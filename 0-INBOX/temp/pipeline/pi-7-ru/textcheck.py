"""plain text checks of the Russian book"""
import re,glob,collections,sys
import os; O=os.environ.get('RU7_OUT','AI_translation/russian/pi-7-russian-plain-rails_split_chapters/')
P='AI_translation/pali/pi-7_split_chapters/'
C=collections.defaultdict(list); lat=collections.Counter()
T=[('ли',r'(?i)\bли\b'),('double word',r'\b([а-яё]{2,}) \1\b'),('double space','  '),('space before mark',r' [,.;?!)]'),('double comma',r',\s*,'),('comma+mark',r',[.;?!)…]'),('pua','[\ue000-\uf8ff\x02]'),('miss mark','[⟦⟧@#]_|⟦|⟧|@'),('colon end',r':$'),('double stop',r'(?<!\.)\.\.(?!\.)'),('no space after mark',r'[а-яё][,;.][А-Яа-яё]'),('brackets',None),('с с',r'(?i)\bс (?=с[бвгджзклмнпрстфхцчшщ])'),('в в',r'(?i)\bв (?=[вф][бвгджзклмнпрстфхцчшщ])')]
for f in sorted(glob.glob(O+'*.md')):
    for n,l in enumerate(open(f,encoding='utf-8').read().split('\n'),1):
        b=re.sub(r' \^[\w-]+$','',l)
        for k,r in T:
            if r:
                m=re.search(r,b)
                if m: C[k].append(f'{f[len(O):]}:{n} …{b[max(0,m.start()-40):m.end()+40]}')
            else:
                for a,z in('()','[]','«»'):
                    if b.count(a)!=b.count(z): C[k].append(f'{f[len(O):]}:{n} {a} {b[:60]}')
        for w in re.findall(r'[A-Za-zĀ-ž]+',re.sub(r'\[вариант[^\]]*\]|\[примечание[^\]]*\]','',b)): lat[w]+=1
for k,v in C.items(): print(k,len(v)); [print('   ',x) for x in v[:int(sys.argv[1]) if len(sys.argv)>1 else 3]]
print('latin',lat.most_common(20))
