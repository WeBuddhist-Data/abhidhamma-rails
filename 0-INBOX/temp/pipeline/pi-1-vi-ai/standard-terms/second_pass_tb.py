"""Second pass (2026-12-05) of the approved standard terms in the pi-1 Vietnamese plain termbase (decisions only).

Reads the assembled termbase and the decision files as they were before this pass (backup-pre-second-pass/termbase/,
copied once), applies second_pass_rules_vi.py (TEXT + TB rules, Pāli = the headword) and its TB_OV hand values to
every sense rendering, and writes
  - ../termbase/decisions-standard.tsv: the row of a changed sense is replaced (or added) there, unless the sense has
    its decision in decisions.tsv / decisions-user.tsv, where the term column is patched instead (one decision per
    headword|index across all decision files);
  - tb-changes-second-pass.tsv (headword, index, old, new, rules).
Always rebuilt from the backups, so it is rerunnable. Then run:
  python -I -X utf8 -B 0-INBOX/temp/pipeline/termbase_assemble.py 1 vietnamese vi-ai plain

usage: python -I -X utf8 -B second_pass_tb.py [--dry]
"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import standard_rules_vi as S
import second_pass_rules_vi as R2

BOOK = "1"
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
TBFILE = os.path.join(ROOT, "AI_translation", "vietnamese", f"pi-{BOOK}-pali-vietnamese-termbase-plain.md")
DEC = os.path.join(HERE, "..", "termbase")
BAK = os.path.join(HERE, "backup-pre-second-pass", "termbase")
FILES = ["decisions-standard.tsv", "decisions.tsv", "decisions-user.tsv"]
STAMP = "standard terms second pass 2026-12-05"


def ensure_backup():
    os.makedirs(BAK, exist_ok=True)
    for f in [TBFILE] + [os.path.join(DEC, x) for x in FILES]:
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
    rules = R2.compiled(tb=True)
    changes = []
    for hw, i, tag, term in senses():
        key = f"{hw}|{i}"
        lg = []
        new = R2.TB_OV.get(key) or S.apply(hw, term, rules, lg)
        if new != term:
            changes.append((hw, i, term, new, ",".join(sorted({x[0] for x in lg})) or "hand"))
    owner = {}
    for f in FILES:
        for line in open(os.path.join(BAK, f), encoding="utf-8-sig").read().splitlines():
            if line.strip() and not line.startswith("#"):
                owner[line.split("\t")[0].strip()] = f
    patch = {f: {} for f in FILES}
    for hw, i, old, new, lem in changes:
        key = f"{hw}|{i}"
        patch[owner.get(key, "decisions-standard.tsv")][key] = (new, lem)
    print("senses changed:", len(changes), "|", {f: len(v) for f, v in patch.items()})
    for c in changes:
        print("  " + "\t".join(map(str, c)))
    if dry:
        return
    with open(os.path.join(HERE, "tb-changes-second-pass.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write("headword\tindex\told\tnew\trules\n")
        for c in changes:
            fo.write("\t".join(map(str, c)) + "\n")
    for f in FILES:
        out, done = [], set()
        for line in open(os.path.join(BAK, f), encoding="utf-8-sig").read().splitlines():
            if line.strip() and not line.startswith("#"):
                p = line.split("\t")
                k = p[0].strip()
                if k in patch[f]:
                    new, lem = patch[f][k]
                    why = p[2] if len(p) > 2 else ""
                    line = "\t".join([p[0], new, (why + "; " if why else "") + f"{STAMP}: {lem}"])
                    done.add(k)
            out.append(line)
        for k, (new, lem) in patch[f].items():
            if k not in done:
                out.append(f"{k}\t{new}\t{STAMP}: {lem}")
        with open(os.path.join(DEC, f), "w", encoding="utf-8", newline="\n") as fo:
            fo.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main("--dry" in sys.argv)
