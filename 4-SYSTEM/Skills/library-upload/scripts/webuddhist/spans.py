"""The backend's own span arithmetic for content edits, and minimal edit operations.

The functions between the two marker lines are the library backend's (WeBuddhist/Webuddhist-library
database/span_database.py, release v2.15.0 = commit b4c3651, the version on testing and prod on
2026-12-03), copied verbatim so that checking "does this content edit keep every segment boundary?"
replays the server, not a re-reading of it. They change now and then: before a large patch, compare
them with the version the environment runs (`GET <url>/__/health` names it).

Two kinds of span, two sets of rules:
  segments      a segment's lines move together with their segment -> apply_op_to_segments
  annotations   table of contents sections, durchens, footnotes, cues -> apply_op_to_annotations
"""
from __future__ import annotations

import difflib


class DataValidationError(ValueError):
    """The server refuses an edit that would leave a page empty."""


# ---- the server's functions, verbatim ----------------------------------------------------------

def _adjust_continuous_for_insert(start: int, end: int, insert_pos: int, insert_len: int) -> tuple[int, int]:
    """Adjust continuous span (Segmentation/Pagination) for INSERT. Expands at end boundary and position 0."""
    if start == end == insert_pos == 0:
        return (start, end)
    if insert_pos == 0 and start == 0:
        return (start, end + insert_len)
    if insert_pos <= start:
        return (start + insert_len, end + insert_len)
    if insert_pos <= end:
        return (start, end + insert_len)
    return (start, end)


def _adjust_annotation_for_insert(start: int, end: int, insert_pos: int, insert_len: int) -> tuple[int, int]:
    """Adjust annotation span for INSERT. Shifts at boundaries, only expands when strictly inside."""
    if insert_pos <= start:
        return (start + insert_len, end + insert_len)
    if insert_pos < end:
        return (start, end + insert_len)
    return (start, end)


def _adjust_span_for_delete(start: int, end: int, del_start: int, del_end: int) -> tuple[int, int] | None:
    """Adjust span for DELETE. Returns None if fully encompassed."""
    del_len = del_end - del_start

    if del_end <= start:
        return (start - del_len, end - del_len)
    if del_start >= end:
        return (start, end)
    if del_start <= start and del_end >= end:
        return None
    if del_start <= start < del_end < end:
        return (del_start, end - del_len)
    if start < del_start < end <= del_end:
        return (start, del_start)
    if start < del_start and del_end < end:
        return (start, end - del_len)
    return (start, end)


def _adjust_annotation_for_replace(
    start: int,
    end: int,
    replace_start: int,
    replace_end: int,
    new_len: int,
) -> tuple[int, int] | None:
    """Adjust annotation span for REPLACE. Deletes on exact match or encompass."""
    delta = new_len - (replace_end - replace_start)

    if replace_start >= end:
        return (start, end)
    if replace_end <= start:
        return (start + delta, end + delta)
    if replace_start <= start and replace_end >= end:
        return None
    if start < replace_start and replace_end < end:
        return (start, end + delta)
    if replace_start <= start < replace_end < end:
        return (replace_start + new_len, end + delta)

    return (start, replace_start + new_len)


def adjust_annotation_span(
    start: int, end: int, edit_start: int, edit_end: int, new_len: int
) -> tuple[int, int] | None:
    """Span after replacing [edit_start, edit_end) with new_len characters; None when the edit removes it."""
    if edit_start == edit_end:
        return _adjust_annotation_for_insert(start, end, edit_start, new_len)
    if new_len == 0:
        return _adjust_span_for_delete(start, end, edit_start, edit_end)
    return _adjust_annotation_for_replace(start, end, edit_start, edit_end, new_len)


def _adjust_continuous_entities(
    entities: dict[tuple[str, str, bool], list[tuple[str, int, int]]], start: int, end: int, new_len: int
) -> dict[str, tuple[int, int]]:
    if start == end:
        return {
            sid: _adjust_continuous_for_insert(left, right, start, new_len)
            for lines in entities.values()
            for sid, left, right in lines
        }
    ordered = sorted(entities.items(), key=lambda item: (item[0][0], item[1][0][1], item[1][-1][2], item[0][1]))
    # One owner per collection: first fully covered entity, otherwise the entity containing the edit's start.
    # Mapping shared boundaries once prevents replacement text being assigned to two neighbors.
    owners: dict[str, int] = {}
    for (collection_id, _, _), lines in ordered:
        left, right = lines[0][1], lines[-1][2]
        if start <= left < right <= end:
            owners.setdefault(collection_id, left)
    for (collection_id, _, _), lines in ordered:
        left, right = lines[0][1], lines[-1][2]
        if left <= start < right:
            owners.setdefault(collection_id, left)

    transformed: dict[str, tuple[int, int]] = {}
    for (collection_id, _, is_page), lines in ordered:

        def boundary(position: int, pivot: int = owners.get(collection_id, start)) -> int:
            if position <= start:
                return position
            if position >= end:
                return position + new_len - (end - start)
            return start if position <= pivot else start + new_len

        if is_page and boundary(lines[0][1]) == boundary(lines[-1][2]):
            raise DataValidationError("Content edits must leave at least one character on every page")
        for sid, left, right in lines:
            adjusted = boundary(left), boundary(right)
            if adjusted[0] < adjusted[1] or left == right:
                transformed[sid] = adjusted
    return transformed


# ---- end of the server's functions -------------------------------------------------------------


def _edit(op):
    """-> (start, end, length of the new text), as the server's content_service reads an operation."""
    if op["type"] == "insert":
        return op["position"], op["position"], len(op["text"])
    return op["start"], op["end"], len(op["text"]) if op["type"] == "replace" else 0


def apply_op_to_segments(segments, op):
    """Replay one operation over segments, each a list of (start, end) lines. Lines the server would delete are
    left out, so a segment it would delete comes back as []. Only the segments the edit touches go through the
    server's function; the others keep their place or shift."""
    start, end, n = _edit(op)
    delta = n - (end - start)
    out, touched = [], {}
    for i, lines in enumerate(segments):
        if not lines or lines[-1][1] < start:
            out.append(lines)
        elif lines[0][0] > end:
            out.append([(a + delta, b + delta) for a, b in lines])
        else:
            out.append(None)
            touched[("", i, False)] = [((i, k), a, b) for k, (a, b) in enumerate(lines)]
    if touched:
        moved = _adjust_continuous_entities(touched, start, end, n)
        for (_, i, _), lines in touched.items():
            out[i] = [moved[sid] for sid, _, _ in lines if sid in moved]
    return out


def apply_op_to_annotations(spans, op):
    """Replay one operation over the spans of table of contents sections, durchens, footnotes or cues. None = the
    server would delete it (for a section: with everything under it)."""
    return [None if s is None else adjust_annotation_span(s[0], s[1], *_edit(op)) for s in spans]


def apply_op_to_spans(spans, op):
    """Replay one operation over a flat list of lines, each taken as a segment of its own. Exact for edits that stay
    inside one line; for an edit over several lines use apply_op_to_segments. None = the server would delete it."""
    return [(s[0] if s else None) for s in apply_op_to_segments([[] if s is None else [s] for s in spans], op)]


def line_ops(old, new, l_segs, b_segs):
    """One replace per changed line, highest position first, taking the live segments (`l_segs`: lines per segment) to
    the note's (`b_segs`). Where the note's segment has fewer lines, its last line replaces all the live lines left in
    that segment. -> ops, or None when a segment would need more lines than it has (that is a re-segmentation)."""
    ops = []
    for a, b in zip(l_segs, b_segs):
        m = len(b)
        if len(a) < m or not m:
            return None
        for i, (x, y) in enumerate(b):
            last = i == m - 1
            s, e = a[i][0], a[-1][1] if last else a[i][1]
            if old[s:e] != new[x:y] or (last and len(a) > m):
                ops.append({"type": "replace", "start": s, "end": e, "text": new[x:y]})
    ops.sort(key=lambda op: op["start"], reverse=True)
    return ops


def apply_op_to_text(text, op):
    if op["type"] == "insert":
        return text[:op["position"]] + op["text"] + text[op["position"]:]
    if op["type"] == "delete":
        return text[:op["start"]] + text[op["end"]:]
    return text[:op["start"]] + op["text"] + text[op["end"]:]


MAX_DIFF = 60_000      # chars per side above which difflib (quadratic) is not run


def make_ops(old, new):
    """Minimal insert/delete/replace ops taking `old` to `new`, positions stated against `old`,
    highest position first so they can be sent in order without re-reading the content.

    The common start and end are trimmed first; only the middle is diffed. If the middle is
    still larger than MAX_DIFF on either side, it becomes one replace — a valid edit whose
    effect on the segment boundaries is replayed like any other (usually: re-segment)."""
    a = 0
    lim = min(len(old), len(new))
    while a < lim and old[a] == new[a]:
        a += 1
    z = 0
    while z < lim - a and old[len(old) - 1 - z] == new[len(new) - 1 - z]:
        z += 1
    o_mid, n_mid = old[a:len(old) - z], new[a:len(new) - z]
    if not o_mid and not n_mid:
        return []
    if len(o_mid) > MAX_DIFF or len(n_mid) > MAX_DIFF:
        if not o_mid:
            return [{"type": "insert", "position": a, "text": n_mid}]
        if not n_mid:
            return [{"type": "delete", "start": a, "end": a + len(o_mid)}]
        return [{"type": "replace", "start": a, "end": a + len(o_mid), "text": n_mid}]
    sm = difflib.SequenceMatcher(None, o_mid, n_mid, autojunk=False)
    ops = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        i1, i2 = i1 + a, i2 + a
        if tag == "equal":
            continue
        if tag == "insert":
            ops.append({"type": "insert", "position": i1, "text": n_mid[j1:j2]})
        elif tag == "delete":
            ops.append({"type": "delete", "start": i1, "end": i2})
        else:
            ops.append({"type": "replace", "start": i1, "end": i2, "text": n_mid[j1:j2]})
    ops.reverse()
    return ops
