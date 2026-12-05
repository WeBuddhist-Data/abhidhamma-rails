import sys,re
sys.path.insert(0,r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r11_stat import load,CH
AB=[('không phải loại','~'),('hiện tượng','ht'),('Hiện tượng','Ht'),('không xác định về mặt đạo đức','kxđ'),('sinh khởi do điều kiện gốc rễ','sk-do-GR'),('Tùy thuộc vào','TTV'),('tùy thuộc vào','ttv'),('thấy được và có tính va chạm','T+V'),('làm điều kiện bằng điều kiện','LĐK'),('trường hợp điều kiện','TH'),('Trường hợp điều kiện','TH')]
for arg in sys.argv[1:]:
    c,r=arg.split(':'); a,b=(r.split('-')+[r])[:2]
    ch=[x for x in CH if x.startswith(c)][0]; p,v=load(ch)
    for i in range(int(a),int(b)+1):
        x=v[i]
        for s,t in AB: x=x.replace(s,t)
        print(c,i,p[i]); print('   ',x)
