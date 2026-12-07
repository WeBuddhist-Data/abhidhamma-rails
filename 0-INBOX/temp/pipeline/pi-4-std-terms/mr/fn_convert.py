"""Copied for the Hindi pi-4 (2026-12-03) from ../../pi-3-std-terms/hi/fn_convert.py, unchanged. Copied for pi-3 (2026-12-02) into hi/ from ../../pi-2-std-terms/fn_convert.py (itself from pi-1), unchanged in logic (REPO one level up). Finish brief item 5 (2026-11-30): turn a book file's markdown footnotes into the library upload's footnotes.json.

How the upload reads footnotes (4-SYSTEM/Skills/library-upload, read only):
- webuddhist/payloads.py runs the vault's own linter and parser (4-SYSTEM/scripts/linter-root-text, parser-root-text)
  and takes the "footnotes" list of output/<stem>/<stem>.footnotes.json, which parser.py writes (write_footnotes);
  webuddhist/text.py POSTs that list to /v2/editions/{edition_id}/footnotes (push / update --only footnotes).
- Schema (durchen.footnote_payload): {"footnotes": [{"position": int, "text": str}, …]}, sorted by position.
  position = the gap in the edition content where the marker stood (Unicode code points, 0…len(content)); the content
  is the parser's: block text without headings, transclusions, block IDs or markers, lines joined with nothing.
- The parser reads only [^fN] labels as footnotes. A bare [^N] (our labels) is the old durchen form: uploaded as it is,
  each note would become a durchen (a variant-reading span), not a footnote. Hence this converter.

What it does, without touching 4-SYSTEM (it imports the parser's functions; nothing is written there):
1. relabels [^n] → [^fn] in markers and definitions (in memory) and runs the parser's own split_definitions,
   _extract_blocks and _build_content_and_segmentation, so the positions are exactly the parser's;
2. writes <out>/<stem>.footnotes.json in the schema (durchen.footnote_payload checks each item);
3. writes <out>/<stem>.md, the text with the markers and definition lines removed: the clean text to upload, so the
   parser makes no durchens from the bare labels and the edition content is unchanged;
4. writes <out>/<stem>.footnotes-map.tsv (label, segment, offset in segment, position, the text before it, note) for review;
5. validates: count as expected, labels 1…N in reading order, each definition used once, no durchens, the clean text
   gives the same edition content and segments, each position right after the footnoted word, and the payload items
   are exactly the definitions.
usage: fn_convert.py <book.md> <out_dir> <expected_count> [<second copy of the same text, e.g. the track file>]
"""
import sys, re, json, pathlib, io, contextlib, csv

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[4]
PARSER = REPO / "4-SYSTEM/scripts/parser-root-text"
sys.path.insert(0, str(PARSER))
sys.dont_write_bytecode = True                     # no __pycache__ in 4-SYSTEM
import durchen                                      # noqa: E402
import parser as P                                  # noqa: E402  (the vault's parser-root-text/parser.py)

MARK = re.compile(r"\[\^(\d+)\]")
DEF = re.compile(r"^\[\^(\d+)\]: .*$", re.M)


def parse(text_path, relabel=True):
    fm, body = P._read_source(pathlib.Path(text_path))
    if relabel:
        body = DEF.sub(lambda m: m.group(0).replace(f"[^{m.group(1)}]", f"[^f{m.group(1)}]", 1), body)
        body = MARK.sub(lambda m: f"[^f{m.group(1)}]", body)
    body, notes, problems = durchen.split_definitions(body)
    blocks = P._extract_blocks(body, warn=False)
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        content, segs, heads, yig, durch, fns = P._build_content_and_segmentation(blocks, "verse", notes)
    return dict(fm=fm, content=content, segs=segs, durchens=durch, footnotes=fns, notes=notes, problems=problems,
                warnings=[l for l in err.getvalue().splitlines() if l.strip()])


def main():
    src, out, expected = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), int(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)
    raw = src.read_text(encoding="utf-8")
    errors = []
    r = parse(src)
    payload = durchen.footnote_payload(r["footnotes"], len(r["content"]))      # the schema check
    labels = [f["label"] for f in sorted(r["footnotes"], key=lambda f: f["position"])]
    marker_order = [f"f{m.group(1)}" for m in MARK.finditer(DEF.sub("", raw))]
    if len(payload) != expected: errors.append(f"{len(payload)} footnotes, expected {expected}")
    if marker_order != [f"f{i}" for i in range(1, len(marker_order) + 1)]: errors.append("markers not 1…N in reading order")
    if labels != marker_order: errors.append("positions not in marker order")
    if sorted(r["notes"]) != sorted(labels) or len(set(labels)) != len(labels): errors.append("definitions and markers differ")
    if r["durchens"]: errors.append(f"{len(r['durchens'])} durchens made")
    if r["problems"] or r["warnings"]: errors.append(f"parser warnings: {(r['problems'] + r['warnings'])[:3]}")
    defs = {f"f{m.group(1)}": m.group(0).split("]: ", 1)[1].strip() for m in DEF.finditer(raw)}
    if [p["text"] for p in payload] != [defs[l] for l in labels]: errors.append("payload texts differ from the definitions")
    # the clean text: markers and definition lines out, no blank-line runs
    clean = re.sub(r"\n{3,}", "\n\n", MARK.sub("", DEF.sub("", raw)))
    (out / src.name).write_text(clean, encoding="utf-8", newline="\n")
    c = parse(out / src.name, relabel=False)
    if c["content"] != r["content"] or c["segs"] != r["segs"]: errors.append("the clean text gives a different edition")
    if c["durchens"] or c["footnotes"] or c["notes"]: errors.append("the clean text still has notes")
    # each position sits right after the footnoted word (or its Pāli bracket)
    seg_of = []
    for s in r["segs"]:
        for ln in s["lines"]:
            seg_of.append((ln["start"], ln["end"], s["reference"]))
    rows = []
    for p, l in zip(payload, labels):
        pos = p["position"]; before = r["content"][max(0, pos - 24):pos]
        if not re.search(r"[ऀ-ॿ)]$", before): errors.append(f"[^{l}] at {pos} not after a word: {before!r}")
        ref = next((s for a, b, s in seg_of if a <= pos <= b), "?")
        start = next((a for a, b, s in seg_of if s == ref), 0)
        rows.append([l[1:], ref, pos - start, pos, before, p["text"]])
    (out / f"{src.stem}.footnotes.json").write_text(json.dumps({"footnotes": payload}, ensure_ascii=False, indent=2) + "\n",
                                                   encoding="utf-8")
    with open(out / f"{src.stem}.footnotes-map.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["n", "segment", "offset_in_segment", "position", "before", "text"])
        w.writerows(rows)
    if len(sys.argv) > 4:                          # the same text with transclusions (the track copy): same payload
        t = parse(pathlib.Path(sys.argv[4]))
        if durchen.footnote_payload(t["footnotes"], len(t["content"])) != payload or t["content"] != r["content"]:
            errors.append(f"{sys.argv[4]} gives a different payload")
        else:
            print("second copy: same content and payload")
    print(f"{src.name}: {len(payload)} footnotes, content {len(r['content'])} code points, {len(r['segs'])} segments, "
          f"positions {payload[0]['position']}…{payload[-1]['position']}")
    for e in errors: print("ERR", e)
    print("VALID" if not errors else "INVALID")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
