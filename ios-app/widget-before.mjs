/* Draws the widget's gold picture (widget-art.js, widgetBefore) into android/app/src/main/res/drawable-nodpi/widget_before.png.
   Run it again only when the gold look changes:  node widget-before.mjs
   It needs Edge or Chrome on this computer (BROWSER=path to pick one) and the internet, for the fonts.
   With a folder as its argument it also saves a few "after" pictures there, to look at:  node widget-before.mjs <folder> */
import { spawn } from 'node:child_process';
import { existsSync } from 'node:fs';
import { mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url)), LOOK = process.argv[2];
const BROWSER = process.env.BROWSER || ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome'].find(existsSync);
if (!BROWSER) throw new Error('no Edge or Chrome found: set BROWSER to one');
const PAGE = `<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Noto+Serif+SC:wght@400&display=swap" rel="stylesheet">
<link href="https://api.fontshare.com/v2/css?f[]=satoshi@1,2&display=swap" rel="stylesheet">
<link href="https://api.fontshare.com/v2/css?f[]=chillax@500&display=swap" rel="stylesheet">`;
const SAMPLES = [{ h: '茶', py: 'chá', en: ['tea'] }, { h: '朋友', py: 'péngyou', en: ['friend'] }, { h: '认识', py: 'rènshi', en: ['to know', 'to recognize', 'to be familiar with'] },
  { h: '是', py: 'shì', en: ['to be', 'am, is, are'] }, { h: '火车站', py: 'huǒchēzhàn', en: ['train station'] }, { h: '乱七八糟', py: 'luànqībāzāo', en: ['everything in disorder; in a hideous mess'] }];

const profile = await mkdtemp(path.join(tmpdir(), 'widget-art-')), port = 9480 + Math.floor(Math.random() * 400);
const browser = spawn(BROWSER, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(ok => setTimeout(ok, ms));
try {
  let tab;
  for (let i = 0; i < 240 && !tab; i++) { try { tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch (_) {} if (!tab) await sleep(250); }
  if (!tab) throw new Error('the browser did not start');
  const ws = new WebSocket(tab.webSocketDebuggerUrl), waiting = new Map(); let id = 0;
  await new Promise(ok => { ws.onopen = ok; });
  ws.onmessage = e => { const m = JSON.parse(e.data); waiting.get(m.id)?.(m); waiting.delete(m.id); };
  const send = (method, params = {}) => new Promise(ok => { waiting.set(++id, ok); ws.send(JSON.stringify({ id, method, params })); });
  const run = async js => { const r = (await send('Runtime.evaluate', { expression: js, awaitPromise: true, returnByValue: true })).result;
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
  await send('Page.enable');
  const tree = await send('Page.getFrameTree');
  await send('Page.setDocumentContent', { frameId: tree.result.frameTree.frame.id, html: PAGE });
  await sleep(1500);
  await run((await readFile(path.join(HERE, 'widget-art.js'), 'utf8')).replace(/^export /gm, '') + '\n;window.widgetBefore = widgetBefore; window.widgetAfter = widgetAfter; 1');
  const png = async js => Buffer.from((await run(`(async () => (await ${js}).toDataURL('image/png').split(',')[1])()`)), 'base64');
  const missing = await run(`(async () => { await widgetBefore(); const no = []; for (const f of ['800 78px "Baloo 2"', '700 12px Satoshi']) if (!document.fonts.check(f)) no.push(f); return no.join(', '); })()`);
  if (missing) throw new Error('fonts did not load: ' + missing);
  const out = path.join(HERE, 'android/app/src/main/res/drawable-nodpi/widget_before.png');
  await writeFile(out, await png('widgetBefore(480)')); console.log('wrote', out);
  if (LOOK) { await writeFile(path.join(LOOK, 'before.png'), await png('widgetBefore(480)'));
    for (const [i, w] of SAMPLES.entries()) await writeFile(path.join(LOOK, `after-${i + 1}.png`), await png(`widgetAfter(${JSON.stringify(w)}, 480)`)); console.log('wrote samples to', LOOK); }
  await send('Browser.close').catch(() => {});
} finally { browser.kill('SIGKILL'); await sleep(300); await rm(profile, { recursive: true, force: true }).catch(() => {}); }
process.exit(0);
