"""Send the pi-1 subtitle copies' line patches and prove the segmentation did not change (user, 2026-12-03: "lets do pi-1
first. verify segmentation remains same"). For each copy: the live segments' references must equal the Pāli subtitle
copy's, in order; every segment id, reference, type and line count and every alignment pair is saved, the whole-line
replaces are sent by line_patch.py (which itself refuses unless the replay is exact), then all of it is read back and
compared. usage: send_pi1.py <testing|prod> [--send] [--confirm prod]   (without --send: checks and dry run only)"""
import json, sys, time
from pathlib import Path
W = Path(__file__).resolve().parent
REPO = W.parents[3]
sys.path.insert(0, str(REPO / "4-SYSTEM/Skills/library-upload/scripts"))
import line_patch as LP
from webuddhist import envs, payloads, spans as SP
from webuddhist.api import ApiError, Client
ENV = sys.argv[1]
SEND = "--send" in sys.argv
if ENV == "prod" and SEND and sys.argv[-2:] != ["--confirm", "prod"]:
    sys.exit("prod needs --confirm prod")
T = "3-TRANSFORMATIONS/Translations/"
PALI = {"testing": "kWjbJBRuNg4hP3CXwFPSl", "prod": "3HVgyHTqmKI7lKjECtbsh"}[ENV]
COPIES = [("hi", T + "hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain-subtitle.md", {"testing": "lkIzYLkgWHPkGJ3J7xHul", "prod": "jMfBXf76IMTMETbHKQHb7"}),
          ("mr", T + "mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain-subtitle.md", {"testing": "QOvaGYVK6IVuqppsOBcy1", "prod": "Gk0RU5pnYtpzvW40neXVK"}),
          ("en", T + "en-Contemporary-English-Abhidhamma/en-dhammasangani-ai-subtitle.md", {"testing": "Cjo4XWTtojEIDTBoUV2NU", "prod": "jmEnobZUU91yucW0YSoW1"})]


class Reads(Client):
    """Reads are retried on a gateway error; writes never are (a 502/504 may have landed: stop, then run again)."""
    def get(self, path, timeout=60):
        for i in range(7):
            try:
                return super().get(path, timeout)
            except ApiError as e:
                if e.status in (500, 502, 503, 504) and i < 6:
                    time.sleep(3 * (i + 1)); continue
                raise


c = Reads(envs.get(ENV))


def pages_(path):
    return LP.pages(c, path)


def segments(eid):
    return pages_(f"/v2/editions/{eid}/segmentation/segments")


def sections(secs):
    for s in secs or []:
        yield (list(s["title"].values())[0], s["span"]["start"], s["span"]["end"])
        yield from sections(s.get("subsections"))


def snap(eid):
    s = segments(eid)
    toc = c.get(f"/v2/editions/{eid}/table-of-contents")
    out, off = [], 0
    while True:
        p = c.get(f"/v2/editions/{eid}/alignments/{PALI}?limit=200&offset={off}")
        its = p if isinstance(p, list) else p.get("items", [])
        out += its
        if isinstance(p, list) or not p.get("has_more") or not its:
            break
        off += len(its)
    return {"segments": [[x["id"], str(x["reference"]), x.get("type"), len(x["lines"])] for x in s],
            "pairs": sorted([x["source_segment"]["id"], x["target_segment"]["id"]] for x in out), "toc_id": toc[0]["id"],
            "lines": LP.lines_of(s), "toc": [list(x) for x in sections(toc[0]["sections"])]}


pali_refs = [str(x["reference"]) for x in segments(PALI)]
for lang, note, ids in COPIES:
    eid = ids[ENV]
    before = snap(eid)
    pay = payloads.build(REPO / note, "translation")
    new, Ln = pay["edition"]["content"], LP.lines_of(pay["edition"]["segmentation"]["segments"])
    refs_note = [str(x["reference"]) for x in pay["edition"]["segmentation"]["segments"]]
    want_toc = [list(x) for x in sections(pay["toc"])]
    old, Lo = LP.content_of(c, eid), [tuple(x) for x in before["lines"]]
    refs = [x[1] for x in before["segments"]]
    starts = {x[1] for x in before["toc"]}
    ops = []
    for (a, b), (x, y) in zip(Lo, Ln):
        o, n = old[a:b], new[x:y]
        if o == n:
            continue
        k = 0
        if a in starts:                                  # a section starts here: leave its unchanged first characters alone
            while k < min(len(o), len(n)) - 1 and o[k] == n[k]:
                k += 1
        ops.append({"type": "replace", "start": a + k, "end": b, "text": n[k:]})
    ops.sort(key=lambda o: -o["start"])
    tx, ls, ts = old, list(Lo), [(x[1], x[2]) for x in before["toc"]]
    for o in ops:
        tx, ls, ts = SP.apply_op_to_text(tx, o), SP.apply_op_to_spans(ls, o), SP.apply_op_to_spans(ts, o)
    checks = {"references = the Pāli subtitle copy's, in order": refs == pali_refs == refs_note, "same number of lines": len(Lo) == len(Ln),
              "replayed text = the note's": tx == new, "replayed lines = the note's": ls == Ln,
              "replayed table of contents = the note's": ts == [(x[1], x[2]) for x in want_toc]}
    print(f"#### {ENV} {lang} {eid}: {len(refs)} segments, {len(before['pairs'])} alignment pairs, {len(ops)} edits")
    for k, v in checks.items():
        print(f"   {'ok ' if v else 'BAD'} {k}", flush=True)
    if not all(checks.values()):
        sys.exit("a check failed: nothing sent")
    if not SEND:
        continue
    if not ops:
        print("   already done: nothing to send"); continue
    (W / "sub" / f"snapshot-{ENV}-{lang}-before.json").write_text(json.dumps({**before, "content": old}, ensure_ascii=False), encoding="utf-8")
    for o in ops:
        c.patch(f"/v2/editions/{eid}/content", o)
    after = snap(eid)
    res = {"text = the note's": LP.content_of(c, eid) == new, "segment ids, references, types and line counts unchanged": after["segments"] == before["segments"],
           "line positions = the note's": [tuple(x) for x in after["lines"]] == Ln, "alignment pairs unchanged": after["pairs"] == before["pairs"],
           "table of contents = the note's": after["toc"] == want_toc and after["toc_id"] == before["toc_id"]}
    print(f"   sent {len(ops)} edits; read back:")
    for k, v in res.items():
        print(f"   {'ok ' if v else 'BAD'} {k}", flush=True)
    if not all(res.values()):
        sys.exit("a check after sending failed: stopped before the next copy")
if not SEND:
    print("dry run: nothing sent")
