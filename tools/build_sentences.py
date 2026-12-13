"""Build dict/sentences.tsv: up to three short example sentences for every single-character HSK word,
and up to three for every HSK word of two or more characters that has whole-word sentences (名人 gets sentences
with 名人 in them, never ones with only 名 or only 人). Shown on the Use page of Word of the day and on Dictionary cards.

Source (not stored in the repo, download it first):
  Tatoeba Mandarin-English pairs, packaged by manythings.org (CC-BY 2.0 France, tatoeba.org)
  https://www.manythings.org/anki/cmn-eng.zip   (unzip it; the file is cmn.txt)

Usage:  python tools/build_sentences.py <cmn.txt> [hsk=dict/hsk.tsv] [out=dict/sentences.tsv]

A sentence is kept only when every character in it appears in the HSK lists (this also drops the
traditional-character ones), and it is 4 to 16 characters long. For each character the easiest
sentences win: the lowest HSK level needed to read all of it, then the length closest to 9.
Output: one line per sentence:  character <TAB> chinese <TAB> english <TAB> tatoeba id
"""
import io, re, sys

src = sys.argv[1]
hsk = sys.argv[2] if len(sys.argv) > 2 else 'dict/hsk.tsv'
out = sys.argv[3] if len(sys.argv) > 3 else 'dict/sentences.tsv'
PER_CHAR = 3
HAN = re.compile(r'[㐀-鿿]')

# each character's level: the lowest HSK level of any word that uses it
lvl, singles, multis = {}, [], []
for line in io.open(hsk, encoding='utf-8'):
    if not line.strip() or line[0] == '#':
        continue
    lv, h = line.split('\t')[:2]
    lv = int(lv)
    for c in h:
        if HAN.match(c) and lv < lvl.get(c, 99):
            lvl[c] = lv
    if len(h) == 1 and HAN.match(h):
        singles.append(h)
    elif len(h) > 1 and all(HAN.match(c) for c in h):
        multis.append((lv, h))

seen, cands, pool = set(), {}, []
for line in io.open(src, encoding='utf-8'):
    parts = line.rstrip('\n').split('\t')
    if len(parts) < 3:
        continue
    en, zh, attr = parts[0].strip(), parts[1].strip(), parts[2]
    if zh in seen:
        continue
    seen.add(zh)
    han = HAN.findall(zh)
    if not 4 <= len(han) <= 16 or any(c not in lvl for c in han) or len(en) > 70:
        continue
    m = re.search(r'#(\d+)', attr)
    hard = max(lvl[c] for c in han)
    for c in set(han):
        cands.setdefault(c, []).append((hard, abs(len(han) - 9), zh, en, m.group(1) if m else ''))
    pool.append((hard, abs(len(han) - 9), zh, en, m.group(1) if m else ''))

n = 0
with io.open(out, 'w', encoding='utf-8', newline='\n') as o:
    o.write('# Example sentences from Tatoeba (tatoeba.org, CC-BY 2.0 FR) via manythings.org. Built by tools/build_sentences.py\n')
    for c in sorted(set(singles), key=lambda c: (lvl[c], c)):
        for hard, _, zh, en, sid in sorted(cands.get(c, []))[:PER_CHAR]:
            o.write(f'{c}\t{zh}\t{en}\t{sid}\n')
            n += 1
    # words: every sentence that holds the whole word, found through its first character's sentences. A sentence where
    # the word only stands inside a longer HSK word (朋友 in 女朋友, girlfriend) means something else and is left out
    allw = {h for _, h in multis}
    sup = {}
    for w in allw:
        for i in range(len(w)):
            for j in range(i + 2, len(w) + 1):
                if (i, j) != (0, len(w)):
                    sup.setdefault(w[i:j], []).append((w, i))
    def alone(h, zh):
        for p in (k for k in range(len(zh)) if zh.startswith(h, k)):
            if not any(zh.startswith(w, p - i) for w, i in sup.get(h, []) if p - i >= 0):
                return True
        return False
    by1 = {}
    for x in pool:
        for c in set(HAN.findall(x[2])):
            by1.setdefault(c, []).append(x)
    done, nw = set(), 0
    for lv, h in sorted(multis):
        if h in done:
            continue
        done.add(h)
        got = sorted(x for x in by1.get(h[0], []) if h in x[2] and alone(h, x[2]))[:PER_CHAR]
        nw += bool(got)
        for hard, _, zh, en, sid in got:
            o.write(f'{h}\t{zh}\t{en}\t{sid}\n')
            n += 1
print(f'{n} sentences for {len(set(singles))} characters and {nw} words -> {out}')
