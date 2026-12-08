"""Writes variants.tsv for Russian pi-2 (one row per note) and checks each lemma against the text. Wording: ROWS; '=' = the same words.
Kept / dropped checked against English and Hindi pi-2 (user, 2026-12-05): both keep d8, d16, d33, d64, d80, d85, d103; English also
d86 and d93. REM: the source reference or remark of the Pāli note, in the Russian translator's words, after the last reading."""
import csv, re, pathlib
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
SP, CMP, GEN, NUMB = 'spelling only', 'compound written apart or together', 'gender or case not shown in Russian', 'singular / plural: reads the same here'
SEQ = 'так же и далее'
ROWS = {  # K: (Russian lemma, [other readings], same_in_ru, reason)
 1: ('съедаемая', ['='], 'yes', SP), 2: ('непроизводная', ['='], 'yes', 'sandhi: no upādā / nupādā'), 3: ('Глаз', ['='], 'yes', SP),
 4: ('жёлтое, красное', ['='], 'yes', 'pītaṃ lohitaṃ / pītakaṃ lohitakaṃ: the same colours'), 5: ('малиновое', ['='], 'yes', SP),
 6: ('солнечного диска', ['='], 'yes', SP), 7: ('звук малых барабанов', ['='], 'yes', SP),
 8: ('солёный', ['лапилака', 'лампика'], 'no', 'other taste words: lapilaka, lampika (English, Hindi keep)'),
 9: ('элемент земли', ['='], 'yes', SP), 10: ('сухожилия', ['='], 'yes', SP), 11: ('костный мозг', ['='], 'yes', GEN), 12: ('серебро', ['='], 'yes', SP),
 13: ('рубин', ['=', '='], 'yes', SP), 14: ('черепки', ['='], 'yes', SP), 15: ('влага, то, что считается влагой', ['='], 'yes', SP),
 16: ('огонь от соломы', ['огонь от щепок'], 'no', 'another fire: sakalikaggi "of wood chips" (English, Hindi keep)'),
 17: ('ветры в кишечнике', ['='], 'yes', SP), 18: ('материальные формы', ['материальная форма'], 'yes', NUMB + ' (as pi-1 d49)'),
 19: ('о возникновении страдания', ['='], 'yes', GEN), 20: ('о прекращении страдания', ['='], 'yes', GEN),
 21: ('сетование, проявление сетования, состояние сетования', ['='], 'yes', SP), 22: ('ведущая к новому существованию', ['='], 'yes', SP),
 23: ('уклонение', ['='], 'yes', SP), 24: ('приложение усердия', ['='], 'yes', SP), 25: ('способность усердия', ['='], 'yes', SP),
 26: ('кончина', ['='], 'yes', SP), 27: ('состояние намеренности', ['='], 'yes', 'the prefix sañ- does not show in Russian (as pi-1 d17)'),
 28: ('превратная хватка', ['='], 'yes', SP), 29: ('грубость', ['='], 'yes', SP), 30: ('распутье', ['='], 'yes', SP), 31: ('отсутствие углубления', ['='], 'yes', SP),
 32: ('со всеохватным объектом земли', ['='], 'yes', SP),
 33: ('Разбор возникновения в зависимости от условий', ['Разбор способа действия условий'], 'no', 'another title: paccayākāravibhaṅgo (English, Hindi keep)'),
 34: ('сухожилия', ['='], 'yes', SP), 35: ('костный мозг', ['='], 'yes', GEN), 36: ('Что такое здесь ревностность', ['='], 'yes', GEN),
 37: ('вялость и сонливость', ['='], 'yes', SP), 38: ('фактор пробуждения усердия', ['='], 'yes', SP), 39: ('проявление желания', ['='], 'yes', SP),
 40: ('поднимает, полностью поднимает', ['='], 'yes', SP), 41: ('однонаправленность ума', ['='], 'yes', CMP), 42: ('название', ['='], 'yes', SP),
 43: ('безмятежность умственного тела', ['='], 'yes', SP), 44: ('безмятежность ума', ['='], 'yes', SP), 45: ('воодушевление', ['='], 'yes', SP),
 46: ('сгибая', ['='], 'yes', SP), 47: ('укрытое от людей', ['='], 'yes', SP), 48: ('угодничеством', ['='], 'yes', SP),
 49: ('ступню на ступню', ['='], 'yes', 'pāde / pādena: the case does not change the sense'), 50: ('подушка', ['='], 'yes', SP), 51: ('пугающих', ['='], 'yes', SP),
 52: ('проявление злобы, состояние злобы', ['='], 'yes', SP), 53: ('вялость', ['='], 'yes', SP), 54: ('проявление вялости, состояние вялости', ['='], 'yes', SP),
 55: ('по порядку счёта', ['='], 'yes', SP), 56: ('провозглашают', ['='], 'yes', SP), 57: ('четвёртую', ['='], 'yes', SP),
 58: ('свободным от неприязни', ['='], 'yes', SP), 59: ('свободно от неприязни', ['='], 'yes', SP), 60: ('аналитическое знание находчивости', ['='], 'yes', SP),
 61: ('являющееся влечением', ['являющееся влечениями'], 'yes', NUMB), 62: ('не является влечением', ['не является влечениями'], 'yes', NUMB),
 63: ('никакого явления', ['='], 'yes', SP),
 64: ('знание охвата умов', ['знание, охватывающее умы'], 'no', 'paricce "having encompassed" for pariye "of encompassing" (English, Hindi keep)'),
 65: ('условное знание', ['='], 'yes', SP), 66: ('мир многих элементов и разных элементов', ['='], 'yes', CMP), 67: ('в высшем', ['=', '='], 'yes', GEN),
 68: ('постигли страдание', ['='], 'yes', SP), 69: ('вращающих колесо', ['='], 'yes', SP), 70: ('ведёт в ад»', ['='], 'yes', GEN),
 71: ('ведёт в мир животных»', ['='], 'yes', 'tiracchānagāminī / tiracchānayonigāmī: the same destination in Russian'),
 72: ('является успехом', ['='], 'yes', SP), 73: ('является неудачей', ['='], 'yes', SP),
 74: ('косность ума', ['='], 'yes', 'without ca "and", which the Russian list does not show'), 75: ('добывание приобретений приобретениями', ['=', '='], 'yes', 'spelling; jigiṃsanatā without the prefix ni-'),
 76: ('заносчивость', ['='], 'yes', SP), 77: ('превратности', ['='], 'yes', SP), 78: ('пут ума', ['='], 'yes', 'vinibaddhā / vinibandhā: the same "fetters" here'),
 79: ('превознесение, надменность', ['='], 'yes', SP),
 80: ('так называемого использования необходимого', ['так называемого отказа от необходимого'], 'no', 'paṭisedhana "refusing", not paṭisevana "using" (English, Hindi keep)'),
 81: ('выставление напоказ манеры держаться', ['='], 'yes', SP), 82: ('науки', ['='], 'yes', SP), 83: ('проявление принижения, состояние принижения', ['='], 'yes', SP),
 84: ('проявление заносчивости', ['проявление заносчивости, состояние заносчивости'], 'no', 'adds an item, palāsāyitattaṃ, that the text does not have (FLAG: English and Hindi drop it)'),
 85: ('зажатость', ['крепкая хватка'], 'no', 'paggahitattaṃ "a firm grip", not aggahitattaṃ "tightness" (English, Hindi keep)'),
 86: ('коварство, коварные уловки', ['очерствелость, чёрствость'], 'no', 'kakkhaḷatā kakkhaḷiyaṃ "hardness", not "scheming" (English keeps; Hindi drops)'),
 87: ('жёсткость', ['='], 'yes', SP), 88: ('отсутствие радушия', ['='], 'yes', SP),
 89: ('расползающаяся сила', ['='], 'yes', 'ṭ / d: the same word here (FLAG: visadā can also mean "clear"; English and Hindi drop it)'),
 90: ('побуждающая сила', ['='], 'yes', SP), 91: ('близость', ['='], 'yes', SP), 92: ('упование, состояние упования', ['='], 'yes', SP),
 93: ('( )', ['(что такое здесь жажда несуществования)'], 'no', 'the editor fills an omission (English keeps; Hindi drops)'),
 94: ('Что такое здесь три обременения', ['='], 'yes', GEN), 95: ('проявление пренебрежения, состояние пренебрежения', ['='], 'yes', SP),
 96: ('Страх перед волнами, страх перед крокодилами', ['='], 'yes', SP), 97: ('такого воззрения', ['='], 'yes', SP),
 98: ('состоящая из четырёх великих элементов', ['='], 'yes', SP), 99: ('выздоровел от болезни', ['='], 'yes', CMP),
 100: ('обвиняемый монахами в проступке', ['='], 'yes', SP), 101: ('против самого обвинителя', ['='], 'yes', 'codakasseva / codakaṃyeva: the case does not change the sense'),
 102: ('оставаясь с проступком', ['='], 'yes', 'āpattiko / sāpattiko: the same "with an offence"'),
 103: ('идущих верным путём', ['живущих в согласии'], 'no', 'samaggatā "united", not sammaggatā "gone rightly" (English, Hindi keep; as pi-1)'),
 104: ('Не разделяя какое-либо явление', ['='], 'yes', GEN), 105: ('Сравнивая себя с другим человеком', ['='], 'yes', CMP),
 106: ('Выделяя какое-либо явление', ['='], 'yes', GEN), 107: ('Съедаемая пища', ['='], 'yes', CMP),
 108: ('у некоторых', ['некоторые'], 'yes', 'keci / kassaci: the case does not change the sense (English, Hindi drop)'),
 109: ('У остальных существ', ['Остальные существа'], 'yes', 'avasesā sattā / avasesānaṃ sattānaṃ: the case does not change the sense (English, Hindi drop)'),
 110: ('условные боги', ['='], 'yes', SP), 111: ('богов Четырёх Великих Царей', ['='], 'yes', SP), 112: ('немного меньше или больше', ['='], 'yes', 'adds vā "or", which the Russian already has'),
 113: ('одни сутки богов Четырёх Великих Царей', ['='], 'yes', SP), 114: ('Эти шесть', ['='], 'yes', 'the emphatic pi, which the Russian does not show'),
 115: ('Эпоха', ['Одна эпоха'], 'yes', 'adds eko "one": the same length of life (English, Hindi drop)'),
 116: ('даже вершины существования', ['или даже вершины существования'], 'yes', 'vāpi / -mpi: the same "even" in the verse (English, Hindi drop)'),
 117: ('вновь приходят', ['вновь идут'], 'yes', 'puna gacchanti / punāgacchanti: the same return to the bad destination (English, Hindi drop)'),
}
REM = {3: 'см. «Перечисление явлений», 596-599', 9: SEQ, 23: SEQ, 40: SEQ, 45: 'см. «Перечисление явлений», 9', 55: SEQ, 60: SEQ,
       61: 'но в «Разборе элементов» разночтений нет', 62: 'но в «Разборе элементов» разночтений нет', 64: 'см. в Дигха-никае', 65: 'см. в Дигха-никае',
       66: 'см. Маджхима-никаю, 1.148', 68: SEQ, 71: SEQ + '; следует свериться с комментарием', 79: 'см. «Перечисление явлений», 1121',
       85: 'см. «Перечисление явлений», 1127', 89: 'см. «Перечисление явлений», 1141', 94: 'см. Дигха-никаю, 3.305', 96: 'kumbha + īra + a = bhaya',
       99: 'следует смотреть подкомментарий к Ангуттара-никае, 6.16', 100: 'см. Ангуттара-никаю, 8.14', 101: 'см. Ангуттара-никаю, 8.14',
       102: 'см. Ангуттара-никаю, 8.14', 112: 'см. Дигха-никаю, 2.7', 113: 'см. Ангуттара-никаю, 3.71'}
P = open(R / '1-SOURCES/Text/pi-2.md', encoding='utf-8').read(); pdef = dict(re.findall(r'(?m)^\[\^d(\d+)\]: (.*)$', P))
body = open(R / 'AI_translation/russian/pi-2-russian-plain.md', encoding='utf-8').read().replace('\r\n', '\n')
NOTE = re.compile(r' \[(?:вариант (?:написания|чтения) [^\[\]]*|\(что такое здесь жажда несуществования\) \(\?\))\]'); notes = list(NOTE.finditer(body))
ID = re.compile(r' \^([\w-]+)$')
def block(i):
    j = body.find('\n', i); l = body[i:j]
    while not ID.search(l): j2 = body.find('\n', j + 1); l = body[j + 1:j2]; j = j2
    return ID.search(l)[1]
out, k = [], 0
for m in notes:
    b = block(m.start()); assert not b.endswith('-0'), b
    k += 1; lem, oth, same, why = ROWS[k]; d = pdef[str(k)]; pairs = re.findall(r'༼(.*?)༽ ([^༼]*)', d)
    assert body[:m.start()].endswith(lem), (k, lem, body[m.start() - 60:m.start()])
    assert len(oth) == len(pairs), k
    assert not re.search('[—–]', lem + ''.join(oth) + REM.get(k, '')), k
    o = [lem if x == '=' else x for x in oth]
    if k in REM: o[-1] += f' ({REM[k]})'
    out.append(dict(K=k, block=b, pali_lemma=d.split(' ༼')[0], sigla=' ; '.join(g for g, _ in pairs), pali_variant=' ; '.join(v.strip() for _, v in pairs),
                    ru_lemma=lem, ru_other=' ; '.join(o), same_in_ru=same, reason=why))
assert k == len(pdef) == len(ROWS), (k, len(pdef))
with open(H / 'variants.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t'); w.writeheader(); w.writerows(out)
print('rows', len(out), '| notes', len(notes), '| kept', [r['K'] for r in out if r['same_in_ru'] == 'no'], '| flagged', [r['K'] for r in out if 'FLAG' in r['reason']])
