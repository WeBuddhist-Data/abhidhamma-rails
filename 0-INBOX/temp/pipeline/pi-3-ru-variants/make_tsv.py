"""Writes variants.tsv for Russian pi-3 (one row per note) and checks each lemma against the text. Wording: ROWS; '=' = the same words.
Kept / dropped checked against English (its track copy keeps d1, d5, d9, d10, d11) and Hindi (pi-3 still has its notes inline; it labels
d1, 3, 5, 7, 9, 11 reading variants). REM: the remark of the Pāli note, in the Russian translator's words, after the last reading."""
import csv, re, pathlib
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
SP = 'spelling only'
ROWS = {  # K: (Russian lemma, [other readings], same_in_ru, reason)
 1: ('существование как действие', ['существование как действие, обусловленное цеплянием'], 'no', 'adds upādānapaccayā "with clinging as condition" (English keeps; Hindi: reading variant)'),
 2: ('Явления с ограниченным объектом', ['='], 'yes', SP + ' (?)'),
 3: ('явления, которые не являются корнями и не имеют корней', ['='], 'yes', 'the same words, with a reference to the Vibhaṅga (English drops; Hindi labels it a reading variant)'),
 4: ('снова', ['='], 'yes', 'punadeva / punareva: the same "again"'),
 5: ('вместе с существованием как действием', ['вместе с существованием как действием, обусловленным цеплянием'], 'no', 'adds upādānapaccayā (English keeps; Hindi: reading variant)'),
 6: ('пары из малых промежуточных', ['='], 'yes', SP),
 7: ('тридцать видов', ['='], 'yes', 'tiṃsavidhanti / tiṃsavidhāti: the quotation ending only (English drops; Hindi labels it a reading variant)'),
 8: ('явлениями, которые не являются корнями, но имеют корни', ['=', '='], 'yes', 'hetū / hetūhi, written apart: the same words'),
 9: ('эти два; такова область применения', ['двадцать два'], 'no', 'dvevīsati "twenty-two" for dve, visayo "two; the range" (English keeps; Hindi: reading variant)'),
 10: ('этими явлениями', ['явлениями, которые не являются корнями, но имеют корни'], 'no', 'other words: na hetūhi sahetukehi for tehi dhammehi (English keeps; Hindi labels it spelling)'),
 11: ('не имеющими объекта', ['не охваченными цеплянием'], 'no', 'anupādiṇṇehi "not clung to", not anārammaṇehi "without an object" (English keeps; Hindi: reading variant)'),
}
REM = {3: 'так же и в «Вибханге», в разделе вопросов о парах'}
P = open(R / '1-SOURCES/Text/pi-3.md', encoding='utf-8').read(); pdef = dict(re.findall(r'(?m)^\[\^d(\d+)\]: (.*)$', P))
body = open(R / 'AI_translation/russian/pi-3-russian-plain.md', encoding='utf-8').read().replace('\r\n', '\n')
NOTE = re.compile(r' \[вариант(?:ы)? (?:написания|чтения)[^\[\]]*\]'); notes = list(NOTE.finditer(body))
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
