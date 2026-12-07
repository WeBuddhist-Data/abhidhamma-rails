"""Phase B, step 1 (pi-5, 2026-12-07; copied from ../../../pi-4-std-terms/plain-fix/phaseB/write_in.py and adapted): into
../../plain-out/ (repo-relative layout), never over the files in use: the chapters (= out-pi1-final/), the termbase draft as
both termbases (AI_translation and the track folder), the frontmatter fm-<lg>.yaml (HEAD's book fm, termbase_approved
2026-12-07, a «revised» line) and the book rebuilt with ../../../merge_rails.py (title unchanged). The Pāli split from
$PI5_PA (the checked scratch copy of HEAD; the repo copy is iCloud-dataless). usage: write_in.py hi|mr"""
import os, sys, re, shutil, subprocess, pathlib
HERE = pathlib.Path(__file__).resolve().parent
B = HERE.parents[1]; REPO = B.parents[3]; PO = B / "plain-out"
lg = sys.argv[1]; L = {"hi": "hindi", "mr": "marathi"}[lg]
T = {"hi": "hi-Contemporary-Hindi-Abhidhamma", "mr": "mr-Contemporary-Marathi-Abhidhamma"}[lg]
FIX = B / ("plain-fix" if lg == "hi" else "plain-fix-mr")
PA = pathlib.Path(os.environ.get("PI5_PA", REPO / "AI_translation/pali/pi-5_split_chapters"))
REV = {
 "hi": "2026-12-07: in line with pi-1 to pi-4 (plain profile): re-run from the plain text with pi-1's renderings (pi-2's, "
       "pi-3's, then pi-4's where pi-1 lacks the term), Pāli-anchored and counted against the Pāli; the person and path terms "
       "as pi-4; termbase in line with the text; 73 footnotes for first-time readers, once in the book at the first use, "
       "labelled [^fN], definitions at the end; 92 reading variants stay पाठभेद, 101 become वर्तनी-भेद, one note form, the "
       "commentaries named अट्ठकथा / टीका; scripts and logs in 0-INBOX/temp/pipeline/pi-5-plain/plain-fix/",
 "mr": "2026-12-07: in line with pi-1 to pi-4 (plain profile): re-run from the plain text with pi-1's renderings (pi-2's, "
       "pi-3's, then pi-4's where pi-1 lacks the term), Pāli-anchored and counted against the Pāli; the person and path terms "
       "as pi-4; termbase in line with the text; 72 footnotes for first-time readers, once in the book at the first use, "
       "labelled [^fN], definitions at the end; 92 reading variants stay पाठभेद, 101 become लेखनभेद, one note form; scripts "
       "and logs in 0-INBOX/temp/pipeline/pi-5-plain/plain-fix-mr/",
}[lg]
dst = PO / f"AI_translation/{L}/pi-5-{L}-plain-rails_split_chapters"
if dst.exists(): shutil.rmtree(dst)
shutil.copytree(FIX / "out-pi1-final", dst)
tb = FIX / f"tb-draft-{lg}.md"
for d in (PO / f"AI_translation/{L}", PO / f"3-TRANSFORMATIONS/Translations/{T}"):
    d.mkdir(parents=True, exist_ok=True); shutil.copyfile(tb, d / f"pi-5-pali-{L}-termbase-plain.md")
book = (REPO / f"AI_translation/{L}/pi-5-{L}-plain.md").read_text(encoding="utf-8")
fm = book.split("\n---\n", 1)[0] + "\n---\n"
fm = re.sub(r"(?m)^termbase_approved: .*$", "termbase_approved: 2026-12-07", fm)
assert "\nrevised:" not in fm
fm = fm.replace("\nstatus: ", f'\nrevised: "{REV}"\nstatus: ', 1)
(FIX / f"fm-{lg}.yaml").write_text(fm, encoding="utf-8")
out = PO / f"AI_translation/{L}/pi-5-{L}-plain.md"
r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(B.parent / "merge_rails.py"), str(PA), str(dst),
                    str(FIX / f"fm-{lg}.yaml"), str(out)], capture_output=True, text=True)
print(r.stdout[-1500:], r.stderr[-800:])
