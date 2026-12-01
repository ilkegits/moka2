/* Builds www/, the copy of ShiHanzi that goes inside the iPhone app: the website's own files, plus everything the
   website loads from elsewhere (libraries, fonts, stroke data), so the app opens and works without internet.
   Nothing here is committed: www/ is made again for every build. Run: npm run sync
   It stops with a message when index.html no longer has a line it has to change. */
import { build } from 'esbuild';
import { cp, mkdir, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url)), SITE = path.join(HERE, '..'), WWW = path.join(HERE, 'www');
const mod = (...p) => path.join(HERE, 'node_modules', ...p), out = (...p) => path.join(WWW, ...p);

await rm(WWW, { recursive: true, force: true });
await mkdir(out('vendor'), { recursive: true });
for (const f of ['course.js', 'dict', 'lib', 'icons', 'mascots', 'comics', 'mon']) await cp(path.join(SITE, f), out(f), { recursive: true });

// libraries
await cp(mod('hanzi-writer/dist/hanzi-writer.min.js'), out('vendor/hanzi-writer.js'));
await cp(mod('pinyin-pro/dist/index.js'), out('vendor/pinyin-pro.js'));
const bundle = { bundle: true, minify: true, target: 'safari16', logLevel: 'warning', absWorkingDir: HERE };
await build({ ...bundle, stdin: { contents: `export { createClient } from '@supabase/supabase-js'`, resolveDir: HERE }, format: 'esm', outfile: out('vendor/supabase.js') });
await build({ ...bundle, entryPoints: ['native.js'], format: 'iife', outfile: out('native.js') });

// stroke data, named by character code: file names in Chinese can change when a Mac copies them
await mkdir(out('strokes'));
const chars = (await readdir(mod('hanzi-writer-data'))).filter(f => /^.\.json$/u.test(f));
if (chars.length < 9000) throw new Error(`only ${chars.length} characters of stroke data`);
for (let i = 0; i < chars.length; i += 200) await Promise.all(chars.slice(i, i + 200).map(f =>
  cp(mod('hanzi-writer-data', f), out('strokes', f.codePointAt(0).toString(16) + '.json'))));

// fonts: each style sheet and every font file it names
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1';
async function get(url) {
  for (let n = 1; ; n++) {
    try { const r = await fetch(url, { headers: { 'User-Agent': UA } }); if (!r.ok) throw new Error(r.status); return Buffer.from(await r.arrayBuffer()); }
    catch (e) { if (n === 4) throw new Error(`${url}: ${e.message}`); await new Promise(ok => setTimeout(ok, n * 1500)); }
  }
}
const saved = new Map();
async function fontCss(url, name) {
  let css = (await get(url)).toString();
  const files = [...new Set([...css.matchAll(/url\(['"]?((?:https:)?\/\/[^'")]+)['"]?\)/g)].map(m => m[1]))];
  if (!files.length) throw new Error('no font files in ' + url);
  for (let i = 0; i < files.length; i += 12) await Promise.all(files.slice(i, i + 12).map(async f => {
    if (saved.has(f)) return;
    const ext = path.extname(new URL(f, 'https://x').pathname) || '.woff2';   // Long Cang and Liu Jian Mao Cao come as a short address without an ending
    const to = createHash('sha1').update(f).digest('hex').slice(0, 16) + ext;
    saved.set(f, to); await writeFile(out('fonts', to), await get(f.startsWith('//') ? 'https:' + f : f));
  }));
  for (const f of files) css = css.replaceAll(f, saved.get(f));
  await writeFile(out('fonts', name + '.css'), css);
  return `fonts/${name}.css`;
}
await mkdir(out('fonts'));

// the page itself
let html = await readFile(path.join(SITE, 'index.html'), 'utf8');
const swap = (from, to) => { const n = html.split(from).length - 1; if (n !== 1) throw new Error(`index.html has this ${n} times, not once: ${from}`); html = html.replace(from, () => to); };
let n = 0;
for (const [, url] of [...html.matchAll(/<link href="(https:\/\/[^"]+)" rel="stylesheet">/g)]) swap(url, await fontCss(url.replaceAll('&amp;', '&'), 'f' + ++n));
if (n < 4) throw new Error(`only ${n} font style sheets found`);
for (const fam of ['TC', 'HK']) await fontCss(`https://fonts.googleapis.com/css2?family=Noto+Serif+${fam}:wght@400;600;900&display=swap`, 'noto-' + fam);
swap('`https://fonts.googleapis.com/css2?family=Noto+Serif+${fam}:wght@400;600;900&display=swap`', '`fonts/noto-${fam}.css`');
html = html.replace(/<link rel="preconnect"[^>]*>\r?\n/g, '').replace(/<link rel="manifest"[^>]*>\r?\n/, '');
swap('https://cdn.jsdelivr.net/npm/hanzi-writer@3.7.2/dist/hanzi-writer.min.js', 'vendor/hanzi-writer.js');
swap('<script src="https://cdn.jsdelivr.net/npm/pinyin-pro@3.26.0/dist/index.js"></script>', '<script src="vendor/pinyin-pro.js"></script>\n<script src="native.js"></script>');
swap('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.0/+esm', './vendor/supabase.js');
const left = html.match(/<(?:script|link)[^>]+(?:src|href)="https?:[^"]+"/g);
if (left) throw new Error('still loaded from the internet: ' + left.join(' '));

// only for the automatic check in the simulator (.github/workflows/ios.yml); never in a version people get
if (process.env.SHI_SELFTEST) { await cp(path.join(HERE, 'selftest.js'), out('selftest.js')); swap('</body>', '<script src="selftest.js"></script>\n</body>'); }
await writeFile(out('index.html'), html);
console.log(`www: version ${html.match(/APP_VERSION = '([^']+)'/)[1]}, ${chars.length} characters, ${saved.size} font files${process.env.SHI_SELFTEST ? ', WITH SELF-TEST' : ''}`);
