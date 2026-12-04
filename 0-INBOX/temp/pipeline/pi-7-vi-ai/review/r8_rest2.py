import re, sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_rest import L
AV = [('không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý', '~DPH'), ('có gốc rễ cần dứt bỏ bằng sự thấy chân lý', 'DPH'), ('không cần dứt bỏ bằng sự thấy chân lý', '~DP'), ('cần dứt bỏ bằng sự thấy chân lý', 'DP'),
 ('không có gốc rễ nào cần dứt bỏ bằng sự tu tập', '~BPH'), ('có gốc rễ cần dứt bỏ bằng sự tu tập', 'BPH'), ('không cần dứt bỏ bằng sự tu tập', '~BP'), ('cần dứt bỏ bằng sự tu tập', 'BP'),
 ('làm điều kiện bằng điều kiện', 'LDK'), ('tùy thuộc vào', 'TT'), ('vật chất do tâm sinh ra', 'VTS'), ('có sự hoài nghi đi kèm', 'HNK'), ('có sự xao động đi kèm', 'XDK'), ('khoảnh khắc kết nối tái sinh', 'KTS'), ('nương tựa mạnh mẽ', 'NTM'), ('nương tựa vào', 'NTV'), ('sự hướng tâm', 'HT'), ('sự duy trì tâm', 'DT'), ('các yếu tố cơ bản', 'YTCB'), ('vật chất do nghiệp đã tạo sinh ra', 'VNT'), ('sự hân hoan', 'HH'), ('thuộc cõi không hình sắc', 'ARU'), ('thuộc cõi hình sắc', 'RU'), ('thuộc cõi dục lạc', 'KA'), ('sinh khởi', 'SK'), ('đối tượng', 'ĐT'), ('dẫn đến giải thoát', 'NIY'), ('không có ', '~')]
AP = [('nadassanena pahātabbahetuk', '~DPH'), ('dassanena pahātabbahetuk', 'DPH'), ('nadassanena pahātabb', '~DP'), ('dassanena pahātabb', 'DP'), ('nabhāvanāya pahātabbahetuk', '~BPH'), ('bhāvanāya pahātabbahetuk', 'BPH'), ('nabhāvanāya pahātabb', '~BP'), ('bhāvanāya pahātabb', 'BP'), ('paccayena paccayo', 'PP'), ('vicikicchāsahagat', 'VS'), ('uddhaccasahagat', 'US'), ('cittasamuṭṭhān', 'CS'), ('khandh', 'KH'), ('paṭicca', 'PC'), ('paṭisandhikkhaṇe', 'PKN'), ('pahātabb', 'PHT'), ('mahābhūt', 'MB'), ('uppajjati', 'UP')]
def ab(s, A):
    for a, b in A:
        s = s.replace(a, b).replace(a[0].upper() + a[1:], '^' + b)
    return s
a, b = int(sys.argv[1]), int(sys.argv[2])
last = None
for n in range(a, min(len(L), b)):
    p, (i, v) = L[n]
    print(('' if i == last else i + ' ') + ab(p, AP) + ' | ' + ab(v, AV)); last = i
