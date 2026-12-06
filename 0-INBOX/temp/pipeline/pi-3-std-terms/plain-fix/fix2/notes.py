"""Hindi pi-3 inline notes, DRAFT proposal (2026-12-05; pi-2's way, 2026-12-02), out-pi1-fn/ -> out-pi1-final/:
 A. reading variants: पाठभेद stays only where the reading differs in sense (^3-66, ^3-182 upādānapaccayā added; ^3-227
    dvevīsati for visayo; ^3-397 anupādiṇṇehi for anārammaṇehi); ^3-192 tiṃsavidhanti (an ending, same sense) and
    ^3-112 (the note repeats the text's own reading «na hetū ahetukā») → वर्तनी-भेद. The 5 वर्तनी-भेद stay.
 B. ^3-227 «, यानी “बाईस”» removed: a gloss added in translation; the Pāli note has only «dvevīsati (syā.)».
 C. the references in Hindi: «विभङ्ग के दो-दो वाले प्रश्न-भाग में भी» (vibha. dukapañhāpucchake) → «विस्तृत विश्लेषण के …»
    (pi-2's Hindi title, as pi-2 cites «धम्मों की गणना N» for dha. sa.).
usage: notes.py [--write]"""
import re, sys, shutil, pathlib
FIX = pathlib.Path(__file__).resolve().parents[1]
IN, OUT = FIX / "out-pi1-fn", FIX / "out-pi1-final"
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
# (kind, block, find, replace)
SUBS = [
    ("A", "3-192", "[पाठभेद (Pī.): tiṃsavidhanti]", "[वर्तनी-भेद (Pī.): tiṃsavidhanti]"),
    ("A", "3-112", "[पाठभेद (Syā., Ka.): na hetū ahetukā;", "[वर्तनी-भेद (Syā., Ka.): na hetū ahetukā;"),
    ("B", "3-227", "[पाठभेद (Syā.): dvevīsati, यानी “बाईस”]", "[पाठभेद (Syā.): dvevīsati]"),
    ("C", "3-112", "विभङ्ग के दो-दो वाले प्रश्न-भाग में भी]", "विस्तृत विश्लेषण के दो-दो वाले प्रश्न-भाग में भी]"),
]
files = sorted(IN.glob("*.md")); text = {f.name: f.read_text(encoding="utf-8") for f in files}
bad = 0
for kind, bid, a, b in SUBS:
    n = 0
    for name, t in text.items():
        out = []; pos = 0
        for m in BID.finditer(t):
            seg = t[pos:m.end()]
            if m.group(1) == bid and a in seg:
                n += seg.count(a); seg = seg.replace(a, b)
            out.append(seg); pos = m.end()
        text[name] = "".join(out) + t[pos:]
    print("OK " if n == 1 else "BAD", kind, "^" + bid, n, a[:60]); bad += n != 1
allt = "".join(text.values())
print("पाठभेद", allt.count("[पाठभेद"), "वर्तनी-भेद", allt.count("[वर्तनी-भेद"))
if "--write" in sys.argv and not bad:
    OUT.mkdir(exist_ok=True)
    for f in files:
        (OUT / f.name).write_text(text[f.name], encoding="utf-8", newline="")
    print("written", OUT)
