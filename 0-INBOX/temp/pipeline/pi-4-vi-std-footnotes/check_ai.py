"""Scratch checks for the pi-4 list: (1) the rows on the AI_translation copy (same first block and words?);
(2) markers ([^dN] / [^fN]) that touch a term-note spot in the track and AI copies; (3) term markers before each
existing [^fN] of the two copies. usage: python -I -X utf8 -B check_ai.py"""
import re, sys
sys.path.insert(0, "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-4-vi-std-footnotes")
import build_list as B
import vi_text as V
AI = "D:/Work/OpenPecha/abhidhamma-rails/AI_translation/vietnamese/pi-4-vietnamese-plain.md"
MK = re.compile(r"\[\^[df]\d+\]|↩️")


def strip_map(raw):
    """raw line (block id removed) -> (stripped text, list mapping stripped index -> raw index)"""
    keep, i = [], 0
    while i < len(raw):
        k = MK.match(raw, i)
        if k:
            i = k.end(); continue
        keep.append(i); i += 1
    txt = "".join(raw[j] for j in keep)
    lead = len(txt) - len(txt.lstrip())
    return txt.strip(), keep[lead:lead + len(txt.strip())]


def spots(path):
    lines = V.running_lines(path)
    _, is_title, order = B.setup(lines)
    raw = open(path, encoding="utf-8").read().split("\n")
    res = {}
    for r in B.R:
        h = B.find(lines, is_title, order, r)
        if not h:
            res[r["term"]] = None; continue
        pos, off, bid, ln, t, m = h
        s = raw[ln - 1].strip()
        mb = V.BID.search(s)
        body = s[: mb.start()] if mb else s
        txt, mp = strip_map(body)
        assert txt == t, (r["term"], ln)
        r0, r1 = mp[m.start()], mp[m.end() - 1] + 1
        inside = MK.findall(body[r0:r1])
        after = re.match(r"(?:\[\^[df]\d+\])+", body[r1:])
        res[r["term"]] = (bid, m.group(0), ln, r1, [x for x in inside if x != "↩️"], after.group(0) if after else "")
    return res, raw


tr, raw_t = spots(V.TRACK)
ai, raw_a = spots(AI)


def report():
    diff = [k for k in tr if not ai[k] or tr[k][:2] != ai[k][:2]]
    print("rows differing track/AI:", diff or 0)
    for name, res in (("track", tr), ("AI", ai)):
        for k, v in res.items():
            if v and (v[4] or v[5]):
                print(name, "marker at/in note spot:", k, v[0], "inside:", v[4], "after:", v[5])
    for name, res, raw in (("track", tr, raw_t), ("AI", ai, raw_a)):
        pts = sorted((v[2], v[3]) for v in res.values() if v)
        for i, s in enumerate(raw):
            if s.startswith("[^"):
                continue
            for m in re.finditer(r"\[\^(f\d+)\]", s):
                n = sum(1 for p in pts if p <= (i + 1, m.start()))
                print(name, m.group(1), "line", i + 1, "term markers before it:", n)


if __name__ == "__main__":
    report()
