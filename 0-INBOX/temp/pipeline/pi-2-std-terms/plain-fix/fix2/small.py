"""Hindi pi-2 small fixes (2026-12-02), on the split chapters, every count checked:
 1. «तृष्णा से उपजी नौ धम्म» → «उपजे» (धम्म m pl; taṇhāmūlakā dhammā)
 2. the ^2-750 variant note: «तत्वों के विश्लेषण» → «धातुओं के विश्लेषण» (dhātuvibhaṅge = chapter 3, «धातुओं का विश्लेषण»)
 3. the «dha. sa.» cross-references in the variant notes: «धम्मसंगणी N» → «धम्मों की गणना N» (pi-1's Hindi title)"""
import re, sys, pathlib
CH = pathlib.Path(__file__).resolve().parents[6] / "AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters"
FIX = [("तृष्णा से उपजी नौ धम्म", "तृष्णा से उपजे नौ धम्म", 4),
       ("तत्वों के विश्लेषण में पाठभेद नहीं है", "धातुओं के विश्लेषण में पाठभेद नहीं है", 2),
       (r"धम्मसंगणी (?=\d)", "धम्मों की गणना ", 5)]
files = sorted(CH.glob("*.md")); text = {f: f.read_text(encoding="utf-8") for f in files}; bad = 0
for a, b, exp in FIX:
    n = 0
    for f in files:
        text[f], k = re.subn(a, b, text[f]); n += k
    print("OK " if n == exp else "BAD", n, exp, a); bad += n != exp
if "--write" in sys.argv and not bad:
    for f in files: f.write_text(text[f], encoding="utf-8", newline="")
    print("written")
