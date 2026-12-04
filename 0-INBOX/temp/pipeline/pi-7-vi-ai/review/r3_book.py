import sys, re, os
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
PT = [r'chỗ dựa thuộc phần bên ngoài',
      r'(?:các|hai) yếu tố cơ bản thuộc phần bên ngoài',
      r'cho quả của nghiệp(?:, cho| và cho) sự (?:hướng|duy)',
      r'mà có không có', r'có phần cần dứt bỏ']
for p in PT:
    print('##', p)
    for f in sorted(os.listdir(V)):
        a = load(os.path.join(V, f))
        for k, (i, t) in enumerate(a):
            for m in re.finditer(p, t):
                j = next((a[q][0] for q in range(k, len(a)) if a[q][0]), None)
                print(f[:5], k, j, t[max(0, m.start() - 30):m.end() + 110])
