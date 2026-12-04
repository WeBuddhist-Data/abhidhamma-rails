"""Coordinator fix (time word before «…»).
  --snapshot : copy the current chapter files to rails\\timecomma-old\\ (python, under rails\\ only)
  (default)  : run each builder in order, diff against the snapshot; the only allowed change is
               «<time word>,…» → «<time word>…» (plus the capital where that leaves a sentence start);
               then the three verify checks.
usage: python -I -X utf8 -B recheck_timecomma_1-01.py [--snapshot]
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails")
RAILS = ROOT / "0-INBOX/temp/pipeline/pi-7-vi-ai/rails"
SNAP = RAILS / "timecomma-old"
OUT = ROOT / "AI_translation/vietnamese/pi-7-vietnamese-plain-rails_split_chapters"
PALI = ROOT / "AI_translation/pali/pi-7_split_chapters"
ORDER = ["1-02", "1-03", "1-04", "1-05"] + [f"2-{i:02d}" for i in range(1, 18)] + ["3-01", "3-02"]
TIMEW = ("khoảnh khắc kết nối tái sinh không có gốc rễ", "khoảnh khắc kết nối tái sinh", "khoảnh khắc nhập thai",
         "ở cõi không hình sắc")
PY = [sys.executable, "-I", "-X", "utf8", "-B"]


def fixed(line):
    for w in TIMEW:
        line = re.sub(re.escape(w) + r",…", lambda m: m.group(0)[:-2] + "…", line, flags=re.I)
    # a sentence start after the change takes a capital
    line = re.sub(r"(^|[.?] )(" + "|".join(re.escape(w) for w in TIMEW) + ")",
                  lambda m: m.group(1) + m.group(2)[0].upper() + m.group(2)[1:], line, flags=re.I)
    return line


def run(args):
    r = subprocess.run(PY + args, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout + r.stderr).strip()


def chapter(n):
    ch = sorted(OUT.glob(f"{n}-*.md"))
    return ch[0] if len(ch) == 1 else None


if len(sys.argv) > 1 and sys.argv[1] == "--snapshot":
    SNAP.mkdir(exist_ok=True)
    for n in ORDER:
        ch = chapter(n)
        (SNAP / ch.name).write_text(ch.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    print("snapshot", len(ORDER), "chapters")
    sys.exit(0)

for n in ORDER:
    b, ch = RAILS / f"build_rails_{n}_vi.py", chapter(n)
    old = (SNAP / ch.name).read_text(encoding="utf-8")
    rc, log = run([str(b)])
    if rc:
        print(n, "BUILD FAILED:", log[-600:])
        sys.exit(1)
    new = ch.read_text(encoding="utf-8")
    ol, nl = old.split("\n"), new.split("\n")
    if len(ol) != len(nl):
        print(n, "LINE COUNT CHANGED", len(ol), len(nl))
        sys.exit(1)
    changed = [k for k, (a, c) in enumerate(zip(ol, nl)) if a != c]
    other = [k for k in changed if fixed(ol[k]) != fixed(nl[k]) or fixed(ol[k]) != nl[k]]
    checks = []
    for args in ([str(ROOT / "0-INBOX/temp/pipeline/check_chapter_ids.py"), str(PALI), str(OUT), ch.name],
                 [str(ROOT / "0-INBOX/temp/pipeline/dashcheck.py"), str(PALI / ch.name), str(ch)],
                 [str(ROOT / "0-INBOX/temp/pipeline/pi-1-vi-ai/verify_rails_vi.py"), str(PALI / ch.name), str(ch)]):
        rc2, log2 = run(args)
        last = log2.splitlines()[-1] if log2 else f"rc {rc2}"
        ok = (rc2 == 0 and ("OK" in last or "mismatches 0 []" in last))
        checks.append("ok" if ok else "FAIL: " + last[:150])
    print(f"{n}: {len(changed)} lines changed, other diffs {len(other)}, checks {' / '.join(checks)}")
    for k in other[:3]:
        a, c = fixed(ol[k]), nl[k]
        i = next((j for j in range(min(len(a), len(c))) if a[j] != c[j]), min(len(a), len(c)))
        print("   OTHER line", k + 1, "\n   old(fixed):", a[max(0, i - 80):i + 60], "\n   new:       ", c[max(0, i - 80):i + 60])
    if other:
        sys.exit(1)
