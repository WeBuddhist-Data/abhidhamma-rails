"""F1: the three checks over every chapter (runs the given scripts, prints only the failures and a count)."""
import concurrent.futures as cf
import pathlib
import subprocess
import sys

R = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails")
P = R / "AI_translation/pali/pi-7_split_chapters"
V = R / "AI_translation/vietnamese/pi-7-vietnamese-plain-rails_split_chapters"
PY = [sys.executable, "-I", "-X", "utf8", "-B"]


def one(f):
    out = []
    for cmd in ([str(R / "0-INBOX/temp/pipeline/check_chapter_ids.py"), str(P), str(V), f.name],
                [str(R / "0-INBOX/temp/pipeline/dashcheck.py"), str(P / f.name), str(V / f.name)],
                [str(R / "0-INBOX/temp/pipeline/pi-1-vi-ai/verify_rails_vi.py"), str(P / f.name), str(V / f.name)]):
        r = subprocess.run(PY + cmd, capture_output=True, text=True, encoding="utf-8", cwd=R)
        out.append((pathlib.Path(cmd[0]).name, r.returncode, (r.stdout + r.stderr).strip()))
    return f.name, out


fs = sorted(P.glob("[1-5]-*.md"))
with cf.ThreadPoolExecutor(1) as ex:               # one check at a time (RAM)
    res = list(ex.map(one, fs))
sample = res[1][1]
for n, rc, t in sample:
    print("sample", res[1][0], n, rc, t[-200:])
bad = 0
for name, out in res:
    for n, rc, t in out:
        tail = t.split("\n")[-1]
        if rc or "FAIL" in t or "mismatch" in t.lower() and "mismatches 0 []" not in t:
            bad += 1
            print("CHECK", name, n, rc, t[:400])
print(len(res), "chapters;", bad, "flags")
