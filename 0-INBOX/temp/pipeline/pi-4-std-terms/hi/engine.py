"""Rule engine (pi-4 copy, 2026-12-03, of ../../pi-3-std-terms/hi/engine.py; unchanged), first written for the Hindi pi-1 practitioner version.

A Family has a Pāli spec (regex, optionally 'A MINUS B MINUS C' = count(A) - count(B) - ...), and a list of
Hindi substitutions. In every block whose Pāli has the term, the substitutions are applied and their
match count is compared with the Pāli count. Blocks where the counts differ are mismatches; blocks
whose Hindi has the old wording but whose Pāli lacks the term are 'hindi-only' and are left unchanged
unless a resolution says 'apply'. Every mismatch must carry a resolution (read by hand), or the run fails.

Agreement rules (Agr) are plain substitutions applied to all blocks (they only match new-term contexts),
each with an expected count.
"""
import re, sys
from common import L, mask, load

W = r"(?<![" + L + r"])"     # no Devanagari letter before
E = r"(?![" + L + r"])"      # no Devanagari letter after


class Pali:
    def __init__(self, spec):
        parts = spec.split(" MINUS ")
        self.pos = re.compile(parts[0]); self.neg = [re.compile(x) for x in parts[1:]]
    def count(self, t):
        return max(len(self.pos.findall(t)) - sum(len(r.findall(t)) for r in self.neg), 0)


class Family:
    def __init__(self, key, pali, subs, expected=None, res=None, note="", auto=None, honly=None, func=None):
        self.key, self.pali, self.expected, self.note, self.auto = key, Pali(pali), expected, note, auto
        self.func, self.log = func, {}  # func(masked) -> (text, n, log): a whole-block transform (dhamma step)
        self.honly = honly  # reason for leaving Hindi-only blocks unchanged (the old word renders something else there)
        self.subs = [(re.compile(a), b) for a, b in subs]
        self.res = res or {}          # block -> (action, reason); action in ok / apply / skip
        self.kind = "family"


class Agr:
    def __init__(self, key, subs, expected=None, note=""):
        self.key, self.expected, self.note = key, expected, note
        self.subs = [(re.compile(a), b) for a, b in subs]
        self.kind = "agr"


def _win(r, i, p, h, m, pt, W):
    def w(t, rx):
        o = [t[max(0, x.start()-W):x.end()+W].replace("\n", " / ") for x in rx.finditer(t)][:4]
        return " ‖ ".join(o) if o else "(none)"
    print(f"--- {r.key} [{i}] P={p} H={h}")
    print("  P:", w(pt, re.compile(r.pali.pos.pattern, re.I)))
    print("  H:", w(m, re.compile("|".join("(?:%s)" % rx.pattern for rx, _ in r.subs))))


def run(rules, data, P, show=(), W=45, Pd=None):
    """data: list of (chapter, blocks, tail) -- modified in place. Returns (report rows, mismatch rows, errors)."""
    rows, mm, errors = [], [], []
    for r in rules:
        if r.kind == "agr":
            n = 0
            for ch, bl, _ in data:
                for b in bl:
                    m, restore = mask(b[1])
                    for rx, rep in r.subs:
                        m, k = rx.subn(rep, m); n += k
                    b[1] = restore(m)
            ok = r.expected is None or n == r.expected
            rows.append(("agr", r.key, n, r.expected, "", ok))
            if not ok: errors.append(f"{r.key}: {n} != {r.expected}")
            continue
        tot_p = tot_h = applied = 0; used = set()
        for ch, bl, _ in data:
            for b in bl:
                i = b[0]; p = r.pali.count(P[i])
                m, restore = mask(b[1])
                m2, h, flog = m, 0, {}
                if r.func:
                    m2, h, flog = r.func(m)
                for rx, rep in r.subs:
                    m2, k = rx.subn(rep, m2); h += k
                act = r.res.get(i)
                if act: used.add(i)
                elif r.auto and p != h:
                    act = r.auto(i, P[i], m, p, h)
                if act is None and p == 0 and h > 0 and r.honly:
                    act = ("skip", r.honly)
                if p == 0 and h == 0:
                    continue
                do = p > 0
                status = ""
                if p != h:
                    if act is None:
                        status = "UNRESOLVED"; errors.append(f"{r.key} {i}: Pāli {p} Hindi {h}")
                        if r.key in show or "ALL" in show:
                            _win(r, i, p, h, m, Pd[i] if Pd else P[i], W)
                    else:
                        status = act[0]
                        if act[0] == "apply": do = True
                        elif act[0] == "skip": do = False
                    mm.append((r.key, i, p, h, status, act[1] if act else ""))
                elif act is not None and act[0] == "skip":
                    do = False; mm.append((r.key, i, p, h, "skip", act[1]))
                if act is not None and act[0] == "custom":
                    m2, h = m, 0
                    for a, rep in act[2]:
                        m2, k = re.subn(a, rep, m2); h += k
                    do = True
                if do and h and not hasattr(r, "first"):
                    subs_ = act[2] if (act is not None and act[0] == "custom") else [(rx.pattern, rep) for rx, rep in r.subs]
                    best = None
                    for a, rep in subs_:
                        x = re.search(a, m)
                        if x and (best is None or x.start() < best[0]):
                            best = (x.start(), x.group(0), x.expand(rep) if isinstance(rep, str) else rep(x))
                    if r.func and best is None:
                        best = (0, "", "")
                    r.first = (i, best[1], best[2])
                if do:
                    tot_p += p; applied += h
                    b[1] = restore(m2)
                    for k_, v_ in flog.items():
                        r.log[k_] = r.log.get(k_, 0) + v_
        unused = set(r.res) - used
        if unused: errors.append(f"{r.key}: resolutions for blocks without matches: {sorted(unused)[:5]}")
        ok = r.expected is None or applied == r.expected
        rows.append(("family", r.key, applied, r.expected, tot_p, ok))
        if not ok: errors.append(f"{r.key}: applied {applied} != expected {r.expected}")
    return rows, mm, errors
