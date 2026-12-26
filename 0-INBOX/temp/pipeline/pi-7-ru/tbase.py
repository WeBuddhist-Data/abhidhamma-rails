import re,unicodedata
N=lambda s:unicodedata.normalize('NFC',s)
def load(f='D:/Work/OpenPecha/abhidhamma-rails/AI_translation/russian/pi-7-pali-russian-termbase-plain.md'):
    d={}
    for l in N(open(f,encoding='utf-8-sig').read()).replace('\r','').split('\n'):
        m=re.match(r'^([^:{]+): \{(.+)\}\s*$',l)
        if m: d[m[1]]=[x.rpartition(': ')[2] for x in re.split(r'; (?=[^;]+: )',m[2])]
    return d
TB=load()
