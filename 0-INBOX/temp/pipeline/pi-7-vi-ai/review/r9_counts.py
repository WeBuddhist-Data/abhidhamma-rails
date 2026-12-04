import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
from r9_cat import COND
from collections import Counter
LOC = {'hetuyā':'hetu','ārammaṇe':'ārammaṇa','adhipatiyā':'adhipati','anantare':'anantara','samanantare':'samanantara','sahajāte':'sahajāta','aññamaññe':'aññamañña','nissaye':'nissaya','upanissaye':'upanissaya','purejāte':'purejāta','pacchājāte':'pacchājāta','āsevane':'āsevana','kamme':'kamma','vipāke':'vipāka','āhāre':'āhāra','indriye':'indriya','jhāne':'jhāna','magge':'magga','sampayutte':'sampayutta','vippayutte':'vippayutta','atthiyā':'atthi','natthiyā':'natthi','vigate':'vigata','avigate':'avigata'}
NUM = {'ekaṃ':'một','dve':'hai','tīṇi':'ba','cattāri':'bốn','pañca':'năm','cha':'sáu','satta':'bảy','aṭṭha':'tám','nava':'chín','dasa':'mười'}
def ploc(w):
    w = w.lower()
    if w in LOC: return 'trường hợp điều kiện ' + COND[LOC[w]]
    for pre in ('na', 'no'):
        if w.startswith(pre) and w[2:] in LOC: return 'trường hợp không do điều kiện ' + COND[LOC[w[2:]]]
def pc(w):
    w = w.lower()
    if w.endswith('paccayā'):
        b = w[:-7]
        if b in COND: return 'do điều kiện ' + COND[b]
        if b[:2] in ('na', 'no') and b[2:] in COND: return 'không do điều kiện ' + COND[b[2:]]
PT = re.compile(r'[a-zāīūṭḍṇḷñṅṃA-ZĀĪŪṬḌṆṢÑ]+|…')
conds = sorted(COND.values(), key=len, reverse=True)
ca = '|'.join(conds)
VT = re.compile(r'(?:[Tt]rường hợp )?(?:[Kk]hông )?(?:[Dd]o )?điều kiện (?:' + ca + r')|\bcó (?:một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\b(?! câu| hướng)|, (?:một|hai|ba)\b|…')
if __name__ == '__main__':
    n1 = 0; bad = 0
    for ch, i, n, p, v in pairs():
        if p.startswith('#') or 'paccayena paccayo' in p: continue
        p2 = re.sub(r'\([^()]*\)', '', p) if '-p' not in sys.argv else p
        v2 = re.sub(r'\([^()]*\)', '', v) if '-p' not in sys.argv else v
        e = []
        toks = PT.findall(p2.replace('…pe…', '…'))
        for t in toks:
            if t == '…': e.append('…'); continue
            x = ploc(t) or pc(t)
            if x: e.append(x)
            elif t.lower() in NUM: e.append('có ' + NUM[t.lower()])
        g = [x.lower() for x in VT.findall(v2)]
        g = [re.sub('^, ', 'có ', x) for x in g]
        n1 += 1
        if e != g:
            # ignore paccayā verb forms
            bad += 1; print(i, n, [x for x in e if x not in g] , '|', [x for x in g if x not in e], '|', len(e), len(g)); print('   P', p); print('   V', v)
    print(n1, bad)
