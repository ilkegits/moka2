/* send-email: Supabase's "Send Email" auth hook. Every sign-up code, password-reset code and other account mail of the
   shared Supabase project goes through here instead of Supabase's own mailer, so each app's mail comes from that app's
   own Gmail and names only that app (before, all three sent from the ShiHanzi Gmail with "ShiHanzi and ShiKanji").

   Which app: the app passes its own web address as the mail's redirect address (MAIL_APP in each app's index.html:
   signUp emailRedirectTo, resend emailRedirectTo, resetPasswordForEmail redirectTo). It reaches us as
   email_data.redirect_to. "shikanji" in it = ShiKanji, "shihangul" = ShiHangul, anything else (ShiHanzi, ShiHanzi2,
   the website, older app versions) = ShiHanzi.

   Secrets (Supabase, Edge Functions, Secrets), all pasted by ilkem:
     SEND_EMAIL_HOOK_SECRET   the hook's secret from Authentication, Auth Hooks (v1,whsec_...): only Supabase can call us
     GMAIL_SHIHANZI_PASS      Google app password of shihanzi.app@gmail.com
     GMAIL_SHIKANJI_PASS      Google app password of the ShiKanji Gmail (address in GMAIL_SHIKANJI_USER)
     GMAIL_SHIHANGUL_PASS     Google app password of shihangul.app@gmail.com
   An app whose Gmail password is missing sends from the ShiHanzi Gmail, still under its own name, so no code is ever lost.
   Deploy with "Verify JWT" OFF: Supabase signs hook calls itself (checked below), it sends no user token. */
import { Webhook } from 'npm:standardwebhooks@1.0.0';
import nodemailer from 'npm:nodemailer@6.9.16';

const env = (k: string) => Deno.env.get(k) ?? '';
const pw = (k: string) => env(k).replace(/\s+/g, '');   // Google shows app passwords in groups of four: spaces pasted with them are dropped
type App = { name: string; user: string; pass: string; colour: string };
const APPS: Record<string, App> = {
  shihanzi:  { name: 'ShiHanzi',  user: env('GMAIL_SHIHANZI_USER') || 'shihanzi.app@gmail.com',  pass: pw('GMAIL_SHIHANZI_PASS'),  colour: '#C8241E' },
  shikanji:  { name: 'ShiKanji',  user: env('GMAIL_SHIKANJI_USER') || 'shikanji.app@gmail.com',  pass: pw('GMAIL_SHIKANJI_PASS'),  colour: '#27408B' },
  shihangul: { name: 'ShiHangul', user: env('GMAIL_SHIHANGUL_USER') || 'shihangul.app@gmail.com', pass: pw('GMAIL_SHIHANGUL_PASS'), colour: '#7436DC' },
};
export const pickApp = (redirect: string) => /shikanji/i.test(redirect) ? 'shikanji' : /shihangul/i.test(redirect) ? 'shihangul' : 'shihanzi';

const esc = (s: string) => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]!));

// one mail: subject, heading, lines before the code, lines after it. No code = a plain notice.
export function letter(kind: string, app: App, code: string) {
  const n = app.name, keep = 'The code works for one hour and only once. Never share it: we will never ask you for it.';
  const t: Record<string, [string, string, string[], string[]]> = {
    signup:           [`${code} is your sign-up code for ${n}`, 'Confirm your email', ['Type this code in the app to finish making your account:'],
                       [keep, 'If you didn’t sign up, you can ignore this email. No account is made without this code.']],
    invite:           [`${code} is your sign-up code for ${n}`, 'Confirm your email', ['Type this code in the app to finish making your account:'], [keep]],
    recovery:         [`${code} is your code for ${n}`, 'Reset your password', ['Type this code in the app to set a new password:'],
                       [keep, 'If you didn’t ask for this, you can ignore this email. Your password stays the same.']],
    magiclink:        [`${code} is your sign-in code for ${n}`, 'Your sign-in code', ['Type this code in the app to sign in:'],
                       [keep, 'If you didn’t ask for this, you can ignore this email.']],
    email_change:     [`${code} is your code for ${n}`, 'Confirm your email', ['Type this code in the app to confirm this email address:'],
                       [keep, 'If you didn’t ask for this, you can ignore this email.']],
    reauthentication: [`${code} is your code for ${n}`, 'Confirm it’s you', ['Type this code in the app to go on:'], [keep]],
  };
  const notice: Record<string, string> = {
    password_changed_notification: 'The password of your account was just changed.',
    email_changed_notification: 'The email address of your account was just changed.',
    phone_changed_notification: 'The phone number of your account was just changed.',
    identity_linked_notification: 'A new way to sign in was just added to your account.',
    identity_unlinked_notification: 'A way to sign in was just removed from your account.',
    mfa_factor_enrolled_notification: 'A new sign-in check was just added to your account.',
    mfa_factor_unenrolled_notification: 'A sign-in check was just removed from your account.',
  };
  let subject: string, head: string, before: string[], after: string[];
  if (t[kind] && code) [subject, head, before, after] = t[kind];
  else { subject = `Your ${n} account`; head = 'Your account'; before = [notice[kind] || 'Something changed in your account.'];
         after = ['If this wasn’t you, reset your password in the app.']; code = ''; }
  const p = (s: string) => `<p style="margin:0 0 12px">${esc(s)}</p>`;
  const html = `<div style="font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;font-size:16px;line-height:1.5;color:#1d1d1f;max-width:480px">`
    + `<h2 style="margin:0 0 16px;color:${app.colour}">${esc(head)}</h2>` + before.map(p).join('')
    + (code ? `<p style="font-size:32px;font-weight:700;letter-spacing:6px;margin:16px 0">${esc(code)}</p>` : '')
    + after.map(p).join('') + `<p style="margin:16px 0 0;font-weight:600">${esc(n)}</p></div>`;
  const text = [head, '', ...before, ...(code ? ['', code, ''] : []), ...after, '', n].join('\n');
  return { subject, html, text };
}

const mailers = new Map<string, ReturnType<typeof nodemailer.createTransport>>();
function mailer(user: string, pass: string) {
  if (!mailers.has(user)) mailers.set(user, nodemailer.createTransport({ host: 'smtp.gmail.com', port: 465, secure: true, auth: { user, pass } }));
  return mailers.get(user)!;
}
async function send(app: App, to: string, kind: string, code: string) {
  const from = app.pass ? app : { ...APPS.shihanzi, name: app.name };   // no password yet: the ShiHanzi Gmail, the app's own name
  const m = letter(kind, app, code);
  await mailer(from.user, from.pass).sendMail({ from: { name: app.name, address: from.user }, to, ...m });
}

const fail = (status: number, message: string) =>
  new Response(JSON.stringify({ error: { http_code: status, message } }), { status, headers: { 'content-type': 'application/json' } });

Deno.serve(async req => {
  if (req.method !== 'POST') return fail(405, 'POST only');
  const body = await req.text();
  let data: any;
  try {
    data = new Webhook(env('SEND_EMAIL_HOOK_SECRET').replace(/^v1,whsec_/, '')).verify(body, Object.fromEntries(req.headers));
  } catch { return fail(401, 'not from Supabase'); }
  const { user, email_data: d } = data;
  const app = APPS[pickApp(d.redirect_to || '')];
  try {
    if (d.email_action_type === 'email_change' && user.new_email) {
      // secure email change: a code to the new address, and (if Supabase made one) a code to the old one
      const jobs = [send(app, user.new_email, 'email_change', d.token_new || d.token)];
      if (d.token && d.token_new) jobs.push(send(app, user.email, 'email_change', d.token));
      await Promise.all(jobs);
    } else await send(app, user.email, d.email_action_type, d.token || '');
  } catch (e) {
    console.error('send failed', app.name, d.email_action_type, String(e));
    return fail(500, 'Could not send the email. Try again in a minute.');
  }
  return new Response('{}', { headers: { 'content-type': 'application/json' } });
});
