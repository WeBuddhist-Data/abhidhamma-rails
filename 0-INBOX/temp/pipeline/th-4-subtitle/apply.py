"""Put the six parts' Thai pieces into th-4 (↩️ markers in the main text) and build its subtitle copy.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/th-4-subtitle/apply.py [--write]
Dry run by default: validates all parts, builds both texts in memory and checks them. --write writes
1-SOURCES/Translations/Thai/th-4-thai_tipitaka.md (markers only) and th-4-thai_tipitaka-subtitle.md (new)."""
import json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import R, TH, PSUB, ID, blocks, rd, strip  # noqa: E402

H = Path(__file__).parent
SUB = TH[:-3] + "-subtitle.md"
if subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", str(H / "validate.py"), *"123456"]).returncode:
    sys.exit("validation failed: nothing built")
pieces = {}  # Thai block id -> [(text, [pali ids])]
for n in range(1, 7):
    for b in json.loads((H / "parts" / f"part-{n}-output.json").read_text(encoding="utf-8"))["blocks"]:
        pieces[b["id"]] = [(p["text"], p["pali"]) for p in b["pieces"]]
letters = lambda k: ("" if k < 26 else "abcdefghijklmnopqrstuvwxyz"[k // 26 - 1]) + "abcdefghijklmnopqrstuvwxyz"[k % 26]


def marked(text, pcs):
    """text (old markers removed) with ' ↩️' after each piece but the last; cut points found by counting
    non-space characters, so the Thai is never changed."""
    text = text.replace(" ↩️", "").replace("↩️", "")
    cuts, acc = set(), 0
    for t, _ in pcs[:-1]:
        acc += len(re.sub(r"\s", "", t))
        cuts.add(acc)
    out, seen = [], 0
    for ch in text:
        out.append(ch)
        if not ch.isspace():
            seen += 1
            if seen in cuts:
                out.append(" ↩️")
                cuts.discard(seen)
    assert not cuts, "cut beyond the text"
    return "".join(out)


raw = (R / TH).read_bytes()
crlf = b"\r\n" in raw
fm, _, body = rd(TH).partition("\n---\n")
fm = fm + "\n---\n"
paras = body.split("\n\n")
new_paras, sub_paras, done = [], [], set()
for p in paras:
    lines = p.split("\n")
    trans = [l for l in lines if l.startswith("![[")]
    rest = "\n".join(l for l in lines if not l.startswith("![[")).strip("\n")
    m = ID.search(rest)
    if m and m.group(1) in pieces:
        bid = m.group(1)
        txt = marked(rest[:m.start()], pieces[bid])
        new_paras.append("\n".join(trans + [txt + rest[m.start():]]) if trans else txt + rest[m.start():])
        pcs = pieces[bid]
        segs = [s.strip(" ") for s in txt.split(" ↩️")]
        assert len(segs) == len(pcs), bid
        for k, (seg, (_, links)) in enumerate(zip(segs, pcs)):
            pid = bid if len(pcs) == 1 else bid + letters(k)
            sub_paras += ["\n".join(f"![[{PSUB}#^{x}]]" for x in links), f"{seg.strip()} ^{pid}"]
        done.add(bid)
    else:
        new_paras.append(p)
        if rest.startswith("#"):
            sub_paras.append(rest)
missing = [b for b in pieces if b not in done]
assert not missing, f"Thai blocks not found in the file: {missing[:5]}"
new_main = fm + "\n\n".join(new_paras)
new_main += body[len(body.rstrip("\n")):] if not new_main.endswith("\n") else ""

# the main text must be unchanged apart from the markers
norm = lambda s: re.sub(r"[ \t]*↩️[ \t]*", " ", s)
A, B = re.sub(r"\s+", " ", norm(new_main)), re.sub(r"\s+", " ", norm(rd(TH)))
if A != B:
    k = next((i for i, (x, y) in enumerate(zip(A, B)) if x != y), min(len(A), len(B)))
    sys.exit(f"main text changed beyond markers at {k}:\n new {A[k - 80:k + 40]!r}\n old {B[k - 80:k + 40]!r}")

# subtitle frontmatter: th-4's, as th-3's subtitle copy differs from th-3
psub_text_id = re.search(r"^text_id: (\S+)", rd(PSUB), re.M).group(1)
sfm = []
for l in fm.strip("\n").split("\n")[1:-1]:
    if l.startswith("title: "):
        l = 'title: "ปุคคลปัญญัติปกรณ์ (subtitles)"'
    elif l.startswith("root_text: "):
        l = f"root_text: {PSUB}"
    elif l.startswith("alignment: "):
        l = (f'alignment: "piece-aligned to {PSUB}: each text block of {TH} is cut at its ↩️ markers into pieces '
             '(ID = the Thai block ID, plus a, b, c ... when cut); each piece is preceded by transclusions of the '
             'Pāli subtitle pieces it renders, matched by meaning; a Pāli piece rendered across two Thai pieces is '
             'transcluded before both; headings carry the root heading ID with no transclusion"')
    elif re.match(r"(translation_of|text_id|edition_id|toc_id|aligned_to_edition_id): ", l):
        continue
    sfm.append(l)
sfm.append(f"translation_of: {psub_text_id}")
new_sub = "---\n" + "\n".join(sfm) + "\n---\n\n" + "\n\n".join(sub_paras) + "\n"

nmark = sum(len(v) - 1 for v in pieces.values())
links = [x for v in pieces.values() for _, ln in v for x in ln]
pali_ids = [i for i, t in blocks(PSUB).items() if not t.startswith("#")]
print(f"Thai blocks {len(pieces)}, pieces {sum(len(v) for v in pieces.values())}, markers {nmark} (were "
      f"{rd(TH).count('↩️')}); Pali pieces linked {len(set(links))}/{len(pali_ids)}; transclusions {len(links)}")
print("Pali pieces not linked:", [i for i in pali_ids if i not in set(links)])
if "--write" in sys.argv:
    enc = lambda s: (s.replace("\n", "\r\n") if crlf else s).encode("utf-8")
    (R / TH).write_bytes(enc(new_main))
    assert not (R / SUB).exists() or "--force" in sys.argv, f"{SUB} exists"
    (R / SUB).write_bytes(enc(new_sub))
    print("written", TH, "and", SUB, "(CRLF)" if crlf else "")
