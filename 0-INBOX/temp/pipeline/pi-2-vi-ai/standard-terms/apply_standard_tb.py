"""Step A: standard Buddhist terms in the pi-2 Vietnamese plain termbase (decisions only; the assembler builds the file).

Reads the termbase as it was before this step (backup-pre-standard/termbase/, made once from AI_translation), applies
standard_rules_vi.py to every sense rendering (Pāli = the headword) plus the hand overrides below, and writes
  - ../termbase/decisions-standard.tsv  for senses without an earlier decision;
  - the term column of ../termbase/decisions.tsv / decisions-user.tsv / decisions-review.tsv for senses that already had a decision there
    (always rebuilt from the backed-up originals, so the script is rerunnable);
  - tb-changes.tsv (headword, index, old, new) for the review and for apply_standard_vi.py.
Then run: python -I -X utf8 -B 0-INBOX/temp/pipeline/termbase_assemble.py 2 vietnamese vi-ai plain

usage: python -I -X utf8 -B apply_standard_tb.py [--dry]
"""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import standard_rules_vi as S

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
TBFILE = os.path.join(ROOT, "AI_translation", "vietnamese", "pi-2-pali-vietnamese-termbase-plain.md")
DEC = os.path.join(HERE, "..", "termbase")
BAK = os.path.join(HERE, "backup-pre-standard", "termbase")
OLD_DEC = ["decisions.tsv", "decisions-user.tsv", "decisions-review.tsv"]
STAMP = "standard terms 2026-12-04"

# hand overrides (key -> new rendering, where the component rules cannot give the right form) and
# senses the rules touch but that must stay (key -> reason): see member_overrides.py
from member_overrides import OV as OVERRIDE, KEEP  # noqa: E402


def ensure_backup():
    os.makedirs(BAK, exist_ok=True)
    for f in [TBFILE] + [os.path.join(DEC, x) for x in OLD_DEC]:
        dst = os.path.join(BAK, os.path.basename(f))
        if not os.path.exists(dst):
            shutil.copyfile(f, dst)


def senses():
    for line in open(os.path.join(BAK, os.path.basename(TBFILE)), encoding="utf-8-sig").read().splitlines():
        if not line.strip():
            continue
        hw, body = line.split(": {", 1)
        for i, s in enumerate(body[:-1].split("; ")):
            tag, term = s.rsplit(": ", 1)
            yield hw, i, tag, term


def main(dry):
    ensure_backup()
    rules = S.compiled()
    changes = []
    for hw, i, tag, term in senses():
        key = f"{hw}|{i}"
        lg = []
        new = OVERRIDE.get(key) or S.apply(hw, term, rules, lg)
        if key in KEEP:
            new = term
        if new != term:
            lemmas = sorted({x[0] for x in lg}) or ["hand"]
            changes.append((hw, i, term, new, ",".join(lemmas)))
    print("senses changed:", len(changes))
    old_keys = {}
    for f in OLD_DEC:
        for n, line in enumerate(open(os.path.join(BAK, f), encoding="utf-8-sig").read().splitlines()):
            if line.strip() and not line.startswith("#"):
                old_keys[line.split("\t")[0].strip()] = f
    std, patch = [], {f: {} for f in OLD_DEC}
    for hw, i, old, new, lem in changes:
        key = f"{hw}|{i}"
        if key in old_keys:
            patch[old_keys[key]][key] = new
        else:
            std.append(f"{key}\t{new}\t{STAMP}: {lem}")
    if dry:
        for c in changes:
            print("\t".join(map(str, c)))
        print("patched in old decision files:", {f: len(v) for f, v in patch.items()})
        return
    with open(os.path.join(HERE, "tb-changes.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write("headword\tindex\told\tnew\tlemmas\n")
        for c in changes:
            fo.write("\t".join(map(str, c)) + "\n")
    with open(os.path.join(DEC, "decisions-standard.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write(f"# pi-2 Vietnamese plain termbase: approved standard Buddhist terms ({STAMP}; vi-standard-terms/"
                 "standard-terms-proposed.tsv + APPROVED.md). Made by ../standard-terms/apply_standard_tb.py. "
                 "Only the Buddhist-term part of each rendering changes; senses that already had a decision are "
                 "changed in decisions.tsv / decisions-user.tsv / decisions-review.tsv instead.\n")
        fo.write("\n".join(std) + "\n")
    for f in OLD_DEC:
        out = []
        for line in open(os.path.join(BAK, f), encoding="utf-8-sig").read().splitlines():
            if line.strip() and not line.startswith("#"):
                p = line.split("\t")
                k = p[0].strip()
                if k in patch[f]:
                    p[1] = patch[f][k]
                    p[2:] = [(p[2] + "; " if len(p) > 2 and p[2] else "") + STAMP] if True else p[2:]
                    line = "\t".join(p)
            out.append(line)
        open(os.path.join(DEC, f), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("decisions-standard.tsv:", len(std), "| patched:", {f: len(v) for f, v in patch.items()})


if __name__ == "__main__":
    main("--dry" in sys.argv)
