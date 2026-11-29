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

# v3.45.136: more topics, and longer lists for some
TOPICS += [
 ('Everyday', 'numbers', '数字', 'Numbers', '一', '#3E5C80', """
  一 yī = one | 二 èr = two | 三 sān = three | 四 sì = four | 五 wǔ = five | 六 liù = six | 七 qī = seven | 八 bā = eight
  九 jiǔ = nine | 十 shí = ten | 零 líng = zero | 百 bǎi = hundred | 千 qiān = thousand | 万 wàn = ten thousand
  两 liǎng = two (of something) | 半 bàn = half | 几 jǐ = how many (small numbers) | 多少 duōshao = how many; how much
  号 hào = number; day of the month | 第一 dì-yī = first | 块 kuài = yuan (money) | 岁 suì = years old"""),
 ('Everyday', 'time', '时间', 'Time', '时', '#7B4B67', """
  时间 shíjiān = time | 现在 xiànzài = now | 今天 jīntiān = today | 明天 míngtiān = tomorrow | 昨天 zuótiān = yesterday
  早上 zǎoshang = morning | 上午 shàngwǔ = morning (before noon) | 中午 zhōngwǔ = noon | 下午 xiàwǔ = afternoon
  晚上 wǎnshang = evening | 点 diǎn = o'clock | 分钟 fēnzhōng = minute | 小时 xiǎoshí = hour | 天 tiān = day
  星期 xīngqī = week | 星期天 xīngqītiān = Sunday | 周末 zhōumò = weekend | 月 yuè = month | 年 nián = year
  去年 qùnián = last year | 明年 míngnián = next year | 时候 shíhou = time; moment | 以前 yǐqián = before
  以后 yǐhòu = after; later | 刚才 gāngcái = just now | 生日 shēngrì = birthday | 春节 Chūnjié = Spring Festival"""),
 ('Everyday', 'clothes', '衣服', 'Clothes', '衣', '#B23A2C', """
  衣服 yīfu = clothes | 穿 chuān = to wear; to put on | 裤子 kùzi = trousers | 裙子 qúnzi = skirt | 鞋 xié = shoe
  帽子 màozi = hat | 衬衫 chènshān = shirt | 毛衣 máoyī = jumper | 袜子 wàzi = socks | 大衣 dàyī = overcoat
  外套 wàitào = jacket | 手套 shǒutào = gloves | 围巾 wéijīn = scarf | 眼镜 yǎnjìng = glasses | 包 bāo = bag
  戴 dài = to wear (hat, glasses) | 脱 tuō = to take off | 换 huàn = to change | 短裤 duǎnkù = shorts
  西装 xīzhuāng = suit | 雨伞 yǔsǎn = umbrella"""),
 ('Everyday', 'home', '家里', 'At home', '门', '#3F7A5F', """
  房间 fángjiān = room | 门 mén = door | 窗户 chuānghu = window | 桌子 zhuōzi = table | 椅子 yǐzi = chair | 床 chuáng = bed
  沙发 shāfā = sofa | 电视 diànshì = TV | 冰箱 bīngxiāng = fridge | 厨房 chúfáng = kitchen | 卫生间 wèishēngjiān = bathroom
  客厅 kètīng = living room | 卧室 wòshì = bedroom | 灯 dēng = lamp; light | 钥匙 yàoshi = key | 杯子 bēizi = cup
  碗 wǎn = bowl | 筷子 kuàizi = chopsticks | 盘子 pánzi = plate | 电脑 diànnǎo = computer | 手机 shǒujī = mobile phone
  空调 kōngtiáo = air conditioner | 洗衣机 xǐyījī = washing machine | 镜子 jìngzi = mirror | 楼梯 lóutī = stairs
  照片 zhàopiàn = photo | 花园 huāyuán = garden"""),
 ('Everyday', 'shopping', '买东西', 'Shopping', '钱', '#B5893A', """
  钱 qián = money | 买 mǎi = to buy | 卖 mài = to sell | 东西 dōngxi = thing | 贵 guì = expensive | 便宜 piányi = cheap
  元 yuán = yuan | 块 kuài = yuan (spoken) | 毛 máo = ten fen (spoken) | 多少钱 duōshao qián = how much is it
  商店 shāngdiàn = shop | 超市 chāoshì = supermarket | 付 fù = to pay | 打折 dǎzhé = to give a discount
  信用卡 xìnyòngkǎ = credit card | 现金 xiànjīn = cash | 价格 jiàgé = price | 试 shì = to try | 送 sòng = to deliver; to give
  网上 wǎngshàng = online | 顾客 gùkè = customer | 售货员 shòuhuòyuán = shop assistant"""),
 ('Out and about', 'travel', '旅行', 'Travel', '飞', '#3E5C80', """
  旅行 lǚxíng = to travel | 旅游 lǚyóu = tourism; to tour | 飞机 fēijī = plane | 火车 huǒchē = train | 船 chuán = boat
  护照 hùzhào = passport | 签证 qiānzhèng = visa | 行李 xíngli = luggage | 票 piào = ticket | 机场 jīchǎng = airport
  酒店 jiǔdiàn = hotel | 地图 dìtú = map | 出发 chūfā = to set off | 到达 dàodá = to arrive | 国家 guójiā = country
  外国 wàiguó = foreign country | 照相 zhàoxiàng = to take photos | 导游 dǎoyóu = tour guide | 礼物 lǐwù = gift
  订 dìng = to book | 自行车 zìxíngchē = bicycle | 开车 kāichē = to drive | 迷路 mílù = to get lost | 晚点 wǎndiǎn = to be late (trains, planes)"""),
 ('Out and about', 'directions', '方向', 'Directions', '东', '#3F7A5F', """
  上 shàng = up; on | 下 xià = down; under | 左边 zuǒbian = left | 右边 yòubian = right | 前边 qiánbian = in front
  后边 hòubian = behind | 里 lǐ = inside | 外 wài = outside | 旁边 pángbiān = beside | 中间 zhōngjiān = in the middle
  东 dōng = east | 南 nán = south | 西 xī = west | 北 běi = north | 对面 duìmiàn = opposite | 附近 fùjìn = nearby
  这里 zhèlǐ = here | 那里 nàli = there | 哪里 nǎlǐ = where | 一直 yīzhí = straight on | 往 wǎng = towards | 拐 guǎi = to turn"""),
 ('Out and about', 'countries', '国家', 'Countries', '国', '#B23A2C', """
  国家 guójiā = country | 中国 Zhōngguó = China | 美国 Měiguó = USA | 英国 Yīngguó = UK | 法国 Fǎguó = France
  德国 Déguó = Germany | 日本 Rìběn = Japan | 韩国 Hánguó = South Korea | 意大利 Yìdàlì = Italy | 西班牙 Xībānyá = Spain
  俄罗斯 Éluósī = Russia | 加拿大 Jiānádà = Canada | 澳大利亚 Àodàlìyà = Australia | 印度 Yìndù = India
  土耳其 Tǔ'ěrqí = Türkiye | 巴西 Bāxī = Brazil | 中文 Zhōngwén = Chinese (language) | 汉语 Hànyǔ = Chinese (spoken)
  英语 Yīngyǔ = English | 法语 Fǎyǔ = French | 外国人 wàiguórén = foreigner | 中国人 Zhōngguórén = Chinese person
  北京 Běijīng = Beijing | 上海 Shànghǎi = Shanghai | 香港 Xiānggǎng = Hong Kong"""),
 ('People', 'feelings', '心情', 'Feelings', '心', '#7B4B67', """
  高兴 gāoxìng = happy | 快乐 kuàilè = joyful | 开心 kāixīn = cheerful | 难过 nánguò = sad | 伤心 shāngxīn = heartbroken
  生气 shēngqì = angry | 害怕 hàipà = afraid | 累 lèi = tired | 饿 è = hungry | 渴 kě = thirsty | 着急 zháojí = anxious; in a hurry
  担心 dānxīn = worried | 紧张 jǐnzhāng = nervous | 舒服 shūfu = comfortable | 无聊 wúliáo = bored | 爱 ài = to love
  喜欢 xǐhuan = to like | 讨厌 tǎoyàn = to dislike | 满意 mǎnyì = satisfied | 激动 jīdòng = excited | 放心 fàngxīn = to feel at ease
  失望 shīwàng = disappointed | 吃惊 chījīng = surprised | 害羞 hàixiū = shy | 感动 gǎndòng = moved | 孤独 gūdú = lonely"""),
 ('People', 'health', '健康', 'Health', '药', '#3F7A5F', """
  健康 jiànkāng = healthy | 病 bìng = illness | 生病 shēngbìng = to fall ill | 药 yào = medicine | 疼 téng = to hurt
  发烧 fāshāo = to have a fever | 感冒 gǎnmào = a cold | 咳嗽 késou = to cough | 头疼 tóuténg = headache | 休息 xiūxi = to rest
  看病 kànbìng = to see a doctor | 医院 yīyuàn = hospital | 医生 yīshēng = doctor | 护士 hùshi = nurse | 检查 jiǎnchá = to examine
  受伤 shòushāng = to get hurt | 打针 dǎzhēn = to have an injection | 牙医 yáyī = dentist | 过敏 guòmǐn = allergy
  运动 yùndòng = exercise | 睡觉 shuìjiào = to sleep | 舒服 shūfu = well; comfortable"""),
 ('Life', 'school', '学校', 'School', '书', '#3E5C80', """
  学校 xuéxiào = school | 老师 lǎoshī = teacher | 学生 xuésheng = student | 同学 tóngxué = classmate | 上课 shàngkè = to go to class
  下课 xiàkè = class is over | 教室 jiàoshì = classroom | 书 shū = book | 本子 běnzi = notebook | 笔 bǐ = pen | 铅笔 qiānbǐ = pencil
  作业 zuòyè = homework | 考试 kǎoshì = exam | 问题 wèntí = question; problem | 回答 huídá = to answer | 学习 xuéxí = to study
  练习 liànxí = to practise | 汉字 Hànzì = Chinese character | 词典 cídiǎn = dictionary | 大学 dàxué = university | 课 kè = lesson
  黑板 hēibǎn = blackboard | 成绩 chéngjì = grades | 毕业 bìyè = to graduate | 图书馆 túshūguǎn = library
  留学生 liúxuéshēng = student from abroad | 校长 xiàozhǎng = head teacher | 班 bān = class | 意思 yìsi = meaning
  句子 jùzi = sentence | 生词 shēngcí = new word | 复习 fùxí = to revise | 预习 yùxí = to prepare a lesson | 讲 jiǎng = to explain
  明白 míngbai = to understand | 难 nán = difficult | 容易 róngyì = easy"""),
 ('Life', 'hobbies', '爱好', 'Hobbies and sport', '球', '#B5893A', """
  爱好 àihào = hobby | 运动 yùndòng = sport | 跑步 pǎobù = to run | 游泳 yóuyǒng = to swim | 篮球 lánqiú = basketball
  足球 zúqiú = football | 乒乓球 pīngpāngqiú = table tennis | 网球 wǎngqiú = tennis | 爬山 páshān = to climb mountains
  唱歌 chànggē = to sing | 跳舞 tiàowǔ = to dance | 画画 huàhuà = to paint; to draw | 电影 diànyǐng = film | 音乐 yīnyuè = music
  游戏 yóuxì = game | 照相 zhàoxiàng = to take photos | 做饭 zuòfàn = to cook | 钓鱼 diàoyú = to fish | 下棋 xiàqí = to play chess
  钢琴 gāngqín = piano | 吉他 jítā = guitar | 比赛 bǐsài = match; competition | 健身 jiànshēn = to work out
  散步 sànbù = to go for a walk | 滑雪 huáxuě = to ski | 踢 tī = to kick | 打 dǎ = to play (ball games)"""),
 ('Kinds of words', 'small', '常用词', 'Little words', '的', '#7B4B67', """
  我 wǒ = I; me | 你 nǐ = you | 他 tā = he | 她 tā = she | 我们 wǒmen = we | 你们 nǐmen = you (more than one) | 他们 tāmen = they
  这 zhè = this | 那 nà = that | 哪 nǎ = which | 谁 shéi = who | 什么 shénme = what | 为什么 wèishénme = why | 怎么 zěnme = how
  怎么样 zěnmeyàng = how about; how is it | 和 hé = and | 也 yě = also | 都 dōu = all; both | 很 hěn = very | 不 bù = not
  没 méi = not (have); didn't | 在 zài = at; in | 是 shì = to be | 有 yǒu = to have; there is | 吗 ma = (makes a question)
  呢 ne = (and ...?) | 吧 ba = (suggestion) | 了 le = (done; changed) | 的 de = of; 's | 还 hái = still; also | 再 zài = again
  就 jiù = just; then | 太 tài = too | 最 zuì = most | 可以 kěyǐ = can; may | 会 huì = can (know how to); will
  能 néng = can (be able to) | 要 yào = to want; will | 因为 yīnwèi = because | 所以 suǒyǐ = so | 但是 dànshì = but
  如果 rúguǒ = if | 已经 yǐjīng = already | 一起 yīqǐ = together | 一点 yīdiǎn = a little | 每 měi = every | 别 bié = don't"""),
]
EXTRA = {   # longer lists for two of the first topics
 'verbs': """打 dǎ = to hit; to play | 叫 jiào = to call; to be called | 问 wèn = to ask | 告诉 gàosu = to tell | 认识 rènshi = to know (someone)
  觉得 juéde = to feel; to think | 住 zhù = to live | 用 yòng = to use | 拿 ná = to take; to hold | 放 fàng = to put | 穿 chuān = to wear
  送 sòng = to give; to see off | 借 jiè = to borrow; to lend | 回 huí = to go back | 到 dào = to arrive | 出 chū = to go out | 进 jìn = to enter
  起床 qǐchuáng = to get up | 洗澡 xǐzǎo = to have a shower | 做饭 zuòfàn = to cook | 上班 shàngbān = to go to work
  下班 xiàbān = to finish work | 开始 kāishǐ = to start | 结束 jiéshù = to end | 记得 jìde = to remember | 忘 wàng = to forget
  懂 dǒng = to understand | 准备 zhǔnbèi = to prepare | 教 jiāo = to teach | 笑 xiào = to laugh; to smile | 哭 kū = to cry
  站 zhàn = to stand | 跳 tiào = to jump | 飞 fēi = to fly""",
 'adj': """好吃 hǎochī = tasty | 好看 hǎokàn = good-looking | 有意思 yǒu yìsi = interesting | 胖 pàng = fat | 瘦 shòu = thin
  老 lǎo = old (people) | 年轻 niánqīng = young | 聪明 cōngming = clever | 安静 ānjìng = quiet | 热闹 rènao = lively
  重要 zhòngyào = important | 简单 jiǎndān = simple | 舒服 shūfu = comfortable | 可爱 kě'ài = cute | 有名 yǒumíng = famous
  奇怪 qíguài = strange | 对 duì = right | 错 cuò = wrong | 甜 tián = sweet | 辣 là = spicy | 酸 suān = sour | 苦 kǔ = bitter
  亮 liàng = bright | 干 gān = dry""",
}
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from more_topics import MORE   # v3.45.138: about fifty more topics, first words to HSK 7-9
TOPICS += MORE
REGROUP = {'city': 'Out and about', 'shopping': 'Out and about', 'food': 'Food and drink', 'school': 'Work and study', 'hobbies': 'Free time'}
GROUPS = ['Everyday', 'Food and drink', 'Out and about', 'People', 'Work and study', 'Free time', 'The world', 'Society and culture', 'Kinds of words']
FAMILY = [('verbs', 'verbs2', 'verbs3'), ('adj', 'adj2')]   # no word twice inside one of these sets
TOPICS = [(REGROUP.get(k, g), k, zh, en, hz, c, raw + ('\n|' + EXTRA[k] if k in EXTRA else '')) for g, k, zh, en, hz, c, raw in TOPICS]
TOPICS.sort(key=lambda x: GROUPS.index(x[0]))

def norm(p):  # compare readings without spaces, apostrophes or case
    return unicodedata.normalize('NFC', re.sub(r"[\s'’·-]", '', p.lower()))

hsk = {}
for line in (ROOT / 'dict' / 'hsk.tsv').read_text(encoding='utf-8').splitlines():
    if not line or line[0] == '#': continue
    lv, h, p, *_ = line.split('\t')
    hsk.setdefault(h, []).append((int(lv), p))

HAND = set('您好 晚上好 好的 好久不见 麻烦你 真的吗 做作业 看电视 换衣服 洗衣服 倒垃圾 多少钱 水电费 还钱'.split())   # phrases, read by hand
cedict = {}   # readings of words outside HSK, to check those too
for line in (ROOT / 'dict' / 'zh-en.tsv').read_text(encoding='utf-8').splitlines():
    if not line or line[0] == '#': continue
    h, p, *_ = line.split('	'); cedict.setdefault(h, set()).add(norm(p))

def band(levels):   # the topic's level: the middle HSK level of its words that are on the HSK lists
    lv = sorted(l for l in levels if l < 9)
    if not lv: return 1
    m = lv[(len(lv) - 1) // 2]
    return 1 if m <= 2 else 3 if m <= 4 else 5 if m <= 6 else 7

out, problems, total = [], [], 0
for g, key, zh, en, hz, col, raw in TOPICS:
    words = []
    for i, item in enumerate(x.strip() for x in raw.replace('\n', '|').split('|')):
        if not item: continue
        m = re.match(r'^(\S+) (.+?) = (.+)$', item) or re.match(r'^(\S+)() = (.+)$', item)
        if not m: problems.append(f'{key}: cannot read "{item}"'); continue
        h, p, e = m.groups()
        if not p:   # no reading written: take the HSK list's, a four-character idiom as two pairs
            if h not in hsk: problems.append(f'{key}: {h} has no reading and is not on the HSK lists'); continue
            sy = hsk[h][0][1].split()
            join = lambda xs: ''.join(x if i == 0 or x[0] not in 'aāáǎàeēéěèoōóǒò' else "'" + x for i, x in enumerate(xs))   # xī'ān, not xīan
            p = ' '.join([join(sy[:2]), join(sy[2:])]) if len(sy) == 4 else join(sy)
        lv = 9
        if h in hsk:
            lvls = hsk[h]; lv = min(l for l, _ in lvls)
            if not any(norm(q) == norm(p) for _, q in lvls): problems.append(f'{key}: {h} {p} but HSK list says {", ".join(q for _, q in lvls)}')
        elif h in HAND: pass
        elif h in cedict:
            if norm(p) not in cedict[h]: problems.append(f'{key}: {h} {p} (not HSK) but CC-CEDICT says {", ".join(sorted(cedict[h]))}')
        else: problems.append(f'{key}: {h} {p} (not HSK) is not in CC-CEDICT either: check by hand')
        if any(x[2] == h for x in words): problems.append(f'{key}: {h} is in the list twice')
        words.append((lv, i, h, p, e))
    words.sort()
    total += len(words)
    out.append({'g': g, 'k': key, 'zh': zh, 'en': en, 'hz': hz, 'c': col, 'b': band([w[0] for w in words]), 'w': [[h, p, e, lv] for lv, _, h, p, e in words]})

keys = [t['k'] for t in out]
if len(set(keys)) != len(keys): problems.append('a topic key is used twice')
for fam in FAMILY:
    seen = {}
    for t in out:
        if t['k'] not in fam: continue
        for w in t['w']:
            if w[0] in seen: problems.append(f"{t['k']}: {w[0]} is already in {seen[w[0]]}")
            else: seen[w[0]] = t['k']
from collections import Counter
print('levels:', dict(sorted(Counter(t['b'] for t in out).items())))

for p in problems: print('CHECK', p)
js = 'const TOPICS = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';'
idx = ROOT / 'index.html'; s = idx.read_text(encoding='utf-8')
a, b = '/*TOPICS*/', '/*/TOPICS*/'
if a not in s: sys.exit('markers not found in index.html')
s = s[:s.index(a) + len(a)] + js + s[s.index(b):]
idx.write_text(s, encoding='utf-8', newline='')
print(f'{len(out)} topics, {total} words written; {len(problems)} readings to check')
