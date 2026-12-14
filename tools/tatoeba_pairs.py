"""Make Mandarin-English sentence pairs from Tatoeba's own exports, for tools/build_sentences.py.
The full Tatoeba set has about three times as many Mandarin sentences as the manythings.org pack (89,000 against 32,000).

Download these into one folder and unpack them (bunzip2), from https://downloads.tatoeba.org/exports/per_language/ :
  cmn/cmn_sentences_detailed.tsv.bz2   cmn/cmn-eng_links.tsv.bz2   eng/eng_sentences_detailed.tsv.bz2

Usage:  python tools/tatoeba_pairs.py <folder> <out=pairs.txt>

Output, in the manythings.org layout (english TAB chinese TAB attribution), so build_sentences.py reads either:
  english <TAB> chinese <TAB> CC-BY 2.0 (France) Attribution: tatoeba.org #<chinese id> (<author>) & #<english id> (<author>)
A Chinese sentence with several English translations keeps the shortest one.
Licence: Tatoeba's sentences are CC-BY 2.0 FR; credit Tatoeba and the authors (the app's About sheet does).
"""
import io, sys

d, out = sys.argv[1], sys.argv[2]
rows = lambda f: (l.rstrip('\n').split('\t') for l in io.open(f'{d}/{f}', encoding='utf-8'))
who = lambda u: '' if u == '\\N' else u
cmn = {p[0]: (p[2], who(p[3])) for p in rows('cmn_sentences_detailed.tsv') if len(p) >= 4}
links = {}
for p in rows('cmn-eng_links.tsv'):
    if len(p) == 2 and p[0] in cmn:
        links.setdefault(p[0], []).append(p[1])
need = {b for v in links.values() for b in v}
eng = {p[0]: (p[2], who(p[3])) for p in rows('eng_sentences_detailed.tsv') if len(p) >= 4 and p[0] in need}
n = 0
with io.open(out, 'w', encoding='utf-8', newline='\n') as o:
    for a in sorted(links, key=int):
        ens = sorted(((eng[b][0], b) for b in links[a] if b in eng), key=lambda x: len(x[0]))
        if not ens:
            continue
        (en, b), (zh, u) = ens[0], cmn[a]
        o.write(f'{en}\t{zh}\tCC-BY 2.0 (France) Attribution: tatoeba.org #{a} ({u}) & #{b} ({eng[b][1]})\n')
        n += 1
print(f'{n} pairs -> {out}')
