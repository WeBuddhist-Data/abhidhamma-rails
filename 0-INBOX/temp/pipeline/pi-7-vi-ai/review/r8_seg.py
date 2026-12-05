import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import pi, vi
from r8_uniq import ID
w = set(sys.argv[1:])
for i in range(len(pi)):
    if ID[i] in w and not pi[i].startswith('#'): print(ID[i], 'P', pi[i], '\n   V', vi[i])
