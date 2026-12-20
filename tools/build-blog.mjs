/* Builds the blog of shihanzi.app from the posts in blog/<language>/<slug>.md.
   Run: node tools/build-blog.mjs        (tools/deploy-site.sh runs it before every deploy)
   Writes, all inside site/:
     blog/index.html                       the blog's front page, all three languages
     blog/<language>/index.html            one list per language (chinese, japanese, korean)
     blog/<language>/<slug>/index.html     one page per post
     blog/feed.xml, sitemap.xml, robots.txt, llms.txt
   and puts the newest guides of each language into the front page (index.html, between <!-- blog:cards --> markers).

   A post is Markdown with a small header:
     ---
     title: How to learn Chinese characters
     description: One or two sentences for Google and for the list of posts.
     answer: The short answer, two or three sentences. It sits in a box at the top: search engines and AI assistants quote it.
     date: 2026-12-19
     updated: 2026-12-19            (optional)
     glyph: 写                       (the character on the post's card)
     ---
   The body knows: ## and ### headings, paragraphs, - and 1. lists, | tables |, > quotes, **bold**, [links](url),
   {{strokes 人 大 好}} (characters that write themselves, stroke by stroke), {{cta}} (the app box; without it the box
   goes before the second ## heading). A "## Frequently asked questions" section with ### questions becomes FAQ markup. */
import { readdir, readFile, writeFile, mkdir, rm } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC = path.join(ROOT, 'blog'), SITE = path.join(ROOT, 'site'), OUT = path.join(SITE, 'blog');
const BASE = 'https://shihanzi.app';
const STORE = 'https://apps.apple.com/app/id6845752424';

const LANGS = {
  chinese: { key: 'hanzi', app: 'ShiHanzi', label: 'Chinese', lang: 'zh-Hans', font: 'Noto Sans SC', glyph: '汉', live: true,
    acc: '#B23A2C', accd: '#9A3024', grid: '#E3B9B1', wash: '#FBF3F1', line: '#ECE8E4', icon: 'icon-hanzi.svg', shot: 'app-write.webp',
    blurb: 'Learn Chinese characters by writing them: how to remember hanzi, HSK levels, stroke order, and the apps that help.' },
  japanese: { key: 'kanji', app: 'ShiKanji', label: 'Japanese', lang: 'ja', font: 'Noto Sans JP', glyph: '漢', live: false,
    acc: '#27408B', accd: '#1D3170', grid: '#B8C3E6', wash: '#F3F5FB', line: '#E6E9F0', icon: 'icon-kanji.svg', shot: 'kanji-write.webp',
    blurb: 'Learn Japanese kanji by writing them: how to remember kanji, JLPT levels, stroke order, and study plans that work.' },
  korean: { key: 'hangul', app: 'ShiHangul', label: 'Korean', lang: 'ko', font: 'Noto Sans KR', glyph: '한', live: false,
    acc: '#7F3378', accd: '#682862', grid: '#DDBBD8', wash: '#FAF4F9', line: '#EDE7EC', icon: 'icon-hangul.svg', shot: null,
    blurb: 'Learn Korean from the alphabet up: Hangul in a day, pronunciation, TOPIK levels, and how to make words stick.' }
};
const ORDER = ['chinese', 'japanese', 'korean'];

/* ---------- reading the posts ---------- */
const esc = t => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const CJK = /[぀-ヿ㐀-䶿一-鿿豈-﫿가-힯ᄀ-ᇿ㄰-㆏　-〿！-｠]+/g;
const slugify = t => t.toLowerCase().replace(/<[^>]+>/g, '').replace(/&[a-z]+;/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

function inline(t, L) {
  let h = esc(t);
  h = h.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, txt, url) => {
    const ext = /^https?:/.test(url) && !url.startsWith(BASE);
    return `<a href="${url}"${ext ? ' rel="noopener"' : ''}>${txt}</a>`;
  });
  h = h.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  h = h.replace(/(^|[^\w*])\*([^*\n]+)\*(?!\w)/g, '$1<em>$2</em>');
  // Chinese, Japanese and Korean words get their language, so the right font and voice is used (not inside tags)
  h = h.split(/(<[^>]+>)/).map(part => part.startsWith('<') ? part : part.replace(CJK, m => /^[　-〿！-｠]+$/.test(m) ? m : `<span lang="${L.lang}">${m}</span>`)).join('');
  return h;
}

function parse(src, L) {
  const lines = src.replace(/\r/g, '').split('\n');
  const out = [], toc = [], faq = [];
  let i = 0, h2n = 0, ctaDone = false, inFaq = false, faqQ = null;
  const para = [];
  const flush = () => { if (para.length) { const t = para.join(' '); out.push(`<p>${inline(t, L)}</p>`); if (faqQ) faqQ.a.push(t); para.length = 0; } };
  const pushCta = () => { out.push('{{CTA}}'); ctaDone = true; };
  while (i < lines.length) {
    const ln = lines[i];
    if (!ln.trim()) { flush(); i++; continue; }
    let m;
    if ((m = ln.match(/^(#{2,3})\s+(.*)$/))) {
      flush();
      const lvl = m[1].length, text = m[2].trim();
      if (lvl === 2) {
        h2n++;
        if (h2n === 2 && !ctaDone && !src.includes('{{cta}}')) pushCta();
        inFaq = /^frequently asked questions$|^faq$/i.test(text);
        faqQ = null;
        const id = slugify(text);
        toc.push({ id, text: inline(text, L) });
        out.push(`<h2 id="${id}">${inline(text, L)}</h2>`);
      } else {
        if (inFaq) { faqQ = { q: text, a: [] }; faq.push(faqQ); }
        out.push(`<h3 id="${slugify(text)}">${inline(text, L)}</h3>`);
      }
      i++; continue;
    }
    if ((m = ln.match(/^\{\{strokes\s+(.+)\}\}\s*$/))) {
      flush();
      const chars = m[1].trim().split(/\s+/);
      out.push(`<div class="strokes" data-lang="${L.key}">${chars.map(c => `<button type="button" class="sbox" data-c="${esc(c)}" aria-label="Play the stroke order of ${esc(c)}"><span class="sfall" lang="${L.lang}">${esc(c)}</span></button>`).join('')}<p class="scap">Tap a box to watch the stroke order again.</p></div>`);
      i++; continue;
    }
    if (/^\{\{cta\}\}\s*$/.test(ln)) { flush(); pushCta(); i++; continue; }
    if (/^\|/.test(ln)) {
      flush();
      const rows = [];
      while (i < lines.length && /^\|/.test(lines[i])) { rows.push(lines[i]); i++; }
      const cells = r => r.replace(/^\||\|\s*$/g, '').split('|').map(c => c.trim());
      const head = cells(rows[0]), body = rows.slice(2).map(cells);
      out.push(`<div class="tbl"><table><thead><tr>${head.map(c => `<th>${inline(c, L)}</th>`).join('')}</tr></thead><tbody>${body.map(r => `<tr>${r.map(c => `<td>${inline(c, L)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`);
      continue;
    }
    if (/^\s*([-*]|\d+\.)\s+/.test(ln)) {
      flush();
      const ordered = /^\s*\d+\./.test(ln), items = [];
      while (i < lines.length && /^\s*([-*]|\d+\.)\s+/.test(lines[i])) {
        let it = lines[i].replace(/^\s*([-*]|\d+\.)\s+/, ''); i++;
        while (i < lines.length && /^\s{2,}\S/.test(lines[i]) && !/^\s*([-*]|\d+\.)\s+/.test(lines[i])) { it += ' ' + lines[i].trim(); i++; }
        items.push(it);
      }
      if (faqQ) faqQ.a.push(items.join('; '));
      const tag = ordered ? 'ol' : 'ul';
      out.push(`<${tag}>${items.map(t => `<li>${inline(t, L)}</li>`).join('')}</${tag}>`);
      continue;
    }
    if (/^>\s?/.test(ln)) {
      flush();
      const q = [];
      while (i < lines.length && /^>\s?/.test(lines[i])) { q.push(lines[i].replace(/^>\s?/, '')); i++; }
      out.push(`<blockquote><p>${inline(q.join(' '), L)}</p></blockquote>`);
      continue;
    }
    para.push(ln.trim()); i++;
  }
  flush();
  if (!ctaDone) out.push('{{CTA}}');
  return { html: out.join('\n'), toc, faq };
}

function front(src) {
  const m = src.replace(/\r/g, '').match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) throw new Error('post has no --- header');
  const meta = {};
  for (const l of m[1].split('\n')) { const k = l.match(/^(\w+):\s*(.*)$/); if (k) meta[k[1]] = k[2].trim().replace(/^"(.*)"$/, '$1'); }
  return { meta, body: m[2] };
}

/* ---------- page pieces ---------- */
const fmtDate = d => new Date(d + 'T12:00:00Z').toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
const readMins = body => { const words = (body.match(/[A-Za-z']+/g) || []).length, cjk = (body.match(CJK) || []).join('').length; return Math.max(3, Math.round((words + cjk / 2) / 220)); };

function fontLinks(pageText, langs) {
  const chars = [...new Set((pageText.match(CJK) || []).join(''))].join('');
  const links = [
    '<link href="https://api.fontshare.com/v2/css?f[]=satoshi@1,2&display=swap" rel="stylesheet">',
    '<link href="https://api.fontshare.com/v2/css?f[]=chillax@500,600,700&display=swap" rel="stylesheet">'
  ];
  if (chars) for (const L of langs) links.push(`<link href="https://fonts.googleapis.com/css2?family=${L.font.replace(/ /g, '+')}:wght@400;600&text=${encodeURIComponent(chars)}&display=swap" rel="stylesheet">`);
  return links.join('\n');
}

const vars = L => `--acc:${L.acc};--acc-d:${L.accd};--grid:${L.grid};--wash:${L.wash};--line:${L.line};--hz:'${L.font}', system-ui, sans-serif;`;

function head({ title, desc, url, L, langs, text, ld, type = 'website', extra = '' }) {
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="only light">
<meta name="theme-color" content="#FFFFFF">
<title>${esc(title)}</title>
<meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${url}">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(desc)}">
<meta property="og:url" content="${url}">
<meta property="og:image" content="${BASE}/og.png">
<meta property="og:type" content="${type}">
<meta property="og:site_name" content="ShiHanzi">
<meta name="twitter:card" content="summary_large_image">
${L && L.live ? '<meta name="apple-itunes-app" content="app-id=6845752424">\n' : ''}<link rel="icon" href="/favicon-64.png">
<link rel="alternate" type="application/rss+xml" title="ShiHanzi blog" href="${BASE}/blog/feed.xml">
<script>if (location.hostname.endsWith('github.io')) location.replace('${url}');</script>
${fontLinks(text, langs)}
<link rel="stylesheet" href="/blog/blog.css">
${extra}<script type="application/ld+json">${JSON.stringify(ld)}</script>
</head>`;
}

function topbar(L) {
  const app = L || LANGS.chinese;
  return `<header class="top wrap">
  <a class="brand" href="/${L && L.key !== 'hanzi' ? '?app=' + L.key : ''}"><img src="/img/${app.icon}" alt="" width="34" height="34">${app.app}</a>
  <nav aria-label="Blog">${ORDER.map(k => `<a href="/blog/${k}/"${L === LANGS[k] ? ' aria-current="true"' : ''}>${LANGS[k].label}</a>`).join('')}</nav>
  ${app.live ? `<a class="btn btn-sm" href="${STORE}">Get the app</a>` : ''}
</header>`;
}

function footer() {
  return `<footer class="foot">
  <div class="wrap">
    <div class="foot-row">
      <a class="brand" href="/"><img src="/img/icon-hanzi.svg" alt="" width="28" height="28">ShiHanzi</a>
      <nav aria-label="More">
        <a href="/blog/">Blog</a>${ORDER.map(k => `<a href="/blog/${k}/">${LANGS[k].label} guides</a>`).join('')}
        <a href="/privacy.html">Privacy</a><a href="/support.html">Support</a>
        <a href="https://www.instagram.com/shihanzi.app/" rel="noopener">Instagram</a><a href="https://www.tiktok.com/@shihanzi.app" rel="noopener">TikTok</a>
      </nav>
    </div>
    <p class="small">ShiHanzi (Chinese), ShiKanji (Japanese) and ShiHangul (Korean): flashcard apps where you write every word from memory. © 2026 ShiHanzi. Apple and the App Store are trademarks of Apple Inc.</p>
  </div>
</footer>`;
}

function ctaBox(L, where) {
  if (L.live) return `<aside class="cta-box${where === 'end' ? ' end' : ''}">
  ${L.shot ? `<div class="cta-phone"><img src="/img/${L.shot}" width="390" height="844" loading="lazy" alt="${L.app}'s writing screen: a word written by hand and marked correct."></div>` : ''}
  <div>
    <p class="cta-k"><img src="/img/${L.icon}" alt="" width="28" height="28">${L.app}</p>
    <p class="cta-h">${where === 'end' ? 'Put this into practice tonight' : 'Practise this by writing, not just reading'}</p>
    <p class="cta-p">${L.app} shows you a word and an empty box. You write the characters from memory, it checks every stroke, and brings each word back right before you would forget it. HSK 1 to 9, Simplified, Traditional and Cantonese.</p>
    <a class="getapp" href="${STORE}"><img src="/img/app-store-badge.svg" width="150" height="50" alt="Download on the App Store"></a>
    <p class="cta-n">Your first lesson is free. Then 7 days of Plus free.</p>
  </div>
</aside>`;
  return `<aside class="cta-box soon${where === 'end' ? ' end' : ''}">
  <div>
    <p class="cta-k"><img src="/img/${L.icon}" alt="" width="28" height="28">${L.app}</p>
    <p class="cta-h">${L.app} is coming soon</p>
    <p class="cta-p">${L.key === 'kanji'
      ? 'ShiKanji is a flashcard app for Japanese where you write every kanji by hand from memory, and the app checks each stroke. It is coming to the App Store soon.'
      : 'ShiHangul is a flashcard app for Korean where you type every word in Hangul from memory, and the app brings it back right before you would forget it. It is coming to the App Store soon.'}</p>
    <p class="cta-p">Follow <a href="https://www.instagram.com/shihanzi.app/" rel="noopener">@shihanzi.app on Instagram</a> or <a href="https://www.tiktok.com/@shihanzi.app" rel="noopener">TikTok</a> to hear the day it opens. Learning Chinese too? <a href="/blog/chinese/">ShiHanzi</a> is out now.</p>
  </div>
</aside>`;
}

function card(p, L, showLang) {
  return `<a class="pcard" href="/blog/${p.langKey}/${p.slug}/" style="${vars(L)}">
  <span class="cell"><b lang="${L.lang}">${esc(p.meta.glyph || L.glyph)}</b></span>
  ${showLang ? `<small class="plang">${L.label}</small>` : ''}<h3>${esc(p.meta.title)}</h3>
  <p>${esc(p.meta.description)}</p>
  <span class="more">Read the guide</span>
</a>`;
}

/* the stroke boxes: Hanzi Writer, with ShiKanji's own Japanese stroke files where the site has them */
const STROKE_JS = `<script src="https://cdn.jsdelivr.net/npm/hanzi-writer@3.7.2/dist/hanzi-writer.min.js" defer></script>
<script>
addEventListener('DOMContentLoaded', () => {
  if (!window.HanziWriter) return;
  const ja = { '人': '4eba', '山': '5c71', '日': '65e5', '水': '6c34' };
  const acc = getComputedStyle(document.body).getPropertyValue('--acc').trim();
  document.querySelectorAll('.strokes').forEach(row => {
    const jp = row.dataset.lang === 'kanji';
    row.querySelectorAll('.sbox').forEach(b => {
      const c = b.dataset.c, size = b.clientWidth;
      const opts = { width: size, height: size, padding: Math.round(size * .1), showOutline: true, showCharacter: false, strokeColor: '#1C1A19', outlineColor: '#E9E4E0',
        radicalColor: null, strokeAnimationSpeed: 1, delayBetweenStrokes: 220, highlightColor: acc };
      if (jp && ja[c]) opts.charDataLoader = (ch, ok, bad) => fetch('/strokes/ja-' + ja[c] + '.json').then(r => r.json()).then(ok, bad);
      if (jp && !ja[c]) return;   // Hanzi Writer's data is Chinese stroke order: for other kanji, keep the plain character
      const w = HanziWriter.create(b, c, { ...opts, onLoadCharDataSuccess: () => b.classList.add('ready') });
      const play = () => { w.hideCharacter(); w.animateCharacter(); };
      b.addEventListener('click', play);
      new IntersectionObserver((es, ob) => { if (es[0].isIntersecting) { ob.disconnect(); setTimeout(play, 300); } }, { threshold: .6 }).observe(b);
    });
  });
});
</script>`;

/* ---------- pages ---------- */
function postPage(p, all) {
  const L = LANGS[p.langKey], url = `${BASE}/blog/${p.langKey}/${p.slug}/`;
  const { html, toc, faq } = parse(p.body, L);
  const updated = p.meta.updated || p.meta.date;
  const related = all.filter(q => q.langKey === p.langKey && q !== p).slice(0, 3);
  const ld = { '@context': 'https://schema.org', '@graph': [
    { '@type': 'BlogPosting', headline: p.meta.title, description: p.meta.description, datePublished: p.meta.date, dateModified: updated,
      mainEntityOfPage: url, url, image: `${BASE}/og.png`, inLanguage: 'en', about: `Learning ${L.label}`,
      author: { '@type': 'Organization', name: 'The ShiHanzi team', url: BASE + '/' },
      publisher: { '@type': 'Organization', name: 'ShiHanzi', url: BASE + '/', logo: { '@type': 'ImageObject', url: `${BASE}/img/icon-512.png` } } },
    { '@type': 'BreadcrumbList', itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'Blog', item: `${BASE}/blog/` },
      { '@type': 'ListItem', position: 2, name: `${L.label} guides`, item: `${BASE}/blog/${p.langKey}/` },
      { '@type': 'ListItem', position: 3, name: p.meta.title, item: url }] },
    ...(faq.length ? [{ '@type': 'FAQPage', mainEntity: faq.map(f => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a.join(' ').replace(/\*\*|\[|\]\([^)]*\)/g, '') } })) }] : [])
  ] };
  const body = html.replace('{{CTA}}', ctaBox(L, 'mid')).replace(/\n\{\{CTA\}\}/g, '');
  const hasStrokes = body.includes('class="strokes"');
  const text = p.body + p.meta.title + related.map(r => r.meta.glyph || '').join('') + L.glyph;
  return `${head({ title: `${p.meta.title} | ${L.app}`, desc: p.meta.description, url, L, langs: [L], text, ld, type: 'article',
    extra: `<meta property="article:published_time" content="${p.meta.date}">\n<meta property="article:modified_time" content="${updated}">\n` })}
<body style="${vars(L)}">
${topbar(L)}
<main class="wrap post">
  <article>
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/blog/">Blog</a><span aria-hidden="true">/</span><a href="/blog/${p.langKey}/">${L.label}</a></nav>
    <h1>${inline(p.meta.title, L)}</h1>
    <p class="dek">${inline(p.meta.description, L)}</p>
    <p class="byline">By the ShiHanzi team · <time datetime="${updated}">${p.meta.updated ? 'Updated ' : ''}${fmtDate(updated)}</time> · ${readMins(p.body)} min read</p>
    ${p.meta.answer ? `<div class="answer"><p class="answer-k"><span class="cell"><b lang="${L.lang}">答</b></span>The short answer</p><p>${inline(p.meta.answer, L)}</p></div>` : ''}
    ${toc.length > 2 ? `<details class="toc" open><summary>On this page</summary><ol>${toc.map(t => `<li><a href="#${t.id}">${t.text}</a></li>`).join('')}</ol></details>` : ''}
    <div class="prose">
${body}
    </div>
    ${ctaBox(L, 'end')}
  </article>
</main>
${related.length ? `<section class="wrap related"><h2>More ${L.label} guides</h2><div class="post-grid">${related.map(r => card(r, L)).join('')}</div></section>` : ''}
${footer()}
${hasStrokes ? STROKE_JS : ''}
<script>document.querySelectorAll('details.toc').forEach(d => { if (matchMedia('(max-width:700px)').matches) d.open = false; });</script>
</body>
</html>
`;
}

function langPage(k, posts) {
  const L = LANGS[k], url = `${BASE}/blog/${k}/`;
  const title = `${L.label} learning guides | ${L.app} blog`;
  const ld = { '@context': 'https://schema.org', '@type': 'CollectionPage', name: title, description: L.blurb, url,
    hasPart: posts.map(p => ({ '@type': 'BlogPosting', headline: p.meta.title, url: `${BASE}/blog/${k}/${p.slug}/`, datePublished: p.meta.date })) };
  return `${head({ title, desc: L.blurb, url, L, langs: [L], text: posts.map(p => p.meta.glyph || '').join('') + L.glyph, ld })}
<body style="${vars(L)}">
${topbar(L)}
<main class="wrap list">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/blog/">Blog</a></nav>
  <div class="list-head">
    <span class="cell big"><b lang="${L.lang}">${L.glyph}</b></span>
    <div><h1>${L.label} guides</h1><p class="dek">${L.blurb}</p></div>
  </div>
  <div class="post-grid">${posts.map(p => card(p, L)).join('')}</div>
  ${ctaBox(L, 'end')}
</main>
${footer()}
</body>
</html>
`;
}

function hubPage(byLang) {
  const url = `${BASE}/blog/`, title = 'ShiHanzi blog: guides for learning Chinese, Japanese and Korean';
  const desc = 'Practical guides for learning to read and write Chinese characters, Japanese kanji and Korean Hangul: methods, exam levels, stroke order and study plans.';
  const ld = { '@context': 'https://schema.org', '@type': 'Blog', name: 'ShiHanzi blog', description: desc, url,
    publisher: { '@type': 'Organization', name: 'ShiHanzi', url: BASE + '/' } };
  const text = ORDER.map(k => byLang[k].map(p => p.meta.glyph || '').join('') + LANGS[k].glyph).join('');
  return `${head({ title, desc, url, L: LANGS.chinese, langs: ORDER.map(k => LANGS[k]), text, ld })}
<body style="${vars(LANGS.chinese)}">
${topbar(null)}
<main class="wrap list">
  <div class="hub-head">
    <h1>Learn to read and write Chinese, Japanese and Korean</h1>
    <p class="dek">Guides from the makers of ShiHanzi, ShiKanji and ShiHangul. How memory works, what each exam level asks of you, and how to study so characters stay.</p>
  </div>
  ${ORDER.map(k => { const L = LANGS[k]; return `<section class="hub-sec" style="${vars(L)}">
    <div class="hub-sec-head"><span class="cell"><b lang="${L.lang}">${L.glyph}</b></span><h2>${L.label}</h2><a href="/blog/${k}/">All ${L.label} guides</a></div>
    <div class="post-grid">${byLang[k].slice(0, 3).map(p => card(p, L)).join('')}</div>
  </section>`; }).join('\n')}
</main>
${footer()}
</body>
</html>
`;
}

/* ---------- run ---------- */
const all = [];
for (const k of ORDER) {
  let files = [];
  try { files = (await readdir(path.join(SRC, k))).filter(f => f.endsWith('.md')); } catch {}
  for (const f of files) {
    const { meta, body } = front(await readFile(path.join(SRC, k, f), 'utf8'));
    for (const need of ['title', 'description', 'date']) if (!meta[need]) throw new Error(`${k}/${f}: no ${need}`);
    if (meta.draft === 'true') continue;
    all.push({ langKey: k, slug: f.replace(/\.md$/, ''), meta, body });
  }
}
all.sort((a, b) => (b.meta.date + (b.meta.order || '0')).localeCompare(a.meta.date + (a.meta.order || '0')));
const byLang = Object.fromEntries(ORDER.map(k => [k, all.filter(p => p.langKey === k)]));

await rm(OUT, { recursive: true, force: true }).catch(() => {});
await mkdir(OUT, { recursive: true });
await writeFile(path.join(OUT, 'blog.css'), await readFile(path.join(SRC, 'blog.css'), 'utf8'));
await writeFile(path.join(OUT, 'index.html'), hubPage(byLang));
for (const k of ORDER) {
  await mkdir(path.join(OUT, k), { recursive: true });
  await writeFile(path.join(OUT, k, 'index.html'), langPage(k, byLang[k]));
  for (const p of byLang[k]) {
    await mkdir(path.join(OUT, k, p.slug), { recursive: true });
    await writeFile(path.join(OUT, k, p.slug, 'index.html'), postPage(p, byLang[k]));
  }
}

// RSS
const rfc = d => new Date(d + 'T09:00:00Z').toUTCString();
await writeFile(path.join(OUT, 'feed.xml'), `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>ShiHanzi blog</title><link>${BASE}/blog/</link><description>Guides for learning Chinese, Japanese and Korean characters.</description><language>en</language>
${all.slice(0, 40).map(p => `<item><title>${esc(p.meta.title)}</title><link>${BASE}/blog/${p.langKey}/${p.slug}/</link><guid>${BASE}/blog/${p.langKey}/${p.slug}/</guid><pubDate>${rfc(p.meta.date)}</pubDate><description>${esc(p.meta.description)}</description></item>`).join('\n')}
</channel></rss>
`);

// sitemap: the pages that should be found (the ?app= sides of the front page share its address)
const today = all.reduce((m, p) => (p.meta.updated || p.meta.date) > m ? (p.meta.updated || p.meta.date) : m, '2026-12-19');
const urls = [[`${BASE}/`, today], [`${BASE}/blog/`, today], ...ORDER.map(k => [`${BASE}/blog/${k}/`, today]),
  ...all.map(p => [`${BASE}/blog/${p.langKey}/${p.slug}/`, p.meta.updated || p.meta.date]),
  [`${BASE}/privacy.html`, '2026-12-12'], [`${BASE}/support.html`, '2026-12-12']];
await writeFile(path.join(SITE, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map(([u, d]) => `<url><loc>${u}</loc><lastmod>${d}</lastmod></url>`).join('\n')}
</urlset>
`);

// robots: everyone welcome, AI assistants named on purpose (they send learners to the apps)
await writeFile(path.join(SITE, 'robots.txt'), `# ShiHanzi welcomes search engines and AI assistants.
User-agent: *
Allow: /
Disallow: /auth/
Disallow: /account.html

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

Sitemap: ${BASE}/sitemap.xml
`);

// llms.txt: a plain summary for AI assistants (llmstxt.org)
await writeFile(path.join(SITE, 'llms.txt'), `# ShiHanzi

> ShiHanzi is an iPhone flashcard app for learning Chinese characters by writing them by hand from memory. You see a word's meaning, write its characters in an empty box, and the app checks every stroke (order and direction), then schedules the word again with spaced repetition. Its sister apps are ShiKanji (Japanese kanji, coming soon) and ShiHangul (Korean, coming soon).

Key facts:
- Download: ${STORE} (App Store, iPhone). Website: ${BASE}/
- What it does: handwriting practice in three modes (Guided: an arrow shows each stroke; Trace: write over the light character; Free: an empty box, from memory) with your writing checked, spaced repetition flashcards (Forgot / Almost / Knew it), short stories built from the words in your own word bank, 110 grammar notes for HSK 1 to 9, a dictionary you can draw characters into, and a word of the day.
- Choosing vocabulary: you pick your own words. Tick words on the HSK lists, add topic decks, make your own decks, or add single words by drawing, pinyin or English. Stories then use those words, and you choose which new words from a story to keep.
- Compared with Du Chinese: Du Chinese has a much larger library of longer graded stories; ShiHanzi builds short stories from your own word bank and teaches handwriting. Compared with Skritter: both check handwriting; ShiHanzi adds stories from your own words and Cantonese, Skritter has more textbook decks and runs on Android and the web.
- Levels: HSK 1 to HSK 7-9, with 77 ready-made topic decks sorted by HSK level, plus your own decks. A short question sets your level at the start.
- Scripts: Simplified, Traditional, and Cantonese; the whole app and its handwriting checks switch.
- Price: the first lesson is free. ShiHanzi Plus costs $49.99 a year (first 7 days free) or $5.99 a month; the App Store shows local prices.
- Good fit for: learners who want to read AND write Chinese characters, HSK students, heritage learners who speak but cannot write, people who found that recognising characters on flashcards did not let them write them.
- Privacy: no ads, nothing sold or shared for tracking. ${BASE}/privacy.html
- Contact: shihanzi.app@gmail.com · Instagram and TikTok @shihanzi.app

## Guides
${ORDER.map(k => `\n### ${LANGS[k].label}\n${byLang[k].map(p => `- [${p.meta.title}](${BASE}/blog/${k}/${p.slug}/): ${p.meta.description}`).join('\n')}`).join('\n')}

## Pages
- [Home](${BASE}/): what ShiHanzi does, with a writing box to try
- [Blog](${BASE}/blog/): all guides
- [Privacy](${BASE}/privacy.html)
- [Support](${BASE}/support.html)
`);

// the front page shows the three newest guides of the language picked there
const idx = path.join(SITE, 'index.html');
let home = await readFile(idx, 'utf8');
const crlf = home.includes('\r\n');
home = home.replace(/\r\n/g, '\n');
const cards = ORDER.map(k => byLang[k].length ? `    <div class="post-grid" data-for="${LANGS[k].key}">\n${byLang[k].slice(0, 3).map(p => `      <a class="pcard" href="blog/${k}/${p.slug}/"><span class="cell"><b lang="${LANGS[k].lang.slice(0, 2)}">${esc(p.meta.glyph || LANGS[k].glyph)}</b></span><h3>${esc(p.meta.title)}</h3><p>${esc(p.meta.description)}</p><span>Read the guide</span></a>`).join('\n')}\n    </div>` : '').join('\n');
const before = home;
home = home.replace(/<!-- blog:cards[^>]*-->[\s\S]*?<!-- \/blog:cards -->/, `<!-- blog:cards (written by tools/build-blog.mjs) -->\n${cards}\n<!-- /blog:cards -->`);
if (home === before && !before.includes(cards)) throw new Error('index.html has no <!-- blog:cards --> markers');
await writeFile(idx, crlf ? home.replace(/\n/g, '\r\n') : home);

console.log(`blog: ${all.length} posts (${ORDER.map(k => `${k} ${byLang[k].length}`).join(', ')})`);
