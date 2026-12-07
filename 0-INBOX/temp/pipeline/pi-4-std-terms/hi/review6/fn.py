import sys,re
sys.path.insert(0,'.')
import blk
T={'परामर्श':r'परामर्श','औद्धत्य':r'औद्धत्य','मात्सर्य':r'मात्सर्य','शैक्ष':r'(?<![ऀ-ॿ])अ?शैक्ष','प्रतिपदा':r'प्रतिपदा','काम':r'(?<![ऀ-ॿ])काम(?!ावचर|ना|ुक)','प्रज्ञप्ति':r'प्रज्ञप्ति','कायसाक्षी':r'कायसाक्षी'}
L=blk.load('hi')
seen={}
for f,i,t in L:
    if i.endswith('-0') or i in('0','T-1'): continue
    for k,rx in T.items():
        for m in re.finditer(rx,t):
            key=(f,k)
            after=t[m.end():m.end()+30]
            mk=re.match(r'[ऀ-ॿ]*(\s*\([^)]*\))?\[\^\d+\]',after)
            if key not in seen:
                seen[key]=1
                print(f[:2],k,'FIRST',i,'marker' if mk else 'NO-MARK','|',t[max(0,m.start()-30):m.end()+40].replace('\n',' '))
            elif mk: print(f[:2],k,'EXTRA-MARK',i)
