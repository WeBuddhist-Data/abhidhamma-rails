"""pi-7 Phase B, last step: the pi-7 files in use are unchanged against HEAD (git hash-object of the working file vs the HEAD
blob). Paths: every tracked pi-7 file under AI_translation/{hindi,marathi,pali}/, the two 3-TRANSFORMATIONS/Translations/
{hi,mr}-…/ folders and 1-SOURCES/Text/pi-7.md. A file that fails to read (iCloud «mmap failed», timeout) is downloaded with
brctl and hashed again, up to 4 tries. usage (from anywhere): hashcheck7.py"""
import subprocess, pathlib, time, sys
REPO = pathlib.Path(__file__).resolve().parents[6]
SPECS = ["AI_translation/hindi", "AI_translation/marathi", "AI_translation/pali",
         "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma",
         "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma", "1-SOURCES/Text"]
git = lambda *a, **k: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, **k)
rows = []
for s in SPECS:
    out = git("ls-tree", "-r", "HEAD", "--", s + "/").stdout
    for l in out.splitlines():
        meta, p = l.split("\t", 1)
        if "/pi-7" in "/" + p.split("/", 2)[-1] or pathlib.PurePath(p).name.startswith("pi-7"):
            rows.append((p, meta.split()[2]))
rows = [(p, h) for p, h in rows if "pi-7" in p]
same, diff, fail, retried = 0, [], [], 0
for p, h in rows:
    for k in range(4):
        try:
            r = git("hash-object", "--", p, timeout=120)
        except subprocess.TimeoutExpired:
            r = subprocess.CompletedProcess([], 1, "", "timeout")
        if r.returncode == 0 and r.stdout.strip():
            break
        retried += 1
        subprocess.run(["brctl", "download", str(REPO / p)], capture_output=True); time.sleep(3 * (k + 1))
    if r.returncode != 0:
        fail.append((p, r.stderr.strip()[:120])); continue
    if r.stdout.strip() == h: same += 1
    else: diff.append(p)
print(f"pi-7 files tracked: {len(rows)}; SAME {same}; DIFF {len(diff)}; unreadable {len(fail)}; retries {retried}")
for p in diff: print("DIFF", p)
for p, e in fail: print("FAIL", p, e)
sys.exit(1 if diff or fail else 0)
