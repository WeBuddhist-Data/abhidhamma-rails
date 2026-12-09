"""Writes variants.tsv for Russian pi-4 (one row per note) and checks each lemma against the text. Wording: ROWS; '=' = the same words.
Kept / dropped checked against English (its track copy keeps d2, 13, 15, 24, 27, 30, 68, 69, 71, 73, 92) and Hindi (pi-4 still has its
notes inline; its labels: reading variant / spelling). REM: the source reference or remark of the Pāli note, in Russian, after the
last reading. Not notes: the Pāli's own brackets [pisuṇāvāco] (^4-136) and [pakkavaṇṇī] (^4-159), «[вариант написания: …]» with no
siglum in Russian, and the reference in ^4-182 (inline in the Pāli too)."""
import csv, re, pathlib
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
SP, GEN, EMPH = 'spelling only', 'number, gender or case not shown in Russian', 'an emphatic particle the Russian does not show'
AN = lambda n: f'см. Ангуттара-никаю, {n}'
MN = lambda n: f'см. Маджхима-никаю, {n}'
ROWS = {  # K: (Russian lemma, [other readings], same_in_ru, reason)
 1: ('Будда-одиночка', ['='], 'yes', 'paccekabuddho / paccekasambuddho: the same (Hindi: reading variant; English drops)'),
 2: ('к осуществлению плода достоинства', ['к достоинству'], 'no', 'arahattāya "for arahantship", not "for realizing its fruit" (English keeps; Hindi: reading variant)'),
 3: ('заносчивый', ['='], 'yes', SP), 4: ('подобна подолу', ['='], 'yes', SP), 5: ('уважая', ['='], 'yes', SP), 6: ('действует в полной мере', ['='], 'yes', SP),
 7: ('в малой мере достойный порицания', ['='], 'yes', 'appasāvajjo / appavajjo: the same "little blame" (Hindi: reading variant; English drops)'),
 8: ('понимающий после разъяснения', ['='], 'yes', SP), 9: ('подобных быкам', ['='], 'yes', SP), 10: ('остывший', ['='], 'yes', SP),
 11: ('достигший другого берега', ['='], 'yes', SP), 12: ('совершает проступок', ['='], 'yes', SP),
 13: ('власти над силами', ['власти над плодами'], 'no', 'phalesu "over the fruits", not balesu "over the powers" (English keeps; Hindi: reading variant)'),
 14: ('тем, кто не вернётся', ['='], 'yes', 'anāgantvā / anāgantā: the same "not coming back" (Hindi: reading variant; English drops)'),
 15: ('возвращающимся', ['вступившим в поток или однажды возвращающимся'], 'no', 'sotāpannasakadāgāmī "a stream-enterer or a once-returner" (English keeps; Hindi: reading variant)'),
 16: ('коснувшись', ['='], 'yes', SP), 17: ('мудры', ['='], 'yes', GEN + ' (Hindi: reading variant; English drops)'), 18: ('устремлённым к полному пробуждению', ['='], 'yes', SP),
 19: ('на пороге смерти', ['='], 'yes', 'written apart'), 20: ('озлобленность, состояние злобы', ['='], 'yes', SP), 21: ('удерживание', ['='], 'yes', SP),
 22: ('проявление принижения, состояние принижения', ['=', '='], 'yes', SP), 23: ('ревнивая неприязнь, проявление ревнивой неприязни', ['='], 'yes', SP),
 24: ('коварство, коварные уловки', ['очерствелость, чёрствость'], 'no', 'kakkhaḷatā kakkhaḷiyaṃ "hardness", not "scheming" (English keeps; Hindi: reading variant; as pi-2 d86)'),
 25: ('неохватывание, отсутствие углубления', ['='], 'yes', SP), 26: ('у хорошо и дурно совершённых', ['='], 'yes', SP),
 27: ('идущих верным путём', ['живущих в согласии'], 'no', 'samaggatā "united", not sammaggatā "gone rightly" (English keeps; Hindi: reading variant; as pi-1, pi-2)'),
 28: ('превратная хватка', ['='], 'yes', SP),
 29: ('Будды-одиночки', ['Будда-одиночка'], 'yes', 'only the number (English drops; Hindi: reading variant)'),
 30: ('и удовлетворяет других', ['и удовлетворяет других; такой человек называется «Удовлетворённый»'], 'no', 'adds "this person is called satisfied" (English keeps; Hindi: reading variant)'),
 31: ('Точно так же', ['='], 'yes', SP), 32: ('Подойди', ['='], 'yes', 'ehi bho / ehambho: the same, written apart (Hindi: reading variant; English drops)'),
 33: ('упрямится', ['='], 'yes', SP), 34: ('черепком', ['=', '='], 'yes', 'kathalāya / kathalena: the same "potsherd" (Hindi: reading variant; English drops)'),
 35: ('сочится', ['='], 'yes', 'assavanoti / āsavaṃ deti: the same "discharges" (Hindi: reading variant; English drops)'),
 36: ('ходит', ['=', '='], 'yes', 'gato, gantvā / gantā: other forms of "goes" (Hindi: reading variant; English drops)'),
 37: ('слушать учение', ['='], 'yes', SP), 38: ('перевёрнут', ['='], 'yes', SP), 39: ('кунжут, рис', ['='], 'yes', 'written together'), 40: ('на земле', ['='], 'yes', SP),
 41: ('ладит', ['='], 'yes', EMPH + ' (… ceva / -meva; Hindi: reading variant; English drops)'), 42: ('сохраняет мир', ['='], 'yes', EMPH), 43: ('остаётся дружелюбным', ['='], 'yes', EMPH),
 44: ('Тем, от кого он', ['Тем, от кого'], 'yes', 'without so "he", which the Russian sentence needs anyway (Hindi: reading variant; English drops)'),
 45: ('принимает', ['='], 'yes', SP), 46: ('будет идти легко', ['='], 'yes', SP), 47: ('провозглашает', ['='], 'yes', SP),
 48: ('прибегает к грубой речи', ['='], 'yes', SP), 49: ('придерживается ложных взглядов', ['='], 'yes', SP), 50: ('придерживается правильных взглядов', ['='], 'yes', SP),
 51: ('Уместно находчивый', ['='], 'yes', SP), 52: ('выглядящий незрелым', ['='], 'yes', SP), 53: ('сгибает', ['='], 'yes', SP), 54: ('быка', ['='], 'yes', SP),
 55: ('свирепый к своему стаду', ['='], 'yes', 'sagava- / sakagava-: the same "own herd" (Hindi: reading variant; English drops)'), 56: ('ядовитые змеи', ['='], 'yes', SP),
 57: ('гневается не часто', ['='], 'yes', EMPH + ' (neva / naheva; Hindi: reading variant; English drops)'),
 58: ('богов, властвующих над созданным другими', ['='], 'yes', 'written together'), 59: ('в семье плетельщиков', ['='], 'yes', SP), 60: ('в бедной', ['='], 'yes', SP),
 61: ('прославляют', ['='], 'yes', 'paravaṇṇahāriyā / -hārikāya: the same (Hindi: reading variant; English drops)'), 62: ('облизывает руки', ['='], 'yes', SP),
 63: ('прямо из миски', ['='], 'yes', SP), 64: ('раз в два дня', ['='], 'yes', SP), 65: ('совиные перья', ['='], 'yes', SP), 66: ('трижды в день, включая вечер', ['='], 'yes', SP),
 67: ('помазанным на царство', ['='], 'yes', 'muddhābhisitto / muddhāvasitto: the same "anointed" (Hindi: reading variant; English drops)'),
 68: ('дом для собраний', ['=', 'дом для жертвоприношений'], 'no', 'the Sri Lankan yaññāgāraṃ "a sacrificial hall" (English keeps; Hindi: reading variant)'),
 69: ('грубую шкуру антилопы', ['шкуру антилопы с копытами'], 'no', 'khurājinaṃ "a hide with the hooves" (English keeps; Hindi: reading variant)'),
 70: ('почёсывая спину рогом оленя', ['='], 'yes', SP),
 71: ('(пусть для жертвоприношения будет убито столько-то коней)', ['( )'], 'no', 'the Sri Lankan edition leaves the phrase out (English keeps)'),
 72: ('будет скошено столько-то травы»', ['='], 'yes', 'parihiṃsa- / barihisa-: read as a spelling of "for strewing" (FLAG: English drops it; Hindi labels it a reading variant)'),
 73: ('живёт в стороне', ['не предаётся этому'], 'no', 'anācārī "not engaging in it", not ārācārī "living apart" (English keeps; Hindi: reading variant)'),
 74: ('и лукавства', ['='], 'yes', SP + ' (Hindi: reading variant; English drops)'), 75: ('вялость и сонливость', ['='], 'yes', SP),
 76: ('ни учения этого немногого услышанного и не идёт путём, согласным с учением', ['=', '='], 'yes', 'the negatives are already in the Russian sentence (Hindi: reading variant; English drops)'),
 77: ('рождённые проступком', ['='], 'yes', SP),
 78: ('а этот', ['='], 'yes', 'adds pana "but", which "а" already gives (English drops; Hindi: reading variant)'),
 79: ('не выстаивает', ['='], 'yes', SP), 80: ('боевой клич', ['=', '='], 'yes', 'ussādana- / ussāraṇa-: the same "battle cry" (Hindi: reading variant; English drops)'),
 81: ('продолжать святую жизнь', ['='], 'yes', 'santānetuṃ / sandhāretuṃ: the same "keep up" (Hindi: reading variant; English drops)'),
 82: ('признав свою слабость в обучении', ['='], 'yes', SP), 83: ('сам', ['='], 'yes', EMPH + ' (Hindi: reading variant; English drops)'),
 84: ('смеётся', ['='], 'yes', SP), 85: ('лишь ради малых желаний', ['='], 'yes', 'appicchaṃ / appicchataṃ: the same (Hindi: reading variant; English drops)'),
 86: ('лишь ради того, что это уместно', ['='], 'yes', SP), 87: ('главный', ['='], 'yes', 'mokkho / pāmokkho: the same "chief" (Hindi: reading variant; English drops)'),
 88: ('свежее масло', ['='], 'yes', 'nonītaṃ / navanītaṃ: the same "butter" (Hindi: reading variant; English drops)'),
 89: ('кладёт конец страданию', ['='], 'yes', 'written apart (Hindi: reading variant; English drops)'), 90: ('хороша', ['='], 'yes', SP), 91: ('усердие', ['='], 'yes', SP),
 92: ('к осуществлению плода достоинства', ['к достоинству'], 'no', 'arahattāya, as d2 (English keeps; Hindi: reading variant)'),
}
REM = {7: AN('4.135'), 8: AN('4.133'), 14: AN('4.171'), 21: 'см. «Подробный разбор», 891', 23: 'см. «Подробный разбор», 893',
       24: 'так же и в «Разборе малых тем», в разъяснении пар', 28: 'правильность формы слова требует рассмотрения',
       32: MN('1.440') + '; Ангуттара-никаю, 3.28', 33: AN('3.25'), 34: AN('3.25'), 38: AN('3.30'), 39: AN('3.30'), 41: AN('3.133'), 42: AN('3.133'),
       43: AN('3.133'), 44: AN('3.100'), 45: 'что согласуется с подкомментарием к «Рупасиддхи»', 46: AN('3.26'), 48: 'см. Дигха-никаю, 3.115',
       51: AN('4.132'), 52: AN('4.105'), 55: AN('4.108'), 57: AN('4.110'), 60: 'см. Ангуттара-никаю', 63: MN('2.7'), 66: MN('2.7'), 72: MN('2.9'),
       77: AN('5.142'), 78: AN('5.141'), 79: AN('5.141'), 80: AN('5.141'), 81: AN('5.75'), 84: AN('5.75'), 85: AN('5.181'), 89: 'так же и далее',
       90: 'так же во всех трёх местах', 92: AN('8.59')}
P = open(R / '1-SOURCES/Text/pi-4.md', encoding='utf-8').read(); pdef = dict(re.findall(r'(?m)^\[\^d(\d+)\]: (.*)$', P))
body = open(R / 'AI_translation/russian/pi-4-russian-plain.md', encoding='utf-8').read().replace('\r\n', '\n')
NOTE = re.compile(r' \[(?:вариант(?:ы)? (?:написания|чтения)(?!: (?:pisuṇāvāco|pakkavaṇṇī)\])[^\[\]]*|\( \) нет в сингальской рукописи[^\[\]]*)\]')
notes = list(NOTE.finditer(body))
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
    assert len(oth) == len(pairs), (k, len(pairs))
    assert not re.search('[—–]', lem + ''.join(oth) + REM.get(k, '')), k
    o = [lem if x == '=' else x for x in oth]
    if k in REM: o[-1] += f' ({REM[k]})'
    out.append(dict(K=k, block=b, pali_lemma=d.split(' ༼')[0], sigla=' ; '.join(g for g, _ in pairs), pali_variant=' ; '.join(v.strip() for _, v in pairs),
                    ru_lemma=lem, ru_other=' ; '.join(o), same_in_ru=same, reason=why))
assert k == len(pdef) == len(ROWS), (k, len(pdef))
with open(H / 'variants.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t'); w.writeheader(); w.writerows(out)
print('rows', len(out), '| notes', len(notes), '| kept', [r['K'] for r in out if r['same_in_ru'] == 'no'], '| flagged', [r['K'] for r in out if 'FLAG' in r['reason']])
