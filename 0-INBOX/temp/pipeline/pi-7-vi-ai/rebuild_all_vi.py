r"""Rebuild every pi-7 Vietnamese zero-shot file from its builder and compare with a snapshot.

usage (cwd anywhere; python -I -X utf8 -B):
  rebuild_all_vi.py snapshot NAME      copy the current outputs to harmonise\NAME\
  rebuild_all_vi.py build [ONLY ...]   run the builders (all, or only those whose N prefix is given, e.g. 3-01 4-02)
  rebuild_all_vi.py diff NAME          list files that differ from harmonise\NAME\ with the changed line numbers

Builders run in a fixed order: sample, 1-01A, 1-01B, 1-01C, join 1-01, then every other build_<N>_vi.py sorted.
Each builder runs in its own process with cwd = this folder; a builder that fails or runs over 20 minutes is reported.
Importing this file writes nothing.
"""
import pathlib, shutil, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
VP = ROOT / "AI_translation/vietnamese/pi-7-vietnamese-plain-zeroshot_split_chapters"
SNAP = HERE / "harmonise"
PY = [sys.executable, "-I", "-X", "utf8", "-B"]


def order():
    first = ["build_sample_vi.py", "build_1-01A_vi.py", "build_1-01B_vi.py", "build_1-01C_vi.py", "JOIN"]
    rest = sorted(p.name for p in HERE.glob("build_*_vi.py") if p.name not in first)
    return first + rest


def run_one(name):
    cmd = PY + [str(HERE / "split_parts_vi.py"), "join", "1-01-kusalattika"] if name == "JOIN" else PY + [str(HERE / name)]
    t = time.time()
    try:
        r = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True, encoding="utf-8", timeout=1200)
        ok = r.returncode == 0
        tail = (r.stdout + r.stderr).strip().splitlines()[-2:]
    except subprocess.TimeoutExpired:
        ok, tail = False, ["TIMEOUT"]
    print(f"{'ok ' if ok else 'FAIL'} {name} {time.time() - t:.0f}s {' | '.join(tail)[:200]}", flush=True)
    return ok


def build(only):
    bad = 0
    for n in order():
        if only and n not in ("JOIN",) and not any(n.startswith(f"build_{o}") for o in only):
            continue
        if only and n == "JOIN" and not any(o.startswith("1-01") for o in only):
            continue
        bad += not run_one(n)
    print("builders failed:", bad)


def snapshot(name):
    d = SNAP / name
    if d.exists():
        raise SystemExit(f"{d} exists")
    d.mkdir(parents=True)
    for p in VP.glob("*.md"):
        shutil.copy2(p, d / p.name)
    print("snapshot", d, len(list(d.glob('*.md'))), "files")


def diff(name):
    d = SNAP / name
    n = 0
    for p in sorted(VP.glob("*.md")):
        a = (d / p.name).read_text(encoding="utf-8").split("\n")
        b = p.read_text(encoding="utf-8").split("\n")
        ch = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
        if len(a) != len(b) or ch:
            n += 1
            print(p.name, "lines", len(a), "->", len(b), "changed", len(ch), ch[:15])
    print("files changed:", n)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    if a[0] == "snapshot":
        snapshot(a[1])
    elif a[0] == "build":
        build(a[1:])
    elif a[0] == "diff":
        diff(a[1])
    else:
        raise SystemExit(__doc__)
