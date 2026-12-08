"""Third pass (2026-12-05) of the standard terms in the pi-1 Vietnamese plain termbase (decisions only).

Reads the assembled termbase and the decision files as they were before this pass (backup-pre-third-pass/termbase/,
copied once), applies the hand values TB_OV of third_pass_rules_vi.py (headword|index -> (old, new); the old value is
asserted against the assembled termbase) and writes
  - ../termbase/decisions-standard.tsv: the row of a changed sense is replaced (or added) there, unless the sense has
    its decision in decisions.tsv / decisions-user.tsv, where the term column is patched instead (one decision per
    headword|index across all decision files);
  - tb-changes-third-pass.tsv (headword, index, old, new, file).
Always rebuilt from the backups, so it is rerunnable. Then run:
  python -I -X utf8 -B 0-INBOX/temp/pipeline/termbase_assemble.py 1 vietnamese vi-ai plain

usage: python -I -X utf8 -B third_pass_tb.py [--dry]
"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import third_pass_rules_vi as R3
from third_pass_vi import read, write, retry

BOOK = "1"
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
TBFILE = os.path.join(ROOT, "AI_translation", "vietnamese", f"pi-{BOOK}-pali-vietnamese-termbase-plain.md")
DEC = os.path.join(HERE, "..", "termbase")
BAK = os.path.join(HERE, "backup-pre-third-pass", "termbase")
FILES = ["decisions-standard.tsv", "decisions.tsv", "decisions-user.tsv"]
STAMP = "standard terms third pass 2026-12-05"


def ensure_backup():
    os.makedirs(BAK, exist_ok=True)
    for f in [TBFILE] + [os.path.join(DEC, x) for x in FILES]:
        dst = os.path.join(BAK, os.path.basename(f))
        if not os.path.exists(dst):
            retry(lambda: shutil.copyfile(f, dst))


def senses():
    out = {}
    for line in read(os.path.join(BAK, os.path.basename(TBFILE)), "utf-8-sig").splitlines():
        if not line.strip():
            continue
        hw, body = line.split(": {", 1)
        for i, s in enumerate(body[:-1].split("; ")):
            tag, term = s.rsplit(": ", 1)
            out[f"{hw}|{i}"] = term
    return out


def main(dry):
    ensure_backup()
    have = senses()
    owner = {}
    for f in FILES:
        for line in read(os.path.join(BAK, f), "utf-8-sig").splitlines():
            if line.strip() and not line.startswith("#"):
                owner[line.split("\t")[0].strip()] = f
    patch = {f: {} for f in FILES}
    changes = []
    for key, (old, new) in R3.TB_OV.items():
        assert have.get(key) == old, (key, have.get(key), old)
        f = owner.get(key, "decisions-standard.tsv")
        patch[f][key] = new
        changes.append((*key.split("|"), old, new, f))
    print("senses changed:", len(changes), "|", {f: len(v) for f, v in patch.items()})
    for c in changes:
        print("  " + "\t".join(c))
    if dry:
        return
    write(os.path.join(HERE, "tb-changes-third-pass.tsv"),
          "headword\tindex\told\tnew\tfile\n" + "".join("\t".join(c) + "\n" for c in changes))
    for f in FILES:
        out, done = [], set()
        for line in read(os.path.join(BAK, f), "utf-8-sig").splitlines():
            if line.strip() and not line.startswith("#"):
                p = line.split("\t")
                k = p[0].strip()
                if k in patch[f]:
                    why = p[2] if len(p) > 2 else ""
                    line = "\t".join([p[0], patch[f][k], (why + "; " if why else "") + STAMP])
                    done.add(k)
            out.append(line)
        for k, new in patch[f].items():
            if k not in done:
                out.append(f"{k}\t{new}\t{STAMP}")
        write(os.path.join(DEC, f), "\n".join(out) + "\n")


if __name__ == "__main__":
    main("--dry" in sys.argv)
