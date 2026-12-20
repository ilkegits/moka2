// Puts the translated store listing and pictures on App Store Connect. It only ever touches a version that is still
// being prepared, and it never submits anything for review.
//   node upload.mjs            says what it would do
//   node upload.mjs --apply    does it
import { sign, createHash } from 'node:crypto';
import { readFileSync, existsSync } from 'node:fs';
import { homedir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PICS = path.join(homedir(), 'HANZI', 'app-store-redesign', 'i18n');
const APPLY = process.argv.includes('--apply');
const dir = homedir() + '/.shicards/apple/';
const ids = Object.fromEntries(readFileSync(dir + 'ids.txt', 'utf8').split(/\r?\n/).map(l => l.split(/:\s*|=\s*/)).filter(x => x.length >= 2).map(([k, ...v]) => [k.trim(), v.join(':').trim()]));
const b64u = b => Buffer.from(b).toString('base64url');
async function api(method, url, data) {
  const now = Math.floor(Date.now() / 1000);
  const head = b64u(JSON.stringify({ alg: 'ES256', kid: ids['Key ID'], typ: 'JWT' }));
  const body = b64u(JSON.stringify({ iss: ids['Issuer ID'], iat: now, exp: now + 900, aud: 'appstoreconnect-v1' }));
  const sig = b64u(sign('sha256', Buffer.from(`${head}.${body}`), { key: readFileSync(dir + `AuthKey_${ids['Key ID']}.p8`, 'utf8'), dsaEncoding: 'ieee-p1363' }));
  const res = await fetch('https://api.appstoreconnect.apple.com' + url, { method, headers: { Authorization: `Bearer ${head}.${body}.${sig}`, 'Content-Type': 'application/json' }, body: data ? JSON.stringify({ data }) : undefined });
  if (res.status === 204) return null;
  const json = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(`${method} ${url.split('?')[0]} ${res.status}: ` + (json.errors || []).map(e => e.detail).join('; '));
  return json;
}

async function pictures(locId, type, files) {
  const sets = await api('GET', `/v1/appStoreVersionLocalizations/${locId}/appScreenshotSets?limit=50`);
  const set = sets.data.find(s => s.attributes.screenshotDisplayType === type) || (await api('POST', '/v1/appScreenshotSets', { type: 'appScreenshotSets',
    attributes: { screenshotDisplayType: type }, relationships: { appStoreVersionLocalization: { data: { type: 'appStoreVersionLocalizations', id: locId } } } })).data;
  const old = (await api('GET', `/v1/appScreenshotSets/${set.id}/appScreenshots?limit=50`)).data;
  for (const o of old) await api('DELETE', `/v1/appScreenshots/${o.id}`);   // a new language starts with copies of nothing or of old ones
  const made = [];
  for (const f of files) {
    const bytes = readFileSync(f);
    const r = (await api('POST', '/v1/appScreenshots', { type: 'appScreenshots', attributes: { fileName: path.basename(f), fileSize: bytes.length },
      relationships: { appScreenshotSet: { data: { type: 'appScreenshotSets', id: set.id } } } })).data;
    for (const op of r.attributes.uploadOperations) {
      const res = await fetch(op.url, { method: op.method, headers: Object.fromEntries(op.requestHeaders.map(h => [h.name, h.value])), body: bytes.subarray(op.offset, op.offset + op.length) });
      if (!res.ok) throw new Error(`part upload ${res.status}`);
    }
    await api('PATCH', `/v1/appScreenshots/${r.id}`, { type: 'appScreenshots', id: r.id, attributes: { uploaded: true, sourceFileChecksum: createHash('md5').update(bytes).digest('hex') } });
    made.push(r.id);
  }
  await api('PATCH', `/v1/appScreenshotSets/${set.id}/relationships/appScreenshots`, made.map(id => ({ type: 'appScreenshots', id })));
}

const listing = JSON.parse(readFileSync(path.join(HERE, 'listing.json'), 'utf8'));
listing['es-MX'] = listing['es-ES'];   // the US store's Spanish speakers read this one
const app = (await api('GET', '/v1/apps?filter[bundleId]=app.shihanzi.ios')).data[0];
const versions = (await api('GET', `/v1/apps/${app.id}/appStoreVersions?limit=5`)).data;
const version = versions.find(v => ['PREPARE_FOR_SUBMISSION', 'DEVELOPER_REJECTED', 'REJECTED', 'METADATA_REJECTED'].includes(v.attributes.appStoreState));
const info = (await api('GET', `/v1/apps/${app.id}/appInfos`)).data.find(i => i.attributes.state !== 'READY_FOR_DISTRIBUTION' && i.attributes.state !== 'WAITING_FOR_REVIEW');
if (!version || !info) { console.log('No version is open for changes. Versions:', versions.map(v => `${v.attributes.versionString} ${v.attributes.appStoreState}`).join(', ')); process.exit(1); }
const vLocs = (await api('GET', `/v1/appStoreVersions/${version.id}/appStoreVersionLocalizations?limit=50`)).data;
const iLocs = (await api('GET', `/v1/appInfos/${info.id}/appInfoLocalizations?limit=50`)).data;
const en = vLocs.find(l => l.attributes.locale === 'en-US').attributes, enInfo = iLocs.find(l => l.attributes.locale === 'en-US').attributes;

for (const [locale, t] of Object.entries(listing)) {
  const lang = locale.slice(0, 2), files = pre => Array.from({ length: 9 }, (_, i) => path.join(PICS, lang, `${pre}-${i + 1}.png`));
  const missing = [...files('iphone61'), ...files('ipad')].filter(f => !existsSync(f));
  if (missing.length) throw new Error(`${locale}: ${missing.length} pictures missing, first ${missing[0]}`);
  console.log(APPLY ? 'uploading' : 'would upload', version.attributes.versionString, locale, `"${t.name}"`, '+ 18 pictures');
  if (!APPLY) continue;
  const words = { description: t.description.replaceAll('shihanzi.vercel.app', new URL(en.marketingUrl).host), keywords: t.keywords, promotionalText: t.promotionalText,
    whatsNew: t.whatsNew, supportUrl: en.supportUrl, marketingUrl: en.marketingUrl };
  let v = vLocs.find(l => l.attributes.locale === locale);
  if (v) await api('PATCH', `/v1/appStoreVersionLocalizations/${v.id}`, { type: 'appStoreVersionLocalizations', id: v.id, attributes: words });
  else v = (await api('POST', '/v1/appStoreVersionLocalizations', { type: 'appStoreVersionLocalizations', attributes: { locale, ...words }, relationships: { appStoreVersion: { data: { type: 'appStoreVersions', id: version.id } } } })).data;
  const head = { name: t.name, subtitle: t.subtitle, privacyPolicyUrl: enInfo.privacyPolicyUrl };
  const i = (await api('GET', `/v1/appInfos/${info.id}/appInfoLocalizations?limit=50`)).data.find(l => l.attributes.locale === locale);   // adding a version language may have made it
  if (i) await api('PATCH', `/v1/appInfoLocalizations/${i.id}`, { type: 'appInfoLocalizations', id: i.id, attributes: head });
  else await api('POST', '/v1/appInfoLocalizations', { type: 'appInfoLocalizations', attributes: { locale, ...head }, relationships: { appInfo: { data: { type: 'appInfos', id: info.id } } } });
  await pictures(v.id, 'APP_IPHONE_61', files('iphone61'));
  await pictures(v.id, 'APP_IPAD_PRO_3GEN_129', files('ipad'));
}
