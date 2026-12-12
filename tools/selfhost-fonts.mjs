/* Serves a built folder's fonts from the folder itself instead of Google Fonts or Fontshare (see tools/fonts.mjs for
   why: German courts ruled that loading them from Google sends visitors' internet addresses out without consent).
   tools/deploy-site.sh runs it on the website copy for shihanzi.vercel.app before it goes live.
   Run: node tools/selfhost-fonts.mjs <folder>     (needs the internet: Google Fonts, GitHub, Fontshare) */
import { readdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { Fonts } from './fonts.mjs';

const DIR = path.resolve(process.argv[2] || '');
if (!process.argv[2]) throw new Error('usage: node tools/selfhost-fonts.mjs <folder>');

const fonts = new Fonts(path.join(DIR, 'fonts'));
const pages = (await readdir(DIR, { recursive: true })).filter(f => f.endsWith('.html') && !f.startsWith('fonts' + path.sep));
for (const f of pages) {
  const file = path.join(DIR, f), prefix = '../'.repeat(f.split(path.sep).length - 1);
  let html = await readFile(file, 'utf8');
  if (!/fonts\.googleapis\.com|fonts\.gstatic\.com|fontshare\.com/.test(html)) continue;
  html = await fonts.page(html, prefix);
  const left = html.match(/https:\/\/(?:fonts\.googleapis\.com|fonts\.gstatic\.com|api\.fontshare\.com|cdn\.fontshare\.com)[^"'`) ]*/g);
  if (left) throw new Error(`${f} still loads fonts from outside: ${left.join(' ')}`);
  await writeFile(file, html);
}
console.log(`fonts in ${path.join(DIR, 'fonts')}: ${await fonts.readme()}`);
