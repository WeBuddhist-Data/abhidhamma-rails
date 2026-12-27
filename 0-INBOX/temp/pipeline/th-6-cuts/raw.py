import re,sys
t=open('1-SOURCES/Translations/Thai/th-6-thai_tipitaka.md',encoding='utf8').read().replace('\r\n','\n'); P=open('1-SOURCES/Text/pi-6.md',encoding='utf8').read().replace('\r\n','\n')
a=t.index(f'#^{sys.argv[1]}]]'); b=t.index(f'#^{sys.argv[2]}]]')
for l in re.sub(' ↩️','|',t[a:b]).split('\n'): print(l[:int(sys.argv[3])])
a=P.index(f' ^{sys.argv[1]}\n'); b=P.index(f' ^{sys.argv[2]}\n'); a=P.rindex('\n\n',0,a); print('=====')
for l in re.sub(' ↩️','|',P[a:b]).split('\n'): print(l[:int(sys.argv[3])])
