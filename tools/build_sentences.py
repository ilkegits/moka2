"""Build dict/sentences.tsv: up to three short example sentences for every single-character HSK word,
and up to three for every HSK word of two or more characters that has whole-word sentences (名人 gets sentences
with 名人 in them, never ones with only 名 or only 人). Shown on the Use page of Word of the day and on Dictionary cards.

Source (not stored in the repo, download it first): Tatoeba Mandarin-English pairs (CC-BY 2.0 France, tatoeba.org),
  either the full set made by tools/tatoeba_pairs.py from Tatoeba's own exports (used since 3.45.360, about three times
  as many sentences), or the smaller manythings.org pack, https://www.manythings.org/anki/cmn-eng.zip (cmn.txt)

Usage:  python tools/build_sentences.py <pairs.txt> [hsk=dict/hsk.tsv] [out=dict/sentences.tsv]
Then run tools/no_erhua.py (standard Mandarin, no Beijing r in the sentences).

A sentence is kept only when every character in it appears in the HSK lists (this also drops the
traditional-character ones), and it is 4 to 16 characters long. For each character the easiest
sentences win: the lowest HSK level needed to read all of it, then the length closest to 9.
A word or character with no such sentence gets up to three from a gentler pass: up to 24 characters, and any
character the dictionary (dict/zh-en.tsv, simplified) knows. (3.45.360, ilkem: 做客 had no sentences.)
Output: one line per sentence:  character <TAB> chinese <TAB> english <TAB> tatoeba id <TAB> authors (chinese/english)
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

# every character the (simplified) dictionary knows, for the gentler pass
simp = set(lvl)
for line in io.open(re.sub(r'hsk\.tsv$', 'zh-en.tsv', hsk), encoding='utf-8'):
    if line[0] != '#':
        simp.update(HAN.findall(line.split('\t')[0]))

seen, cands, pool, loose = set(), {}, [], []
for line in io.open(src, encoding='utf-8'):
    parts = line.rstrip('\n').split('\t')
    if len(parts) < 3:
        continue
    en, zh, attr = parts[0].strip(), parts[1].strip(), parts[2]
    if zh in seen:
        continue
    seen.add(zh)
    han = HAN.findall(zh)
    ids = re.findall(r'#(\d+) \(([^)]*)\)', attr)
    sid, by = (ids[0][0] if ids else ''), '/'.join(u for _, u in ids)
    lat = bool(re.search(r'[A-Za-z]', zh))   # Tom, CD...: all-Chinese sentences go first
    if 4 <= len(han) <= 24 and len(en) <= 90 and all(c in simp for c in han) and not re.search(r'[A-Za-z0-9]', zh):
        loose.append((lat, max(lvl.get(c, 9) for c in han), abs(len(han) - 9), zh, en, sid, by))
    if not 4 <= len(han) <= 16 or any(c not in lvl for c in han) or len(en) > 70:
        continue
    hard = max(lvl[c] for c in han)
    for c in set(han):
        cands.setdefault(c, []).append((lat, hard, abs(len(han) - 9), zh, en, sid, by))
    pool.append((lat, hard, abs(len(han) - 9), zh, en, sid, by))

loose1 = {}
for x in loose:
    for c in set(HAN.findall(x[3])):
        loose1.setdefault(c, []).append(x)
n = nl = 0
with io.open(out, 'w', encoding='utf-8', newline='\n') as o:
    o.write('# Example sentences from Tatoeba (tatoeba.org, CC-BY 2.0 FR): character or word, sentence, English, Tatoeba id, authors. Built by tools/build_sentences.py\n')
    for c in sorted(set(singles), key=lambda c: (lvl[c], c)):
        got = sorted(cands.get(c, []))[:PER_CHAR] or sorted(loose1.get(c, []))[:PER_CHAR]
        for _, hard, _, zh, en, sid, by in got:
            o.write(f'{c}\t{zh}\t{en}\t{sid}\t{by}\n')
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
        for c in set(HAN.findall(x[3])):
            by1.setdefault(c, []).append(x)
    done, nw = set(), 0
    for lv, h in sorted(multis):
        if h in done:
            continue
        done.add(h)
        got = sorted(x for x in by1.get(h[0], []) if h in x[3] and alone(h, x[3]))[:PER_CHAR]
        if not got:
            got = sorted(x for x in loose1.get(h[0], []) if h in x[3] and alone(h, x[3]))[:PER_CHAR]
            nl += bool(got)
        nw += bool(got)
        for _, hard, _, zh, en, sid, by in got:
            o.write(f'{h}\t{zh}\t{en}\t{sid}\t{by}\n')
            n += 1
print(f'{n} sentences for {len(set(singles))} characters and {nw} words ({nl} from the gentler pass) -> {out}')
