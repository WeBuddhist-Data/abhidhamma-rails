import re,unicodedata,collections
N=lambda s:unicodedata.normalize('NFC',s)
def tb(p):
    d={}
    for l in N(open(p,encoding='utf-8-sig').read()).replace('\r','').split('\n'):
        m=re.match(r'^([^:{]+): \{(.+)\}\s*$',l)
        if m: d.setdefault(m[1].strip().lower(),[]).extend(tuple(y.strip() for y in x.rpartition(': ')[::2]) for x in re.split(r'; (?=[^;]+: )',m[2]))
    return d
EN=tb('AI_translation/english/pi-7-pali-english-termbase-plain.md'); BN=tb('AI_translation/bengali/pi-7-pali-bengali-termbase-plain.md')
RU={n:tb(f'AI_translation/russian/pi-{n}-pali-russian-termbase-plain.md') for n in '123456'}
SRC={l.split('\t')[0]:l.split('\t') for l in N(open('0-INBOX/temp/pipeline/pi-7-bn/termbase-sources.tsv',encoding='utf-8').read()).replace('\r','').split('\n') if l}
