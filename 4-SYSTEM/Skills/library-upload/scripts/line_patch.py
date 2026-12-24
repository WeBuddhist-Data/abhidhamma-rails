"""Content update in place by whole-line REPLACE operations (no re-segmentation).

Why: under the backend's span arithmetic (webuddhist/spans.py) an insert at a line's start
goes to the line before. A replace of exactly a line's span keeps the new text in that line.
So when the segments themselves are unchanged (same references, no segment with more lines
than before, same text between lines) but `status` says `resegment-needed`, every changed
line is replaced over its own span instead: segment ids, references and alignments stay.
Where a segment has fewer lines than before, its last line replaces all the live lines left
in it. See SKILL.md, "Content patches", and Rule 14.

What it does: reads the edition's live content and segment lines and the note's payload;
refuses unless the references are unchanged and no segment needs more lines; builds one
replace per changed line (highest position first); replays them with the server's
arithmetic; sends only with --send and only if the replayed content and every line span
equal the note's (so changed text between lines is refused too); reads both back. Lines already equal are skipped, so a run stopped by a
network error is finished by running it again. Afterwards: `update --only toc`, then the
annotations, then `status`.

usage: line_patch.py <note.md> --kind <text|translation|commentary> --env <dev|testing|prod> [--send] [--confirm prod]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from webuddhist import envs, payloads, spans as SP          # noqa: E402
from webuddhist import frontmatter as FM                     # noqa: E402
from webuddhist.api import Client                            # noqa: E402
from webuddhist.ledger import Ledger                         # noqa: E402
from webuddhist.vault import rel                             # noqa: E402
from urllib.parse import quote                               # noqa: E402


def pages(c, path):
    out, off = [], 0
    while True:
        p = c.get(f"{path}?limit=200&offset={off}")
        items = p if isinstance(p, list) else p.get("items", [])
        out += items
        if isinstance(p, list) or not p.get("has_more") or not items:
            return out
        off += len(items)


def content_of(c, eid):
    x = c.get(f"/v2/editions/{eid}/content")
    return x if isinstance(x, str) else x.get("content")


def _edition_of_text(c, text_id, eid=None):
    """eid if the text on this env lists it; else the text's only edition; else None"""
    t = c.get_or_none(f"/v2/texts/{text_id}") if text_id else None
    eds = [str(e) for e in (t or {}).get("editions") or []]
    if eid and eid in eds:
        return eid
    return eds[0] if len(eds) == 1 else None


def find_edition(c, env, note, key):
    """(edition id, where it came from). Ids may differ between environments, and testing is refreshed
    from prod now and then (so its ledger can be stale), so each candidate is checked on this
    environment: the env's ledger; then the note's frontmatter ids (they record the frontmatter env,
    but an env copied from it has the same ones); then the text whose title is exactly the note's title."""
    led = Ledger(env.name, "texts").get(key) or {}
    lid = str(led.get("edition_id") or "") or None
    if lid and _edition_of_text(c, str(led.get("text_id") or "") or None, lid) == lid:
        return lid, "the ledger (checked on this environment)"
    fm = FM.read(note)
    fid = str(fm.get("edition_id") or "") or None
    tid = str(fm.get("text_id") or "") or None
    if fid and tid:
        e = _edition_of_text(c, tid, fid)
        if e == fid:
            return fid, "the frontmatter (checked on this environment)"
    title = str(fm.get("title") or "").strip()
    if not title:
        return None, "not in the ledger, frontmatter ids not on this environment, no title"
    hits, off = [], 0
    while True:
        p = c.get(f"/v2/texts?title={quote(title)}&limit=50&offset={off}")
        items = p.get("items", [])
        hits += [t for t in items if title in [str(v).strip() for v in (t.get("title") or {}).values()]]
        if not p.get("has_more") or not items:
            break
        off += len(items)
    if len(hits) != 1:
        return None, f"not in the ledger, frontmatter ids not on this environment, {len(hits)} texts titled exactly {title!r}"
    e = _edition_of_text(c, str(hits[0]["id"]), fid)
    if not e:
        return None, f"the text titled {title!r} ({hits[0]['id']}) has no single edition to patch"
    return e, f"the title (text {hits[0]['id']})"


def lines_of(segs):
    return [(l["start"], l["end"]) for s in segs for l in s["lines"]]


def shape(segs):
    return [[(l["start"], l["end"]) for l in s["lines"]] for s in segs]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("note")
    ap.add_argument("--kind", required=True, choices=["text", "translation", "commentary"])
    ap.add_argument("--env", required=True)
    ap.add_argument("--send", action="store_true")
    ap.add_argument("--confirm", default="")
    a = ap.parse_args(argv)
    env = envs.get(a.env)
    if a.send and env.name == "prod" and a.confirm != "prod":
        sys.exit("writing to prod needs --confirm prod (and the person's word for this action)")
    note = Path(a.note).resolve()
    key = rel(note)
    c = Client(env)
    eid, source = find_edition(c, env, note, key)
    if not eid:
        sys.exit(f"no edition id for {key} on {env.name}: {source}")
    print(f"edition id from {source}")
    p = payloads.build(note, a.kind)
    new = p["edition"]["content"]
    seg_new = p["edition"]["segmentation"]["segments"]
    old = content_of(c, eid)
    seg_old = pages(c, f"/v2/editions/{eid}/segmentation/segments")
    print(f"{env.name} {eid}: live {len(old)} chars, {len(seg_old)} segments; note {len(new)} chars, {len(seg_new)} segments")
    if [str(s.get("reference")) for s in seg_old] != [str(s.get("reference")) for s in seg_new]:
        sys.exit("segment references differ: this is a real re-segmentation (replace, Rule 6), not a line patch")
    L_old, L_new = lines_of(seg_old), lines_of(seg_new)
    S_old, S_new = shape(seg_old), shape(seg_new)
    more = [str(s.get("reference")) for s, a, b in zip(seg_old, S_old, S_new) if len(b) > len(a)]
    if more:
        sys.exit(f"{len(more)} segment(s) need more lines than they have (e.g. {', '.join(more[:5])}): not a line patch")

    ops = SP.line_ops(old, new, S_old, S_new)
    spans, text = S_old, old
    for op in ops:
        spans = SP.apply_op_to_segments(spans, op)
        text = SP.apply_op_to_text(text, op)
    ok_text, ok_spans = text == new, spans == S_new
    print(f"lines {len(L_old)} -> {len(L_new)}, to replace {len(ops)}; replayed content == note: {ok_text}; "
          f"replayed segments == note: {ok_spans} ({sum(1 for u, v in zip(spans, S_new) if u != v)} differ)")
    if not a.send:
        print("dry run: add --send to send")
        return
    if not (ok_text and ok_spans):
        sys.exit("checks failed: nothing sent")
    for i, op in enumerate(ops):
        c.patch(f"/v2/editions/{eid}/content", op)
        if (i + 1) % 200 == 0:
            print(f"  sent {i + 1}/{len(ops)}", flush=True)
    live = content_of(c, eid)
    after = shape(pages(c, f"/v2/editions/{eid}/segmentation/segments"))
    print(f"sent {len(ops)} | live content == note: {live == new} | live segments == note: {after == S_new}")
    print("next: update --only toc, then the annotations, then status")


if __name__ == "__main__":
    main()
