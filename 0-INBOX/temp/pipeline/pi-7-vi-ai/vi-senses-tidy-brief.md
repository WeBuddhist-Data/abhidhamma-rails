# Brief: tidy pass over the pi-7 Vietnamese senses parts 1-10, then merge

Work in D:\Work\OpenPecha\abhidhamma-rails. Windows: Read/Write/Edit tools for files (scripts with the Write tool at full paths; never write any file from PowerShell), PowerShell for commands, every python run `python -I -X utf8 -B`; every search of a file uses the Grep tool (never Bash grep / sed or PowerShell Select-String); debug output to the console only. You are the only agent running. Edit ONLY 0-INBOX\temp\pipeline\pi-7-vi-ai\senses\decisions-part1..10.txt (never decisions-sample.txt: the sample's 104 lines inside part 1 stay exactly as they are; the user approved them), rebuild with senses_tool_vi.py (READ-ONLY: call it, do not edit it), and write new files only in senses\ (a tidy script, tidy-log.tsv, tidy-notes.md, backup-pre-tidy\, merge_senses_vi.py) and the merged output named below. LF line endings. Nothing at the repo root, outside the repo or in a system temp folder; no __pycache__; no "—" / "–" anywhere. Do not touch 1-SOURCES\ or 4-SYSTEM\ or any pi-1 … pi-6 file, never run git, never write "seed". No web. Only state what a file we have shows: no ordinals or facts from memory. A tag never contains ": " or "; ". Return your report as text. No python left running.

## FORBIDDEN (copyrighted reference translation)
Never open, grep or search: 1-SOURCES\Translations\Vietnamese\ (any file), 0-INBOX\raw-data\vi-*, 0-INBOX\temp\pipeline\pi-1-vi\, pi-2-vi\, pi-3-4-vi\, pi-5-vi\, pi-6-vi\, pi-7-vi\, pi-1-th-vi\, vi-tools\. Grep only single named files.

## Context
Ten agents grouped the senses one part at a time (vi-senses-brief.md; conventions senses\senses-conventions.md; the approved sample decisions-sample.txt). Each part verifies, but the same headword family may be worded differently across parts, mostly because the parts copied tags from different earlier books. agents-run.md ("Word senses") lists their open points.

## Do
1. Back up decisions-part1..10.txt to senses\backup-pre-tidy\.
2. Find family wording differences in code across the ten parts (same family = same Pāli pattern; compare the tag after the trailing grammatical label "(...)" is stripped). At least these, reported by the part agents:
   - the micchatta / sammatta family: pi-5 «destined by wrongness / rightness» on some forms vs pi-2 «fixed in wrongness, certain to lead to a wrong destiny» on others (part 6): one wording;
   - the apacaya family: «dismantling» (part 6, pi-2) vs «dispersal» (part 4): one wording;
   - the vitakka family: «directed thought» (pi-2, part 9) vs «applied thought» (part 4 pair headings): one wording;
   - kusalākusalaṃ «wholesome and unwholesome» (part 1) vs kusalākusale «skilful and unskilful» (part 5, pi-5), and kusala / akusala tags generally: one wording per family;
   - triad ordinals: Vipākattikaṃ (part 1: none; part 5: «third triad», from the pi-7 heading «3-1. Vipākattika-hetudukaṃ»); make each triad's ordinal the same in every part, only where the pi-7 headings show it;
   - terse reused prior tags inside a family whose other members have the fuller sample wording (part 9: saṅkhato «made», abyākate «in the undetermined», anuloma «direct order»): align them to the family wording of the sample / senses-conventions.md;
   - the condition families in all forms (Xpaccayo, -paccayena «by way of the X condition», -paccayā, naXpaccayā, -paccaye, heading fragments, bare stems), the vāra names («the X section»), the count groups, the matrix-pair headings («…, a pair of the matrix», no ordinal; only the sample's Hetudukaṃ keeps «first pair»), the -duka stems in combined headings, the negated categories «not X, not of the X kind …», the count-line numerals;
   - the combined and negated categories of the 4-xx / 5-xx chapters.
3. Choose one wording per family (prefer the sample's / senses-conventions.md wording, then a pi-1 … pi-6 tag, then the majority), apply it with exact replacements in the decisions files (logged in tidy-log.tsv: part, headword, old tag, new tag, reason), rebuild each part with the tool and verify each.
4. Merge: adapt 0-INBOX\temp\pipeline\pi-6-vi-ai\senses\merge_senses_vi.py to pi-7 (copy to pi-7-vi-ai\senses\merge_senses_vi.py: 10 parts, pi-7 output path; do not edit the pi-6 file) and run it with --write → AI_translation\vietnamese\pi-7-pali-word-vietnamese-senses-plain.md (headwords in agg-all.tsv order, ten parts VERIFY OK, no warnings). Write tidy-notes.md: families and the wording chosen, anything left for the termbase step.

## Verify
Every part: senses_tool_vi.py verify --part K → VERIFY OK; the merged file has 2,314 headwords in agg-all order; part 1's 104 sample lines unchanged (compare with sample-senses.md); LF, no CR, no dashes.

## Report (under 350 words, as text)
Families found and the wording chosen for each; lines changed per part; verify results; the merged file's counts (headwords, senses, multi-sense, multi-candidate); anything left for the user (termbase level).
