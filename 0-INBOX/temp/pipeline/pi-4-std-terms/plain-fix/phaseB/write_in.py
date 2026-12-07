"""Phase B, step 1 (pi-4, 2026-12-06): into ../../plain-out/ (repo-relative layout), never over the files in use:
the chapters (= out-pi1-final/), the termbase draft as both termbases (AI_translation and the track folder), the frontmatter
fm-<lg>.yaml (HEAD's book fm, termbase_approved 2026-12-06, a «revised» line) and the book rebuilt with
../../../merge_rails.py (title unchanged). usage: write_in.py hi|mr"""
import sys, re, shutil, subprocess, pathlib
HERE = pathlib.Path(__file__).resolve().parent
B = HERE.parents[1]; REPO = B.parents[3]; PO = B / "plain-out"
lg = sys.argv[1]; L = {"hi": "hindi", "mr": "marathi"}[lg]
T = {"hi": "hi-Contemporary-Hindi-Abhidhamma", "mr": "mr-Contemporary-Marathi-Abhidhamma"}[lg]
FIX = B / ("plain-fix" if lg == "hi" else "plain-fix-mr")
REV = {
 "hi": "2026-12-06: in line with pi-1, pi-2 and pi-3 (plain profile; the standard-terms version of 2026-12-05 was not used): "
       "re-run from the plain text with pi-1's renderings (pi-2's, then pi-3's where pi-1 lacks the term), counted against the "
       "Pāli; the meaning fixes of the review; the mātikā lists and titles as pi-1 / pi-3; termbase in line with the text (2144 "
       "entries); 57 footnotes for first-time readers, once in the book at the first use, labelled [^fN], definitions at the "
       "end; 15 reading variants stay पाठभेद, 78 become वर्तनी-भेद; references in Hindi; glosses added in translation removed; "
       "scripts and logs in 0-INBOX/temp/pipeline/pi-4-std-terms/plain-fix/",
 "mr": "2026-12-06: in line with pi-1, pi-2 and pi-3 (plain profile; the standard-terms version of 2026-12-05 was not used): "
       "re-run from the plain text with pi-1's renderings (pi-2's, then pi-3's where pi-1 lacks the term), counted against the "
       "Pāli; the meaning fixes of the review; the mātikā lists and titles as pi-2 / pi-3; termbase in line with the text (2144 "
       "entries); 54 footnotes for first-time readers, once in the book at the first use, labelled [^fN], definitions at the "
       "end; 15 reading variants stay पाठभेद, 78 become लेखनभेद; references in Marathi; scripts and logs in "
       "0-INBOX/temp/pipeline/pi-4-std-terms/plain-fix-mr/",
}[lg]
# chapters
dst = PO / f"AI_translation/{L}/pi-4-{L}-plain-rails_split_chapters"
if dst.exists(): shutil.rmtree(dst)
shutil.copytree(FIX / "out-pi1-final", dst)
# termbases
tb = FIX / f"tb-draft-{lg}.md"
for d in (PO / f"AI_translation/{L}", PO / f"3-TRANSFORMATIONS/Translations/{T}"):
    d.mkdir(parents=True, exist_ok=True); shutil.copyfile(tb, d / f"pi-4-pali-{L}-termbase-plain.md")
# frontmatter from HEAD's book
book = (REPO / f"AI_translation/{L}/pi-4-{L}-plain.md").read_text(encoding="utf-8")
fm = book.split("\n---\n", 1)[0] + "\n---\n"
fm = re.sub(r"(?m)^termbase_approved: .*$", "termbase_approved: 2026-12-06", fm)
assert "\nrevised:" not in fm
fm = fm.replace("\nstatus: ", f'\nrevised: "{REV}"\nstatus: ', 1)
(FIX / f"fm-{lg}.yaml").write_text(fm, encoding="utf-8")
out = PO / f"AI_translation/{L}/pi-4-{L}-plain.md"
r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(B.parent / "merge_rails.py"), str(REPO / "AI_translation/pali/pi-4_split_chapters"),
                    str(dst), str(FIX / f"fm-{lg}.yaml"), str(out)], capture_output=True, text=True)
print(r.stdout[-1500:], r.stderr[-800:])
