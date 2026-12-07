"""Writes variants.tsv for Russian pi-1 (one row per note) and checks each lemma against the text. Wording: ROWS. = = the same words."""
import csv, re, pathlib
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
SP, CMP, NUM = 'spelling only', 'compound written apart or together', 'reads the same in Russian'
ROWS = {  # K: (Russian lemma, [other readings], same_in_ru, reason)
 1: ('охваченные цеплянием и служащие его объектом', ['='], 'yes', SP), 2: ('не охваченные цеплянием и не служащие его объектом', ['='], 'yes', SP),
 3: ('неомрачённые и не подверженные омрачению', ['='], 'yes', SP), 4: ('без направленной мысли и без удержания мысли', ['='], 'yes', SP),
 5: ('не ведущие ни к накоплению, ни к убыванию', ['='], 'yes', CMP), 6: ('не относящиеся ни к обучающимся, ни к завершившим обучение', ['='], 'yes', SP),
 7: ('Невидимые и не способные к соударению явления', ['='], 'yes', SP), 8: ('охваченные цеплянием', ['='], 'yes', SP), 9: ('Радушие', ['='], 'yes', SP),
 10: ('Матрица пар из наставлений', ['Матрица наставлений'], 'no', 'another title: "of the discourses", not "of the pairs from the discourses"'),
 11: ('способность усердия', ['='], 'yes', SP), 12: ('сила усердия', ['='], 'yes', SP), 13: ('безмятежность умственного тела', ['='], 'yes', SP),
 14: ('безмятежность ума', ['='], 'yes', SP), 15: ('прямота умственного тела', ['='], 'yes', SP), 16: ('прямота ума', ['='], 'yes', SP),
 17: ('состояние намеренности', ['='], 'yes', 'the prefix sañ- does not show in Russian'),
 18: ('приложение усердия', ['='], 'yes', SP), 19: ('упорство', ['='], 'yes', SP), 20: ('движение', ['='], 'yes', SP),
 21: ('отсутствие проявления злобы, отсутствие состояния злобы', ['='], 'yes', SP),
 22: ('полная безмятежность', ['='], 'yes', SP), 23: ('полное утихание', ['='], 'yes', SP), 24: ('состояние полного утихания', ['='], 'yes', SP),
 25: ('кроме', ['='], 'yes', SP), 26: ('первое медитативное погружение', ['='], 'yes', CMP), 27: ('второе медитативное погружение', ['='], 'yes', CMP),
 28: ('третье медитативное погружение', ['='], 'yes', CMP), 29: ('четвёртое медитативное погружение', ['='], 'yes', CMP), 30: ('пятое медитативное погружение', ['='], 'yes', CMP),
 31: ('с трудным способом практики', ['='], 'yes', SP), 32: ('с лёгким способом практики', ['='], 'yes', SP),
 33: ('медитативных погружения божественных обителей', ['='], 'yes', SP), 34: ('кишащего червями трупа', ['='], 'yes', SP),
 35: ('Медитативное погружение на основе непривлекательного', ['='], 'yes', SP),
 36: ('закрепление', ['захват'], 'no', 'another word: paṭiggāho "seizing", not patiṭṭhāho "fixing"'),
 37: ('превратная хватка', ['='], 'yes', SP),
 38: ('является материальной', ['имеет материальную природу'], 'no', 'another word: rūpiyaṃ "of material nature", not rūpaṃ "material"'),
 39: ('невидимой и не способной к соударению', ['='], 'yes', CMP), 40: ('Глаз', ['='], 'yes', SP), 41: ('малиновое', ['='], 'yes', SP),
 42: ('четырёхугольное', ['='], 'yes', SP), 43: ('солнечного диска', ['='], 'yes', SP),
 44: ('кисловатый', ['лапилака'], 'no', 'another taste word: lapilaka'),
 45: ('женственность, женское свойство', ['='], 'yes', SP), 46: ('жёстким', ['='], 'yes', SP), 47: ('извращённость воззрений', ['='], 'yes', SP),
 48: ('Высший', ['='], 'yes', 'upariṭṭhima / uparima: both "highest" here (FLAG)'),
 49: ('материальная форма', ['материальные формы'], 'yes', 'singular / plural: the same aggregate, named in the plural (FLAG; English drops it too)'),
 50: ('страсть к наслаждению', ['='], 'yes', SP), 51: ('сшивающая сила', ['='], 'yes', SP), 52: ('побуждающая сила', ['='], 'yes', SP),
 53: ('упование, состояние упования', ['='], 'yes', SP), 54: ('угодливость', ['=', '='], 'yes', SP), 55: ('желание существования', ['='], 'yes', SP),
 56: ('превознесение, надменность', ['='], 'yes', SP), 57: ('ревность, проявление ревности, состояние ревности', ['='], 'yes', SP),
 58: ('помех', ['='], 'yes', 'masculine / neuter plural: not marked in Russian'),
 59: ('цепляние за чувственные удовольствия, цепляние за воззрения, цепляние за обряды и обеты, цепляние за учение о самости', ['='], 'yes', SP),
 60: ('идущих верным путём', ['живущих в согласии'], 'no', 'another word: samaggatā "united", not sammaggatā "gone rightly"'),
 61: ('богов, властвующих над творениями других', ['='], 'yes', CMP), 62: ('богов Аканиттха', ['='], 'yes', CMP),
 63: ('того, кто пребывает в счастье в этой жизни', ['пребывания в счастье в этой жизни'], 'no', '"of dwelling happily", not "of one who dwells happily"'),
 64: ('для возникновения', ['на основе'], 'no', 'another word: upādāya "based on", not uppādāya "for the arising"'),
 65: ('«Обстоятельство, которое должно потрясать»', ['='], 'yes', SP),
 66: ('освобождённость ума', ['и освобождённость ума'], 'no', 'adds "and": "both the liberation of mind and nibbāna"'),
 67: ('втором медитативном погружении', ['='], 'yes', CMP), 68: ('Все', ['='], 'yes', 'an emphatic particle (-eva) that the Russian does not show (FLAG)'),
}
P = open(R / '1-SOURCES/Text/pi-1.md', encoding='utf-8').read(); pdef = dict(re.findall(r'(?m)^\[\^d(\d+)\]: (.*)$', P))
body = open(R / 'AI_translation/russian/pi-1-russian-plain.md', encoding='utf-8').read()
NOTE = re.compile(r' \[вариант[^\[\]]*\]'); notes = list(NOTE.finditer(body))
ID = re.compile(r' \^([\w-]+)$')
def block(i):
    j = body.find('\n', i); l = body[i:j]
    while not ID.search(l): j2 = body.find('\n', j + 1); l = body[j + 1:j2]; j = j2
    return ID.search(l)[1]
out, k = [], 0
for m in notes:
    b = block(m.start())
    if b.endswith('-0'): out.append(dict(K='', block=b, pali_lemma='', sigla='sī. | syā.', pali_variant='arūpajjhānāni', ru_lemma='Четыре медитативных погружения мира без форм', ru_other='=', same_in_ru='yes', reason='heading: spelling only; the bracket is taken out, no durchen')); continue
    k += 1; lem, oth, same, why = ROWS[k]; d = pdef[str(k)]; pairs = re.findall(r'༼(.*?)༽ ([^༼]*)', d)
    assert body[:m.start()].endswith(lem), (k, lem, body[m.start() - 60:m.start()])
    assert len(oth) == len(pairs), k
    out.append(dict(K=k, block=b, pali_lemma=d.split(' ༼')[0], sigla=' ; '.join(g for g, _ in pairs), pali_variant=' ; '.join(v.strip() for _, v in pairs),
                    ru_lemma=lem, ru_other=' ; '.join(lem if o == '=' else o for o in oth), same_in_ru=same, reason=why))
assert k == len(pdef) == len(ROWS)
with open(H / 'variants.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t'); w.writeheader(); w.writerows(out)
print('rows', len(out), '| notes', len(notes), '| kept', sum(r['same_in_ru'] == 'no' for r in out), '| flagged', [r['K'] for r in out if 'FLAG' in r['reason']])
