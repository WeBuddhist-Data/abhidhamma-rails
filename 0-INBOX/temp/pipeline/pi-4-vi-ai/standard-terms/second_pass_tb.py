"""Second pass of the approved standard terms: pi-4 termbase decisions (2026-12-05).

Each key (headword|sense index) gets the new term: changed in place in the decisions file that already holds it (stamp
«standard terms second pass 2026-12-05» appended to the reason), else added to decisions-standard.tsv. The decision
files are copied once to backup-pre-second-pass/termbase/ and every run starts from that copy (rerunnable).
Then: python -I -X utf8 -B ../../termbase_assemble.py 4 vietnamese vi-ai plain
Log: second-pass-tb.tsv (key, file, old, new).
"""
import os, glob, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.join(HERE, "..", "termbase")
BAK = os.path.join(HERE, "backup-pre-second-pass", "termbase")
STAMP = "standard terms second pass 2026-12-05"

NEW = {
    # nimitta «tướng»; the sense-restraint formula «bằng mắt / tai / mũi / lưỡi» (wording review A10; the only
    # cakkhunā|0 uses besides are the eye similes «con mắt» ^4-104 to 4-106)
    "nimitta|0": "tướng chung", "cakkhunā|0": "mắt", "sotena|0": "tai", "ghānena|0": "mũi", "jivhāya|0": "lưỡi",
    # kammaññatā «thích dụng», santuṭṭhitā «tri túc»
    "kammaniye|0": "thích dụng", "santuṭṭhitā|0": "tri túc", "asantuṭṭhitā|0": "sự không tri túc",
    "santuṭṭho|0": "tri túc",
    # gilānapaccayabhesajja «y dược» (bhesajjāni of the sick-man simile stays «thuốc men»)
    "bhesajja|0": "y dược",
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
    with open(os.path.join(HERE, "second-pass-tb.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write("key\tfile\told\tnew\n")
        for x in log:
            fo.write("\t".join(x) + "\n")
    print("senses changed:", len(log), "| in place:", sum(1 for x in log if "(new)" not in x[1]),
          "| added:", sum(1 for x in log if "(new)" in x[1]))


if __name__ == "__main__":
    main()
