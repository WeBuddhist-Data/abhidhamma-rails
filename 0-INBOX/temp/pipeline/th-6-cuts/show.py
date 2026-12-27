import re,sys
W='0-INBOX/temp/pipeline/th-6-cuts/'; s=open(W+'sub.md',encoding='utf8').read(); P={m[2]:m[1] for m in re.finditer(r'(?s)(?:^|\n\n)([^\n#!].*?) \^(6-[\w-]+)(?=\n\n)',open('1-SOURCES/Text/pi-6-subtitle.md',encoding='utf8').read().replace('\r\n','\n'))}
ps=s.replace('\r\n','\n').split('\n\n')
def show(b):
    for k,q in enumerate(ps):
        m=re.search(r' \^([\d-]+)([a-z]*)$',q)
        if m and m[1]==b and not q.startswith(('!','#')):
            l=re.findall(r'\^([\w-]+)\]\]',ps[k-1]) if ps[k-1].startswith('![[') else ['(as before)']
            print(m[2] or '-','<',' '.join(x[len(b):] or x for x in l),'>',' / '.join(P.get(x,'?').replace('\n',' // ') for x in l)[:190]); print('      ',q[:m.start()].replace("\n"," // ")[:230])
for b in sys.argv[1:]: print('=====',b); show(b)
