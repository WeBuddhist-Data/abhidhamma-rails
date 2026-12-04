import re
R = r'D:\Work\OpenPecha\abhidhamma-rails\AI_translation'
v = open(R + r'\vietnamese\pi-1-vietnamese-plain.md', encoding='utf-8').read()
i = v.find('Những hiện tượng là phiền não')
for m in list(re.finditer(r'[^\n]*phiền não[^\n]*', v))[:3]: print(m.group()[:150])
for p in ('bị phiền não làm vẩn đục', 'là đối tượng của phiền não', 'cần dứt bỏ bằng sự thấy chân lý', 'có gốc rễ cần dứt bỏ bằng sự tu tập', 'không có gốc rễ', 'có sự hân hoan', 'có hạnh phúc đi kèm', 'thuộc cõi dục lạc', 'thuộc cõi không hình sắc', 'nằm trong các cõi tồn tại', 'dẫn đến giải thoát', 'cố định', 'còn có điều cao hơn', 'có xung đột', 'sự uể oải', 'sự xao động', 'sự không biết ghê sợ tội lỗi', 'xen giữa nhỏ', 'bộ đôi cuối', 'hiểu biết thông suốt về các hiện tượng', 'Mười điều là nền tảng của phiền não', 'có sự hướng tâm và sự'):
    m = list(re.finditer(p, v, re.I)); print(p, len(m), '|', v[max(0, m[0].start()-70):m[0].end()+50].replace('\n', ' ') if m else '')
v2 = open(R + r'\vietnamese\pi-2-vietnamese-plain.md', encoding='utf-8').read()
for p in ('hiểu biết thông suốt về [^.,;]{3,30}',):
    from collections import Counter
    print(Counter(x.group() for x in re.finditer(p, v2)).most_common(8))
