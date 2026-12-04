"""F3: the rails before F3 (save, full lines) and the changed lines per chapter now (cmp).
usage: f3_count.py save | cmp [--ids] [--show RE] [--ch 4-02,...]"""
import json
import pathlib
import re
import sys

V = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")
B = pathlib.Path(__file__).with_name("f3_base.json")
PI = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\pali\pi-7_split_chapters")
sys.stdout.reconfigure(encoding="utf-8")
now = {p.name: p.read_text(encoding="utf-8").split("\n") for p in sorted(V.glob("*.md"))}
if sys.argv[1] == "save":
    assert not B.exists()
    B.write_text(json.dumps(now, ensure_ascii=False), encoding="utf-8", newline="\n")
else:
    show = sys.argv[sys.argv.index("--show") + 1] if "--show" in sys.argv else None
    chs = sys.argv[sys.argv.index("--ch") + 1].split(",") if "--ch" in sys.argv else None
    old, tot = json.loads(B.read_text(encoding="utf-8")), 0
    for n, a in now.items():
        if chs and n[:4] not in chs:
            continue
        assert len(a) == len(old[n]), n
        d = [k for k, (x, y) in enumerate(zip(old[n], a)) if x != y]
        tot += len(d)
        if not d:
            continue
        print(n[:4], len(d), end="; ")
        pl = None
        ids = []
        for k in d:
            j = k
            while not re.search(r" \^\S+$", a[j]):
                j += 1
            ids.append(re.search(r"\^\S+$", a[j]).group(0))
            if show and (re.search(show, old[n][k]) or re.search(show, a[k]) or re.search(show, ids[-1])):
                pl = pl or (PI / n).read_text(encoding="utf-8").split("\n")
                print("\n ", ids[-1], "\n  P", pl[k] if len(pl) == len(a) else "?", "\n  OLD", old[n][k], "\n  NEW", a[k])
        if "--ids" in sys.argv:
            print(" ".join(dict.fromkeys(ids)))
    print("total", tot)
