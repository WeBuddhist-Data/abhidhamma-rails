"""Third pass of the standard terms (user decisions 2026-12-05, APPROVED.md last section): pi-4 termbase decisions.

Each key (headword|sense index) gets the new term: changed in place in the decisions file that already holds it (stamp
«standard terms third pass 2026-12-05 …» appended to the reason), else added to decisions-standard.tsv. The decision
files are copied once to backup-pre-third-pass/termbase/ and every run starts from that copy (rerunnable).
Then: python -I -X utf8 -B ../../termbase_assemble.py 4 vietnamese vi-ai plain
Log: third-pass-tb.tsv (key, file, old, new).
"""
import os, glob, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.join(HERE, "..", "termbase")
BAK = os.path.join(HERE, "backup-pre-third-pass", "termbase")
STAMP = "standard terms third pass 2026-12-05 (APPROVED.md A1, A2, A4, C)"

NEW = {
    # A1 niddesa «xiển minh», A2 uddesa «xiển thuật» (as pi-6 «Phần xiển minh / xiển thuật»)
    "Niddeso|0": "xiển minh", "niddese|0": "phần xiển minh", "uddeso|0": "phần xiển thuật",
    # A4 anuseti «tiềm ẩn» (was «âm ỉ», review decision 11)
    "anuseti|0": "tiềm ẩn",
    # chandikā «có ý muốn» (as pi-5, pi-2; acchandikā has no headword of its own here)
    "chandikā|0": "có ý muốn",
}


def main():
    os.makedirs(BAK, exist_ok=True)
    files = sorted(glob.glob(os.path.join(TB, "decisions*.tsv")))
    for f in files:
        b = os.path.join(BAK, os.path.basename(f))
        if not os.path.exists(b):
            shutil.copyfile(f, b)
    NL, data = {}, {}
    for f in files:
        name = os.path.basename(f)
        raw = open(os.path.join(BAK, name), "rb").read().decode("utf-8")
        NL[name] = "\r\n" if "\r\n" in raw else "\n"  # the decision files are CRLF: keep their line ends
        data[name] = raw.split(NL[name])
    done, log = set(), []
    for name, lines in data.items():
        for i, l in enumerate(lines):
            if not l.strip() or l.startswith("#"):
                continue
            p = l.split("\t")
            k = p[0].strip()
            if k in NEW:
                assert k not in done, k
                done.add(k)
                if p[1].strip() != NEW[k]:
                    log.append((k, name, p[1], NEW[k]))
                    p[1] = NEW[k]
                    p[2:] = [(p[2] + "; " if len(p) > 2 and p[2] else "") + STAMP]
                    lines[i] = "\t".join(p)
    std = data["decisions-standard.tsv"]
    while std and std[-1] == "":
        std.pop()
    for k, v in NEW.items():
        if k not in done:
            std.append(f"{k}\t{v}\t{STAMP}")
            log.append((k, "decisions-standard.tsv (new)", "", v))
    std.append("")
    for name, lines in data.items():
        with open(os.path.join(TB, name), "w", encoding="utf-8", newline="") as fo:
            fo.write(NL[name].join(lines))
    with open(os.path.join(HERE, "third-pass-tb.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write("key\tfile\told\tnew\n")
        for x in log:
            fo.write("\t".join(x) + "\n")
    print("senses changed:", len(log), "| in place:", sum(1 for x in log if "(new)" not in x[1]),
          "| added:", sum(1 for x in log if "(new)" in x[1]))


if __name__ == "__main__":
    main()
