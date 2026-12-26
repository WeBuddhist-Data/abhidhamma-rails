"""translate the lines given on stdin and print them: tr.py < file"""
import sys; D='0-INBOX/temp/pipeline/pi-7-ru/'; sys.path[:0]=[D]
import ru7,lines7
for l in sys.stdin.read().split('\n'):
    if not l.strip(): continue
    m=[]; print('P',l); print('R',ru7.text(l,m)); [print('   MISS',x[1][:200]) for x in m]
