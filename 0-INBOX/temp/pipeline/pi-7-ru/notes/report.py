"""Writes notes-for-approval.md from notes.tsv and the merged file (line numbers)."""
import csv, pathlib, re, unicodedata
N = lambda s: unicodedata.normalize("NFC", s)
H = pathlib.Path(__file__).resolve().parent; M = "AI_translation/russian/pi-7-russian-plain.md"; L = pathlib.Path(M).read_text(encoding="utf-8").split("\n")
R = list(csv.DictReader(open(H/"notes.tsv", encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
name = dict(l.split("\t") for l in pathlib.Path("0-INBOX/temp/pipeline/russian-editions.tsv").read_text(encoding="utf-8").split("\n") if "\t" in l)
MEAN = {"d9": "breaking a precept because of a strong wish: «chatters idly»; two editions add «speaks harshly» before it", "d11": "«all the series should be counted»; Thai: «should be taken»",
 "d12": "«wholesome and unwholesome action is a strong-support condition for the result»; Thai: «… for the result of action»", "d18": "«the preparation for the first jhāna is a condition for that same»; the editor suggests «for the first jhāna»",
 "d19": "the same for the base of neither perception nor non-perception", "d20": "«the base of infinite space is an object condition for …»; Thai: only the functional one"}
FM = {"f1": "so also further on", "f2": "to be looked at in the other triads", "f3": "so also in three places further on", "f4": "from here to the triad of internal object no book has the unwholesome and indeterminate terms; should they not be here too, as in the feeling triad and the visible triad?",
 "f5": "this count should be examined; there is no state that is neither mundane nor supramundane", "f6": "eight for root? (the text has eighteen)", "f7": "eight for root? (the text has thirteen)", "f8": "eight for root? (the text has ten)"}
pos = {}
E = [i for i, l in enumerate(L)]; end = {}
for i, l in enumerate(L):
    m = re.search(r" \^([\w-]+)\s*$", l)
    if m: end[m[1]] = i
for r in R:
    e = end[r["block"]]; a = e
    while a and L[a-1].strip(): a -= 1
    hits = [i for i in range(a, e+1) for _ in range(L[i].count(r["note"]))]; k = (r["block"], r["note"]); n = pos.get(k, 0); pos[k] = n+1; r["ln"] = hits[n]+1
lk = lambda n: f"[pi-7-russian-plain.md:{n}](../../../../../{M}#L{n})"
ed = lambda r: " \\| ".join(name[x.strip()] for x in re.split(r"[|;]", r["editions"]))
kept = [r for r in R if r["same"] == "no"]; drop = [r for r in R if r["same"] == "yes"]
o = ["# Russian pi-7: notes out of the text, for approval", "", "Step 10 of `translation-pipeline`, up to the approval stop. The dry run of `move_notes.py write` says OK for both files (`dryrun.txt`); nothing is written yet. The table is `notes.tsv` (filled by `fill.py`). Edition names are the ones approved for pi-3 to pi-6; there is no new name.", "",
 "| | |", "|---|---|", f"| Notes in the text | {len(R)}, all matched to the Pāli's markers |", "| `AI_translation/` copy | 22 durchens, 8 footnotes |", f"| Track copy | {len(kept)} durchens, 7 footnotes |", "", "The six kept durchens are the same six that Hindi, Burmese and Bengali keep.", "",
 "## 1. Durchens the track copy keeps", "", "| Track | Pāli | Line | Block | Definition | What it means |", "|---|---|---|---|---|---|"]
for n, r in enumerate(kept, 1): k = r["root_keys"].split()[0]; o.append(f"| d{n} | {k} | {lk(r['ln'])} | ^{r['block']} | {r['lemma']} ༼{ed(r)}༽ {r['other']} | {MEAN[k]} |")
o += ["", "## 2. Footnotes (remarks of the Pāli's editor)", "", "| Pāli | Line | Block | Footnote | What it means | Track |", "|---|---|---|---|---|---|"]
for r in R:
    if r["footnote"]: f = r["root_keys"].split()[-1]; o.append(f"| {f} | {lk(r['ln'])} | ^{r['block']} | {r['footnote']} | {FM[f]} | {'dropped with its durchen' if r['same'] == 'yes' else 'kept'} |")
q = {r["root_keys"].split()[0]: r for r in R}
o += ["", "## 3. Rows to look at", "", f"- **d11**, {lk(q['d11']['ln'])} ^{q['d11']['block']}: the marked words are longer than in the Pāli, because «следует» and «посчитать» stand apart from the end of the sentence, where the note is.",
 f"- **d12**, {lk(q['d12']['ln'])} ^{q['d12']['block']}: in the Thai reading «action» belongs to «result», so «действие» falls away as the subject: «Благое или неблагое является для результата действий …».",
 f"- **d20**, {lk(q['d20']['ln'])} ^{q['d20']['block']}: the Thai edition reads ākāsānañcāyatanakiriyaṃ. Proposed «Функциональная сфера бесконечного пространства», with the termbase word for kiriya and nothing supplied.",
 f"- **f6, f7, f8**, {lk(q['f6']['ln'])} ^{q['f6']['block']}, {lk(q['f7']['ln'])} ^{q['f7']['block']}, {lk(q['f8']['ln'])} ^{q['f8']['block']}: «hetuyā aṭṭha?», the editor's doubt about a number. Proposed as footnotes, as in the Pāli.", "",
 "## 4. Dropped from the track copy", "", "| Pāli | Line | Block | Words | Reason |", "|---|---|---|---|---|"]
for r in drop: o.append(f"| {r['root_keys'].split()[0]} | {lk(r['ln'])} | ^{r['block']} | {r['lemma']} | {r['reason']} |")
(H/"notes-for-approval.md").write_text(N("\n".join(o))+"\n", encoding="utf-8", newline="\n"); print(len(kept), len(drop))
