"""Hindi pi-2 notes (the user's answers, 2026-12-02):
 A. reading variants: only 7 stay पाठभेद (^2-165, ^2-175, ^2-354, ^2-754, ^2-861, ^2-893, ^2-971); the other 26 → वर्तनी-भेद
 B. «(अपना मानकर) » removed (10): an explanation added in translation; the Pāli has only upādinnaṃ (footnote proposed apart)
 C. ^2-187 «[पाठ में: anidassanaappaṭighā]» removed: a spelling slip rendered as meant
 D. the notes' references in Hindi: (सर्वत्र) → (सभी संस्करणों में), दीघनिकाय → दीघ निकाय, a. ni. / dī. ni. → अंगुत्तर / दीघ निकाय"""
import re, sys, pathlib
CH = pathlib.Path(__file__).resolve().parents[6] / "AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters"
KEEP = {"2-165", "2-175", "2-354", "2-754", "2-861", "2-893", "2-971"}
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
files = sorted(CH.glob("*.md")); text = {f: f.read_text(encoding="utf-8") for f in files}
cnt = {"A": 0, "keep": 0}
for f in files:
    t = text[f]; out = []; pos = 0
    for m in BID.finditer(t):
        seg = t[pos:m.end()]
        if m.group(1) in KEEP:
            cnt["keep"] += seg.count("[पाठभेद")
        else:
            cnt["A"] += seg.count("[पाठभेद"); seg = seg.replace("[पाठभेद", "[वर्तनी-भेद")
        out.append(seg); pos = m.end()
    text[f] = "".join(out) + t[pos:]
SUBS = [("B", "(अपना मानकर) ", "", 10), ("C", " [पाठ में: anidassanaappaṭighā]", "", 1),
        ("D", "(सर्वत्र)", "(सभी संस्करणों में)", 1), ("D", "दीघनिकाय देखें", "दीघ निकाय देखें", 2),
        ("D", "; a. ni. 6.16 pāḷiyā ṭīkā passitabbā", "; अंगुत्तर निकाय 6.16 की पालि की टीका देखनी चाहिए", 1),
        ("D", "; a. ni. 8.14", "; अंगुत्तर निकाय 8.14", 3), ("D", "; dī. ni. 3.305", "; दीघ निकाय 3.305", 1)]
bad = (cnt["A"] != 26) + (cnt["keep"] != 7)
print("A relabelled", cnt["A"], "/ 26; kept पाठभेद", cnt["keep"], "/ 7")
for k, a, b, exp in SUBS:
    n = sum(text[f].count(a) for f in files)
    for f in files: text[f] = text[f].replace(a, b)
    print("OK " if n == exp else "BAD", k, n, exp, a); bad += n != exp
if "--write" in sys.argv and not bad:
    for f in files: f.write_text(text[f], encoding="utf-8", newline="")
    print("written")
