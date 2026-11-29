"""Ready-made topic decks (v3.45.130). Edit the lists here, then run `python tools/topics/topics.py`:
it checks every reading against dict/hsk.tsv, sorts each topic easiest first (by HSK level, words not in HSK last)
and writes the TOPICS block into index.html between the /*TOPICS*/ markers."""
import json, pathlib, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
ROOT = pathlib.Path(__file__).resolve().parents[2]

# group, key, Chinese name, English name, cover character, colour, words as "汉字 pinyin = meaning"
TOPICS = [
 ('Everyday', 'food', '食物', 'Food', '饭', '#B5893A', """
  饭 fàn = meal; cooked rice | 米饭 mǐfàn = rice | 面条 miàntiáo = noodles | 饺子 jiǎozi = dumplings | 包子 bāozi = steamed bun
  面包 miànbāo = bread | 鸡蛋 jīdàn = egg | 肉 ròu = meat | 鱼 yú = fish | 菜 cài = dish; vegetables | 水果 shuǐguǒ = fruit
  苹果 píngguǒ = apple | 香蕉 xiāngjiāo = banana | 西瓜 xīguā = watermelon | 牛奶 niúnǎi = milk | 茶 chá = tea
  咖啡 kāfēi = coffee | 水 shuǐ = water | 汤 tāng = soup | 豆腐 dòufu = tofu | 蛋糕 dàngāo = cake | 糖 táng = sugar; sweets
  盐 yán = salt | 早饭 zǎofàn = breakfast | 午饭 wǔfàn = lunch | 晚饭 wǎnfàn = dinner"""),
 ('Everyday', 'colours', '颜色', 'Colours', '红', '#B23A2C', """
  颜色 yánsè = colour | 红色 hóngsè = red | 白色 báisè = white | 黑色 hēisè = black | 黄色 huángsè = yellow
  蓝色 lánsè = blue | 绿色 lǜsè = green | 粉色 fěnsè = pink | 紫色 zǐsè = purple | 灰色 huīsè = grey
  橙色 chéngsè = orange | 棕色 zōngsè = brown"""),
 ('Everyday', 'weather', '天气', 'Weather', '雨', '#3E5C80', """
  天气 tiānqì = weather | 热 rè = hot | 冷 lěng = cold | 雨 yǔ = rain | 下雨 xià yǔ = to rain | 雪 xuě = snow
  下雪 xià xuě = to snow | 风 fēng = wind | 刮风 guā fēng = to be windy | 太阳 tàiyang = sun | 晴 qíng = sunny
  阴 yīn = cloudy | 云 yún = cloud | 暖和 nuǎnhuo = warm | 凉快 liángkuai = cool | 春天 chūntiān = spring
  夏天 xiàtiān = summer | 秋天 qiūtiān = autumn | 冬天 dōngtiān = winter"""),
 ('Everyday', 'city', '城市', 'In the city', '路', '#3F7A5F', """
  路 lù = road | 商店 shāngdiàn = shop | 饭馆 fànguǎn = restaurant | 医院 yīyuàn = hospital | 学校 xuéxiào = school
  银行 yínháng = bank | 超市 chāoshì = supermarket | 公园 gōngyuán = park | 火车站 huǒchēzhàn = train station
  机场 jīchǎng = airport | 宾馆 bīnguǎn = hotel | 图书馆 túshūguǎn = library | 出租车 chūzūchē = taxi
  公共汽车 gōnggòng qìchē = bus | 地铁 dìtiě = metro | 街 jiē = street | 桥 qiáo = bridge | 楼 lóu = building; floor
  电影院 diànyǐngyuàn = cinema | 咖啡馆 kāfēiguǎn = café | 邮局 yóujú = post office | 厕所 cèsuǒ = toilet"""),
 ('People', 'family', '家人', 'Family', '妈', '#7B4B67', """
  家 jiā = home; family | 妈妈 māma = mum | 爸爸 bàba = dad | 哥哥 gēge = older brother | 姐姐 jiějie = older sister
  弟弟 dìdi = younger brother | 妹妹 mèimei = younger sister | 儿子 érzi = son | 女儿 nǚ'ér = daughter | 孩子 háizi = child
  爷爷 yéye = grandpa (dad's dad) | 奶奶 nǎinai = grandma (dad's mum) | 外公 wàigōng = grandpa (mum's dad)
  外婆 wàipó = grandma (mum's mum) | 丈夫 zhàngfu = husband | 妻子 qīzi = wife | 叔叔 shūshu = uncle | 阿姨 āyí = aunt"""),
 ('People', 'jobs', '工作', 'Jobs', '医', '#3E5C80', """
  工作 gōngzuò = job; to work | 老师 lǎoshī = teacher | 学生 xuésheng = student | 医生 yīshēng = doctor | 护士 hùshi = nurse
  司机 sījī = driver | 服务员 fúwùyuán = waiter | 警察 jǐngchá = police officer | 厨师 chúshī = cook | 律师 lǜshī = lawyer
  记者 jìzhě = journalist | 经理 jīnglǐ = manager | 工程师 gōngchéngshī = engineer | 演员 yǎnyuán = actor | 歌手 gēshǒu = singer
  农民 nóngmín = farmer | 老板 lǎobǎn = boss | 售货员 shòuhuòyuán = shop assistant | 画家 huàjiā = painter
  科学家 kēxuéjiā = scientist | 作家 zuòjiā = writer | 运动员 yùndòngyuán = athlete"""),
 ('People', 'body', '身体', 'Body', '手', '#7B4B67', """
  身体 shēntǐ = body; health | 头 tóu = head | 眼睛 yǎnjing = eye | 耳朵 ěrduo = ear | 鼻子 bízi = nose | 嘴 zuǐ = mouth
  牙 yá = tooth | 脸 liǎn = face | 头发 tóufa = hair | 手 shǒu = hand | 脚 jiǎo = foot | 腿 tuǐ = leg | 肚子 dùzi = belly
  心 xīn = heart | 脖子 bózi = neck | 肩膀 jiānbǎng = shoulder | 手指 shǒuzhǐ = finger | 背 bèi = back | 嗓子 sǎngzi = throat"""),
 ('The world', 'animals', '动物', 'Animals', '猫', '#3F7A5F', """
  动物 dòngwù = animal | 猫 māo = cat | 狗 gǒu = dog | 鱼 yú = fish | 鸟 niǎo = bird | 马 mǎ = horse | 牛 niú = cow
  羊 yáng = sheep | 猪 zhū = pig | 鸡 jī = chicken | 鸭子 yāzi = duck | 熊猫 xióngmāo = panda | 老虎 lǎohǔ = tiger
  狮子 shīzi = lion | 兔子 tùzi = rabbit | 猴子 hóuzi = monkey | 大象 dàxiàng = elephant | 蛇 shé = snake
  老鼠 lǎoshǔ = mouse; rat | 熊 xióng = bear | 狼 láng = wolf | 龙 lóng = dragon | 蝴蝶 húdié = butterfly | 虫子 chóngzi = bug"""),
 ('The world', 'nature', '自然', 'Nature', '山', '#3F7A5F', """
  山 shān = mountain | 河 hé = river | 海 hǎi = sea | 湖 hú = lake | 树 shù = tree | 花 huā = flower | 草 cǎo = grass
  天 tiān = sky | 星星 xīngxing = star | 月亮 yuèliang = moon | 石头 shítou = stone | 叶子 yèzi = leaf | 森林 sēnlín = forest
  岛 dǎo = island | 沙漠 shāmò = desert"""),
 ('Kinds of words', 'verbs', '动词', 'Verbs', '吃', '#B23A2C', """
  吃 chī = to eat | 喝 hē = to drink | 去 qù = to go | 来 lái = to come | 看 kàn = to look; to watch | 听 tīng = to listen
  说 shuō = to speak | 读 dú = to read | 写 xiě = to write | 买 mǎi = to buy | 卖 mài = to sell | 做 zuò = to do; to make
  坐 zuò = to sit | 走 zǒu = to walk | 跑 pǎo = to run | 睡觉 shuìjiào = to sleep | 学习 xuéxí = to study
  开 kāi = to open; to drive | 关 guān = to close | 给 gěi = to give | 找 zhǎo = to look for | 等 děng = to wait
  想 xiǎng = to think; to want | 喜欢 xǐhuan = to like | 知道 zhīdào = to know | 帮助 bāngzhù = to help | 玩 wán = to play
  唱歌 chànggē = to sing | 洗 xǐ = to wash"""),
 ('Kinds of words', 'adj', '形容词', 'Describing words', '大', '#B5893A', """
  大 dà = big | 小 xiǎo = small | 多 duō = many | 少 shǎo = few | 好 hǎo = good | 坏 huài = bad | 新 xīn = new
  旧 jiù = old (things) | 长 cháng = long | 短 duǎn = short (length) | 高 gāo = tall; high | 矮 ǎi = short (height)
  快 kuài = fast | 慢 màn = slow | 贵 guì = expensive | 便宜 piányi = cheap | 漂亮 piàoliang = pretty | 高兴 gāoxìng = happy
  累 lèi = tired | 忙 máng = busy | 难 nán = hard | 容易 róngyì = easy | 干净 gānjìng = clean | 远 yuǎn = far | 近 jìn = near
  早 zǎo = early | 晚 wǎn = late"""),
]

def norm(p):  # compare readings without spaces, apostrophes or case
    return unicodedata.normalize('NFC', re.sub(r"[\s'’·]", '', p.lower()))

hsk = {}
for line in (ROOT / 'dict' / 'hsk.tsv').read_text(encoding='utf-8').splitlines():
    if not line or line[0] == '#': continue
    lv, h, p, *_ = line.split('\t')
    hsk.setdefault(h, []).append((int(lv), p))

out, problems, total = [], [], 0
for g, key, zh, en, hz, col, raw in TOPICS:
    words = []
    for i, item in enumerate(x.strip() for x in raw.replace('\n', '|').split('|')):
        if not item: continue
        m = re.match(r'^(\S+) (.+?) = (.+)$', item)
        if not m: problems.append(f'{key}: cannot read "{item}"'); continue
        h, p, e = m.groups()
        lv = 9
        if h in hsk:
            lvls = hsk[h]; lv = min(l for l, _ in lvls)
            if not any(norm(q) == norm(p) for _, q in lvls): problems.append(f'{key}: {h} {p} but HSK list says {", ".join(q for _, q in lvls)}')
        words.append((lv, i, h, p, e))
    words.sort()
    total += len(words)
    out.append({'g': g, 'k': key, 'zh': zh, 'en': en, 'hz': hz, 'c': col, 'w': [[h, p, e, lv] for lv, _, h, p, e in words]})

for p in problems: print('CHECK', p)
js = 'const TOPICS = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';'
idx = ROOT / 'index.html'; s = idx.read_text(encoding='utf-8')
a, b = '/*TOPICS*/', '/*/TOPICS*/'
if a not in s: sys.exit('markers not found in index.html')
s = s[:s.index(a) + len(a)] + js + s[s.index(b):]
idx.write_text(s, encoding='utf-8', newline='')
print(f'{len(out)} topics, {total} words written; {len(problems)} readings to check')
