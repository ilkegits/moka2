"""Building blocks: the 30 short lessons behind the daily Building blocks card (3.45.310).

Radical lessons and word-family lessons take turns. For each radical lesson this picks its characters
by hand (below), checks that dict/parts.tsv really has the radical in them and where (left, top,
bottom or right), and measures from the stroke data (hanzi-writer-data, the same strokes the app
draws) where the radical ends, so the app can colour just that part red. For each word family it
checks the words are in dict/hsk.tsv and finds a short meaning for each other character.

Run:  python -I tools/blocks/build_blocks.py   (prints the BLOCKS line to paste into index.html)
"""
import json, os, re, sys, urllib.parse, urllib.request

sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.strokes')

# glyph, full form (said aloud), pinyin, meaning, one plain line, its characters (hand-picked, in order)
RADICALS = [
    ('亻', '人', 'rén', 'person', 'Characters with it are often about people.', '你他住做'),
    ('口', '口', 'kǒu', 'mouth', 'Things you do with your mouth: eat, drink, call, sing.', '吃喝叫唱'),
    ('氵', '水', 'shuǐ', 'water', 'Characters with it often have to do with water.', '洗游河海'),
    ('女', '女', 'nǚ', 'woman', 'It sits on the left of words for women and family.', '她好妈姐'),
    ('讠', '言', 'yán', 'speech', 'Characters with it are about speaking and words.', '说请读词'),
    ('扌', '手', 'shǒu', 'hand', 'Things you do with your hands.', '打找换接'),
    ('艹', '草', 'cǎo', 'grass', 'On top of plants and things that grow.', '茶菜花草'),
    ('宀', '宀', 'mián', 'roof', 'A roof on top: homes, rooms, things under cover.', '家字室完'),
    ('忄', '心', 'xīn', 'heart', 'The heart on the side: feelings and how things feel.', '忙快慢懂'),
    ('足', '足', 'zú', 'foot', 'Things you do with your feet.', '跑跳路踢'),
    ('日', '日', 'rì', 'sun', 'The sun: day, time and light.', '早晚晴时'),
    ('心', '心', 'xīn', 'heart', 'The heart at the bottom: thinking and feeling.', '想您忘急'),
    ('木', '木', 'mù', 'tree', 'Trees and things made of wood.', '树楼查'),
    ('饣', '食', 'shí', 'food', 'Food and eating.', '饭饱饿'),
    ('土', '土', 'tǔ', 'earth', 'Earth, ground and land.', '地块坏'),
]
# character, its meaning on the card, its words (hand-picked from HSK 1-3)
FAMILIES = [
    ('学', 'study', '学生学校大学同学'), ('好', 'good', '好吃好看好听好玩'), ('天', 'day', '今天明天昨天天气'),
    ('人', 'person', '家人男人女人病人'), ('上', 'up', '上午上班上课晚上'), ('下', 'down', '下午下班下课下雨'),
    ('饭', 'meal', '早饭午饭晚饭饭店'), ('店', 'shop', '书店商店饭店药店'), ('车', 'vehicle', '开车火车打车车站'),
    ('边', 'side', '左边右边外边旁边'), ('年', 'year', '今年去年明年过年'), ('电', 'electric', '电话电脑电视电影'),
    ('中', 'middle', '中国中学中午中文'), ('出', 'out', '出去出来出门出国'), ('看', 'look', '看见看病好看难看'),
]
# a short meaning for the other character in a word, where the gloss list has none or a long one
PART = {'生': 'life', '校': 'school', '大': 'big', '同': 'same', '吃': 'eat', '看': 'look', '听': 'listen', '玩': 'play',
        '今': 'now', '明': 'next', '昨': 'yester-', '气': 'air', '家': 'home', '男': 'man', '女': 'woman', '病': 'ill',
        '午': 'noon', '班': 'shift', '课': 'class', '晚': 'evening', '雨': 'rain', '早': 'morning', '店': 'shop',
        '书': 'book', '商': 'trade', '饭': 'meal', '药': 'medicine', '开': 'drive', '火': 'fire', '打': 'hail', '站': 'stop',
        '左': 'left', '右': 'right', '外': 'out', '旁': 'beside', '去': 'gone', '过': 'pass', '话': 'talk', '脑': 'brain',
        '视': 'see', '影': 'shadow', '国': 'country', '学': 'study', '文': 'writing', '来': 'come', '门': 'door',
        '见': 'see', '好': 'good', '难': 'hard'}
# a character's reading, short meaning and HSK level where the lists have none or a misleading first one
CHAR = {'妈': ('mā', 'mum', 1), '姐': ('jiě', 'older sister', 1), '花': ('huā', 'flower', 2), '地': ('dì', 'ground', 2),
        '游': ('yóu', 'to swim', 2), '打': ('dǎ', 'to hit', 2), '叫': ('jiào', 'to call', 1), '想': ('xiǎng', 'to think', 1),
        '字': ('zì', 'character', 1), '块': ('kuài', 'piece', 1), '晚': ('wǎn', 'evening', 1), '早': ('zǎo', 'morning', 1),
        '菜': ('cài', 'dish; vegetable', 1), '饭': ('fàn', 'meal; rice', 1), '读': ('dú', 'to read', 1)}


def tsv(name):
    for l in open(os.path.join(ROOT, 'dict', name), encoding='utf8'):
        l = l.rstrip('\r\n')
        if l and not l.startswith('#'):
            yield l.split('\t')


HSK, PY = {}, {}
for p in tsv('hsk.tsv'):
    if p[0].isdigit() and p[1] not in HSK:
        HSK[p[1]], PY[p[1]] = int(p[0]), p[2]
GLOSS = {p[0]: p[2] for p in tsv('gloss.tsv') if len(p) > 2}


def about(c):   # reading, short meaning, HSK level
    if c in CHAR:
        return CHAR[c]
    if c not in HSK or c not in GLOSS:
        raise SystemExit(f'{c}: not an HSK word on its own, or no gloss; add it to CHAR')
    m = GLOSS[c].split(';')[0].strip()
    return PY[c], m, HSK[c]
PARTS = {p[0]: (p[1], p[2] if len(p) > 2 else '') for p in tsv('parts.tsv')}


def strokes(c):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, f'{ord(c):x}.json')
    if not os.path.exists(f):
        url = 'https://cdn.jsdelivr.net/npm/hanzi-writer-data@2.0/' + urllib.parse.quote(c) + '.json'
        with urllib.request.urlopen(url, timeout=20) as r:
            open(f, 'wb').write(r.read())
    return json.load(open(f, encoding='utf8'))['strokes']


def pts(path):   # the stroke's points in screen terms: x right, y down, in a 1024 box (the data's y is up from 900)
    n = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', path)]
    return [(n[i], 900 - n[i + 1]) for i in range(0, len(n) - 1, 2)]


def ranges(spec):   # '氵0-2;可3-7' -> {'氵': {0,1,2}, ...}
    out = {}
    for part in spec.split(';'):
        m = re.match(r'(.+?)([\d,\-]+)$', part)
        if not m or m.group(1) in out:   # only the first time a part shows (楼 has a second 木 inside 娄)
            continue
        ix = set()
        for r in m.group(2).split(','):
            a, _, b = r.partition('-')
            ix.update(range(int(a), int(b or a) + 1))
        out.setdefault(m.group(1), set()).update(ix)
    return out


def cut(c, rad):
    ids, spec = PARTS[c]
    pos = {('⿰', 1): 'L', ('⿰', 2): 'R', ('⿱', 1): 'T', ('⿱', 2): 'B'}.get((ids[0], ids.index(rad)) if rad in ids else None)
    R = ranges(spec).get(rad)
    if not pos or not R:
        raise SystemExit(f'{c}: no {rad} at the side or top/bottom in parts.tsv ({ids} {spec})')
    S = strokes(c)
    rp = [q for i in R for q in pts(S[i])]
    op = [q for i in range(len(S)) if i not in R for q in pts(S[i])]
    k = 0 if pos in 'LR' else 1
    if pos in 'LT':
        v = (max(q[k] for q in rp) + min(q[k] for q in op)) / 2
    else:
        v = (min(q[k] for q in rp) + max(q[k] for q in op)) / 2
    return pos, round(v / 1024, 3)


def inside(c, part, depth=0):   # does c have part anywhere in it (its parts, their parts, ...)
    if c == part:
        return True
    if depth > 4 or c not in PARTS:
        return False
    return any(inside(x, part, depth + 1) for x in PARTS[c][0][1:] if x not in '⿰⿱⿲⿳⿴⿵⿶⿷⿸⿹⿺⿻？')


def others(g, full, mine):   # characters for "Which one has 氵 in it?" that do not have it: HSK 1-2, the same shape (left-right or top-bottom)
    shape = PARTS[mine[0]][0][0]
    pool = sorted((HSK[c], c) for c in HSK if len(c) == 1 and HSK[c] <= 2 and c in PARTS and c in GLOSS and c not in mine
                  and PARTS[c][0][0] == shape and not inside(c, g) and not inside(c, full))
    return ''.join(c for _, c in pool[::max(1, len(pool) // 6)][:6])


lessons = []
for i in range(15):
    g, full, py, en, why, cs = RADICALS[i]
    ch = []
    for c in cs:
        pos, f = cut(c, g)
        ch.append([c, pos, f, *about(c)])
    lessons.append({'k': 'r', 'g': g, 'say': full, 'p': py, 'en': en, 'why': why, 'ch': ch, 'no': others(g, full, cs)})
    h, en2, ws = FAMILIES[i]
    words = [ws[j:j + 2] for j in range(0, len(ws), 2)]
    for w in words:
        if w not in HSK:
            raise SystemExit(f'{w} is not in hsk.tsv')
        o = w.replace(h, '', 1)
        if o not in PART:
            raise SystemExit(f'{w}: no short meaning for {o}')
    lessons.append({'k': 'w', 'h': h, 'p': PY.get(h, ''), 'en': en2, 'lv': HSK.get(h, 1), 'w': [[w, PART[w.replace(h, '', 1)], HSK[w]] for w in words]})

for L in lessons:
    print('  ', L['k'], L.get('g') or L['h'], ' '.join(f'{c}{pos}{f} {p} {m} {lv}' for c, pos, f, p, m, lv in L['ch']) if L['k'] == 'r'
          else ' '.join(f"{w}({lv}:{p})" for w, p, lv in L['w']), L.get('no', ''), file=sys.stderr)
print('const BLOCKS = ' + json.dumps(lessons, ensure_ascii=False, separators=(',', ':')) + ';')
