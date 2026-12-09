"""pi-7 titles check (brief step 5; replaces the pi-6 titles_check.py, which checks yamaka titles): every tika / duka title of the anuloma part (chapters 1-01 … 4-01) in canonical order,
next to pi-1's mātikā entry of the same number (^1-M1-n, ^1-M2-n), for the reader. usage: titles_check7.py [DIR_HI DIR_MR OUT]  (default: the two out-pi1/ and ../titles-check.txt; the words of a title
missing from pi-1's entry go to ../titles-check.miss.txt). Also prints the book title ^7-0 and the closing line ^7-74-92."""
import re, sys, pathlib, unicodedata
R = pathlib.Path("/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails")
nfc = lambda s: unicodedata.normalize("NFC", s)
def blocks(files):
    d = {}
    for f in files:
        t = f.read_text(encoding="utf-8")
        for m in re.finditer(r"(?ms)(?:\A|\n\n)((?:(?!\n\n).)*?)\s*\^([0-9A-Za-z-]+)[ \t]*$", t):
            d.setdefault(m.group(2), nfc(re.sub(r"\s+", " ", m.group(1)).strip()))
    return d
import os
HERE = pathlib.Path(__file__).resolve().parent
if len(sys.argv) < 4:
    sys.argv[1:] = [str(HERE / "out-pi1"), str(HERE.parent / "plain-fix-mr/out-pi1"), str(HERE.parent / "titles-check.txt")]
pa = pathlib.Path(os.environ.get("PI7_DEV", "")) / "pi-7.md"
if not pa.exists():
    pa = R / "1-SOURCES/Text/pi-7.md"
P = blocks([pa]); order = list(P)
hi, mr = blocks(sorted(pathlib.Path(sys.argv[1]).glob("*.md"))), blocks(sorted(pathlib.Path(sys.argv[2]).glob("*.md")))
m1 = {lg: blocks([R / f"AI_translation/{n}/pi-1-{n}-plain-rails_split_chapters/1-matika.md"]) for lg, n in (("hi", "hindi"), ("mr", "marathi"))}
p1 = blocks([R / "1-SOURCES/Text/pi-1.md"])
seen = []; out = []
for i in order:
    t = P[i]
    m = re.match(r"#+ ([^*]*?(?:ttik|duk)aṃ)$", t)
    if not m or m.group(1) in [s for s, _ in seen]:
        continue
    if not re.match(r"7-[123]-", i) and not i.startswith("7-4-1"):
        continue
    seen.append((m.group(1), i))
tk = [x for x in seen if x[0].endswith("ttikaṃ")]; dk = [x for x in seen if x[0].endswith("dukaṃ") and x[0] not in ("Cūḷantaradukaṃ", "Mahantaradukaṃ", "Piṭṭhidukaṃ")]
# pi-1 numbers: the Paṭṭhāna has no ogha / yoga gocchaka of its own (pi-1 ^1-M2-32 … 43)
DN = [n + 1 if n < 31 else n + 13 for n in range(len(dk))]
out.append(f"tikas {len(tk)}, dukas {len(dk)}")
for kind, lst, pre in (("tika", tk, "1-M1-"), ("duka", dk, "1-M2-")):
    for n, (s, i) in enumerate(lst, 1):
        if kind == "duka": n = DN[n - 1]
        k = pre + str(n)
        out.append(f"\n[{kind} {n}] {s}  ^{i}  | pi-1 ^{k}: {p1.get(k, '?')[:90]}")
        out.append(f"  hi pi-7: {hi.get(i, '?')}\n  hi pi-1: {m1['hi'].get(k, '?')[:160]}")
        out.append(f"  mr pi-7: {mr.get(i, '?')}\n  mr pi-1: {m1['mr'].get(k, '?')[:160]}")
pathlib.Path(sys.argv[3]).write_text("\n".join(out) + "\n", encoding="utf-8")
print(out[0])
# word check: words of the pi-7 title (generic words dropped) with no word of the same first 3 letters in pi-1's entry
GEN = {"hi": set("वाला वाले वाली तीन दो का की के वर्गीकरण धम्मों धम्म और से".split()),
       "mr": set("इत्यादींचा धम्मांचा तिहेरी दुहेरी गट व आणि पण स्वतः असलेल्या धम्मांच्या".split())}
miss = []
for kind, lst, pre in (("tika", tk, "1-M1-"), ("duka", dk, "1-M2-")):
    for n, (s, i) in enumerate(lst, 1):
        if kind == "duka": n = DN[n - 1]
        k = pre + str(n)
        for lg, d in (("hi", hi), ("mr", mr)):
            ref = re.sub(r"\[[^\]]*\]", "", m1[lg].get(k, ""))
            rw = set(w[:3] for w in re.findall(r"[ऀ-ॿ]+", ref))
            bad = [w for w in re.findall(r"[ऀ-ॿ]+", re.sub(r"^#+ ", "", d.get(i, ""))) if w not in GEN[lg] and w[:3] not in rw]
            if bad:
                miss.append(f"{lg} {kind} {n} {s}: {' '.join(bad)} | pi-7 «{d.get(i, '')[7:]}» | pi-1 «{ref[:120]}»")
pathlib.Path(sys.argv[3]).with_suffix(".miss.txt").write_text("\n".join(miss) + "\n", encoding="utf-8")
print(len(miss), "title words not in pi-1's entry")
print("book title ^7-0:", hi.get("7-0"), "|", mr.get("7-0"), "| closing ^7-74-92:", hi.get("7-74-92", "")[-40:], "|", mr.get("7-74-92", "")[-40:])
