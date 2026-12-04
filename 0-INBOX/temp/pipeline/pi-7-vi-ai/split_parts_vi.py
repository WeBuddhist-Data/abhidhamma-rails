r"""Split a big pi-7 Pāli chapter into line-range parts so several agents can translate it in parallel,
and join the Vietnamese parts back into the chapter file.

usage: python -I -X utf8 -B split_parts_vi.py split  -> write parts\pali\<ch>-<P>.md (Pāli slices, LF)
       python -I -X utf8 -B split_parts_vi.py join <ch> -> join parts\vi\<ch>-*.md into the zero-shot chapter file
Parts are cut only where the previous line is blank, so no segment is split.
"""
import pathlib, sys

ROOT = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails")
PALI = ROOT / "AI_translation/pali/pi-7_split_chapters"
OUT = ROOT / "AI_translation/vietnamese/pi-7-vietnamese-plain-zeroshot_split_chapters"
PARTS = ROOT / "0-INBOX/temp/pipeline/pi-7-vi-ai/parts"

# chapter stem -> list of (part letter, first line, last line), 1-based inclusive
PLAN = {
    "1-01-kusalattika": [("A", 1, 864), ("C", 865, 2214), ("B", 2215, None)],
}


def read_lines(p):
    t = p.read_text(encoding="utf-8")
    assert "\r" not in t
    return t.split("\n")


def split():
    (PARTS / "pali").mkdir(parents=True, exist_ok=True)
    (PARTS / "vi").mkdir(parents=True, exist_ok=True)
    for ch, parts in PLAN.items():
        lines = read_lines(PALI / f"{ch}.md")
        if lines and lines[-1] == "":
            lines = lines[:-1]
        covered = 0
        for letter, a, b in parts:
            b = len(lines) if b is None else b
            if a > 1:
                assert lines[a - 2].strip() == "", (ch, letter, a, lines[a - 2][:60])
            chunk = lines[a - 1:b]
            covered += len(chunk)
            (PARTS / "pali" / f"{ch}-{letter}.md").write_text("\n".join(chunk) + "\n", encoding="utf-8", newline="\n")
            print(ch, letter, a, b, len(chunk), "lines")
        assert covered == len(lines), (covered, len(lines))


def join(ch):
    parts = sorted(PLAN[ch], key=lambda x: x[1])
    out = []
    for letter, a, b in parts:
        p = PARTS / "vi" / f"{ch}-{letter}.md"
        lines = read_lines(p)
        if lines and lines[-1] == "":
            lines = lines[:-1]
        pl = read_lines(PARTS / "pali" / f"{ch}-{letter}.md")
        if pl and pl[-1] == "":
            pl = pl[:-1]
        assert len(lines) == len(pl), (letter, len(lines), len(pl))
        out.extend(lines)
    dst = OUT / f"{ch}.md"
    dst.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("joined", dst, len(out), "lines")


if __name__ == "__main__":
    if sys.argv[1] == "split":
        split()
    elif sys.argv[1] == "join":
        join(sys.argv[2])
    else:
        raise SystemExit(__doc__)
