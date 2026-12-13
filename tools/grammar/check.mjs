// Checks the grammar notes in grammar/hsk<N>.json: node tools/grammar/check.mjs [N ...]
// Every note must have the fields the Read tab's Grammar pages draw, in the right shape, in Standard Mandarin (no erhua).
import fs from 'fs';
const KINDS = ['t', 'w', 'v', 'o', 'x'];
const ERHUA = /(哪儿|这儿|那儿|一点儿|一会儿|好玩儿|事儿|玩儿)/;
const TONES = /[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]/;
const levels = process.argv.slice(2).length ? process.argv.slice(2) : ['1', '2', '3', '4', '5', '6'];
let bad = 0; const ids = new Set();
const err = (lv, id, m) => { bad++; console.log(`HSK ${lv} ${id}: ${m}`); };
for (const lv of levels) {
  const f = new URL(`../../grammar/hsk${lv}.json`, import.meta.url);
  if (!fs.existsSync(f)) { console.log(`HSK ${lv}: no file yet`); continue; }
  let d; try { d = JSON.parse(fs.readFileSync(f, 'utf8')); } catch (e) { err(lv, '-', 'not valid JSON: ' + e.message); continue; }
  if (d.level !== +lv || !d.name || !d.sample || !Array.isArray(d.notes)) { err(lv, '-', 'needs level, name, sample, notes'); continue; }
  if (d.notes.length < 10 || d.notes.length > 20) err(lv, '-', `has ${d.notes.length} notes (10-20 wanted)`);
  for (const n of d.notes) {
    const id = n.id || '?', E = m => err(lv, id, m), all = JSON.stringify(n);
    if (!/^[a-z0-9-]+$/.test(id)) E('id must be lowercase-with-dashes');
    if (ids.has(id)) E('id used twice'); ids.add(id);
    for (const k of ['title', 'tag', 'rule']) if (typeof n[k] !== 'string' || !n[k].trim()) E(`needs ${k}`);
    if (!Array.isArray(n.chips) || n.chips.length < 1 || n.chips.length > 6 || n.chips.some(c => !Array.isArray(c) || c.length !== 2 || !KINDS.includes(c[0]) || !c[1])) E('chips: 1-6 of [kind, label]');
    const B = n.blocks; if (!B || !Array.isArray(B.parts) || B.parts.length < 2 || B.parts.length > 6 || !B.en
      || B.parts.some(p => !Array.isArray(p) || p.length !== 4 || !p[0] || !TONES.test(p[1]) && !/^[a-z]+$/i.test(p[1]) || !KINDS.includes(p[2]) || !p[3])) E('blocks: {parts: 2-6 of [zh, pinyin, kind, label], en}');
    if (B?.parts?.some(p => [...p[0]].length > 6)) E('a block is longer than 6 characters (it will not fit)');
    if (n.extra && (!n.extra.title || !n.extra.text || n.extra.ladder && (!Array.isArray(n.extra.ladder) || n.extra.ladder.length > 6))) E('extra: {title, text, ladder? (max 6)}');
    if (!Array.isArray(n.examples) || n.examples.length !== 3 || n.examples.some(x => !Array.isArray(x) || x.length !== 3 || !/[一-鿿]/.test(x[0]) || !TONES.test(x[1]) || !x[2])) E('examples: exactly 3 of [zh, pinyin with tone marks, english]');
    if (n.examples?.some(x => !/<u>.+?<\/u>/.test(x[0]))) E('each example marks the pattern with <u>…</u>');
    if (n.examples?.some(x => /\d/.test(x[1]))) E('pinyin must use tone marks, not numbers');
    const W = n.watch; if (!W || !Array.isArray(W.no) || !W.no.length || !Array.isArray(W.yes) || !W.yes.length || !W.why) E('watch: {no: [..], yes: [..], why}');
    if (n.find != null) { try { new RegExp(n.find); } catch { E('find is not a valid regex'); } }
    if (!('find' in n)) E('needs find (a regex string, or null)');
    if (ERHUA.test(all)) E('erhua (哪儿/一点儿/一会儿…): use Standard Mandarin');
    if (/[—]/.test(all)) E('no long dashes (—)');
  }
  console.log(`HSK ${lv}: ${d.notes.length} notes checked`);
}
console.log(bad ? `${bad} problems` : 'all good'); process.exit(bad ? 1 : 0);
