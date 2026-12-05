"""F3: distinct first members of combined headings. console only"""
import re, pathlib, collections
V = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")
c = collections.defaultdict(set)
for p in sorted(V.glob("*.md")):
    for l in p.read_text(encoding="utf-8").split("\n"):
        if l.startswith("#"):
            t = re.sub(r" \^\S+$", "", l)
            m = re.match(r"#+ (?:[\d\- .]+)?\*?((?:Bộ|Thuật|Các bộ|Nhóm|Sáu|Ba)\b.*?) (cùng với|với) ((?:các )?(?:bộ|sáu|nhóm)\b.*)", t)
            if m: c[(m.group(1), m.group(2))].add(p.name[:4])
for (a, b), v in sorted(c.items()): print(a, "|", b, "|", " ".join(sorted(v)))
