"""F2: line fingerprints of the rails before F2 (save) and the changed lines per chapter now (cmp).
usage: f2_count.py save | cmp [--ids]"""
import hashlib
import json
import pathlib
import re
import sys

V = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")
B = pathlib.Path(__file__).with_name("f2_base.json")


def prints(p):
    return [hashlib.md5(x.encode()).hexdigest()[:12] for x in p.read_text(encoding="utf-8").split("\n")]


now = {p.name: prints(p) for p in sorted(V.glob("*.md"))}
if sys.argv[1] == "save":
    assert not B.exists()
    B.write_text(json.dumps(now), encoding="utf-8", newline="\n")
else:
    old, tot = json.loads(B.read_text(encoding="utf-8")), 0
    for n, a in now.items():
        assert len(a) == len(old[n]), n
        d = [k for k, (x, y) in enumerate(zip(old[n], a)) if x != y]
        tot += len(d)
        if d:
            print(n[:4], len(d), end="; ")
            if "--ids" in sys.argv:
                ls = (V / n).read_text(encoding="utf-8").split("\n")
                ids = []
                for k in d:
                    j = k
                    while not re.search(r" \^\S+$", ls[j]):
                        j += 1
                    ids.append(re.search(r"\^\S+$", ls[j]).group(0))
                print(" ".join(dict.fromkeys(ids)))
    print("total", tot)
