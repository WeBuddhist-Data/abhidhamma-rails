import csv, re
from pathlib import Path
R = Path("."); H = R / "0-INBOX/temp/pipeline/my-variants"
ED = {"sī.": "Sri Lankan", "syā.": "Thai", "ka.": "Cambodian", "kaṃ.": "Cambodian", "pī.": "PTS", "bahūsu": "many", "sabbattha": "all", "?": "editor's suggestion"}
def line_of(n):
    out = {}
    for i, l in enumerate((R / f"AI_translation/burmese/pi-{n}-burmese-plain.md").read_text(encoding="utf-8").split("\n"), 1):
        m = re.search(r"\^([\w-]+)\s*$", l)
        if m: out[m.group(1)] = i
    return out
L = ["# Burmese variants and footnotes: review (2026-12-07)", "",
     "Each inline note of the Burmese is matched to what the Pāli root made of it (durchen `dK` and/or footnote `fN`).",
     "The AI_translation book file gets every note, numbered as the Pāli. The track copy (uploaded) keeps only the durchens whose other",
     "reading means something different in Burmese, their tail footnotes, and the standalone footnotes (citations, remarks), renumbered.",
     "Edition names (approved): သီရိလင်္ကာမူ, ထိုင်းမူ, ကမ္ဘောဒီးယားမူ, ပါဠိစာပေအသင်းမူ, မူအများ, မူအားလုံး, တည်းဖြတ်သူ၏ အကြံပြုချက်.", "",
     "| Book | Notes | Durchens (all) | Kept in track | Footnotes (all) | Kept in track | Subtitle copy |", "|---|---|---|---|---|---|---|"]
kept = {}
for n in range(1, 8):
    rows = list(csv.DictReader(open(H / f"inv-pi-{n}.tsv", encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
    d = [r for r in rows if any(k[0] == "d" for k in r["pali_keys"].split())]
    f = [r for r in rows if any(k[0] == "f" for k in r["pali_keys"].split())]
    kd = [r for r in d if r["same_in_my"] == "no"]
    kf = [r for r in f if (r in kd) or (not any(k[0] == "d" for k in r["pali_keys"].split()) and r["same_in_my"] != "yes")]
    kept[n] = (rows, kd)
    L.append(f"| pi-{n} | {len(rows)} | {len(d)} | {len(kd)} | {len(f)} | {len(kf)} | {'rebuilt' if n <= 3 else 'none'} |")
L += ["", "## Kept durchens per book (track copy)", ""]
for n in range(1, 8):
    rows, kd = kept[n]; lo = line_of(n)
    L += [f"### pi-{n}", "", "| Line | Block | Pāli | Burmese lemma → other reading | Why different |", "|---|---|---|---|---|"]
    for r in kd:
        k = [x for x in r["pali_keys"].split() if x[0] == "d"][0]
        pd = r["pali_defs"].split(" || ")[0].split(": ", 1)[1]
        L.append(f"| [{lo.get(r['block'])}](AI_translation/burmese/pi-{n}-burmese-plain.md:{lo.get(r['block'])}) | ^{r['block']} | {k}: {pd} | {r['my_lemma']} → {r['my_other']} | {r['reason']} |")
    L.append("")
(H / "review.md").write_text("\n".join(L) + "\n", encoding="utf-8")
for n in (1, 2, 4, 5):
    lo = line_of(n); print(n, {b: lo.get(b) for b in ["1-381", "1-1381", "1-628", "2-892", "2-165", "2-861", "4-115", "5-299", "5-509"] if b in lo})
