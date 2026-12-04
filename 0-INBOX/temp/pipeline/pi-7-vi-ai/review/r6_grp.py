import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r6_lib import *
PAT = {
 'A scope lobha/patigha/moha (P)': ('p', r'(?:khandh|het|moh)\w*(?:ñca| ca)(?: \w+ ca| vatthuñca)* (?:lobh(?:añca|o ca)|paṭigha)'),
 'A2 noX+X (P)': ('p', r'(?:no(?:gantha|nīvaraṇa|parāmāsa|upādāna)\w* (?:ekaṃ khandhañca|eko khandho ca)|no ca (?:gantha|nīvaraṇa|parāmāsa|upādāna)\w* ekaṃ khandhañca)'),
 'A3 vippayutte khandhe ca lobhañca': ('p', r'vippayutt\w+ khandh\w+ ca lobh'),
 'B hetu X va khong phai': ('v', r'các gốc rễ (?:là [^,.]+? và không phải|vừa [^,.]+? và gắn liền)'),
 'C uể oải, đờ đẫn': ('v', r'uể oải, đờ đẫn'),
 'C2 giới hạnh, nghi thức': ('v', r'giới hạnh, nghi thức'),
 'C3 giới hạnh và nghi thức và': ('v', r'giới hạnh và nghi thức và'),
 'D thi tang thien': ('v', r'thì (?:tầng thiền|con đường|thành quả)…'),
 'E mắt… nhìn thấy rõ': ('v', r'mắt… nhìn thấy rõ'),
 'E2 nhìn thấy rõ mắt…': ('v', r'nhìn thấy rõ mắt…'),
 'F hai khối và…': ('v', r'hai khối và…'),
 'F2 dve khandhā ca…pe…': ('p', r'dve khandhā ca…pe'),
 'G có hai…': ('v', r'… có hai…'),
 'H kusalākusala': ('p', r'kusalākusal'),
 'I Sinh trước, (': ('v', r'(?:[Ss]inh trước|[Cc]ùng sinh|[Ss]inh sau), \('),
 'J (Capital': ('v', r'[^.] \([A-ZĐ]'),
 'K dative va cho…, cho': ('v', r'và cho [^.;,]+?, cho vật chất do tâm sinh ra'),
 'L upanissaya late verb': ('v', r'(?:…|, )(?:giới hạnh…)[^.;]*?nương tựa vào'),
 'M maggaṅga': ('p', r'maggaṅg'),
 'N Vô Tưởng, các yếu tố': ('v', r'Vô Tưởng, các yếu tố'),
 'O bāhir': ('p', r'bāhira'),
 'P pahātabb': ('p', r'pahātabb'),
 'Q misplaced verb objects': ('v', r'(?:thỏa thích, vui thích|lấy) giới hạnh…'),
 'R dative last verb': ('v', r', làm điều kiện bằng điều kiện đối tượng cho sự hướng đến'),
 'S cho X, cho Y. end (two datives without va)': ('v', r'cho [^.;,]+?, cho [^.;,]+?\. \('),
 'T natthi': ('p', r'natthi'),
}
allf = len(sys.argv) > 1 and sys.argv[1] == 'book'
keys = sys.argv[2].split(',') if len(sys.argv) > 2 else None
if allf:
    chs = sorted(f for f in os.listdir(V) if f.endswith('.md') and os.path.exists(os.path.join(P, f)))
else: chs = CH
for name, (side, rx) in PAT.items():
    if keys and name.split()[0] not in keys: continue
    r = re.compile(rx)
    ids = []
    n = 0
    per = {}
    for ch in chs:
        try: ps = pairs(ch)
        except Exception as e:
            continue
        for i, k, p, v in ps:
            if p.startswith('#'): continue
            t = p if side == 'p' else v
            m = r.findall(t)
            if m:
                n += len(m)
                per[ch[:4]] = per.get(ch[:4], 0) + len(m)
                if not ids or ids[-1] != i: ids.append(i)
    print('##', name, 'hits', n, 'segs', len(ids))
    if allf: print('   ', per)
    else: print('   ', ' '.join('%s' % x for x in ids))
