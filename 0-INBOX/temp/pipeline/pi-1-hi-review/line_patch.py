"""Content update of a translation by whole-line REPLACE ops, no re-segment (user approved 2026-12-02 for Hindi pi-1).
Under the backend's span arithmetic (webuddhist/spans.py) only a replace of exactly a line's span keeps the new
text in that line, so every line whose text differs is replaced over its own span; segment ids and alignments stay.
Reads the live content and segments, and the parser output of the note; refuses unless the segment references and
the text between lines are the same; replays the ops with the backend's arithmetic and compares content and line
spans with the parser's. Sends only with --send, then reads back.
usage: line_patch.py <note.md> --env <testing|prod> [--send]"""
import json, re, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO / "4-SYSTEM/Skills/library-upload/scripts"))
from webuddhist import envs, api, spans as SP   # noqa: E402
note = pathlib.Path(sys.argv[1])
env = sys.argv[sys.argv.index("--env") + 1]
c = api.Client(envs.get(env))
key = note.as_posix() if not note.is_absolute() else note.relative_to(REPO).as_posix()
led = json.load(open(REPO / f"4-SYSTEM/ledgers/{env}/texts.json", encoding="utf-8")).get(key) or {}
fm = re.search(r"^edition_id:\s*(\w+)", (REPO / key).read_text(encoding="utf-8"), re.M)
EID = led.get("edition_id") or (fm.group(1) if env == "prod" and fm else None)
assert EID, "no edition id for this env"
stem = pathlib.Path(key).stem
OUT = REPO / f"4-SYSTEM/scripts/parser-root-text/output/{stem}/{stem}"
ed = json.load(open(f"{OUT}.edition.json", encoding="utf-8"))
new = ed.get("content") or ed["edition"]["content"]
seg_new = (ed.get("segmentation") or ed["edition"]["segmentation"])["segments"]


def pages(path):
    out, off = [], 0
    while True:
        p = c.get(f"{path}?limit=200&offset={off}")
        items = p if isinstance(p, list) else p.get("items", [])
        out += items
        if isinstance(p, list) or not p.get("has_more") or not items:
            return out
        off += len(items)


old = c.get(f"/v2/editions/{EID}/content"); old = old if isinstance(old, str) else old.get("content")
seg_old = pages(f"/v2/editions/{EID}/segmentation/segments")
print(f"{env} {EID}: content {len(old)} chars, {len(seg_old)} segments; file {len(new)} chars, {len(seg_new)} segments")
assert [s.get("reference") for s in seg_old] == [s.get("reference") for s in seg_new], "segment references differ"
L_old = [(l["start"], l["end"]) for s in seg_old for l in s["lines"]]
L_new = [(l["start"], l["end"]) for s in seg_new for l in s["lines"]]
assert len(L_old) == len(L_new), (len(L_old), len(L_new))
gaps_old = [old[b:a2] for (_, b), (a2, _) in zip(L_old, L_old[1:])] + [old[:L_old[0][0]], old[L_old[-1][1]:]]
gaps_new = [new[b:a2] for (_, b), (a2, _) in zip(L_new, L_new[1:])] + [new[:L_new[0][0]], new[L_new[-1][1]:]]
assert gaps_old == gaps_new, "text between lines differs"
ops = [{"type": "replace", "start": a, "end": b, "text": new[x:y]}
       for (a, b), (x, y) in zip(L_old, L_new) if old[a:b] != new[x:y]]
empty = sum(1 for (a, b) in L_old if a == b)
print(f"lines {len(L_old)}, changed {len(ops)}, empty live lines {empty}")
ops.sort(key=lambda op: op["start"], reverse=True)
spans, text = list(L_old), old
for op in ops:
    spans = SP.apply_op_to_spans(spans, op); text = SP.apply_op_to_text(text, op)
ok_text, ok_spans = text == new, spans == L_new
print(f"replayed content == file: {ok_text}; replayed line spans == file: {ok_spans} "
      f"({sum(1 for p, q in zip(spans, L_new) if p != q)} differ)")
if "--send" in sys.argv:
    if not (ok_text and ok_spans):
        sys.exit("checks failed: nothing sent")
    for i, op in enumerate(ops):
        c.patch(f"/v2/editions/{EID}/content", op)
        if (i + 1) % 200 == 0:
            print(f"  sent {i + 1}/{len(ops)}", flush=True)
    live = c.get(f"/v2/editions/{EID}/content"); live = live if isinstance(live, str) else live.get("content")
    after = [(l["start"], l["end"]) for s in pages(f"/v2/editions/{EID}/segmentation/segments") for l in s["lines"]]
    print(f"sent {len(ops)} | live content == file: {live == new} | live line spans == file: {after == L_new}")
