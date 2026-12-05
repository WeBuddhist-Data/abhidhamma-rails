"""F1: where a narrative verb stands after a cut object list: «<Object>… nhìn thấy rõ / lấy / thỏa thích / nương tựa vào …».
usage: f1_verb.py FROM TO [verb-regex] [N] [--src]"""
import pathlib
import re
import sys

P = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\pali\pi-7_split_chapters")
V = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")
fr, to = sys.argv[1:3]
verb = sys.argv[3] if len(sys.argv) > 3 else "nhìn thấy rõ|lấy|thỏa thích|quán xét|nương tựa vào"
n = int(sys.argv[4]) if len(sys.argv) > 4 else 20
OBJ = (r"mắt|tai|mũi|lưỡi|thân|chỗ dựa|các hình sắc|các âm thanh|các mùi|các vị|các vật xúc chạm|tầng thiền|con đường|thành quả|"
       r"Niết-bàn|sự tham đắm|quan điểm|sự hoài nghi|sự xao động|nỗi buồn|niềm tin|giới hạnh|trí tuệ|các khối|điều thiện|"
       r"sự dễ chịu nơi thân|sự khó chịu nơi thân|chỗ ở|thời tiết|thức ăn")
rx = re.compile(rf"(?:^|[.;–,:] |\] )((?:{OBJ})(?: [^.;–,]{{0,160}}?)?… (?:[^.;–,]{{0,200}}?… )?(?:{verb}) )", re.I)


def lines(path):
    return [x for x in path.read_text(encoding="utf-8").split("\n") if x.strip()]


c, per = 0, {}
for f in sorted(P.glob("*.md")):
    if f.name[0] == "p" or not (fr <= f.name[:4] <= to):
        continue
    ps, vs = lines(f), lines(V / f.name)
    nxt = [None] * len(ps)
    last = "?"
    for k in range(len(ps) - 1, -1, -1):
        m = re.search(r" (\^\S+)$", ps[k])
        last = m.group(1) if m else last
        nxt[k] = last
    for k, (p, v) in enumerate(zip(ps, vs)):
        for m in rx.finditer(v):
            c += 1
            per[f.name[:4]] = per.get(f.name[:4], 0) + 1
            if c <= n:
                print(f.name[:4], nxt[k], "V", v[m.start():m.end() + 40])
                a = re.search(r"(cakkhuṃ|sotaṃ|jhān|magg|vatthuṃ|saddhaṃ|sīlaṃ|senāsanaṃ).{0,150}", p)
                if "--src" in sys.argv:
                    print("    P", p[:400])
                elif a:
                    print("    P", a.group(0))
print(c, per)
