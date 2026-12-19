/* ShiHanzi in other languages.
   The app is written in English. This file swaps what is on screen for the phone's language, using lang/<code>.json:
   { "English text": "translation" }. A key may hold {0}, {1}… for the parts that change (numbers, words, names):
   "Lesson {0} of {1}": "Lección {0} de {1}". So an update only needs its new lines added to the four files, and no
   screen in index.html has to know about languages. English phones load nothing.
   Chinese text (lang="zh"), what people type and their own deck names are left alone. */
(() => {
  const LANGS = ['es', 'fr', 'de', 'pt'];
  let code = new URLSearchParams(location.search).get('lang');
  if (code) localStorage.setItem('shi.lang', code);
  code = localStorage.getItem('shi.lang') || (navigator.language || 'en').slice(0, 2).toLowerCase();
  if (!LANGS.includes(code)) return;
  let dict = null;
  try {   // read before the app draws, so no English flashes first
    const r = new XMLHttpRequest(); r.open('GET', `lang/${code}.json`, false); r.send();
    if (r.status === 200 || r.status === 0) dict = JSON.parse(r.responseText);
  } catch { }
  if (!dict) return;
  document.documentElement.lang = code === 'pt' ? 'pt-BR' : code;

  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const patterns = Object.keys(dict).filter(k => /\{\d\}/.test(k))
    .sort((a, b) => b.replace(/\{\d\}/g, '').length - a.replace(/\{\d\}/g, '').length)   // the most exact one first
    .map(k => {
      const order = [];
      const re = new RegExp('^' + k.split(/\{(\d)\}/).map((p, i) => i % 2 ? (order.push(p), '(.+?)') : esc(p)).join('') + '$', 's');
      return { re, order, to: dict[k] };
    });

  const ours = new Set();   // what this file has written, so it is never looked up again
  const misses = window.SHI_MISSES = new Set();   // English still on screen: the list of what to translate next
  function look(s) {
    if (ours.has(s)) return null;
    if (Object.hasOwn(dict, s)) return dict[s];
    for (const p of patterns) {
      const m = p.re.exec(s);
      if (m) return p.to.replace(/\{(\d)\}/g, (_, n) => { const got = m[p.order.indexOf(n) + 1]; return dict[got] ?? got; });
    }
    if (/[A-Za-z]{2}/.test(s)) misses.add(s);
    return null;
  }
  function translate(s) {
    const t = s.trim().replace(/\s+/g, ' ');
    if (!t) return null;
    const out = look(t);
    if (out == null || out === t) return null;
    ours.add(out);
    return s.match(/^\s*/)[0] + out + s.match(/\s*$/)[0];
  }

  const ATTRS = ['aria-label', 'placeholder', 'title', 'alt'];
  const SKIP = 'script,style,textarea,[lang^="zh"],[lang^="yue"],[translate="yes"],[contenteditable="true"]';
  const skipped = el => !el || !!el.closest(SKIP);
  function text(n) {
    if (skipped(n.parentElement)) return;
    const out = translate(n.nodeValue);
    if (out != null) n.nodeValue = out;
  }
  function attrs(el) {
    if (el.closest('[lang^="zh"],[lang^="yue"]')) return;
    for (const a of ATTRS) {
      const v = el.getAttribute(a), out = v && translate(v);
      if (out != null) el.setAttribute(a, out);
    }
  }
  function walk(root) {
    if (root.nodeType === 3) return text(root);
    if (root.nodeType !== 1) return;
    attrs(root);
    const w = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) n.nodeType === 3 ? text(n) : attrs(n);
  }
  new MutationObserver(list => {
    for (const m of list) {
      if (m.type === 'childList') m.addedNodes.forEach(walk);
      else if (m.type === 'characterData') text(m.target);
      else attrs(m.target);
    }
  }).observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS });
  document.addEventListener('DOMContentLoaded', () => walk(document.body));
})();
