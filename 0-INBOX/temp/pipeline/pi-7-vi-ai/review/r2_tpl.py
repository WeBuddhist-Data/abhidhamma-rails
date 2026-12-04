import sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_show import *
CH = ['1-02-vedanattika.md', '1-03-vipakattika.md', '1-04-upadinnattika.md', '1-05-sankilitthattika.md', '2-02-pitittika.md']
CATS = {
 0: [('adukkhamasukhāya vedanāya sampayutt', 'gắn liền với cảm giác không khó chịu cũng không dễ chịu'),
     ('sukhāya vedanāya sampayutt', 'gắn liền với cảm giác dễ chịu'),
     ('dukkhāya vedanāya sampayutt', 'gắn liền với cảm giác khó chịu')],
 1: [('nevavipākanavipākadhammadhamm', 'không phải là quả của nghiệp cũng không có khả năng sinh ra quả'),
     ('nevavipākanavipākadhamm', 'không phải là quả của nghiệp cũng không có khả năng sinh ra quả'),
     ('vipākadhammadhamm', 'có khả năng sinh ra quả'), ('vipāk', 'là quả của nghiệp')],
 2: [('anupādinnaanupādāniy', None), ('anupādinnupādāniy', None), ('upādinnupādāniy', None)],
 3: [('asaṃkiliṭṭhaasaṃkilesik', None), ('asaṃkiliṭṭhasaṃkilesik', None), ('saṃkiliṭṭhasaṃkilesik', None)],
 4: [('pītisahagat', 'có sự hân hoan đi kèm'), ('sukhasahagat', 'có hạnh phúc đi kèm'), ('upekkhāsahagat', 'có sự bình thản đi kèm')],
}
CONDP = ['hetu', 'ārammaṇ', 'adhipati', 'samanantar', 'anantar', 'sahajāt', 'aññamaññ', 'upanissay', 'nissay', 'purejāt', 'pacchājāt', 'āsevan', 'kamm', 'vipāk', 'āhār', 'indriy', 'jhān', 'magg', 'sampayutt', 'vippayutt', 'atthi', 'natthi', 'avigat', 'vigat']
CONDV = {'hetu': 'gốc rễ', 'ārammaṇ': 'đối tượng', 'adhipati': 'chủ đạo', 'samanantar': 'kế cận liền ngay', 'anantar': 'kế cận', 'sahajāt': 'cùng sinh', 'aññamaññ': 'lẫn nhau', 'upanissay': 'nương tựa mạnh mẽ', 'nissay': 'nương tựa', 'purejāt': 'sinh trước', 'pacchājāt': 'sinh sau', 'āsevan': 'thực hành', 'kamm': 'nghiệp', 'vipāk': 'quả của nghiệp', 'āhār': 'dưỡng chất', 'indriy': 'năng lực', 'jhān': 'tầng thiền', 'magg': 'con đường', 'sampayutt': 'gắn liền', 'vippayutt': 'không gắn liền', 'atthi': 'hiện diện', 'natthi': 'vắng mặt', 'avigat': 'chưa mất đi', 'vigat': 'đã mất đi'}


# ---------- counts checker ----------
NUM = {'ekaṃ': 'một', 'eko': 'một', 'dve': 'hai', 'tīṇi': 'ba', 'cattāri': 'bốn', 'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám', 'nava': 'chín', 'dasa': 'mười', 'ekādasa': 'mười một', 'dvādasa': 'mười hai', 'terasa': 'mười ba', 'cuddasa': 'mười bốn', 'pannarasa': 'mười lăm', 'soḷasa': 'mười sáu', 'sattarasa': 'mười bảy', 'aṭṭhārasa': 'mười tám', 'ekūnavīsati': 'mười chín', 'vīsati': 'hai mươi', 'ekavīsa': 'hai mươi mốt', 'ekavīsati': 'hai mươi mốt', 'bāvīsa': 'hai mươi hai', 'tevīsa': 'hai mươi ba', 'catuvīsati': 'hai mươi bốn', 'pañcavīsa': 'hai mươi lăm', 'ekūnatiṃsa': 'hai mươi chín'}
LOC = {}
for k, e in [('hetu', 'uyā'), ('ārammaṇ', 'e'), ('adhipati', 'yā'), ('samanantar', 'e'), ('anantar', 'e'), ('sahajāt', 'e'), ('aññamaññ', 'e'), ('upanissay', 'e'), ('nissay', 'e'), ('purejāt', 'e'), ('pacchājāt', 'e'), ('āsevan', 'e'), ('kamm', 'e'), ('vipāk', 'e'), ('āhār', 'e'), ('indriy', 'e'), ('jhān', 'e'), ('magg', 'e'), ('sampayutt', 'e'), ('vippayutt', 'e'), ('atthi', 'yā'), ('natthi', 'yā'), ('avigat', 'e'), ('vigat', 'e')]:
    w = {'hetu': 'hetuyā', 'adhipati': 'adhipatiyā', 'atthi': 'atthiyā', 'natthi': 'natthiyā'}.get(k, k + 'e')
    LOC[w] = 'trường hợp điều kiện ' + CONDV[k]
    LOC['na' + w if not w.startswith('na') else 'no' + w] = 'trường hợp không do điều kiện ' + CONDV[k]
    if w == 'natthiyā':
        LOC['nonatthiyā'] = 'trường hợp không do điều kiện vắng mặt'
LOC['novigate'] = 'trường hợp không do điều kiện đã mất đi'
LOC['noatthiyā'] = 'trường hợp không do điều kiện hiện diện'
LOC['noavigate'] = 'trường hợp không do điều kiện chưa mất đi'
LOC['nonatthiyā'] = 'trường hợp không do điều kiện vắng mặt'
PAC = {}
for k in CONDP:
    stem = {'hetu': 'hetu', 'adhipati': 'adhipati', 'atthi': 'atthi', 'natthi': 'natthi', 'jhān': 'jhāna'}.get(k, k + 'a')
    PAC[stem + 'paccayā'] = 'do điều kiện ' + CONDV[k]
    for pre in ('na', 'no'):
        PAC[pre + stem + 'paccayā'] = 'không do điều kiện ' + CONDV[k]


def render_counts(p):
    toks = re.findall(r'…pe…|[\w]+|[^\w\s]', p)
    out = []
    prevpac = False
    for t in toks:
        tl = t.lower()
        if tl in LOC:
            if prevpac:
                out.append(',')
            out.append(LOC[tl]); prevpac = False
        elif tl in PAC:
            if prevpac:
                out.append(',')
            out.append(PAC[tl]); prevpac = True
        elif tl in NUM:
            out.append('có ' + NUM[tl]); prevpac = False
        elif t == '…pe…':
            out.append('…'); prevpac = False
        elif t in ',.;…()–':
            out.append(t); prevpac = False
        elif tl == 'sabbattha':
            return None
        elif tl == 'saṃkhittaṃ':
            out.append('đã được tóm lược')
        else:
            return None
    s = ' '.join(out)
    s = re.sub(r' ([,.;…)])', r'\1', s).replace('( ', '(')
    s = re.sub(r'…+\.?$', '…', s) if s.endswith(('….', '……', '…')) else s
    return s


if __name__ == '__main__':
    tot = ok = 0
    for n, ch in enumerate(CH):
        p, v = load(P, ch), load(V, ch)
        for i, ((a, b), (c, d)) in enumerate(zip(p, v)):
            s = render_counts(b)
            if s is None or b.startswith('#'):
                continue
            tot += 1
            dd = re.sub(r'\s+', ' ', d).strip().lower()
            if s.lower().strip() == dd:
                ok += 1
            else:
                print(ch, i, a, '\n P', b, '\n V', d, '\n E', s)
    print(tot, ok)
