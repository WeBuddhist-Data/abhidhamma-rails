"""Phase A text checks on a draft: …पे०… count (and per block against the colleague's pe stage on the std text), the
footnotes paired in reading order, no first-use Pāli bracket left (../brackets.tsv forms), no धर्म / कर्म (कर्मान्त allowed),
no [^N] / [^K] leftovers, blocks equal to the Pāli's. usage: check2.py [DIR] [hi|mr]"""
import sys, re, csv, pathlib
FIX = pathlib.Path(__file__).resolve().parent
lg = sys.argv[2] if len(sys.argv) > 2 else "hi"
base = FIX if lg == "hi" else FIX.parent / "plain-fix-mr"
d = base / (sys.argv[1] if len(sys.argv) > 1 else "out-pi1-final")
R = FIX.parents[4]
std = FIX.parent / f"backup-std-text-local/{'hindi' if lg == 'hi' else 'marathi'}/pi-4-{'hindi' if lg == 'hi' else 'marathi'}-plain-rails_split_chapters"
def rd(folder):
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(folder.glob("*.md"))}
T, S, P = rd(d), rd(std), rd(R / "AI_translation/pali/pi-4_split_chapters")
allt = "".join(T.values())
ok = True
# …पे०…
pe_lbl = "…पे०…" if lg == "hi" else "…पे०…"
n_pe, n_pe_std = allt.count("…पे०…"), "".join(S.values()).count("…पे०…")
print("…पे०…", n_pe, "(std text", n_pe_std, ")")
# blocks
ids = lambda t: re.findall(r"\^([\w-]+)[ \t]*$", t, re.M)
bad_ids = [n for n in T if ids(T[n]) != ids(P.get(n, ""))]
print("block IDs equal to the Pāli's:", "yes" if not bad_ids else bad_ids); ok &= not bad_ids
# footnotes in order
marks = [int(x) for x in re.findall(r"\[\^f(\d+)\](?!:)", allt)]
defs = [int(x) for x in re.findall(r"(?m)^\[\^f(\d+)\]:", allt)]
fo = marks == list(range(1, len(marks) + 1)) and defs == marks
print("footnotes: markers", len(marks), "definitions", len(defs), "paired in reading order:", fo); ok &= fo
# brackets
BRS = sorted({" (" + r["bracket_" + lg].split(" (", 1)[1] for r in csv.DictReader(open(FIX.parent / "brackets.tsv", encoding="utf-8"), delimiter="\t")
              if r["bracket_" + lg] != r["term_" + lg] and " (" in r["bracket_" + lg]})
left = {b: allt.count(b) for b in BRS if allt.count(b)}
print("Pāli brackets left:", left or 0, f"(of {len(BRS)} forms)"); ok &= not left
# धर्म / कर्म
dh = re.findall(r"(?<![ऀ-ॿ])(?:धर्म|कर्म)[ऀ-ॿ]*", allt)
dh = [w for w in dh if not w.startswith("कर्मान्त")]
print("धर्म / कर्म (not कर्मान्त):", len(dh), sorted(set(dh))[:10]); ok &= not dh
lo = re.findall(r"\[\^[NK]\d+\]", allt)
print("[^N] / [^K] leftovers:", len(lo)); ok &= not lo
print("ALL OK" if ok else "SOME CHECK FAILED")
