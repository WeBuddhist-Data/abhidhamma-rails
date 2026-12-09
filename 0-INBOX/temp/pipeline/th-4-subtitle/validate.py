"""Check a part's output (parts/part-N-output.json) for the Thai th-4 marker work.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/th-4-subtitle/validate.py N [N ...]
Exit code 0 only when every check passes."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import blocks, strip, TH  # noqa: E402

H = Path(__file__).parent
spec = json.loads((H / "parts" / "spec.json").read_text(encoding="utf-8"))
tb = blocks(TH)
norm = lambda s: re.sub(r"\s+", " ", s.replace("↩️", "")).strip()
bad = 0
for n in sys.argv[1:]:
    errs, sp = [], spec[n]
    pos = {p: k for k, p in enumerate(sp["pali"])}
    try:
        out = json.loads((H / "parts" / f"part-{n}-output.json").read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"part {n}: cannot read output: {e}"); bad += 1; continue
    ids = [b["id"] for b in out.get("blocks", [])]
    if ids != sp["thai"]:
        errs.append(f"Thai block ids differ from the input: missing {[b for b in sp['thai'] if b not in ids][:5]}, "
                    f"extra {[b for b in ids if b not in sp['thai']][:5]}")
    last, linked, npieces, shared, multi = -1, set(), 0, 0, 0
    for b in out.get("blocks", []):
        pcs = b.get("pieces") or []
        if not pcs:
            errs.append(f"{b['id']}: no pieces"); continue
        npieces += len(pcs)
        if b["id"] in tb and norm(strip(tb[b["id"]])) != " ".join(norm(p["text"]) for p in pcs):
            want, got = norm(strip(tb[b["id"]])), " ".join(norm(p["text"]) for p in pcs)
            k = next((i for i, (x, y) in enumerate(zip(want, got)) if x != y), min(len(want), len(got)))
            errs.append(f"{b['id']}: pieces do not rebuild the Thai text (cut inside a word, or text changed) "
                        f"at char {k}: Thai {want[max(0, k - 25):k + 25]!r} / pieces {got[max(0, k - 25):k + 25]!r}")
        for j, p in enumerate(pcs):
            ln = p.get("pali") or []
            if not ln:
                errs.append(f"{b['id']} piece {j + 1}: no Pali link"); continue
            unk = [x for x in ln if x not in pos]
            if unk:
                errs.append(f"{b['id']} piece {j + 1}: Pali ids not in this part: {unk}"); continue
            ix = [pos[x] for x in ln]
            if ix != list(range(ix[0], ix[0] + len(ix))):
                errs.append(f"{b['id']} piece {j + 1}: links not consecutive Pali pieces in order: {ln}")
            if ix[0] < last:
                errs.append(f"{b['id']} piece {j + 1}: links go back ({ln[0]} after {sp['pali'][last]})")
            if ix[0] == last:
                shared += 1
            if ix[0] > last + 1 and not all(sp["pali"][k] in {u["id"] for u in out.get("unlinked_pali", [])}
                                            for k in range(last + 1, ix[0])):
                errs.append(f"{b['id']} piece {j + 1}: skips Pali {sp['pali'][last + 1:ix[0]][:4]} without listing them in unlinked_pali")
            multi += len(ln) > 1
            last = max(last, ix[-1])
            linked.update(ln)
    unl = {u["id"] for u in out.get("unlinked_pali", [])}
    miss = [p for p in sp["pali"] if p not in linked and p not in unl]
    if miss:
        errs.append(f"Pali pieces neither linked nor listed in unlinked_pali: {len(miss)} {miss[:8]}")
    both = [p for p in unl if p in linked]
    if both:
        errs.append(f"listed as unlinked but also linked: {both[:5]}")
    print(f"part {n}: {len(ids)} Thai blocks, {npieces} Thai pieces for {len(sp['pali'])} Pali pieces; "
          f"{shared} Pali pieces shared by two Thai pieces, {multi} Thai pieces linked to 2+ Pali pieces, "
          f"{len(unl)} Pali pieces unlinked -> {'OK' if not errs else str(len(errs)) + ' error(s)'}")
    for e in errs[:40]:
        print("   ", e)
    bad += bool(errs)
sys.exit(1 if bad else 0)
