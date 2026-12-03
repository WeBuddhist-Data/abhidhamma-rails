"""Write the footnote list for approval (reading order): fn/footnote-list-hi.md"""
import re, subprocess, sys, pathlib
FN = pathlib.Path(__file__).resolve().parent
REPO = FN.parents[5]
out = subprocess.run([sys.executable, "-X", "utf8", str(FN / "place.py")], capture_output=True, text=True, encoding="utf-8").stdout
P1 = dict(re.findall(r"^\[\^f(\d+)\]: (.*)$", (REPO / "AI_translation/hindi/pi-1-hindi-plain.md").read_text(encoding="utf-8"), re.M))
NEW = {
 "प्रतिसम्भिदा": "प्रतिसम्भिदा: विश्लेषण करने वाला ज्ञान, चार प्रकार का: अर्थ का ज्ञान, धम्म का ज्ञान, उस अर्थ और धम्म की भाषा का ज्ञान (निरुक्ति) और इन ज्ञानों का ज्ञान (प्रतिभान)।",
 "स्मृतिप्रस्थान": "स्मृति को टिकाने के आधार; ऐसे चार हैं: शरीर, वेदना, चित्त और धम्म।",
 "प्रधान": "यहाँ “प्रधान” का अर्थ मुख्य नहीं, बल्कि पूरी शक्ति से किया गया प्रयास है।",
 "ऋद्धिपाद": "ऋद्धि, यानी सफलता या सिद्धि, का आधार; ऐसे चार हैं: चाह, वीर्य, चित्त और जाँच-परख।",
 "अनुपश्यना": "किसी चीज़ को बार-बार गौर से देखते रहना, जैसे शरीर को शरीर के रूप में देखना।",
 "अप्रमाण": "असीम भाव: मैत्री, करुणा, मुदिता और उपेक्षा, जिन्हें बिना किसी सीमा के सभी प्राणियों तक फैलाया जाता है।",
 "शिक्षापद": "प्रशिक्षण का नियम, जैसे प्राणियों की हत्या से दूर रहना।",
 "नैष्क्रम्य": "इन्द्रिय-सुखों से निकल जाना, यानी उनका त्याग।",
 "ससंस्कारिक": "किसी की प्रेरणा से या स्वयं को उकसाकर उत्पन्न होने वाला।",
 "अभिसंस्कार": "कम्म को रचने वाली चेतना।",
 "चेतोविमुक्ति": "चित्त की मुक्ति, यहाँ मैत्री, करुणा, मुदिता या उपेक्षा के द्वारा।",
}
P2 = {"78": "यहाँ “मात्सर्य” का अर्थ ईर्ष्या नहीं, बल्कि अपने निवास-स्थान, परिवार, लाभ, प्रशंसा या धम्म में दूसरों की भागीदारी न सह पाना है।"}
OPTIONAL = {"अभिसंस्कार", "चेतोविमुक्ति"}
MOVE = {"37": ("2-11", "ध्यान-अवस्था")}
ORDER = [p.stem for p in sorted((REPO / "AI_translation/pali/pi-2_split_chapters").glob("*.md"), key=lambda p: (int(p.stem.split("-")[0]) if p.stem[0].isdigit() else 0)) if p.stem not in ("frontmatter",)]
pos = {}
import collections
bl_order = []
for ch in ["preamble"] + [c for c in ORDER if c != "preamble"]:
    f = REPO / f"AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters/{ch}.md"
    bl_order += re.findall(r"\^([\w-]+)[ \t]*$", f.read_text(encoding="utf-8"), re.M)
idx = {b: i for i, b in enumerate(bl_order)}
rows = []
for line in out.splitlines():
    m = re.match(r"(p1-f(\d+)|NEW) (\S+)\s+\^(\S+)\s+(\S+)", line)
    if not m: continue
    n, term, bid, word = m.group(2), m.group(3).split("/")[0], m.group(4), m.group(5)
    if n in MOVE: bid, word = MOVE[n]
    if term == "प्रधान": word = "सम्यक प्रधान"
    text = P2.get(n) or (P1[n] if n else NEW[term])
    src = (f"pi-1 f{n}" + (" (pi-2 wording)" if n in P2 else "")) if n else ("NEW" + (" (optional)" if term in OPTIONAL else ""))
    rows.append((idx[bid], bid, word, src, text))
rows.sort()
md = ["# Hindi pi-2 footnotes, for approval (2026-12-02)", "",
      "Once in the book, at the first use in running text (never a heading), labels `[^fN]` in reading order, definitions at the end of the book.", "",
      "| # | block | marker after | source | note |", "|---|---|---|---|---|"]
for i, (_, bid, word, src, text) in enumerate(rows, 1):
    md.append(f"| f{i} | ^{bid} | {word} | {src} | {text} |")
md += ["", "Not placed: pi-1 f36 अपत्राप्य and f69 प्रत्यवेक्षण (the terms do not occur in pi-2); pi-1's dropped f82 stays dropped."]
(FN / "footnote-list-hi.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(len(rows), "notes;", sum(1 for r in rows if r[3].startswith("NEW")), "new")
