import re, sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import vi
from r8_uniq import ID
for name, rx in (('truth/tu tap + si me', r'khối (?:không )?có gốc rễ (?:nào )?cần dứt bỏ bằng (?:sự thấy chân lý|sự tu tập) và sự si mê'),
                 ('phien nao', r'khối (?:bị phiền não làm vẩn đục nhưng )?không phải là phiền não(?: và|,) (?:các phiền não|phiền não|sự tham lam)'),
                 ('A', r'khối không có sự (?:hướng tâm|hân hoan) và sự (?:hướng tâm|hân hoan)')):
    d = collections.OrderedDict()
    n = 0
    for i, v in enumerate(vi):
        for m in re.finditer(rx, v): d[ID[i]] = 1; n += 1
    print(name, n, ' '.join(d))
