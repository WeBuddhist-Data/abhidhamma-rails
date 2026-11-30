"""residual.py: after agree.py, flag swapped nouns (gender changed) whose neighbouring agreeing word still shows the old
gender only (one word before, skipping invariant words; the next words up to a finite verb). Prints unique windows."""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import agree as A

def tgt_ok(w, g1):
    """w is a valid agreeing form for gender g1 (either number)"""
    for tb in A.PRON.values():
        if w in tb[g1]: return True
    for rx, key in ((A.PART_RE, "ला"), (A.NAR_RE, "णारा"), (A.GEN_RE, "चा")):
        m = rx.match(w)
        if m and m.group(2) in A.SUFF[key][g1]: return True
    m = A.VERB_RE.match(w)
    if m and (m.group(2) == "ात" or m.group(2) == {"m": "ो", "f": "े", "n": "े"}[g1]): return True
    return False

def old_only(w, g0, g1):
    if tgt_ok(w, g1): return False
    return A.conv(w, g0, g1, None) is not None or (A.VERB_RE.match(w) and A.verb_conv(w, g0, g1, None))

out = collections.Counter(); first = {}
data = load(STAGE2)
for ch, bl, _ in data:
    for b in bl:
        m, restore = mask(b[1])
        after = A.process(m, b[0])
        # locate nouns via the tagged text: tokens
        parts = re.split(r"(\s+)", m); toks = parts[0::2]
        parts2 = re.split(r"(\s+)", after); toks2 = parts2[0::2]
        if len(toks) != len(toks2): continue
        for i, tk in enumerate(toks):
            mt = A.TAGRE.search(tk)
            if not mt: continue
            g0, g1 = A.START[mt.group(1)]
            flags = []
            # before
            k = i - 1
            while k >= 0:
                l, w, t = A.split_tok(toks2[k])
                if w in A.INV or w in A.NUM or re.fullmatch(r"\d+", w) or w == "वेळी" or w == "त्या" and k + 1 < len(toks2) and A.split_tok(toks2[k+1])[1] == "वेळी":
                    k -= 1; continue
                if not t and old_only(w, g0, g1): flags.append(k)
                break
            # after
            k = i + 1; steps = 0
            while k < len(toks2) and steps < 4:
                l, w, t = A.split_tok(toks2[k]); steps += 1
                if old_only(w, g0, g1) and not w.startswith(("असलेल", "नसलेल")): flags.append(k); break
                if A.VERB_RE.match(w) or t: break
                k += 1
            if flags:
                lo, hi = max(0, i - 5), min(len(toks2), i + 6)
                w = " ".join(toks2[lo:hi]).replace("\n", " / ")
                w = re.sub(r"[-]", "", w)
                key = f"{g0}>{g1} {mt.group(2)} :: {w}"
                out[key] += 1; first.setdefault(key, b[0])
for k, v in sorted(out.items(), key=lambda x: -x[1]):
    print(v, first[k], k)
print(len(out), sum(out.values()), file=sys.stderr)
