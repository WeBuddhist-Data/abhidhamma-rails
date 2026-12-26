"""Build and check pi-7 English chapters from frames_en.py.

python -I -X utf8 -B book.py todo 1-02        lines frames_en.line() cannot translate yet, grouped by reason
python -I -X utf8 -B book.py build 1-02 1-03  write the chapters (stops if a line is not covered)
python -I -X utf8 -B book.py check            rebuild every finished chapter in memory: any difference from its file,
                                              and any Pāli line that has two different English lines in the book
A chapter is named by the start of its file name (1-02 = 1-02-vedanattika.md).
"""
import collections
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import frames_en as F  # noqa: E402

ROOT = HERE.parents[4]
PALI = ROOT / "AI_translation/pali/pi-7_split_chapters"
ENG = ROOT / "AI_translation/english/pi-7-english-plain-rails_split_chapters"
END = re.compile(r" (\^[0-9A-Za-z-]+)\s*$")


def chapter(stem):
    hit = [p for p in PALI.glob("*.md") if p.stem == stem or p.stem.startswith(stem + "-")]
    if len(hit) != 1:
        sys.exit(f"{stem}: {len(hit)} chapters match")
    return hit[0]


def lines(path):
    """(Pāli line without its ID, ' ^id' or '') for every line that is not blank."""
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        if raw.strip():
            raw = raw.replace("↩️", "").rstrip()
            m = END.search(raw)
            yield (raw[: m.start()] if m else raw), (" " + m[1] if m else "")


def render(path):
    out, buf = [], []
    for pali, i in lines(path):
        buf.append(F.line(pali) + i)
        if i:
            out.append("\n".join(buf))
            buf = []
    return "\n\n".join(out) + "\n"


cmd, args = sys.argv[1], sys.argv[2:]
if cmd == "todo":
    for a in args:
        bad, n = collections.OrderedDict(), 0
        for pali, i in lines(chapter(a)):
            n += 1
            try:
                F.line(pali)
            except Exception as e:  # noqa: BLE001
                bad.setdefault(str(e)[:150], []).append(pali)
        print(f"{chapter(a).name}: {n} lines, {sum(map(len, bad.values()))} not covered, {len(bad)} reasons")
        for k, v in sorted(bad.items(), key=lambda z: -len(z[1]))[:60]:
            print(f"  {len(v)}x {k}")
elif cmd == "build":
    ENG.mkdir(parents=True, exist_ok=True)
    for a in args:
        p = chapter(a)
        (ENG / p.name).write_text(render(p), encoding="utf-8", newline="\n")
        print("wrote", p.name)
elif cmd == "check":
    seen, diff, two, n = {}, 0, 0, 0
    for f in sorted(ENG.glob("*.md")):
        n += 1
        new, old = render(PALI / f.name), f.read_text(encoding="utf-8")
        if new != old:
            diff += 1
            a = next((x, y) for x, y in zip(old.splitlines(), new.splitlines()) if x != y)
            print("DIFFERS", f.name, "\n   file:", a[0][:200], "\n   now: ", a[1][:200])
        eng = [END.sub("", x) for x in old.splitlines() if x.strip()]
        for (pali, _), e in zip(lines(PALI / f.name), eng):
            k = re.sub(r"^#+ ", "# ", pali)  # a heading "Paccanīyaṃ" and a closing line "Paccanīyaṃ" are worded differently
            e = re.sub(r"^#+ ", "", e)
            if seen.setdefault(k, (e, f.name))[0] != e:
                two += 1
                if two <= 15:
                    print("TWO WORDINGS", pali[:90], "|", seen[k][0][:110], f"({seen[k][1]})", "|", e[:110], f"({f.name})")
    print(f"{n} chapters checked: {diff} differ from frames_en.py, {two} Pāli lines with two wordings")
else:
    sys.exit(__doc__)
