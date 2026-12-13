# One-off (3.45.321): HSK 1 notes get a pattern (the rule as coloured slots) and 3-5 colour-coded examples,
# in place of one worked sentence. Run: python -I tools/grammar/hsk1_v2.py
# Example chunks are written "zh:k|zh:k|zh" (no kind = plain); kinds as in check.mjs.
import json, pathlib
F = pathlib.Path(__file__).resolve().parents[2] / 'grammar' / 'hsk1.json'
d = json.loads(F.read_text(encoding='utf8'))

def ex(chunks, py, en):
    p = []
    for c in chunks.split('|'):
        zh, _, k = c.partition(':') if ':' in c else (c, '', '')
        p.append([zh, k])
    return {'p': p, 'py': py, 'en': en}

S = lambda h='who': ['w', 'Subject', h]
V = ['v', 'Verb', 'the action']
O = ['o', 'Object', 'what']
fix = lambda zh, py, label, k='x': [k, label, '', zh, py]

NEW = {
  'svo': dict(
    rule="A sentence goes <b>subject</b>, then <b>verb</b>, then <b>object</b>: who, the action, then what. It's the same order as English, and the verb never changes its form.",
    pattern=[S(), V, O],
    examples=[
      ex('我:w|喝:v|茶:o|。', 'Wǒ hē chá.', 'I drink tea.'),
      ex('她:w|看:v|书:o|。', 'Tā kàn shū.', 'She reads books.'),
      ex('我们:w|学习:v|汉语:o|。', 'Wǒmen xuéxí Hànyǔ.', 'We study Chinese.'),
      ex('我和爸爸:w|看:v|书:o|。', 'Wǒ hé bàba kàn shū.', 'Dad and I read books.'),
      ex('我的老师:w|喜欢:v|中国菜:o|。', 'Wǒ de lǎoshī xǐhuan Zhōngguó cài.', 'My teacher likes Chinese food.'),
    ]),
  'shi-is': dict(
    rule="<b>是</b> links a subject to a noun: who or what it is. Use it between two nouns, <b>not</b> before describing words like 高 or 好.",
    pattern=[S('who or what'), fix('是', 'shì', 'Is'), ['o', 'Noun', 'what it is']],
    examples=[
      ex('我:w|是:x|中国人:o|。', 'Wǒ shì Zhōngguó rén.', "I'm Chinese."),
      ex('这:w|是:x|我的书:o|。', 'Zhè shì wǒ de shū.', 'This is my book.'),
      ex('她:w|是:x|老师:o|。', 'Tā shì lǎoshī.', "She's a teacher."),
      ex('我爸爸:w|是:x|医生:o|。', 'Wǒ bàba shì yīshēng.', 'My dad is a doctor.'),
      ex('他:w|不是:x|学生:o|。', 'Tā bú shì xuésheng.', "He isn't a student."),
    ]),
  'hen-describing': dict(
    rule="To say what a subject is like: the subject, then <b>很</b>, then the describing word. Here 很 is mostly a link, not a strong 'very'.",
    pattern=[S('who or what'), fix('很', 'hěn', 'Link'), ['v', 'Describing word', "what it's like"]],
    examples=[
      ex('她:w|很:x|高:v|。', 'Tā hěn gāo.', "She's tall."),
      ex('今天:w|很:x|热:v|。', 'Jīntiān hěn rè.', "It's hot today."),
      ex('这个菜:w|很:x|好吃:v|。', 'Zhège cài hěn hǎochī.', 'This dish is tasty.'),
      ex('我:w|很:x|高兴:v|。', 'Wǒ hěn gāoxìng.', "I'm happy."),
      ex('我们的学校:w|很:x|大:v|。', 'Wǒmen de xuéxiào hěn dà.', 'Our school is big.'),
    ]),
  'ma-questions': dict(
    rule="Take any statement and put <b>吗</b> at the end: it becomes a yes-or-no question. The word order stays exactly the same.",
    pattern=[['o', 'Statement', 'any sentence'], fix('吗', 'ma', 'Question')],
    examples=[
      ex('你喝茶:o|吗:x|？', 'Nǐ hē chá ma?', 'Do you drink tea?'),
      ex('你是学生:o|吗:x|？', 'Nǐ shì xuésheng ma?', 'Are you a student?'),
      ex('你喜欢中国菜:o|吗:x|？', 'Nǐ xǐhuan Zhōngguó cài ma?', 'Do you like Chinese food?'),
      ex('他今天来:o|吗:x|？', 'Tā jīntiān lái ma?', 'Is he coming today?'),
      ex('你的朋友会说汉语:o|吗:x|？', 'Nǐ de péngyou huì shuō Hànyǔ ma?', 'Can your friend speak Chinese?'),
    ]),
  'question-words': dict(
    rule="To ask who, what or where, put the question word <b>where the answer will go</b>. Nothing moves.",
    pattern=[S(), V, ['x', 'Question word', '什么, 谁, 哪里']],
    examples=[
      ex('你:w|吃:v|什么:x|？', 'Nǐ chī shénme?', 'What are you eating?'),
      ex('他:w|是:v|谁:x|？', 'Tā shì shéi?', 'Who is he?'),
      ex('你:w|去:v|哪里:x|？', 'Nǐ qù nǎlǐ?', 'Where are you going?'),
      ex('你们:w|想喝:v|什么:x|？', 'Nǐmen xiǎng hē shénme?', 'What would you like to drink?'),
      ex('你妈妈:w|叫:v|什么名字:x|？', 'Nǐ māma jiào shénme míngzi?', "What's your mum's name?"),
    ]),
  'bu-no': dict(
    rule="Put <b>不</b> right before the verb or describing word to say no. 不 is said <b>bù</b>, but it turns into <b>bú</b> before a 4th tone: 不是 bú shì, 不去 bú qù.",
    pattern=[S(), fix('不', 'bù', 'Not'), V, O],
    examples=[
      ex('我:w|不:x|喝:v|咖啡:o|。', 'Wǒ bù hē kāfēi.', "I don't drink coffee."),
      ex('我:w|不:x|喜欢:v|下雨:o|。', 'Wǒ bù xǐhuan xià yǔ.', "I don't like rain."),
      ex('他:w|不:x|去:v|学校:o|。', 'Tā bú qù xuéxiào.', "He isn't going to school."),
      ex('我妈妈:w|不:x|吃:v|肉:o|。', 'Wǒ māma bù chī ròu.', "My mum doesn't eat meat."),
      ex('他们:w|不:x|是:v|老师:o|。', 'Tāmen bú shì lǎoshī.', "They aren't teachers."),
    ]),
  'mei-you': dict(
    rule="Put <b>没</b> before the verb to say something <b>didn't happen</b>. 没有, or just 没, is also the 'no' for 有: 我没有钱, 'I have no money'.",
    pattern=[S(), fix('没', 'méi', "Didn't"), V, O],
    examples=[
      ex('她:w|没:x|去:v|商店:o|。', 'Tā méi qù shāngdiàn.', "She didn't go to the shop."),
      ex('我:w|没:x|看:v|电视:o|。', 'Wǒ méi kàn diànshì.', "I didn't watch TV."),
      ex('他:w|没:x|买:v|那本书:o|。', 'Tā méi mǎi nà běn shū.', "He didn't buy that book."),
      ex('我和我朋友:w|没:x|吃:v|米饭:o|。', 'Wǒ hé wǒ péngyou méi chī mǐfàn.', "My friend and I didn't eat rice."),
    ]),
  'de-possessive': dict(
    rule="<b>的</b> works like English <b>'s</b>: the owner comes first, then 的, then the thing.",
    pattern=[['w', 'Owner', 'whose'], fix('的', 'de', "'s"), ['o', 'Thing', 'what']],
    examples=[
      ex('妈妈:w|的:x|猫:o', 'Māma de māo', "Mum's cat"),
      ex('这是|我:w|的:x|书:o|。', 'Zhè shì wǒ de shū.', 'This is my book.'),
      ex('那是|老师:w|的:x|杯子:o|。', 'Nà shì lǎoshī de bēizi.', "That's the teacher's cup."),
      ex('我朋友:w|的:x|狗:o|很大。', 'Wǒ péngyou de gǒu hěn dà.', "My friend's dog is big."),
      ex('他:w|的:x|电脑:o|在桌子上。', 'Tā de diànnǎo zài zhuōzi shang.', 'His computer is on the table.'),
    ]),
  'measure-words': dict(
    rule="Between a number and a thing goes a <b>measure word</b>, a small counting word. When you're not sure which one, 个 works for most things.",
    pattern=[['w', 'Number', 'how many'], ['x', 'Measure word', '个, 本, 杯'], ['o', 'Thing', 'what']],
    examples=[
      ex('三:w|个:x|朋友:o', 'sān ge péngyou', 'three friends'),
      ex('我有|三:w|个:x|朋友:o|。', 'Wǒ yǒu sān ge péngyou.', 'I have three friends.'),
      ex('我想买|一:w|本:x|书:o|。', 'Wǒ xiǎng mǎi yì běn shū.', 'I want to buy a book.'),
      ex('我要|两:w|杯:x|茶:o|。', 'Wǒ yào liǎng bēi chá.', "I'd like two cups of tea."),
      ex('这里有|五:w|个:x|人:o|。', 'Zhèlǐ yǒu wǔ ge rén.', 'There are five people here.'),
    ]),
  'zai-location': dict(
    rule="<b>在</b> says where someone or something is: the subject, then 在, then the place. For 'on', 'under' or 'in', the place word goes <b>after</b> the thing: 桌子上.",
    pattern=[S('who or what'), fix('在', 'zài', 'Is at'), ['o', 'Place', 'where']],
    examples=[
      ex('我:w|在:x|家:o|。', 'Wǒ zài jiā.', "I'm at home."),
      ex('妈妈:w|在:x|医院:o|。', 'Māma zài yīyuàn.', 'Mum is at the hospital.'),
      ex('你的书:w|在:x|桌子上:o|。', 'Nǐ de shū zài zhuōzi shang.', 'Your book is on the table.'),
      ex('我的猫:w|在:x|椅子下面:o|。', 'Wǒ de māo zài yǐzi xiàmiàn.', 'My cat is under the chair.'),
      ex('我和爸爸:w|在:x|饭店:o|。', 'Wǒ hé bàba zài fàndiàn.', 'Dad and I are at the restaurant.'),
    ]),
  'you-have': dict(
    rule="<b>有</b> means 'have'. Start with a place instead of a person and it means <b>'there is'</b>: 桌子上有一本书, 'there's a book on the table'.",
    pattern=[['w', 'Who or where', 'a person or a place'], fix('有', 'yǒu', 'Has'), ['o', 'Thing', 'what']],
    examples=[
      ex('我:w|有:x|一个哥哥:o|。', 'Wǒ yǒu yí ge gēge.', 'I have an older brother.'),
      ex('他:w|有:x|很多书:o|。', 'Tā yǒu hěn duō shū.', 'He has lots of books.'),
      ex('桌子上:w|有:x|一本书:o|。', 'Zhuōzi shang yǒu yì běn shū.', "There's a book on the table."),
      ex('学校里:w|有:x|很多人:o|。', 'Xuéxiào li yǒu hěn duō rén.', 'There are lots of people in the school.'),
      ex('杯子里:w|有:x|水:o|。', 'Bēizi li yǒu shuǐ.', "There's water in the cup."),
    ]),
  'ne-and-you': dict(
    rule="Say something about yourself, then ask it back with just a person and <b>呢</b>: 'and you?'.",
    pattern=[['o', 'Your sentence', 'say it first'], ['w', 'Person', 'who'], fix('呢', 'ne', 'And…?')],
    examples=[
      ex('我很好:o|，|你:w|呢:x|？', 'Wǒ hěn hǎo, nǐ ne?', "I'm fine, and you?"),
      ex('我是老师:o|，|你:w|呢:x|？', 'Wǒ shì lǎoshī, nǐ ne?', "I'm a teacher. How about you?"),
      ex('我喜欢喝茶:o|，|你:w|呢:x|？', 'Wǒ xǐhuan hē chá, nǐ ne?', 'I like tea. What about you?'),
      ex('我想去中国:o|，|你们:w|呢:x|？', 'Wǒ xiǎng qù Zhōngguó, nǐmen ne?', 'I want to go to China. What about you all?'),
      ex('我明天不去:o|，|你朋友:w|呢:x|？', 'Wǒ míngtiān bú qù, nǐ péngyou ne?', "I'm not going tomorrow. What about your friend?"),
    ]),
  'ye-dou': dict(
    rule="<b>也</b> 'also, too' and <b>都</b> 'all, both' go right after the subject, before the verb, never at the end.",
    pattern=[S(), fix('也 / 都', 'yě / dōu', 'Also / all'), V, O],
    examples=[
      ex('我:w|也:x|是:v|学生:o|。', 'Wǒ yě shì xuésheng.', "I'm a student too."),
      ex('他:w|也:x|喝:v|咖啡:o|。', 'Tā yě hē kāfēi.', 'He drinks coffee too.'),
      ex('我们:w|都:x|喜欢喝:v|茶:o|。', 'Wǒmen dōu xǐhuan hē chá.', 'We all like tea.'),
      ex('他们:w|都:x|认识:v|我:o|。', 'Tāmen dōu rènshi wǒ.', 'They all know me.'),
      ex('我和我妹妹:w|都:x|会说:v|汉语:o|。', 'Wǒ hé wǒ mèimei dōu huì shuō Hànyǔ.', 'My little sister and I both speak Chinese.'),
    ]),
  'xiang-hui-neng': dict(
    rule="Put <b>想</b>, <b>会</b> or <b>能</b> before another verb: 想 'want to', 会 'know how to' (a skill you learned), 能 'be able to' (right now, or you're allowed).",
    pattern=[S(), ['x', 'Want to / can', '想, 会, 能'], V, O],
    examples=[
      ex('我:w|想:x|去:v|中国:o|。', 'Wǒ xiǎng qù Zhōngguó.', 'I want to go to China.'),
      ex('她:w|会:x|做:v|中国菜:o|。', 'Tā huì zuò Zhōngguó cài.', 'She can cook Chinese food.'),
      ex('我:w|会:x|说:v|汉语:o|。', 'Wǒ huì shuō Hànyǔ.', 'I can speak Chinese.'),
      ex('你:w|能:x|来:v|我家:o|吗？', 'Nǐ néng lái wǒ jiā ma?', 'Can you come to my place?'),
      ex('我和我朋友:w|想:x|看:v|电影:o|。', 'Wǒ hé wǒ péngyou xiǎng kàn diànyǐng.', 'My friend and I want to see a film.'),
    ]),
}
for n in d['notes']:
    u = NEW[n['id']]
    n['rule'] = u['rule']; n['pattern'] = u['pattern']; n['examples'] = u['examples']
    n.pop('blocks', None)
order = ['id', 'title', 'tag', 'rule', 'chips', 'pattern', 'extra', 'examples', 'watch', 'find']
d['notes'] = [{k: n[k] for k in order if k in n} | {k: v for k, v in n.items() if k not in order} for n in d['notes']]
F.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf8', newline='\n')
print('hsk1:', len(d['notes']), 'notes')
