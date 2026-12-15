/* apple-token: keeps each Sign in with Apple account's refresh token, so Delete account can revoke it. Apple requires
   that (App Review 5.1.1(v)): deleting an account that signed in with Apple must also end the app's access at Apple.
   Called by the app (index.html, CLOUD.native and CLOUD.remove) with the person's own sign-in:
     POST { code }          right after an Apple sign-in in the iPhone app: trades Apple's one-time code (valid 5 minutes)
                            for a refresh token and keeps it in public.apple_tokens (tools/cloud/apple-tokens.sql)
     POST { revoke: true }  in Delete account, before delete_me: asks Apple to revoke it, then forgets it. Fine to call for
                            accounts that never used Apple: there is nothing to revoke, the answer is { revoked: false }
   Secrets (Supabase, Edge Functions, Secrets): APPLE_TEAM_ID, APPLE_KEY_ID, APPLE_CLIENT_ID (app.shihanzi.ios) and
   APPLE_PRIVATE_KEY (the text of the Sign in with Apple .p8 key). SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY come with
   every function. No packages: Deno's own crypto and fetch. */
const env = (k: string) => Deno.env.get(k) ?? '';
const SB = env('SUPABASE_URL');
// the server key: the classic service-role key, else the first of the project's new secret keys (sb_secret_...)
const SRK = env('SUPABASE_SERVICE_ROLE_KEY') || (() => { try { return Object.values(JSON.parse(env('SUPABASE_SECRET_KEYS') || '{}'))[0] as string || ''; } catch { return ''; } })();
const srvAuth: Record<string, string> = SRK.startsWith('eyJ') ? { Authorization: `Bearer ${SRK}` } : {};   // new secret keys go in apikey only
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type' };
const json = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CORS, 'content-type': 'application/json' } });
const b64u = (b: ArrayBuffer | Uint8Array) => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const db = (path: string, init: RequestInit = {}) => fetch(`${SB}/rest/v1/${path}`,
  { ...init, headers: { apikey: SRK, ...srvAuth, 'content-type': 'application/json', ...(init.headers || {}) } });

// Apple's "client secret": a short-lived token signed with the Sign in with Apple key (ES256)
async function clientSecret() {
  const pem = env('APPLE_PRIVATE_KEY').replace(/-----[^-]+-----|\\n|\s/g, '');
  const key = await crypto.subtle.importKey('pkcs8', Uint8Array.from(atob(pem), c => c.charCodeAt(0)),
    { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  const now = Math.floor(Date.now() / 1000), enc = (o: unknown) => b64u(new TextEncoder().encode(JSON.stringify(o)));
  const head = enc({ alg: 'ES256', kid: env('APPLE_KEY_ID') });
  const body = enc({ iss: env('APPLE_TEAM_ID'), iat: now, exp: now + 300, aud: 'https://appleid.apple.com', sub: env('APPLE_CLIENT_ID') });
  const sig = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, key, new TextEncoder().encode(`${head}.${body}`));
  return `${head}.${body}.${b64u(sig)}`;
}
const apple = async (path: string, form: Record<string, string>) => fetch(`https://appleid.apple.com/auth/${path}`, {
  method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' },
  body: new URLSearchParams({ client_id: env('APPLE_CLIENT_ID'), client_secret: await clientSecret(), ...form }) });

Deno.serve(async req => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: CORS });
  if (req.method !== 'POST') return json({ error: 'POST only' }, 405);
  // who is asking: their own sign-in token, checked by Supabase
  const who = await fetch(`${SB}/auth/v1/user`, { headers: { apikey: SRK, Authorization: req.headers.get('Authorization') ?? '' } });
  if (!who.ok) return json({ error: 'not signed in' }, 401);
  const uid = (await who.json()).id as string;
  const body = await req.json().catch(() => ({}));
  try {
    if (typeof body.code === 'string' && body.code) {
      const r = await apple('token', { code: body.code, grant_type: 'authorization_code' });
      const t = await r.json().catch(() => ({}));
      if (!r.ok || !t.refresh_token) return json({ error: 'apple said no', detail: t.error || r.status }, 502);
      const w = await db('apple_tokens', { method: 'POST', headers: { Prefer: 'resolution=merge-duplicates' },
        body: JSON.stringify({ user_id: uid, refresh_token: t.refresh_token, updated_at: new Date().toISOString() }) });
      if (!w.ok) return json({ error: 'could not keep it', detail: w.status }, 500);
      return json({ kept: true });
    }
    if (body.revoke === true) {
      const q = await db(`apple_tokens?user_id=eq.${uid}&select=refresh_token`);
      if (!q.ok) return json({ error: 'could not read it', detail: q.status }, 500);
      const rows = await q.json();
      if (!rows?.length) return json({ revoked: false });
      const r = await apple('revoke', { token: rows[0].refresh_token, token_type_hint: 'refresh_token' });
      if (!r.ok) return json({ error: 'apple said no', detail: r.status }, 502);
      await db(`apple_tokens?user_id=eq.${uid}`, { method: 'DELETE' });
      return json({ revoked: true });
    }
    return json({ error: 'send { code } or { revoke: true }' }, 400);
  } catch (e) {
    return json({ error: String((e as Error)?.message || e) }, 500);
  }
});
