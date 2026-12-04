"""Build 1-SOURCES/Text/bo-2-subtitle.md from the translation tables (ch*.py) in this folder.

    python build.py              write the file
    python build.py --missing 2-1-2-0 2-1-3-0    list untranslated clauses in a range
Every block is assembled from its clauses; a block is written only if all clauses are known.
"""
import importlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
VAULT = HERE.parents[3]
ROOT = "1-SOURCES/Text/pi-2-subtitle.md"
SOURCE, OUTPUT = VAULT / ROOT, VAULT / "1-SOURCES/Text/bo-2-subtitle.md"
ID_RE = re.compile(r"[ \t]*\^([\w-]+)[ \t]*$")
SPLIT = re.compile(r"(…pe…|…|\([A-Za-z]{1,3}\)|\(\d+\. ?[A-Za-z]{1,3}(?:-[A-Za-z]{1,3})?\)|\([A-Za-z]{1,3}-[A-Za-z]{1,3}\)|[,.;?:\n–‘’“”\"])")
LABELS = dict(zip("Ka Kha Ga Gha Ṅa Ca Cha Ja Jha Ña".split(), "ཀ ཁ ག ང ཅ ཆ ཇ ཉ ཏ ཐ".split()))

MODULES = sorted(p.stem for p in HERE.glob("ch*.py")) + ["zz_book1"]
mods = [importlib.import_module(m) for m in MODULES]
X, HEADS = {}, {}
FIXED = {"diṭṭhi": "ལྟ་བ"}
for m in mods:
    for k, v in getattr(m, "X", {}).items():
        X.setdefault(k.lower(), v)
    HEADS.update(getattr(m, "HEADS", {}))


def parse(text):
    lines = text.replace("\r\n", "\n").split("\n")
    if lines[0] == "---":
        lines = lines[lines.index("---", 1) + 1:]
    items, buf = [], []
    for line in lines:
        if not line.strip() or line.startswith(("[^", "![[")):
            continue
        buf.append(line.rstrip())
        m = ID_RE.search(line)
        if m:
            buf[-1] = ID_RE.sub("", buf[-1])
            body = "\n".join(b for b in buf if b).strip()
            h = re.match(r"(#+)\s+", body)
            marks = h[1] if h else ""
            body = re.sub(r"\[\^[\w-]+\]", "", body[h.end():] if h else body)
            items.append((m[1], marks, body))
            buf = []
    return items


def clause(c):
    s = re.sub(r"\s+", " ", c.strip().lower())
    if s in FIXED:
        return FIXED[s]
    if s in X:
        return X[s]
    for m in mods:
        f = getattr(m, "translate", None)
        if f:
            bo = f(s)
            if bo:
                return bo
    return None


def shad(s):
    if s.endswith(("…", "།", ")")):
        return s
    if s.endswith(("ག", "གོ")) and s.endswith("ག"):
        return s
    return s + ("་།" if s.endswith("ང") else "།")


def labels(text):
    """'Ka', 'Kha-gha', '3. Ka' -> Tibetan letters and digits."""
    num, _, letters = text.rpartition(".")
    parts = [LABELS.get(p.strip().capitalize()) for p in letters.split("-")]
    if None in parts:
        return None
    digits = num.strip().translate(str.maketrans("0123456789", "༠༡༢༣༤༥༦༧༨༩"))
    return (digits + " " if digits else "") + "-".join(parts)


def tidy(bo):
    """'ayaṃ vuccati "X"' reads as 'this is called X'; no doubled tsheg."""
    bo = re.sub(r'(འདི་ནི|འདི་དག་ནི|འདི་དག་ལ)(?:་དེ)?་?ཞེས་བྱའོ"([^"\n]+?)"',
                lambda m: f"{m[1]}་{m[2]}་ཞེས་བྱའོ", bo)
    # same sentence where the source never closes the quote (2-277b)
    bo = re.sub(r'(འདི་ནི)་?ཞེས་བྱའོ"([^"\n]+?)།$', lambda m: f"{m[1]}་{m[2]}་ཞེས་བྱའོ།", bo)
    # 'Tena vuccati "X"ti' reads as 'therefore it is called X'
    bo = re.sub(r'(དེས་ན)"([^"\n]+?)་ཞེས་བྱའོ"ཞེས', lambda m: f"{m[1]}་{m[2]}་ཞེས་བྱའོ", bo)
    # '"Viharatī"ti' opening a gloss reads like the other glossed words
    bo = bo.replace('"གནས་པ་ཞེས་བྱའོ"ཞེས', '"གནས་པ་ཞེས་བྱ་བ"ནི')
    return re.sub("་{2,}", "་", bo)


def block(pali):
    out = ""
    for n, piece in enumerate(SPLIT.split(pali)):
        if n % 2:
            if piece == "\n":
                out = out.rstrip(" ") + "\n"
            elif piece in ("…pe…", "…"):
                out = out.rstrip(" ") + "… "
            elif piece.startswith("("):
                label = labels(piece[1:-1])
                if label is None:
                    return None
                out += f"({label}) "
            elif piece in ",.;?:–":
                if out and not out.endswith(("\n", " ")):
                    out = shad(out) + " "
            else:
                out += piece
        elif piece.strip():
            bo = clause(piece)
            if bo is None:
                return None
            out += bo
    return tidy("\n".join(shad(x.strip()) if x.strip() else "" for x in out.split("\n")))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    items = parse(SOURCE.read_text(encoding="utf-8-sig"))
    ids = [i[0] for i in items]
    done = {}
    for bid, marks, pali in items:
        bo = HEADS.get(bid) if marks else block(pali)
        if bo:
            done[bid] = bo
    if "--missing" in sys.argv:
        a, b = (ids.index(x) for x in sys.argv[2:4])
        seen, n = [], 0
        for bid, marks, pali in items[a:b]:
            if bid in done:
                continue
            n += 1
            if marks:
                print("HEAD", bid, pali)
                continue
            for c in SPLIT.split(pali)[::2]:
                c = re.sub(r"\s+", " ", c.strip().lower())
                if c and clause(c) is None and c not in seen:
                    seen.append(c)
        print(n, "blocks", len(seen), "clauses")
        print("\n".join(seen))
        return
    text_total = sum(1 for i in items if not i[1])
    text_done = sum(1 for bid, marks, _ in items if not marks and bid in done)
    out = ["---", "title: རྣམ་པར་དབྱེ་བ། (subtitles)", "language: Tibetan", "script: Tibetan (Unicode)",
           "file_type: translation", "lang_tag: bo", "verse_id_format: book-verse", f"root_text: {ROOT}",
           'source_description: "AI draft translation from the Pali by Claude, not human-reviewed. Assembled with '
           '0-INBOX/temp/pipeline/pi-2-tibetan/build.py."',
           f"segment_id_coverage: {len(done)} of {len(items)}", "status: draft",
           f'alignment: "block-aligned to {ROOT}: each text block carries the root block ID and is preceded by a '
           'transclusion of the root block; headings carry the root heading ID with no transclusion"', "---", ""]
    for bid, marks, _ in items:
        if bid not in done:
            continue
        if not marks:
            out += [f"![[{ROOT}#^{bid}]]", ""]
        out += [f"{marks + ' ' if marks else ''}{done[bid]} ^{bid}", ""]
    OUTPUT.write_text("\n".join(out), encoding="utf-8", newline="\n")
    first = next((bid for bid, _, _ in items if bid not in done), None)
    print(f"{len(done)} of {len(items)} blocks; text blocks {text_done} of {text_total}; first untranslated: {first}")


if __name__ == "__main__":
    main()
