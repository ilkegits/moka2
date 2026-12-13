# One-off (3.45.322): HSK 1 example translations, written out in full (it is, not it's) and coloured to match
# the Chinese: {k:words} marks the English words for a pattern slot of kind k. Run: python -I tools/grammar/hsk1_en.py
import json, pathlib
F = pathlib.Path(__file__).resolve().parents[2] / 'grammar' / 'hsk1.json'
d = json.loads(F.read_text(encoding='utf8'))
EN = {
  'svo': ["{w:I} {v:drink} {o:tea}.", "{w:She} {v:reads} {o:books}.", "{w:We} {v:study} {o:Chinese}.",
          "{w:Dad and I} {v:read} {o:books}.", "{w:My teacher} {v:likes} {o:Chinese food}."],
  'shi-is': ["{w:I} {x:am} {o:Chinese}.", "{w:This} {x:is} {o:my book}.", "{w:She} {x:is} {o:a teacher}.",
             "{w:My dad} {x:is} {o:a doctor}.", "{w:He} {x:is not} {o:a student}."],
  'hen-describing': ["{w:She} {x:is} {v:tall}.", "{x:It is} {v:hot} {w:today}.", "{w:This dish} {x:is} {v:tasty}.",
                     "{w:I} {x:am} {v:happy}.", "{w:Our school} {x:is} {v:big}."],
  'ma-questions': ["{x:Do} {o:you drink tea}?", "{x:Are} {o:you a student}?", "{x:Do} {o:you like Chinese food}?",
                   "{x:Is} {o:he coming today}?", "{x:Can} {o:your friend speak Chinese}?"],
  'question-words': ["{x:What} are {w:you} {v:eating}?", "{x:Who} {v:is} {w:he}?", "{x:Where} are {w:you} {v:going}?",
                     "{x:What} {v:would} {w:you} {v:like to drink}?", "{x:What} {v:is} {w:your mum} {v:called}?"],
  'bu-no': ["{w:I} {x:do not} {v:drink} {o:coffee}.", "{w:I} {x:do not} {v:like} {o:rain}.", "{w:He} {x:is not} {v:going} to {o:school}.",
            "{w:My mum} {x:does not} {v:eat} {o:meat}.", "{w:They} {v:are} {x:not} {o:teachers}."],
  'mei-you': ["{w:She} {x:did not} {v:go} to {o:the shop}.", "{w:I} {x:did not} {v:watch} {o:TV}.",
              "{w:He} {x:did not} {v:buy} {o:that book}.", "{w:My friend and I} {x:did not} {v:eat} {o:rice}."],
  'de-possessive': ["{w:Mum}{x:'s} {o:cat}", "This is {w:my} {o:book}.", "That is {w:the teacher}{x:'s} {o:cup}.",
                    "{w:My friend}{x:'s} {o:dog} is big.", "{w:His} {o:computer} is on the table."],
  'measure-words': ["{w:three} {o:friends}", "I have {w:three} {o:friends}.", "I want to buy {w:a} {o:book}.",
                    "I would like {w:two} {x:cups} of {o:tea}.", "There are {w:five} {o:people} here."],
  'zai-location': ["{w:I} {x:am} {o:at home}.", "{w:Mum} {x:is} {o:at the hospital}.", "{w:Your book} {x:is} {o:on the table}.",
                   "{w:My cat} {x:is} {o:under the chair}.", "{w:Dad and I} {x:are} {o:at the restaurant}."],
  'you-have': ["{w:I} {x:have} {o:an older brother}.", "{w:He} {x:has} {o:lots of books}.", "{x:There is} {o:a book} {w:on the table}.",
               "{x:There are} {o:lots of people} {w:in the school}.", "{x:There is} {o:water} {w:in the cup}."],
  'ne-and-you': ["{o:I am fine}, {x:and} {w:you}?", "{o:I am a teacher}. {x:How about} {w:you}?", "{o:I like tea}. {x:What about} {w:you}?",
                 "{o:I want to go to China}. {x:What about} {w:you all}?", "{o:I am not going tomorrow}. {x:What about} {w:your friend}?"],
  'ye-dou': ["{w:I} {v:am} {x:also} {o:a student}.", "{w:He} {x:also} {v:drinks} {o:coffee}.", "{w:We} {x:all} {v:like} {o:tea}.",
             "{w:They} {x:all} {v:know} {o:me}.", "{w:My little sister and I} {x:both} {v:speak} {o:Chinese}."],
  'xiang-hui-neng': ["{w:I} {x:want to} {v:go} to {o:China}.", "{w:She} {x:can} {v:cook} {o:Chinese food}.", "{w:I} {x:can} {v:speak} {o:Chinese}.",
                     "{x:Can} {w:you} {v:come} to {o:my place}?", "{w:My friend and I} {x:want to} {v:see} {o:a film}."],
}
for n in d['notes']:
    e = EN[n['id']]; assert len(e) == len(n['examples']), n['id']
    for x, t in zip(n['examples'], e): x['en'] = t
F.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf8', newline='\n')
print('hsk1 English done')
