"""Keep only the Pāli words of the English keyword map, as the keyword list for every other language of the same
audience profile.

usage: python -I -X utf8 make_pali_keywords.py <book number> <audience>      e.g. make_pali_keywords.py 4 plain
in:  AI_translation/english/pi-N-keywords-by-reference-pali-english-<audience>.md   ([id] pali=english, …)
out: AI_translation/pali/pi-N-keywords-by-reference-pali-<audience>.md              ([id] pali, …)
Pairs without a Pāli word, "(no direct equivalent)=english", and repeats inside a block are dropped; a block left
with no keyword gets no line. Refuses to overwrite an existing output file.
"""
import pathlib, sys

B = pathlib.Path(__file__).resolve().parents[4]  # vault root
if len(sys.argv) != 3:
    sys.exit(__doc__)
n, aud = sys.argv[1:3]
src = B / f"AI_translation/english/pi-{n}-keywords-by-reference-pali-english-{aud}.md"
out = B / f"AI_translation/pali/pi-{n}-keywords-by-reference-pali-{aud}.md"
if out.exists():
    sys.exit(f"{out.name} already exists, not touching it")
rows = []
for line in src.read_text(encoding="utf-8-sig").splitlines():
    if not line.strip():
        continue
    i, body = line.split("] ", 1)
    words = dict.fromkeys(p.split("=", 1)[0] for p in body.split(", "))  # unique, in order
    words.pop("(no direct equivalent)", None)
    if words:
        rows.append(f"{i}] " + ", ".join(words))
out.write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
print(out.name, len(rows), "lines")
