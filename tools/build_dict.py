"""Build dict/zh-en.tsv, the compact Chinese-English dictionary ShiCards uses for quick add.

Sources (not stored in the repo, download them first):
  CC-CEDICT  https://www.mdbg.net/chinese/export/cedict/cedict_1_0_ts_utf-8_mdbg.txt.gz   (CC BY-SA 4.0)
  jieba word frequencies  https://cdn.jsdelivr.net/gh/fxsjy/jieba@v0.42.1/jieba/dict.txt  (MIT)

Usage:  python tools/build_dict.py <cedict .txt or .txt.gz> <jieba dict.txt> [out=dict/zh-en.tsv]

Output: one line per word, most common first:  simplified <TAB> pinyin with tone marks <TAB> meanings ("; " between them)
"""
import gzip, io, re, sys, unicodedata

src, freqsrc = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else 'dict/zh-en.tsv'

# Every CC-CEDICT word is kept (any length, however rare), so quick add can tell a real word from
# characters strung together; jieba frequency only decides the order.
MAX_DEFS = 4
MAX_CHARS = 110     # total length of the meanings shown

freq = {}
for line in io.open(freqsrc, encoding='utf-8'):
    p = line.split()
    if len(p) >= 2 and p[1].isdigit():
        freq[p[0]] = max(freq.get(p[0], 0), int(p[1]))

MARKS = {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}
def syl(s):
    m = re.fullmatch(r"([a-zü:]+)([1-5])", s, re.I)
    if not m:
        return s.replace('u:', 'ü')
    base, tone = m.group(1).lower().replace('u:', 'ü').replace('v', 'ü'), int(m.group(2))
    if tone == 5:
        return base
    if 'a' in base: i = base.index('a')
    elif 'e' in base: i = base.index('e')
    elif 'ou' in base: i = base.index('o')
    else:
        i = max(base.rfind(v) for v in 'aeiouü')
        if i < 0: return base
    return base[:i] + MARKS[base[i]][tone - 1] + base[i + 1:]
def pinyin(p):
    return ' '.join(syl(s) for s in p.split())

HAN = re.compile(r'^[㐀-鿿豈-﫿]+$')
SKIP_DEF = re.compile(r'^(surname |(old |archaic |Japanese |Korean )?variant of|see also |abbr\. for |used in |CL:|Taiwan pr\.|also pr\.|also written)', re.I)
REF = re.compile(r'[㐀-鿿]+\|([㐀-鿿]+)\[[^\]]*\]|([㐀-鿿]+)\[[^\]]*\]')

def clean(d):
    d = REF.sub(lambda m: m.group(1) or m.group(2), d)
    d = re.sub(r'\s*[(（]?\bCL:[^)）/;]*[)）]?', '', d)       # drop measure-word notes
    d = re.sub(r'\s+', ' ', d).strip(' ,;')
    return d

entries = []  # (rank key, simp, py, defs)
raw = gzip.open(src, 'rt', encoding='utf-8') if src.endswith('.gz') else io.open(src, encoding='utf-8')
for line in raw:
    if line.startswith('#'):
        continue
    m = re.match(r'^(\S+) (\S+) \[([^\]]*)\] /(.*)/\s*$', line)
    if not m:
        continue
    trad, simp, py, defs = m.groups()
    if not HAN.match(simp):
        continue
    f = freq.get(simp, 0)
    every = [clean(d) for d in defs.split('/') if d]
    real = [d for d in every if d and not SKIP_DEF.match(d)]
    ds = real or [d for d in every if d][:1]   # "variant of …" words stay, with that note
    ds = [d if len(d) < 90 else d[:86].rsplit(' ', 1)[0] + ' …' for d in ds]                # long meanings are shortened, not dropped
    if not ds:
        continue
    proper = py[:1].isupper()
    entries.append((-f, proper, len(simp), simp, pinyin(py).lower(), ds, not real))

# CC-CEDICT has one line per traditional form, so a simplified word with one reading can have several lines:
# 里 [li3] is 裡 "inside", 裏 "variant of 裡" and 里 "li, ancient measure of length". Until 3.45.245 only the first line
# was kept, which for 342 common words was the "variant of" note (里, 时, 从, 最, 老板) or a rare sense (后 "empress"
# without "after", 钟 "handleless cup" without "clock"). Now the lines of one word and reading are joined: real
# meanings first, in the file's order, each once; a note-only line counts only when there is nothing else.
merged = {}
for f, proper, n, simp, py, ds, note in entries:
    m = merged.setdefault((simp, py), [f, proper, n, simp, py, [], []])
    m[1] = m[1] and proper
    (m[6] if note else m[5]).extend(d for d in ds if d not in m[5] and d not in m[6])

rows = []
for f, proper, n, simp, py, real, notes in merged.values():
    keep = []
    for d in (real or notes[:1])[:MAX_DEFS]:
        if keep and len('; '.join(keep + [d])) > MAX_CHARS:
            break
        keep.append(d)
    rows.append((f, proper, n, simp, py, '; '.join(keep)))

rows.sort(key=lambda e: (e[0], e[1], e[2]))
with io.open(out, 'w', encoding='utf-8', newline='\n') as w:
    w.write('# CC-CEDICT (CC BY-SA 4.0, mdbg.net) ranked with jieba word frequencies (MIT). Built by tools/build_dict.py\n')
    n = 0
    for _, _, _, simp, py, ds in rows:
        w.write(f'{simp}\t{py}\t{ds}\n'); n += 1
print(n, 'entries ->', out)
