import re, sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import pi, vi
from r8_uniq import ID
P = {
 'verbcho': r'cho [^,;.…]+, làm điều kiện bằng[^.;…]*',
 'mat': r'(?<!thích )(?<!lấy )(?<!rõ )mắt… (?:nhìn|chỗ)',
 'ntv': r', nương tựa vào[^,.;…]*',
 'thuctan': r'thức qua thân có[^,.;…]*',
 'ngoai': r'bên ngoài…',
 'ma': r' mà (?!có |bố|làm|sát|nuôi|chấp|với|thỏa|quán|hiện|các khối|sự|quan|nỗi|biết|nhìn|tước|phiền|yếu|sinh)[^,.;…]*',
 'thay': r', (?:nhìn thấy rõ|thỏa thích, vui thích) (?!mắt)[^,.;…]*',
 'nirodha': r'đang xuất khỏi sự chấm dứt',
 'khongvi': r'đi kèm dòng|thánh thánh|và và|là là|của của|cho cho',
 'comma': r', \(|\s,|,\.',
 'nhulai': r'Như Lai',
}
k = sys.argv[1]
for i, v in enumerate(vi):
    for m in re.finditer(P[k], v):
        print(ID[i], '|', v[max(0, m.start()-int(sys.argv[2])):m.end()+int(sys.argv[3])])
