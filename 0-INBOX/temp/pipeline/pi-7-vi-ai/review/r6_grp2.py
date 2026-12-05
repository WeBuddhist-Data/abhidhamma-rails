import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r6_lib import *
PAT = {
 'A1 quan điểm và sự tham lam': r'quan điểm và sự tham lam',
 'A2 nỗi buồn đi kèm và sự ác cảm': r'nỗi buồn đi kèm và sự ác cảm',
 'A3 không gắn liền với (nút thắt|sự bám víu) và/, sự tham lam': r'không gắn liền với (?:nút thắt|sự bám víu)(?:,| và) sự (?:tham lam|ác cảm)',
 'A4 có sự tham lam đi kèm và sự tham lam': r'có sự tham lam đi kèm và sự tham lam',
 'A5 quan điểm và chỗ dựa / buồn và chỗ dựa': r'(?:quan điểm|nỗi buồn đi kèm) và chỗ dựa',
 'A6 quan điểm, sự tham lam, các khối': r'quan điểm, sự tham lam, các khối',
 'A7 không phải là X và (các) X': r'không phải là (?:nút thắt|chướng ngại|sự hiểu sai lệch|sự bám víu) và (?:các |)(?:nút thắt|chướng ngại|sự hiểu sai lệch|sự bám víu)(?! nắm)',
 'W hoai nghi ... va cho dua': r'sự xao động đi kèm và chỗ dựa',
 'X sau nua, cho': r'sau nữa, cho',
 'Y chi phần': r'chi phần của con đường[^.;]{0,40}',
 'Z giới hạnh… late (all)': r'(?:kiêu mạn|quan điểm)[,;] giới hạnh…',
}
for name, rx in PAT.items():
    r = re.compile(rx)
    ids = []; n = 0
    for ch in CH:
        for i, k, p, v in pairs(ch):
            if p.startswith('#'): continue
            m = r.findall(v)
            if m:
                n += len(m)
                if not ids or ids[-1] != i: ids.append(i)
    print('##', name, 'hits', n, 'segs', len(ids)); print('   ', ' '.join(ids))
# book totals
for name in ('A1 quan điểm và sự tham lam', 'A2 nỗi buồn đi kèm và sự ác cảm', 'Y chi phần', 'Z giới hạnh… late (all)', 'X sau nua, cho'):
    r = re.compile(PAT[name]); per = {}
    for ch in sorted(f for f in os.listdir(V) if f.endswith('.md') and os.path.exists(os.path.join(P, f))):
        try: ps = pairs(ch)
        except Exception: continue
        for i, k, p, v in ps:
            if p.startswith('#'): continue
            m = r.findall(v)
            if m:
                per[ch[:4]] = per.get(ch[:4], 0) + len(m)
    print('BOOK', name, per)
