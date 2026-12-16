"""Termbase adherence: for each block's root-language keywords, check that a locked term stands in that block of the
translation. Works for any root language and any target language.

usage: python -I -X utf8 -B termbase_adherence.py <lang tag> <root keywords.md> <termbase.md> <chapter folder> [report.md]
  e.g. … termbase_adherence.py ru AI_translation/pali/pi-4-keywords-by-reference-pali-plain.md <termbase> <chapters>

A keyword passes if ANY term of its senses is found (which sense fits depends on the context).
How a term is found comes from languages/<lang tag>.json next to this script. Without that file the term is looked up
literally, ignoring case, punctuation and bracketed notes; that works in every language, also those written without
spaces, but inflected forms are then reported as misses. Keys of the file:
  match        "stem" = word by word, ignoring word endings; "phrase" = the whole term as it stands
  fold         {"from": "to"} letters to treat as the same
 for "stem":
  word         pattern of one word (regular expression)
  skip         words of a term that need not be found (articles, particles, postpositions)
  min_letters  shorter words of a term are ignored
  endings      endings to take off; without this key the last letters are cut (3 of up to 6, 5 of longer words)
 for "phrase":
  spaces       true if the language puts spaces between words: the term must then start and end at a word border
  lead         words that may be missing at the start of a term
A term with " … " in it is, for "phrase", looked up part by part, in order.
"""
import collections, json, pathlib, re, sys, unicodedata

if len(sys.argv) not in (5, 6):
    sys.exit(__doc__)
tag, kw_path, tb_path, chapters = sys.argv[1:5]
report = sys.argv[5] if len(sys.argv) > 5 else None
ID = re.compile(r"\^([0-9A-Za-z-]+)\s*$")

rules_file = pathlib.Path(__file__).resolve().parent / "languages" / f"{tag}.json"
if rules_file.exists():
    R = json.loads(rules_file.read_text(encoding="utf-8"))
else:
    R = {"match": "phrase"}
    print(f"no languages/{tag}.json: terms are looked up literally")
FOLD = R.get("fold", {})


def fold(s):
    s = unicodedata.normalize("NFC", s).lower()
    for a, b in FOLD.items():
        s = s.replace(a, b)
    return s


if R["match"] == "stem":
    WORD, SKIP, MIN = re.compile(R["word"]), set(R.get("skip", [])), R.get("min_letters", 2)
    ENDINGS = sorted(R.get("endings", []), key=len, reverse=True)

    def stem(w):
        if ENDINGS:
            return next((w[:-len(e)] for e in ENDINGS if w.endswith(e) and len(w) - len(e) >= 2), w)
        return w if len(w) <= 3 else w[:max(3, len(w) - (3 if len(w) < 7 else 5))]

    def prepare(text):
        words = WORD.findall(fold(text))
        return [stem(w) for w in words] if ENDINGS else words

    def same(x, w):  # x = stem of the term's word, w = a prepared word of the block
        return w.startswith(x) or bool(ENDINGS) and len(w) >= 3 and x.startswith(w)

    def found(term, words):
        parts = [x for x in WORD.findall(fold(term)) if x not in SKIP and len(x) >= MIN]
        return all(any(same(stem(x), w) for w in words) for x in parts)
else:
    LEAD = [fold(x) + " " for x in R.get("lead", [])]
    BORDER = (r"(?<!\w)", r"(?!\w)") if R.get("spaces") else ("", "")

    def prepare(text):
        text = re.sub(r"\s*\[[^\]]*\]", " ", fold(text))
        text = "".join(" " if unicodedata.category(c)[0] == "P" and c != "-" or c == "|" else c for c in text)
        return re.sub(r"\s+", " ", text).strip()

    def found(term, text):
        forms = [fold(term)]
        while (lead := next((x for x in LEAD if forms[-1].startswith(x)), None)):
            forms.append(forms[-1][len(lead):])
        return any(in_order(f, text) for f in forms)

    def in_order(term, text):
        pos = 0
        for part in filter(None, map(prepare, term.split(" … "))):
            m = re.compile(BORDER[0] + re.escape(part) + BORDER[1]).search(text, pos)
            if not m:
                return False
            pos = m.end()
        return True

blocks = {}
for p in pathlib.Path(chapters).glob("*.md"):
    buf = []
    for line in p.read_text(encoding="utf-8-sig").splitlines():
        buf.append(line)
        m = ID.search(line)
        if m:
            blocks[m.group(1)] = prepare(" ".join(buf)); buf = []

termbase = {}
for line in pathlib.Path(tb_path).read_text(encoding="utf-8-sig").splitlines():
    if ": {" in line:
        w, body = line.split(": {", 1)
        termbase[w] = [s.rsplit(": ", 1)[1] for s in body[:-1].split("; ")]
any_case = {k.lower(): v for k, v in termbase.items()}

total = miss = 0
misses, examples = collections.Counter(), collections.defaultdict(list)
for line in pathlib.Path(kw_path).read_text(encoding="utf-8-sig").splitlines():
    if not line.strip():
        continue
    i, body = line.split("] ", 1); i = i[1:]
    if i not in blocks:
        continue  # chapter not in the folder
    for k in body.split(", "):
        for word in k.split(" / "):
            terms = termbase.get(word) or any_case.get(word.lower())
            if not terms:
                continue
            total += 1
            if not any(found(t, blocks[i]) for t in terms):
                miss += 1; misses[(word, " | ".join(terms))] += 1
                if len(examples[word]) < 3:
                    examples[word].append(i)

print(f"checked {total} keyword occurrences in {len(blocks)} blocks; {miss} without the termbase term "
      f"({100 * miss / max(total, 1):.1f}%)")
out = [f"{n:4d}  {k}  ->  {t}   e.g. {', '.join(examples[k])}" for (k, t), n in misses.most_common()]
print("\n".join(out[:40]))
if report:
    pathlib.Path(report).write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
if not total:
    sys.exit("nothing was checked: wrong keyword file, termbase or chapter folder")
