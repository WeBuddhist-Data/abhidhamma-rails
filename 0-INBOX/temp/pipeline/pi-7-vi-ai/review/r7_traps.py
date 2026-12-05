import sys
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
P = pairs()


def show(name, f, n=60, w=70):
    hits = []
    for i, p, v in P:
        m = f(p, v)
        if m:
            hits.append((nat(i), m))
    print('##', name, len(hits))
    d = {}
    for i, m in hits:
        d.setdefault(m if isinstance(m, str) else m.group(0)[:w], []).append(i)
    for k, ids in d.items():
        print('   ', k, '::', ', '.join(ids))


show('t6 verb after', lambda p, v: re.search(r'(?:[^.;–]{0,60}…|, )\s?nhìn thấy rõ [^.;–]{0,50}', v) if re.search(r'(?:^|[–;.,]) (?:mắt|các hình sắc|các|thân)[^;.–]*… ?(?:[^;.–]*)nhìn thấy rõ', v) else None, w=110)
show('t6 verb-first', lambda p, v: re.search(r'nhìn thấy rõ (mắt|các hình sắc)[^;.–]{0,30}', v, re.I))
show('t6 upanissaya', lambda p, v: re.search(r'[^;.–]{0,60}, nương tựa vào[^;.–]{0,40}', v))
show('t6 garu', lambda p, v: re.search(r'(?:[–;] )?mắt… lấy[^;.–]{0,40}', v))
show('t2', lambda p, v: re.search(r'cho quả của nghiệp, cho[^;.–(]{0,60}', v))
show('t8', lambda p, v: re.search(r'(?:một khối|các khối)[^;.…]{0,30}có thức qua thân đi kèm… (?:có|là|do|không|vừa|gắn|cùng|thuộc|[a-zđ])[^;.…]{0,50}', v), w=120)
show('t1', lambda p, v: re.search(r'hai yếu tố cơ bản thuộc phần bên ngoài[^;…]{0,60}', v))
show('bahi', lambda p, v: re.search(r'.{0,30}do dưỡng chất sinh ra.{0,60}', v) if 'samuṭṭhān' in p and 'āhārasam' in p else None, w=130)
show('co hai', lambda p, v: 'có hai…' in v and not re.search('dve(pi)? pañh|kātabb', p) and p[-160:])
show('verb last', lambda p, v: re.search(r'cho [^…;.–]*, làm điều kiện bằng điều kiện[^…;.–]{0,40}', v) if re.search(r', cho [^…;.–]*, làm điều kiện|cho [^;.–…]*\. cho|, làm điều kiện bằng điều kiện đối tượng cho sự hướng', v) else None)
show('lowercase after period', lambda p, v: re.search(r'.{0,20}\. [a-zđ].{0,20}', v))
show('huong di', lambda p, v: re.search(r'hướng đi[^,.)]{0,30}', v))
show('purejatam no dash', lambda p, v: re.search(r'Sinh trước, .{0,30}', v))
show('dve khandha ca -> no va', lambda p, v: None)
show('cakka', lambda p, v: re.search(r'.{0,20}vòng xoay.{0,10}', v))
show('ca stacked', lambda p, v: re.search(r'và [^,.;–…]{3,40} và [^,.;–…]{3,40} làm điều kiện bằng', v) if len(v) < 0 else None)
