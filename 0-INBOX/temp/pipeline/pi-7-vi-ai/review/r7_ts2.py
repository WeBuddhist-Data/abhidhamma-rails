import sys
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
# print-only tail / search of the reference translation between the two ids
t = open(R + '1-SOURCES/Translations/Vietnamese/vi-7-tinh_su.md', encoding='utf-8').read()
a = t.find('^7-32-239')
for m in re.finditer(re.escape(sys.argv[1]), t):
    x = m.start()
    pos = t.rfind('^7-32-', 0, x)
    if t.find('^7-32-1\n') <= x <= t.find('^7-33-1\n') or '^7-32-' in t[max(0, x - 6000):x]:
        print('..', t[max(0, x - int(sys.argv[2])):x + int(sys.argv[2])].replace('\n', ' / '))
        print()
