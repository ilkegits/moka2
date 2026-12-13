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
    // 3.45.321: the rule as a pattern of 2-5 coloured slots: [kind, label, hint] for a slot you fill in, or
    // [kind, label, '', zh, pinyin] for a fixed grammar word shown in Chinese (是, 吗, 也 / 都)
    const P = n.pattern;
    if (n.blocks) E('blocks are gone: use pattern');
    if (!Array.isArray(P) || P.length < 2 || P.length > 5 || P.some(p => !Array.isArray(p) || ![3, 5].includes(p.length) || !KINDS.includes(p[0]) || !p[1] || typeof p[2] !== 'string'
      || p.length === 5 && (!/[一-鿿]/.test(p[3]) || !TONES.test(p[4]) && !/^[a-z /]+$/i.test(p[4])))) E('pattern: 2-5 of [kind, label, hint] or [kind, label, "", zh, pinyin]');
    if (P?.some(p => p[1].length > 16)) E('a pattern label is longer than 16 letters (it will not fit)');
    if (P?.some(p => p.length === 3 && !p[2])) E('a slot you fill in needs a short hint');
    if (P?.some(p => p.length === 5 && [...p[3]].length > 7)) E('a fixed word is longer than 7 characters');
    if (n.extra && (!n.extra.title || !n.extra.text || n.extra.ladder && (!Array.isArray(n.extra.ladder) || n.extra.ladder.length > 6))) E('extra: {title, text, ladder? (max 6)}');
    // examples: 3-5 of {p: [[zh, kind], ...], py, en}; kind '' leaves a piece plain (punctuation, words outside the pattern)
    const X = n.examples, kinds = new Set((P || []).map(p => p[0]));
    if (!Array.isArray(X) || X.length < 3 || X.length > 5 || X.some(x => !x || !Array.isArray(x.p) || !x.p.length || !TONES.test(x.py || '') || !x.en
      || x.p.some(c => !Array.isArray(c) || c.length !== 2 || !c[0] || c[1] !== '' && !kinds.has(c[1])))) E('examples: 3-5 of {p: [[zh, kind from the pattern or ""]], py with tone marks, en}');
    if (X?.some(x => x.p?.filter(c => c[1]).length < 2)) E('each example colours at least two pieces of the pattern');
    if (X?.some(x => /\d/.test(x.py || ''))) E('pinyin must use tone marks, not numbers');
    // 3.45.322: the English is coloured to match ({k:words} marks the words for slot kind k) and written in full
    const enMarks = t => [...String(t || '').matchAll(/\{([a-z]):([^{}]+)\}/g)];
    if (X?.some(x => enMarks(x.en).length < 2)) E('each example\'s English marks at least two slots, like {w:I} {v:drink} {o:tea}');
    if (X?.some(x => enMarks(x.en).some(m => !kinds.has(m[1])))) E('English marks a kind that is not in the pattern');
    if (X?.some(x => /[{}]/.test(String(x.en || '').replace(/\{([a-z]):([^{}]+)\}/g, '')))) E('English has a stray { or }');
    if (X?.some(x => /n't\b|'(m|re|ve|ll|d)\b|\b(it|that|he|she|what|there|here|who|where|how)'s\b/i.test(String(x.en || '').replace(/\{[a-z]:|\}/g, '')))) E("English must be written in full: it is, do not, I am (not it's, don't, I'm)");
    if (X?.some(x => x.p?.some(c => /[<>]/.test(c[0])))) E('no markup inside example pieces');
    const W = n.watch; if (!W || !Array.isArray(W.no) || !W.no.length || !Array.isArray(W.yes) || !W.yes.length || !W.why) E('watch: {no: [..], yes: [..], why}');
    if (n.find != null) { try { new RegExp(n.find); } catch { E('find is not a valid regex'); } }
    if (!('find' in n)) E('needs find (a regex string, or null)');
    if (ERHUA.test(all)) E('erhua (哪儿/一点儿/一会儿…): use Standard Mandarin');
    if (/[—]/.test(all)) E('no long dashes (—)');
  }
  console.log(`HSK ${lv}: ${d.notes.length} notes checked`);
}
console.log(bad ? `${bad} problems` : 'all good'); process.exit(bad ? 1 : 0);
