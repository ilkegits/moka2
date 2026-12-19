# v3.45.138: about fifty more topics, from first words to HSK 7-9. Read by topics.py; same format as TOPICS there.
G, R, B, Y, P = '#3F7A5F', '#B23A2C', '#3E5C80', '#B5893A', '#7B4B67'
MORE = [
 ('Everyday', 'greetings', '问候', 'Greetings', '好', R, """
  你好 nǐ hǎo = hello | 您好 nín hǎo = hello (polite) | 早上好 zǎoshang hǎo = good morning | 晚上好 wǎnshang hǎo = good evening
  晚安 wǎn'ān = good night | 再见 zàijiàn = goodbye | 谢谢 xièxie = thank you | 不客气 bù kèqi = you're welcome | 对不起 duìbuqǐ = sorry
  没关系 méi guānxi = it's OK | 请 qǐng = please | 请问 qǐngwèn = excuse me, may I ask | 不好意思 bù hǎoyìsi = sorry; excuse me
  没问题 méi wèntí = no problem | 好的 hǎo de = OK | 欢迎 huānyíng = welcome | 好久不见 hǎojiǔ bù jiàn = long time no see
  慢走 màn zǒu = take care (goodbye) | 一路平安 yīlù píng'ān = have a safe trip | 加油 jiāyóu = go for it! | 恭喜 gōngxǐ = congratulations
  生日快乐 shēngrì kuàilè = happy birthday | 新年快乐 xīnnián kuàilè = Happy New Year | 麻烦你 máfan nǐ = sorry to trouble you
  没事 méishì = it's nothing | 当然 dāngrán = of course | 真的吗 zhēn de ma = really?"""),
 ('Everyday', 'routine', '一天', 'My day', '起', B, """
  起床 qǐchuáng = to get up | 洗脸 xǐ liǎn = to wash your face | 刷牙 shuā yá = to brush your teeth | 洗澡 xǐzǎo = to shower; to bathe
  穿 chuān = to put on; to wear | 出门 chūmén = to go out | 上学 shàngxué = to go to school | 上班 shàngbān = to go to work
  下课 xiàkè = to finish class | 下班 xiàbān = to finish work | 回家 huí jiā = to go home | 做作业 zuò zuòyè = to do homework
  看电视 kàn diànshì = to watch TV | 休息 xiūxi = to rest | 睡觉 shuìjiào = to sleep | 做梦 zuòmèng = to dream | 早上 zǎoshang = morning
  中午 zhōngwǔ = noon | 晚上 wǎnshang = evening | 每天 měi tiān = every day | 散步 sànbù = to take a walk | 锻炼 duànliàn = to exercise
  换衣服 huàn yīfu = to get changed | 化妆 huàzhuāng = to put on make-up | 准备 zhǔnbèi = to get ready | 迟到 chídào = to be late
  闹钟 nàozhōng = alarm clock | 累 lèi = tired | 困 kùn = sleepy"""),
 ('Everyday', 'housework', '家务', 'Housework', '扫', G, """
  家务 jiāwù = housework | 打扫 dǎsǎo = to clean | 收拾 shōushi = to tidy | 洗衣服 xǐ yīfu = to do the laundry | 洗碗 xǐ wǎn = to wash up
  擦 cā = to wipe | 扫地 sǎo dì = to sweep the floor | 拖地 tuō dì = to mop the floor | 倒垃圾 dào lājī = to take out the rubbish
  垃圾 lājī = rubbish | 洗衣机 xǐyījī = washing machine | 晾 liàng = to hang out to dry | 叠 dié = to fold | 整理 zhěnglǐ = to sort out
  干净 gānjìng = clean | 脏 zāng = dirty | 乱 luàn = messy | 整齐 zhěngqí = neat | 灰尘 huīchén = dust | 吸尘器 xīchénqì = vacuum cleaner
  毛巾 máojīn = towel | 肥皂 féizào = soap | 换 huàn = to change | 修 xiū = to repair | 浇花 jiāo huā = to water the flowers"""),
 ('Everyday', 'shapes', '形状', 'Shapes and sizes', '圆', Y, """
  形状 xíngzhuàng = shape | 圆 yuán = round | 方 fāng = square | 圆形 yuánxíng = circle | 正方形 zhèngfāngxíng = square
  长方形 chángfāngxíng = rectangle | 三角形 sānjiǎoxíng = triangle | 线 xiàn = line | 点 diǎn = dot; point | 角 jiǎo = corner; angle
  边 biān = side; edge | 直 zhí = straight | 弯 wān = bent | 平 píng = flat | 尖 jiān = pointed | 厚 hòu = thick | 薄 báo = thin
  宽 kuān = wide | 窄 zhǎi = narrow | 深 shēn = deep | 浅 qiǎn = shallow | 粗 cū = thick (round) | 细 xì = thin (fine)
  大小 dàxiǎo = size | 长度 chángdù = length | 高度 gāodù = height | 重量 zhòngliàng = weight | 米 mǐ = metre | 公里 gōnglǐ = kilometre
  厘米 límǐ = centimetre | 公斤 gōngjīn = kilogram | 斤 jīn = jin (half a kilo)"""),
 ('Everyday', 'materials', '材料', 'What things are made of', '木', P, """
  材料 cáiliào = material | 木头 mùtou = wood | 石头 shítou = stone | 铁 tiě = iron | 钢 gāng = steel | 金 jīn = gold | 银 yín = silver
  铜 tóng = copper | 塑料 sùliào = plastic | 玻璃 bōli = glass | 纸 zhǐ = paper | 布 bù = cloth | 棉 mián = cotton | 皮 pí = leather; skin
  丝绸 sīchóu = silk | 毛 máo = wool; fur | 橡胶 xiàngjiāo = rubber | 水泥 shuǐní = cement | 砖 zhuān = brick | 沙子 shāzi = sand
  泥 ní = mud | 金属 jīnshǔ = metal | 竹子 zhúzi = bamboo | 陶瓷 táocí = ceramics | 软 ruǎn = soft | 硬 yìng = hard"""),

 ('Food and drink', 'fruitveg', '果蔬', 'Fruit and vegetables', '果', G, """
  水果 shuǐguǒ = fruit | 苹果 píngguǒ = apple | 香蕉 xiāngjiāo = banana | 西瓜 xīguā = watermelon | 橙子 chéngzi = orange
  葡萄 pútao = grape | 草莓 cǎoméi = strawberry | 梨 lí = pear | 桃 táo = peach | 芒果 mángguǒ = mango | 柠檬 níngméng = lemon
  菠萝 bōluó = pineapple | 樱桃 yīngtáo = cherry | 蔬菜 shūcài = vegetables | 西红柿 xīhóngshì = tomato | 土豆 tǔdòu = potato
  黄瓜 huángguā = cucumber | 白菜 báicài = Chinese cabbage | 胡萝卜 húluóbo = carrot | 洋葱 yángcōng = onion | 茄子 qiézi = aubergine
  辣椒 làjiāo = chilli | 大蒜 dàsuàn = garlic | 蘑菇 mógu = mushroom | 玉米 yùmǐ = corn | 豆子 dòuzi = beans | 葱 cōng = spring onion
  姜 jiāng = ginger"""),
 ('Food and drink', 'drinks', '饮料', 'Drinks', '茶', B, """
  饮料 yǐnliào = drink | 开水 kāishuǐ = boiled water | 绿茶 lǜchá = green tea | 红茶 hóngchá = black tea | 果汁 guǒzhī = juice
  可乐 kělè = cola | 啤酒 píjiǔ = beer | 酒 jiǔ = alcohol | 葡萄酒 pútaojiǔ = wine | 白酒 báijiǔ = baijiu (Chinese spirit)
  奶茶 nǎichá = milk tea | 豆浆 dòujiāng = soy milk | 矿泉水 kuàngquánshuǐ = mineral water | 冰 bīng = ice | 杯 bēi = cup of
  瓶 píng = bottle of | 喝 hē = to drink | 渴 kě = thirsty | 醉 zuì = drunk | 茶叶 cháyè = tea leaves | 吸管 xīguǎn = straw
  咖啡 kāfēi = coffee | 牛奶 niúnǎi = milk | 茶 chá = tea | 水 shuǐ = water | 干杯 gānbēi = cheers"""),
 ('Food and drink', 'cooking', '做饭', 'Cooking', '锅', Y, """
  做饭 zuò fàn = to cook | 厨房 chúfáng = kitchen | 锅 guō = pot; wok | 碗 wǎn = bowl | 盘子 pánzi = plate | 筷子 kuàizi = chopsticks
  勺子 sháozi = spoon | 刀 dāo = knife | 叉子 chāzi = fork | 杯子 bēizi = cup | 炒 chǎo = to stir-fry | 煮 zhǔ = to boil | 蒸 zhēng = to steam
  烤 kǎo = to roast; to bake | 炸 zhá = to deep-fry | 切 qiē = to cut | 尝 cháng = to taste | 油 yóu = oil | 酱油 jiàngyóu = soy sauce
  醋 cù = vinegar | 味道 wèidao = taste | 甜 tián = sweet | 酸 suān = sour | 苦 kǔ = bitter | 辣 là = spicy | 咸 xián = salty
  香 xiāng = fragrant | 新鲜 xīnxiān = fresh | 熟 shú = cooked; ripe | 生 shēng = raw | 菜谱 càipǔ = recipe"""),
 ('Food and drink', 'restaurant', '饭馆', 'At a restaurant', '菜', R, """
  饭馆 fànguǎn = restaurant | 餐厅 cāntīng = restaurant; dining hall | 服务员 fúwùyuán = waiter | 菜单 càidān = menu
  点菜 diǎn cài = to order food | 位子 wèizi = seat | 预订 yùdìng = to book | 买单 mǎidān = to pay the bill | 结账 jiézhàng = to settle the bill
  打包 dǎbāo = to take leftovers away | 外卖 wàimài = takeaway | 饿 è = hungry | 饱 bǎo = full | 好吃 hǎochī = tasty | 一共 yīgòng = in total
  发票 fāpiào = receipt | 小费 xiǎofèi = tip | 素菜 sùcài = vegetable dish | 招牌菜 zhāopáicài = house speciality | 多少钱 duōshao qián = how much?
  请客 qǐngkè = to treat (pay for others) | 餐巾纸 cānjīnzhǐ = napkin | 自助餐 zìzhùcān = buffet | 服务 fúwù = service | 排队 páiduì = to queue"""),

 ('Out and about', 'transport', '交通', 'Getting around', '车', B, """
  交通 jiāotōng = traffic; transport | 车 chē = vehicle | 汽车 qìchē = car | 自行车 zìxíngchē = bicycle | 骑 qí = to ride | 开车 kāichē = to drive
  打车 dǎchē = to take a taxi | 堵车 dǔchē = traffic jam | 站 zhàn = stop; station | 车站 chēzhàn = station | 船 chuán = boat
  飞机 fēijī = plane | 高铁 gāotiě = high-speed train | 摩托车 mótuōchē = motorbike | 电动车 diàndòngchē = e-bike
  红绿灯 hónglǜdēng = traffic lights | 路口 lùkǒu = crossroads | 停车 tíngchē = to park | 停车场 tíngchēchǎng = car park
  加油站 jiāyóuzhàn = petrol station | 司机 sījī = driver | 乘客 chéngkè = passenger | 票 piào = ticket | 上车 shàng chē = to get on
  下车 xià chē = to get off | 出发 chūfā = to set off | 到达 dàodá = to arrive | 安全带 ānquándài = seat belt | 驾照 jiàzhào = driving licence
  车祸 chēhuò = car crash"""),
 ('Out and about', 'hotel', '酒店', 'At the hotel', '住', P, """
  酒店 jiǔdiàn = hotel | 宾馆 bīnguǎn = hotel | 前台 qiántái = front desk | 房间 fángjiān = room | 单人间 dānrénjiān = single room
  双人间 shuāngrénjiān = twin room | 入住 rùzhù = to check in | 退房 tuìfáng = to check out | 预订 yùdìng = to book | 护照 hùzhào = passport
  钥匙 yàoshi = key | 房卡 fángkǎ = key card | 押金 yājīn = deposit | 行李 xíngli = luggage | 电梯 diàntī = lift | 早餐 zǎocān = breakfast
  密码 mìmǎ = password | 空调 kōngtiáo = air conditioning | 热水 rèshuǐ = hot water | 毛巾 máojīn = towel | 服务 fúwù = service
  住 zhù = to stay; to live | 满 mǎn = full | 安静 ānjìng = quiet | 干净 gānjìng = clean"""),
 ('Out and about', 'airport', '机场', 'At the airport', '机', B, """
  机场 jīchǎng = airport | 飞机 fēijī = plane | 航班 hángbān = flight | 起飞 qǐfēi = to take off | 降落 jiàngluò = to land | 登机 dēngjī = to board
  登机牌 dēngjīpái = boarding pass | 护照 hùzhào = passport | 签证 qiānzhèng = visa | 行李 xíngli = luggage | 托运 tuōyùn = to check in (bags)
  安检 ānjiǎn = security check | 海关 hǎiguān = customs | 晚点 wǎndiǎn = delayed | 取消 qǔxiāo = to cancel | 机票 jīpiào = plane ticket
  座位 zuòwèi = seat | 出口 chūkǒu = exit | 入口 rùkǒu = entrance | 国际 guójì = international | 国内 guónèi = domestic
  转机 zhuǎnjī = to change planes | 接 jiē = to pick up | 送 sòng = to see off | 准时 zhǔnshí = on time"""),
 ('Out and about', 'china', '中国', 'Places in China', '京', R, """
  中国 Zhōngguó = China | 北京 Běijīng = Beijing | 上海 Shànghǎi = Shanghai | 广州 Guǎngzhōu = Guangzhou | 深圳 Shēnzhèn = Shenzhen
  香港 Xiānggǎng = Hong Kong | 澳门 Àomén = Macau | 台湾 Táiwān = Taiwan | 西安 Xī'ān = Xi'an | 成都 Chéngdū = Chengdu
  重庆 Chóngqìng = Chongqing | 杭州 Hángzhōu = Hangzhou | 南京 Nánjīng = Nanjing | 天津 Tiānjīn = Tianjin | 武汉 Wǔhàn = Wuhan
  苏州 Sūzhōu = Suzhou | 桂林 Guìlín = Guilin | 拉萨 Lāsà = Lhasa | 哈尔滨 Hā'ěrbīn = Harbin | 昆明 Kūnmíng = Kunming
  长城 Chángchéng = Great Wall | 长江 Cháng Jiāng = Yangtze River | 黄河 Huáng Hé = Yellow River | 故宫 Gùgōng = Forbidden City
  西湖 Xī Hú = West Lake | 首都 shǒudū = capital | 省 shěng = province | 城市 chéngshì = city | 农村 nóngcūn = countryside"""),
 ('Out and about', 'renting', '租房', 'Renting a home', '租', G, """
  租 zū = to rent | 房子 fángzi = house; flat | 房租 fángzū = rent | 房东 fángdōng = landlord | 押金 yājīn = deposit | 合同 hétong = contract
  搬家 bānjiā = to move house | 邻居 línjū = neighbour | 小区 xiǎoqū = housing estate | 公寓 gōngyù = apartment | 卧室 wòshì = bedroom
  客厅 kètīng = living room | 卫生间 wèishēngjiān = bathroom | 厨房 chúfáng = kitchen | 阳台 yángtái = balcony | 家具 jiājù = furniture
  水电费 shuǐdiànfèi = water and power bills | 中介 zhōngjiè = letting agent | 装修 zhuāngxiū = to do up (a home) | 层 céng = floor
  电梯 diàntī = lift | 吵 chǎo = noisy | 方便 fāngbiàn = convenient | 平方米 píngfāngmǐ = square metre | 室友 shìyǒu = flatmate"""),
 ('Out and about', 'online', '网购', 'Shopping online', '购', Y, """
  网购 wǎnggòu = online shopping | 购物车 gòuwùchē = basket | 下单 xiàdān = to place an order | 付款 fùkuǎn = to pay | 快递 kuàidì = delivery
  包裹 bāoguǒ = parcel | 地址 dìzhǐ = address | 收货 shōuhuò = to receive goods | 退货 tuìhuò = to return goods | 退款 tuìkuǎn = refund
  打折 dǎzhé = discount | 优惠 yōuhuì = special offer | 优惠券 yōuhuìquàn = coupon | 包邮 bāoyóu = free delivery | 评价 píngjià = review
  好评 hǎopíng = good review | 差评 chàpíng = bad review | 卖家 màijiā = seller | 买家 mǎijiā = buyer | 客服 kèfú = customer service
  质量 zhìliàng = quality | 尺码 chǐmǎ = size | 物流 wùliú = shipping | 发货 fāhuò = to send out goods | 签收 qiānshōu = to sign for
  正品 zhèngpǐn = genuine product | 假货 jiǎhuò = fake goods"""),

 ('People', 'relatives', '亲戚', 'More family', '亲', P, """
  亲戚 qīnqi = relatives | 父母 fùmǔ = parents | 父亲 fùqīn = father | 母亲 mǔqīn = mother | 兄弟 xiōngdì = brothers | 姐妹 jiěmèi = sisters
  表哥 biǎogē = older cousin (male, other surname) | 表姐 biǎojiě = older cousin (female, other surname) | 堂哥 tánggē = older cousin (dad's brother's son)
  堂妹 tángmèi = younger cousin (dad's brother's daughter) | 舅舅 jiùjiu = uncle (mum's brother) | 姑姑 gūgu = aunt (dad's sister)
  伯伯 bóbo = uncle (dad's older brother) | 孙子 sūnzi = grandson | 孙女 sūnnǚ = granddaughter | 侄子 zhízi = nephew (brother's son)
  外甥 wàishēng = nephew (sister's son) | 公公 gōnggong = father-in-law (husband's dad) | 婆婆 pópo = mother-in-law (husband's mum)
  岳父 yuèfù = father-in-law (wife's dad) | 岳母 yuèmǔ = mother-in-law (wife's mum) | 老公 lǎogōng = husband | 老婆 lǎopó = wife
  双胞胎 shuāngbāotāi = twins | 家庭 jiātíng = family; household | 长辈 zhǎngbèi = elders | 祖先 zǔxiān = ancestors"""),
 ('People', 'looks', '外貌', 'How people look', '美', R, """
  长 zhǎng = to grow; to look | 样子 yàngzi = look; appearance | 漂亮 piàoliang = pretty | 好看 hǎokàn = good-looking | 帅 shuài = handsome
  美 měi = beautiful | 可爱 kě'ài = cute | 丑 chǒu = ugly | 高 gāo = tall | 矮 ǎi = short | 胖 pàng = fat | 瘦 shòu = thin | 年轻 niánqīng = young
  老 lǎo = old | 头发 tóufa = hair | 长发 chángfà = long hair | 短发 duǎnfà = short hair | 卷发 juǎnfà = curly hair | 眼镜 yǎnjìng = glasses
  胡子 húzi = beard | 皮肤 pífū = skin | 苗条 miáotiao = slim | 身材 shēncái = figure | 个子 gèzi = height | 酷 kù = cool
  打扮 dǎban = to dress up | 化妆 huàzhuāng = make-up | 像 xiàng = to look like"""),
 ('People', 'personality', '性格', 'Personality', '性', P, """
  性格 xìnggé = personality | 热情 rèqíng = warm-hearted | 友好 yǒuhǎo = friendly | 开朗 kāilǎng = cheerful | 活泼 huópo = lively | 害羞 hàixiū = shy
  聪明 cōngming = clever | 笨 bèn = stupid | 认真 rènzhēn = conscientious | 马虎 mǎhu = careless | 懒 lǎn = lazy | 勤奋 qínfèn = hard-working
  诚实 chéngshí = honest | 善良 shànliáng = kind-hearted | 耐心 nàixīn = patient | 幽默 yōumò = funny | 自信 zìxìn = confident
  骄傲 jiāo'ào = proud; arrogant | 谦虚 qiānxū = modest | 大方 dàfang = generous | 小气 xiǎoqì = stingy | 礼貌 lǐmào = polite
  勇敢 yǒnggǎn = brave | 温柔 wēnróu = gentle | 固执 gùzhí = stubborn | 冷静 lěngjìng = calm | 浪漫 làngmàn = romantic | 成熟 chéngshú = mature
  乐观 lèguān = optimistic | 悲观 bēiguān = pessimistic | 自私 zìsī = selfish | 脾气 píqi = temper"""),
 ('People', 'deepfeel', '情感', 'Deeper feelings', '感', B, """
  感动 gǎndòng = moved | 激动 jīdòng = excited | 失望 shīwàng = disappointed | 后悔 hòuhuǐ = to regret | 羡慕 xiànmù = to envy
  嫉妒 jídù = jealous | 惭愧 cánkuì = ashamed | 尴尬 gāngà = awkward | 委屈 wěiqu = wronged | 无奈 wúnài = helpless | 孤独 gūdú = lonely
  寂寞 jìmò = lonesome | 绝望 juéwàng = in despair | 焦虑 jiāolǜ = anxious | 沮丧 jǔsàng = dejected | 烦恼 fánnǎo = troubled
  恐惧 kǒngjù = fear | 愤怒 fènnù = rage | 惊讶 jīngyà = astonished | 满足 mǎnzú = content | 自豪 zìháo = proud | 感激 gǎnjī = grateful
  同情 tóngqíng = sympathy | 怀念 huáiniàn = to miss (fondly) | 舍不得 shěbude = can't bear to part with | 心疼 xīnténg = to ache for
  犹豫 yóuyù = hesitant | 矛盾 máodùn = torn | 平静 píngjìng = calm | 幸福 xìngfú = happy (deeply)"""),
 ('People', 'love', '感情', 'Love and friends', '爱', R, """
  朋友 péngyou = friend | 男朋友 nánpéngyou = boyfriend | 女朋友 nǚpéngyou = girlfriend | 爱 ài = to love | 约会 yuēhuì = date
  恋爱 liàn'ài = romance | 谈恋爱 tán liàn'ài = to be going out | 结婚 jiéhūn = to marry | 离婚 líhūn = to divorce | 婚礼 hūnlǐ = wedding
  分手 fēnshǒu = to break up | 想念 xiǎngniàn = to miss | 吵架 chǎojià = to quarrel | 原谅 yuánliàng = to forgive | 关心 guānxīn = to care about
  相信 xiāngxìn = to trust | 陪 péi = to keep company | 抱 bào = to hug | 同事 tóngshì = colleague | 同学 tóngxué = classmate
  认识 rènshi = to know (someone) | 见面 jiànmiàn = to meet | 关系 guānxi = relationship | 单身 dānshēn = single | 对象 duìxiàng = partner
  爱人 àiren = spouse | 感情 gǎnqíng = feelings | 友谊 yǒuyì = friendship"""),
 ('People', 'hospital', '医院', 'At the hospital', '医', G, """
  挂号 guàhào = to register | 看病 kànbìng = to see a doctor | 急诊 jízhěn = A&E | 救护车 jiùhùchē = ambulance | 检查 jiǎnchá = check-up
  手术 shǒushù = operation | 打针 dǎzhēn = to have an injection | 输液 shūyè = IV drip | 症状 zhèngzhuàng = symptom | 过敏 guòmǐn = allergy
  发炎 fāyán = inflammation | 感染 gǎnrǎn = infection | 血 xiě = blood | 血压 xuèyā = blood pressure | 心脏 xīnzàng = heart
  骨头 gǔtou = bone | 骨折 gǔzhé = broken bone | 伤口 shāngkǒu = wound | 病毒 bìngdú = virus | 疫苗 yìmiáo = vaccine | 治疗 zhìliáo = treatment
  恢复 huīfù = to recover | 住院 zhùyuàn = to be in hospital | 出院 chūyuàn = to leave hospital | 病人 bìngrén = patient
  体温 tǐwēn = body temperature | 咳嗽 késou = cough | 失眠 shīmián = can't sleep"""),
 ('People', 'morejobs', '职业', 'More jobs', '职', Y, """
  职业 zhíyè = profession | 秘书 mìshū = secretary | 会计 kuàijì = accountant | 教授 jiàoshòu = professor | 校长 xiàozhǎng = head teacher
  导游 dǎoyóu = tour guide | 翻译 fānyì = translator | 导演 dǎoyǎn = director | 设计师 shèjìshī = designer | 程序员 chéngxùyuán = programmer
  建筑师 jiànzhùshī = architect | 理发师 lǐfàshī = hairdresser | 快递员 kuàidìyuán = courier | 保安 bǎo'ān = security guard
  消防员 xiāofángyuán = firefighter | 军人 jūnrén = soldier | 飞行员 fēixíngyuán = pilot | 空姐 kōngjiě = flight attendant | 牙医 yáyī = dentist
  兽医 shòuyī = vet | 主持人 zhǔchírén = presenter | 模特 mótè = model | 摄影师 shèyǐngshī = photographer | 商人 shāngrén = businessperson
  工人 gōngrén = worker | 志愿者 zhìyuànzhě = volunteer | 公务员 gōngwùyuán = civil servant | 编辑 biānjí = editor"""),

 ('Work and study', 'uni', '大学', 'University', '学', B, """
  大学 dàxué = university | 大学生 dàxuéshēng = university student | 专业 zhuānyè = subject (major) | 学期 xuéqī = term | 课程 kèchéng = course
  宿舍 sùshè = dorm | 食堂 shítáng = canteen | 教授 jiàoshòu = professor | 讲座 jiǎngzuò = lecture | 论文 lùnwén = thesis; paper
  研究 yánjiū = research | 研究生 yánjiūshēng = postgraduate | 博士 bóshì = PhD | 硕士 shuòshì = master's degree | 本科 běnkē = undergraduate
  毕业 bìyè = to graduate | 申请 shēnqǐng = to apply | 奖学金 jiǎngxuéjīn = scholarship | 留学 liúxué = to study abroad
  学费 xuéfèi = tuition fees | 实习 shíxí = internship | 校园 xiàoyuán = campus | 成绩 chéngjì = grades | 学位 xuéwèi = degree
  导师 dǎoshī = supervisor | 学分 xuéfēn = credit | 社团 shètuán = club; society"""),
 ('Work and study', 'office', '上班', 'At work', '班', P, """
  公司 gōngsī = company | 办公室 bàngōngshì = office | 同事 tóngshì = colleague | 老板 lǎobǎn = boss | 经理 jīnglǐ = manager
  上班 shàngbān = to go to work | 下班 xiàbān = to finish work | 加班 jiābān = to work overtime | 开会 kāihuì = to have a meeting
  会议 huìyì = meeting | 工资 gōngzī = salary | 请假 qǐngjià = to ask for time off | 出差 chūchāi = business trip | 面试 miànshì = interview
  简历 jiǎnlì = CV | 招聘 zhāopìn = to hire | 辞职 cízhí = to resign | 退休 tuìxiū = to retire | 任务 rènwu = task | 计划 jìhuà = plan
  报告 bàogào = report | 文件 wénjiàn = document | 打印 dǎyìn = to print | 复印 fùyìn = to photocopy | 电子邮件 diànzǐ yóujiàn = email
  客户 kèhù = client | 部门 bùmén = department | 经验 jīngyàn = experience | 压力 yālì = pressure; stress | 合作 hézuò = to work together
  负责 fùzé = to be in charge"""),
 ('Work and study', 'money', '钱', 'Money and banks', '银', Y, """
  钱 qián = money | 块 kuài = yuan (spoken) | 元 yuán = yuan | 毛 máo = ten fen | 分 fēn = fen (cent) | 现金 xiànjīn = cash
  银行 yínháng = bank | 银行卡 yínhángkǎ = bank card | 信用卡 xìnyòngkǎ = credit card | 账户 zhànghù = account | 存钱 cún qián = to save money
  取钱 qǔ qián = to take out money | 换钱 huàn qián = to change money | 汇率 huìlǜ = exchange rate | 利息 lìxī = interest
  贷款 dàikuǎn = loan | 付钱 fù qián = to pay | 花钱 huā qián = to spend money | 借 jiè = to borrow; to lend | 还钱 huán qián = to pay back
  省钱 shěng qián = to save money | 浪费 làngfèi = to waste | 收入 shōurù = income | 价格 jiàgé = price | 扫码 sǎomǎ = to scan a QR code
  支付 zhīfù = to pay | 余额 yú'é = balance | 人民币 rénmínbì = renminbi | 美元 měiyuán = US dollar | 存款 cúnkuǎn = savings"""),
 ('Work and study', 'business', '商业', 'Business', '商', R, """
  商业 shāngyè = business | 企业 qǐyè = company; enterprise | 市场 shìchǎng = market | 经济 jīngjì = economy | 产品 chǎnpǐn = product
  合同 hétong = contract | 签 qiān = to sign | 谈判 tánpàn = to negotiate | 投资 tóuzī = to invest | 利润 lìrùn = profit | 成本 chéngběn = cost
  竞争 jìngzhēng = competition | 品牌 pǐnpái = brand | 广告 guǎnggào = advert | 营销 yíngxiāo = marketing | 销售 xiāoshòu = sales
  股票 gǔpiào = shares | 风险 fēngxiǎn = risk | 破产 pòchǎn = to go bankrupt | 创业 chuàngyè = to start a business | 管理 guǎnlǐ = to manage
  发展 fāzhǎn = to develop | 增长 zēngzhǎng = to grow | 进口 jìnkǒu = to import | 出口 chūkǒu = to export | 贸易 màoyì = trade
  资金 zījīn = funds | 效率 xiàolǜ = efficiency | 战略 zhànlüè = strategy | 行业 hángyè = industry | 供应 gōngyìng = to supply
  需求 xūqiú = demand"""),

 ('Free time', 'phone', '手机', 'Phones and the internet', '网', B, """
  手机 shǒujī = mobile phone | 打电话 dǎ diànhuà = to make a call | 电脑 diànnǎo = computer | 上网 shàngwǎng = to go online
  网站 wǎngzhàn = website | 网络 wǎngluò = internet; network | 密码 mìmǎ = password | 账号 zhànghào = account | 登录 dēnglù = to log in
  下载 xiàzài = to download | 上传 shàngchuán = to upload | 发 fā = to send | 短信 duǎnxìn = text message | 聊天 liáotiān = to chat
  视频 shìpín = video | 拍照 pāizhào = to take a photo | 充电 chōngdiàn = to charge | 充电器 chōngdiànqì = charger | 电池 diànchí = battery
  信号 xìnhào = signal | 软件 ruǎnjiàn = software; app | 搜索 sōusuǒ = to search | 点赞 diǎnzàn = to like (a post) | 关注 guānzhù = to follow
  粉丝 fěnsī = followers | 链接 liànjiē = link | 屏幕 píngmù = screen | 键盘 jiànpán = keyboard | 鼠标 shǔbiāo = mouse (computer)"""),
 ('Free time', 'music', '艺术', 'Music and art', '乐', P, """
  音乐 yīnyuè = music | 歌 gē = song | 唱歌 chànggē = to sing | 跳舞 tiàowǔ = to dance | 乐器 yuèqì = instrument | 钢琴 gāngqín = piano
  吉他 jítā = guitar | 小提琴 xiǎotíqín = violin | 鼓 gǔ = drum | 弹 tán = to play (piano, guitar) | 演奏 yǎnzòu = to perform (music)
  音乐会 yīnyuèhuì = concert | 乐队 yuèduì = band | 歌手 gēshǒu = singer | 艺术 yìshù = art | 画 huà = painting; to paint
  博物馆 bówùguǎn = museum | 展览 zhǎnlǎn = exhibition | 书法 shūfǎ = calligraphy | 京剧 jīngjù = Peking opera | 舞台 wǔtái = stage
  观众 guānzhòng = audience | 表演 biǎoyǎn = to perform | 节奏 jiézòu = rhythm | 作品 zuòpǐn = work (of art) | 雕塑 diāosù = sculpture
  摄影 shèyǐng = photography | 古典 gǔdiǎn = classical | 流行 liúxíng = pop; popular"""),
 ('Free time', 'films', '影视', 'Film and TV', '影', R, """
  电影 diànyǐng = film | 电视 diànshì = TV | 电视剧 diànshìjù = TV series | 节目 jiémù = programme | 新闻 xīnwén = news | 演员 yǎnyuán = actor
  导演 dǎoyǎn = director | 明星 míngxīng = star | 角色 juésè = role | 故事 gùshi = story | 情节 qíngjié = plot | 结局 jiéjú = ending
  主角 zhǔjué = lead role | 喜剧 xǐjù = comedy | 悲剧 bēijù = tragedy | 动画片 dònghuàpiàn = cartoon | 纪录片 jìlùpiàn = documentary
  恐怖片 kǒngbùpiàn = horror film | 字幕 zìmù = subtitles | 频道 píndào = channel | 拍 pāi = to film | 上映 shàngyìng = to be on (in cinemas)
  票房 piàofáng = box office | 精彩 jīngcǎi = brilliant | 无聊 wúliáo = boring | 感人 gǎnrén = moving | 好笑 hǎoxiào = funny"""),
 ('Free time', 'newyear', '春节', 'Chinese New Year', '福', R, """
  春节 Chūnjié = Chinese New Year; Spring Festival | 过年 guònián = to celebrate New Year | 新年 xīnnián = New Year | 新年快乐 xīnnián kuàilè = Happy New Year
  恭喜发财 gōngxǐ fācái = wishing you wealth | 除夕 chúxī = New Year's Eve | 年夜饭 niányèfàn = New Year's Eve dinner | 团圆 tuányuán = family reunion
  饺子 jiǎozi = dumplings | 鱼 yú = fish | 年糕 niángāo = New Year rice cake | 汤圆 tāngyuán = sweet rice balls in soup | 糖 táng = sweets
  红包 hóngbāo = red envelope | 压岁钱 yāsuìqián = New Year money for children | 拜年 bàinián = to pay a New Year visit | 春联 chūnlián = New Year couplets
  福 fú = good fortune | 灯笼 dēnglóng = lantern | 鞭炮 biānpào = firecrackers | 烟花 yānhuā = fireworks | 舞狮 wǔshī = lion dance | 舞龙 wǔlóng = dragon dance
  生肖 shēngxiào = zodiac animal | 打扫 dǎsǎo = to clean | 红色 hóngsè = red | 家人 jiārén = family members | 回家 huí jiā = to go home
  祝 zhù = to wish | 元宵节 Yuánxiāojié = Lantern Festival"""),
 ('Free time', 'festivals', '节日', 'Festivals', '节', R, """
  节日 jiérì = festival | 春节 Chūnjié = Spring Festival | 新年 xīnnián = New Year | 过年 guònián = to celebrate New Year | 除夕 chúxī = New Year's Eve
  红包 hóngbāo = red envelope | 拜年 bàinián = to pay a New Year visit | 鞭炮 biānpào = firecrackers | 烟花 yānhuā = fireworks
  春联 chūnlián = New Year couplets | 元宵节 Yuánxiāojié = Lantern Festival | 灯笼 dēnglóng = lantern | 清明节 Qīngmíngjié = Tomb-Sweeping Day
  端午节 Duānwǔjié = Dragon Boat Festival | 粽子 zòngzi = sticky rice parcel | 龙舟 lóngzhōu = dragon boat | 中秋节 Zhōngqiūjié = Mid-Autumn Festival
  月饼 yuèbǐng = mooncake | 国庆节 Guóqìngjié = National Day | 圣诞节 Shèngdànjié = Christmas | 生日 shēngrì = birthday | 礼物 lǐwù = present
  庆祝 qìngzhù = to celebrate | 祝 zhù = to wish | 快乐 kuàilè = happy | 放假 fàngjià = to have a holiday | 团圆 tuányuán = family reunion
  传统 chuántǒng = tradition | 习俗 xísú = custom"""),

 ('The world', 'wild', '野生动物', 'Wild animals', '鹿', G, """
  野生动物 yěshēng dòngwù = wildlife | 长颈鹿 chángjǐnglù = giraffe | 斑马 bānmǎ = zebra | 河马 hémǎ = hippo | 犀牛 xīniú = rhino
  鳄鱼 èyú = crocodile | 袋鼠 dàishǔ = kangaroo | 考拉 kǎolā = koala | 狐狸 húli = fox | 鹿 lù = deer | 骆驼 luòtuo = camel | 豹子 bàozi = leopard
  猩猩 xīngxing = ape | 鹰 yīng = eagle | 孔雀 kǒngquè = peacock | 天鹅 tiān'é = swan | 鹦鹉 yīngwǔ = parrot | 猫头鹰 māotóuyīng = owl
  北极熊 běijíxióng = polar bear | 动物园 dòngwùyuán = zoo | 草原 cǎoyuán = grassland | 保护 bǎohù = to protect | 灭绝 mièjué = to die out
  危险 wēixiǎn = dangerous | 尾巴 wěiba = tail | 翅膀 chìbǎng = wing | 野 yě = wild"""),
 ('The world', 'sea', '海洋', 'Sea life', '海', B, """
  海洋 hǎiyáng = ocean | 鲨鱼 shāyú = shark | 鲸鱼 jīngyú = whale | 海豚 hǎitún = dolphin | 章鱼 zhāngyú = octopus | 螃蟹 pángxiè = crab
  虾 xiā = prawn | 海龟 hǎiguī = sea turtle | 贝壳 bèiké = shell | 珊瑚 shānhú = coral | 水母 shuǐmǔ = jellyfish | 海星 hǎixīng = starfish
  海浪 hǎilàng = wave | 沙滩 shātān = beach | 海岸 hǎi'àn = coast | 游泳 yóuyǒng = to swim | 潜水 qiánshuǐ = to dive | 船 chuán = boat
  鱿鱼 yóuyú = squid | 海鸥 hǎi'ōu = seagull | 企鹅 qǐ'é = penguin | 海豹 hǎibào = seal | 海 hǎi = sea | 鱼 yú = fish | 岛 dǎo = island"""),
 ('The world', 'bugs', '小动物', 'Small creatures', '虫', Y, """
  虫子 chóngzi = bug | 昆虫 kūnchóng = insect | 蚂蚁 mǎyǐ = ant | 蜜蜂 mìfēng = bee | 蝴蝶 húdié = butterfly | 蚊子 wénzi = mosquito
  苍蝇 cāngying = fly | 蜘蛛 zhīzhū = spider | 蜻蜓 qīngtíng = dragonfly | 蟑螂 zhāngláng = cockroach | 瓢虫 piáochóng = ladybird
  蚯蚓 qiūyǐn = earthworm | 蜗牛 wōniú = snail | 青蛙 qīngwā = frog | 蝙蝠 biānfú = bat | 松鼠 sōngshǔ = squirrel | 乌龟 wūguī = tortoise
  刺猬 cìwei = hedgehog | 壁虎 bìhǔ = gecko | 萤火虫 yínghuǒchóng = firefly | 毛毛虫 máomaochóng = caterpillar | 咬 yǎo = to bite
  飞 fēi = to fly | 爬 pá = to crawl"""),
 ('The world', 'plants', '植物', 'Plants and flowers', '花', G, """
  植物 zhíwù = plant | 树 shù = tree | 花 huā = flower | 草 cǎo = grass | 叶子 yèzi = leaf | 根 gēn = root | 种子 zhǒngzi = seed
  种 zhòng = to plant | 浇水 jiāo shuǐ = to water | 开花 kāihuā = to bloom | 果实 guǒshí = fruit (of a plant) | 花园 huāyuán = garden
  竹子 zhúzi = bamboo | 玫瑰 méiguī = rose | 荷花 héhuā = lotus | 菊花 júhuā = chrysanthemum | 梅花 méihuā = plum blossom
  樱花 yīnghuā = cherry blossom | 向日葵 xiàngrìkuí = sunflower | 松树 sōngshù = pine tree | 柳树 liǔshù = willow | 仙人掌 xiānrénzhǎng = cactus
  枯 kū = withered | 土 tǔ = soil | 发芽 fāyá = to sprout"""),
 ('The world', 'environment', '环境', 'Environment', '环', G, """
  环境 huánjìng = environment | 保护 bǎohù = to protect | 污染 wūrǎn = pollution | 空气 kōngqì = air | 雾霾 wùmái = smog | 垃圾 lājī = rubbish
  回收 huíshōu = to recycle | 分类 fēnlèi = to sort | 塑料袋 sùliàodài = plastic bag | 节约 jiéyuē = to save | 浪费 làngfèi = to waste
  能源 néngyuán = energy | 太阳能 tàiyángnéng = solar power | 气候 qìhòu = climate | 全球变暖 quánqiú biànnuǎn = global warming
  温度 wēndù = temperature | 排放 páifàng = to give off (gases) | 二氧化碳 èryǎnghuàtàn = carbon dioxide | 资源 zīyuán = resources
  自然 zìrán = nature | 生态 shēngtài = ecology | 砍 kǎn = to chop down | 低碳 dītàn = low-carbon | 环保 huánbǎo = eco-friendly
  破坏 pòhuài = to damage | 地球 dìqiú = the Earth | 干旱 gānhàn = drought"""),
 ('The world', 'wildweather', '灾害', 'Wild weather', '雷', B, """
  灾害 zāihài = disaster | 地震 dìzhèn = earthquake | 台风 táifēng = typhoon | 洪水 hóngshuǐ = flood | 暴雨 bàoyǔ = rainstorm
  火灾 huǒzāi = fire | 火山 huǒshān = volcano | 海啸 hǎixiào = tsunami | 雷 léi = thunder | 闪电 shǎndiàn = lightning | 打雷 dǎléi = to thunder
  冰雹 bīngbáo = hail | 雾 wù = fog | 沙尘暴 shāchénbào = sandstorm | 龙卷风 lóngjuǎnfēng = tornado | 气温 qìwēn = temperature
  预报 yùbào = forecast | 零下 língxià = below zero | 度 dù = degree | 潮湿 cháoshī = humid | 干燥 gānzào = dry | 闷热 mēnrè = muggy
  寒冷 hánlěng = freezing | 救 jiù = to rescue | 逃 táo = to flee | 损失 sǔnshī = losses | 受伤 shòushāng = to be hurt"""),
 ('The world', 'space', '宇宙', 'Space', '星', P, """
  宇宙 yǔzhòu = universe | 太空 tàikōng = outer space | 地球 dìqiú = the Earth | 月球 yuèqiú = the Moon | 太阳 tàiyang = sun
  星星 xīngxing = star | 星球 xīngqiú = planet; star | 行星 xíngxīng = planet | 火星 Huǒxīng = Mars | 金星 Jīnxīng = Venus | 木星 Mùxīng = Jupiter
  土星 Tǔxīng = Saturn | 银河 yínhé = Milky Way | 卫星 wèixīng = satellite | 火箭 huǒjiàn = rocket | 宇航员 yǔhángyuán = astronaut
  外星人 wàixīngrén = alien | 望远镜 wàngyuǎnjìng = telescope | 发射 fāshè = to launch | 轨道 guǐdào = orbit | 重力 zhònglì = gravity
  光 guāng = light | 黑洞 hēidòng = black hole | 流星 liúxīng = shooting star | 探索 tànsuǒ = to explore | 天文 tiānwén = astronomy"""),
 ('The world', 'geography', '地理', 'Geography', '洲', Y, """
  地理 dìlǐ = geography | 世界 shìjiè = world | 地图 dìtú = map | 大陆 dàlù = mainland; continent | 亚洲 Yàzhōu = Asia | 欧洲 Ōuzhōu = Europe
  非洲 Fēizhōu = Africa | 美洲 Měizhōu = the Americas | 大洋洲 Dàyángzhōu = Oceania | 南极洲 Nánjízhōu = Antarctica | 太平洋 Tàipíngyáng = Pacific
  大西洋 Dàxīyáng = Atlantic | 赤道 chìdào = equator | 北极 běijí = North Pole | 南极 nánjí = South Pole | 高原 gāoyuán = plateau
  平原 píngyuán = plain | 山脉 shānmài = mountain range | 峡谷 xiágǔ = canyon | 瀑布 pùbù = waterfall | 半岛 bàndǎo = peninsula
  边境 biānjìng = border | 人口 rénkǒu = population | 面积 miànjī = area | 海拔 hǎibá = height above sea level | 首都 shǒudū = capital"""),

 ('Society and culture', 'culture', '文化', 'Chinese culture', '文', R, """
  文化 wénhuà = culture | 历史 lìshǐ = history | 传统 chuántǒng = tradition | 汉字 hànzì = Chinese character | 书法 shūfǎ = calligraphy
  功夫 gōngfu = kung fu | 太极拳 tàijíquán = tai chi | 中医 zhōngyī = Chinese medicine | 针灸 zhēnjiǔ = acupuncture | 皇帝 huángdì = emperor
  朝代 cháodài = dynasty | 孔子 Kǒngzǐ = Confucius | 儒家 Rújiā = Confucianism | 道教 Dàojiào = Taoism | 佛教 Fójiào = Buddhism
  寺庙 sìmiào = temple | 风水 fēngshuǐ = feng shui | 旗袍 qípáo = qipao dress | 剪纸 jiǎnzhǐ = paper-cutting | 瓷器 cíqì = porcelain
  丝绸 sīchóu = silk | 生肖 shēngxiào = zodiac animal | 诗 shī = poem | 唐诗 Tángshī = Tang poems | 成语 chéngyǔ = idiom
  京剧 jīngjù = Peking opera | 茶 chá = tea | 龙 lóng = dragon"""),
 ('Society and culture', 'zodiac', '生肖', 'Zodiac animals', '龙', Y, """
  鼠 shǔ = rat | 牛 niú = ox | 虎 hǔ = tiger | 兔 tù = rabbit | 龙 lóng = dragon | 蛇 shé = snake | 马 mǎ = horse | 羊 yáng = goat
  猴 hóu = monkey | 鸡 jī = rooster | 狗 gǒu = dog | 猪 zhū = pig | 生肖 shēngxiào = zodiac animal | 属 shǔ = to be born in the year of
  本命年 běnmìngnián = your own zodiac year | 星座 xīngzuò = star sign"""),
 ('Society and culture', 'news', '新闻', 'News and media', '报', B, """
  新闻 xīnwén = news | 报纸 bàozhǐ = newspaper | 杂志 zázhì = magazine | 记者 jìzhě = journalist | 采访 cǎifǎng = to interview
  报道 bàodào = to report | 消息 xiāoxi = news; message | 媒体 méitǐ = media | 文章 wénzhāng = article | 作者 zuòzhě = author
  读者 dúzhě = reader | 发表 fābiǎo = to publish | 出版 chūbǎn = to publish (a book) | 评论 pínglùn = comment | 观点 guāndiǎn = point of view
  社交媒体 shèjiāo méitǐ = social media | 直播 zhíbō = live stream | 热搜 rèsōu = trending | 网红 wǎnghóng = influencer
  真实 zhēnshí = true | 事件 shìjiàn = incident | 发布会 fābùhuì = press conference | 公开 gōngkāi = public | 影响 yǐngxiǎng = influence
  舆论 yúlùn = public opinion | 宣传 xuānchuán = publicity | 头条 tóutiáo = headline"""),
 ('Society and culture', 'science', '科技', 'Science and tech', '科', G, """
  科学 kēxué = science | 科技 kējì = technology | 技术 jìshù = technique | 实验 shíyàn = experiment | 研究 yánjiū = research
  发明 fāmíng = to invent | 发现 fāxiàn = to discover | 理论 lǐlùn = theory | 数据 shùjù = data | 物理 wùlǐ = physics | 化学 huàxué = chemistry
  生物 shēngwù = biology | 数学 shùxué = maths | 电子 diànzǐ = electronic | 机器 jīqì = machine | 机器人 jīqìrén = robot
  人工智能 réngōng zhìnéng = AI | 程序 chéngxù = program | 系统 xìtǒng = system | 信息 xìnxī = information | 能量 néngliàng = energy
  原理 yuánlǐ = principle | 分析 fēnxī = to analyse | 证明 zhèngmíng = to prove | 创新 chuàngxīn = innovation | 工程 gōngchéng = engineering
  显微镜 xiǎnwēijìng = microscope | 细胞 xìbāo = cell | 基因 jīyīn = gene | 原子 yuánzǐ = atom"""),
 ('Society and culture', 'politics', '政治', 'Politics', '政', P, """
  政治 zhèngzhì = politics | 政府 zhèngfǔ = government | 国家 guójiā = country; state | 总统 zǒngtǒng = president | 总理 zǒnglǐ = prime minister
  领导 lǐngdǎo = leader | 政策 zhèngcè = policy | 法律 fǎlǜ = law | 选举 xuǎnjǔ = election | 投票 tóupiào = to vote | 民主 mínzhǔ = democracy
  自由 zìyóu = freedom | 权利 quánlì = rights | 权力 quánlì = power | 外交 wàijiāo = diplomacy | 大使馆 dàshǐguǎn = embassy
  和平 hépíng = peace | 战争 zhànzhēng = war | 军队 jūnduì = army | 改革 gǎigé = reform | 社会 shèhuì = society | 公民 gōngmín = citizen
  人民 rénmín = the people | 议会 yìhuì = parliament | 抗议 kàngyì = to protest | 制度 zhìdù = system | 独立 dúlì = independent"""),
 ('Society and culture', 'law', '法律', 'Law and crime', '法', R, """
  法律 fǎlǜ = law | 法院 fǎyuàn = court | 法官 fǎguān = judge | 律师 lǜshī = lawyer | 警察 jǐngchá = police officer | 犯罪 fànzuì = crime
  罪犯 zuìfàn = criminal | 小偷 xiǎotōu = thief | 偷 tōu = to steal | 抢 qiǎng = to rob | 骗 piàn = to cheat | 骗子 piànzi = con artist
  抓 zhuā = to catch | 逮捕 dàibǔ = to arrest | 监狱 jiānyù = prison | 判 pàn = to sentence | 罚款 fákuǎn = fine | 证据 zhèngjù = evidence
  证人 zhèngrén = witness | 报警 bàojǐng = to call the police | 违法 wéifǎ = against the law | 合法 héfǎ = legal | 案件 ànjiàn = case
  调查 diàochá = to investigate | 规定 guīdìng = rule | 责任 zérèn = responsibility | 无辜 wúgū = innocent | 赔偿 péicháng = compensation"""),

 ('Kinds of words', 'verbs2', '动词二', 'More verbs', '拿', R, """
  搬 bān = to move (something heavy) | 带 dài = to bring
  还 huán = to give back | 换 huàn = to change | 选 xuǎn = to choose | 试 shì = to try
  练习 liànxí = to practise | 复习 fùxí = to revise | 决定 juédìng = to decide | 同意 tóngyì = to agree
  拒绝 jùjué = to refuse | 解释 jiěshì = to explain | 讨论 tǎolùn = to discuss | 介绍 jièshào = to introduce | 回答 huídá = to answer
  担心 dānxīn = to worry | 害怕 hàipà = to be afraid | 照顾 zhàogu = to look after
  完成 wánchéng = to finish | 参加 cānjiā = to take part | 发生 fāshēng = to happen | 变 biàn = to change; to become | 增加 zēngjiā = to increase
  减少 jiǎnshǎo = to reduce | 提高 tígāo = to improve | 举 jǔ = to lift | 推 tuī = to push | 拉 lā = to pull | 扔 rēng = to throw
  挂 guà = to hang | 敲 qiāo = to knock | 接受 jiēshòu = to accept | 允许 yǔnxǔ = to allow | 鼓励 gǔlì = to encourage | 适应 shìyìng = to adapt
  坚持 jiānchí = to keep at it | 放弃 fàngqì = to give up | 估计 gūjì = to reckon"""),
 ('Kinds of words', 'verbs3', '动词三', 'Advanced verbs', '承', P, """
  承担 chéngdān = to take on | 承认 chéngrèn = to admit | 维护 wéihù = to uphold | 促进 cùjìn = to promote | 实现 shíxiàn = to achieve
  克服 kèfú = to overcome | 采取 cǎiqǔ = to adopt (measures) | 具备 jùbèi = to have (what it takes) | 体现 tǐxiàn = to embody
  反映 fǎnyìng = to reflect | 显示 xiǎnshì = to show | 强调 qiángdiào = to stress | 承诺 chéngnuò = to promise | 违反 wéifǎn = to break (a rule)
  避免 bìmiǎn = to avoid | 追求 zhuīqiú = to pursue | 改善 gǎishàn = to improve | 应对 yìngduì = to cope with | 掌握 zhǎngwò = to master
  利用 lìyòng = to make use of | 培养 péiyǎng = to foster | 吸引 xīyǐn = to attract | 依赖 yīlài = to depend on | 忽视 hūshì = to overlook
  珍惜 zhēnxī = to cherish | 衡量 héngliáng = to weigh up | 寻找 xúnzhǎo = to look for | 观察 guānchá = to observe | 总结 zǒngjié = to sum up
  预防 yùfáng = to prevent | 争取 zhēngqǔ = to strive for | 调整 tiáozhěng = to adjust | 突破 tūpò = to break through | 尊重 zūnzhòng = to respect
  赞成 zànchéng = to approve of | 反对 fǎnduì = to oppose | 怀疑 huáiyí = to doubt | 批评 pīpíng = to criticise | 表达 biǎodá = to express
  确定 quèdìng = to confirm"""),
 ('Kinds of words', 'adj2', '形容词二', 'More describing words', '难', Y, """
  安全 ānquán = safe | 危险 wēixiǎn = dangerous | 方便 fāngbiàn = convenient | 麻烦 máfan = troublesome
  复杂 fùzá = complicated | 特别 tèbié = special | 普通 pǔtōng = ordinary
  厉害 lìhai = impressive | 轻松 qīngsōng = relaxed | 紧张 jǐnzhāng = nervous
  正确 zhèngquè = correct | 清楚 qīngchu = clear | 详细 xiángxì = detailed | 严重 yánzhòng = serious
  严格 yángé = strict | 主要 zhǔyào = main | 合适 héshì = suitable | 精彩 jīngcǎi = brilliant | 无聊 wúliáo = boring | 可怕 kěpà = scary
  普遍 pǔbiàn = widespread | 优秀 yōuxiù = excellent | 丰富 fēngfù = rich; plentiful | 激烈 jīliè = intense | 稳定 wěndìng = stable
  明显 míngxiǎn = obvious | 完美 wánměi = perfect | 独特 dútè = unique | 新鲜 xīnxiān = fresh | 健康 jiànkāng = healthy"""),
 ('Kinds of words', 'adverbs', '副词', 'Adverbs', '已', B, """
  非常 fēicháng = extremely | 太 tài = too | 还 hái = still; also | 再 zài = again (later) | 又 yòu = again (already) | 已经 yǐjīng = already
  刚 gāng = just | 才 cái = only then | 就 jiù = right away | 一直 yīzhí = all along | 常常 chángcháng = often | 总是 zǒngshì = always
  有时候 yǒushíhou = sometimes | 马上 mǎshàng = at once | 一起 yīqǐ = together | 一定 yīdìng = surely | 可能 kěnéng = maybe
  也许 yěxǔ = perhaps | 真 zhēn = really | 最 zuì = most | 更 gèng = even more | 比较 bǐjiào = fairly | 特别 tèbié = especially
  突然 tūrán = suddenly | 终于 zhōngyú = finally | 只 zhǐ = only | 正在 zhèngzài = in the middle of | 互相 hùxiāng = each other
  几乎 jīhū = almost | 到底 dàodǐ = after all; on earth | 难道 nándào = surely not | 居然 jūrán = unexpectedly | 果然 guǒrán = sure enough
  千万 qiānwàn = whatever you do | 尽量 jǐnliàng = as far as possible | 渐渐 jiànjiàn = gradually | 偶尔 ǒu'ěr = now and then"""),
 ('Kinds of words', 'linking', '关联词', 'Linking words', '但', G, """
  还是 háishi = or (in questions) | 或者 huòzhě = or | 但是 dànshì = but | 可是 kěshì = but | 因为 yīnwèi = because | 所以 suǒyǐ = so
  如果 rúguǒ = if | 虽然 suīrán = although | 而且 érqiě = and also | 不过 bùguò = however | 然后 ránhòu = then | 只要 zhǐyào = as long as
  只有 zhǐyǒu = only if | 除了 chúle = apart from | 不但 bùdàn = not only | 即使 jíshǐ = even if | 无论 wúlùn = no matter
  不管 bùguǎn = no matter | 否则 fǒuzé = otherwise | 于是 yúshì = so then | 因此 yīncǐ = therefore | 并且 bìngqiě = and also
  尽管 jǐnguǎn = even though | 既然 jìrán = since | 甚至 shènzhì = even | 要是 yàoshi = if | 那么 nàme = in that case | 另外 lìngwài = besides
  总之 zǒngzhī = in short | 首先 shǒuxiān = first of all | 最后 zuìhòu = finally | 例如 lìrú = for example | 比如 bǐrú = for example
  何况 hékuàng = let alone"""),
 ('Kinds of words', 'measure', '量词', 'Measure words', '个', P, """
  个 gè = (the general one) | 本 běn = (books) | 张 zhāng = (flat things: paper, tables) | 杯 bēi = cup of | 瓶 píng = bottle of
  件 jiàn = (clothes, matters) | 条 tiáo = (long thin things) | 只 zhī = (animals; one of a pair) | 块 kuài = piece; yuan | 双 shuāng = pair
  辆 liàng = (vehicles) | 位 wèi = (people, polite) | 口 kǒu = (family members) | 次 cì = time (occurrence) | 岁 suì = years old
  层 céng = floor; layer | 封 fēng = (letters) | 支 zhī = (pens) | 把 bǎ = (things with a handle) | 家 jiā = (shops, companies)
  头 tóu = (cattle, pigs) | 匹 pǐ = (horses) | 座 zuò = (mountains, buildings) | 棵 kē = (trees) | 朵 duǒ = (flowers) | 片 piàn = slice; piece
  碗 wǎn = bowl of | 份 fèn = portion; copy | 场 chǎng = (games, films) | 部 bù = (films, phones) | 顿 dùn = (meals) | 遍 biàn = time (start to end)
  套 tào = set | 群 qún = group; crowd | 节 jié = (lessons) | 页 yè = page"""),
 ('Kinds of words', 'idioms', '成语', 'Idioms', '成', R, """
  一心一意 yīxīn yīyì = wholeheartedly | 三心二意 sānxīn èryì = half-hearted | 马马虎虎 mǎmahūhū = so-so | 乱七八糟 luànqībāzāo = a total mess
  五颜六色 wǔyán liùsè = colourful | 七上八下 qīshàng bāxià = on edge | 一举两得 yījǔ liǎngdé = two birds with one stone
  半途而废 bàntú'érfèi = to give up halfway | 画蛇添足 huàshé tiānzú = to spoil it by adding more | 守株待兔 shǒuzhū dàitù = to wait for luck to drop in
  对牛弹琴 duìniú tánqín = to talk to a brick wall | 亡羊补牢 wángyáng bǔláo = better late than never | 井底之蛙 jǐngdǐ zhī wā = a frog in a well (narrow view)
  入乡随俗 rùxiāng suísú = when in Rome, do as the Romans do | 千方百计 qiānfāng bǎijì = by every means | 不知不觉 bùzhī bùjué = without noticing
  莫名其妙 mòmíngqímiào = baffling | 津津有味 jīnjīn yǒuwèi = with relish | 自言自语 zìyán zìyǔ = to talk to yourself | 一模一样 yīmú yīyàng = exactly alike
  熟能生巧 shúnéngshēngqiǎo = practice makes perfect | 塞翁失马 sàiwēng shīmǎ = a blessing in disguise | 杞人忧天 qǐrén yōutiān = needless worry
  拔苗助长 bámiáo zhùzhǎng = to ruin things by rushing | 胸有成竹 xiōngyǒuchéngzhú = to have it all planned | 半信半疑 bànxìn bànyí = half-believing
  十全十美 shíquán shíměi = perfect in every way | 一见钟情 yījiàn zhōngqíng = love at first sight | 全力以赴 quánlìyǐfù = to go all out"""),
 ('Kinds of words', 'idioms2', '情感成语', 'Idioms for feelings', '喜', P, """
  兴高采烈 = happy and excited | 喜出望外 = overjoyed | 提心吊胆 = on edge with fear | 惊慌失措 = to panic | 目瞪口呆 = stunned
  哭笑不得 = not knowing whether to laugh or cry | 热泪盈眶 = eyes filling with tears | 无精打采 = listless | 恍然大悟 = to suddenly see it
  不知所措 = at a loss | 心甘情愿 = perfectly happy to | 情不自禁 = can't help it | 受宠若惊 = flattered beyond words
  恼羞成怒 = to get angry out of embarrassment | 无忧无虑 = carefree | 迫不及待 = can't wait | 念念不忘 = to never forget
  记忆犹新 = still fresh in your memory | 过意不去 = to feel bad (about it) | 无动于衷 = unmoved | 犹豫不决 = to dither | 喜怒哀乐 = joys and sorrows
  无可奈何 = nothing you can do | 爱不释手 = can't put it down | 大惊小怪 = to make a fuss over nothing | 心安理得 = with a clear conscience
  束手无策 = at your wits' end | 精疲力竭 = worn out | 小心翼翼 = very carefully | 不由自主 = without meaning to"""),
 ('Kinds of words', 'idioms3', '常用成语', 'Idioms for life and work', '易', B, """
  不可思议 = unbelievable | 与众不同 = out of the ordinary | 独一无二 = one of a kind | 显而易见 = obvious | 一目了然 = clear at a glance
  理所当然 = only natural | 轻而易举 = easy as anything | 名副其实 = true to its name | 微不足道 = not worth mentioning | 必不可少 = essential
  想方设法 = to try every way | 竭尽全力 = to do your utmost | 脱颖而出 = to stand out | 一无所知 = to know nothing at all
  一塌糊涂 = a complete mess | 随时随地 = anytime, anywhere | 顺其自然 = to let things take their course | 实话实说 = to tell it like it is
  没完没了 = on and on | 雪上加霜 = to make things even worse | 锦上添花 = the icing on the cake | 一针见血 = to hit the nail on the head
  家喻户晓 = known to everyone | 物美价廉 = good and cheap | 供不应求 = demand outstrips supply | 讨价还价 = to haggle
  循序渐进 = step by step | 持之以恒 = to keep at it | 日新月异 = changing by the day | 五花八门 = all sorts of
  纸上谈兵 = all talk, no action | 得不偿失 = not worth it | 狼吞虎咽 = to wolf down food | 接二连三 = one after another"""),
]
