# Brief: harmonise pass for the pi-7 Vietnamese zero-shot (one agent at a time)

Work in D:\Work\OpenPecha\abhidhamma-rails. Windows: Read/Write/Edit tools for files, PowerShell for commands, `python -I -X utf8 -B` (-B: no __pycache__). LF line endings. Never create any file at the repo root (a relative path in a PowerShell command lands there), outside the repo or in a system temp folder. Do not touch 1-SOURCES\ or 4-SYSTEM\, never run git (not even appended to another command), never write "seed" or "unseeded". No web access. Return your report as text.

## FORBIDDEN (copyrighted reference translation)
Never open, grep or search: 1-SOURCES\Translations\Vietnamese\ (any file), 0-INBOX\raw-data\vi-*, 0-INBOX\temp\pipeline\pi-1-vi\, pi-2-vi\, pi-3-4-vi\, pi-5-vi\, pi-6-vi\, pi-7-vi\, pi-1-th-vi\, vi-tools\. No folder-wide searches over 1-SOURCES\ or AI_translation\pali\.

## What you may read and change
- You MAY Grep / read across our own pi-7 files for this task: 0-INBOX\temp\pipeline\pi-7-vi-ai\build_*_vi.py, notes-*.md, and the outputs in AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters\ (with the Pāli of the same name in AI_translation\pali\pi-7_split_chapters\, file by file).
- You MAY edit any pi-7 builder (build_*_vi.py) and notes file, but ONLY to make the changes your item list names. Change the builder, never an output file by hand: every output must still come from its builder.
- Do not edit build_sample_vi.py's approved constants, the terms file (vi-zeroshot-terms.md), the preview, or the coordinator rules; report if an item seems to need that.
- Builders import each other (e.g. 3-03 / 3-05 / 3-07 / 3-08 / 4-01 import build_3-03_vi, which imports build_3-01_vi; many 4-xx / 5-xx import build_4-02_vi). A change to one builder can change other outputs: that is expected where the Pāli is the same, and must not happen anywhere else.

## Procedure
1. Read the coordinator rules (zeroshot-coordinator-rules.md) and vietnamese-style.md. Read your item list (in your prompt) in full.
2. For each item, find every place it applies (Grep the outputs / builders), decide the exact fix by the rule given, and make it in the builder(s).
3. Rebuild: `python -I -X utf8 -B 0-INBOX\temp\pipeline\pi-7-vi-ai\rebuild_all_vi.py build` (all builders, in order; several minutes; run it in the foreground with a long timeout, never leave it running). You may pass N prefixes (e.g. `build 3-01 3-03 3-05`) while iterating, but finish with a full `build`.
4. Compare: `python -I -X utf8 -B 0-INBOX\temp\pipeline\pi-7-vi-ai\rebuild_all_vi.py diff before` lists every changed file and line against the pre-harmonise snapshot. Every changed line must be explained by one of your items; read each changed line against its Pāli. Fix anything else.
5. Check all files: `python -I -X utf8 -B C:\Users\UZUMAK~1\AppData\Local\Temp\claude\e02ece8b8eb8d843\052df980-e7a6-40a3-a7a1-4a56c41d79e0\scratchpad\chk7zs.py` must print "files with problems: 0", "root strays: none", "pycache: none".
6. Add a line per item to the notes file of each chapter you changed ("Harmonise 2026-11-27: <old> → <new>, <why>").
7. Make sure no python process of yours is left running.

## Rules (binding, as in the zero-shot brief)
Identical Pāli = identical Vietnamese. Translate the Pāli as written: add nothing, drop nothing (no «…» added or lost). DASH RULE: "–" exactly where the Pāli has it. No "—", no "….", no ":-", no doubled «là» / «được». Comma before the frame verb when the subject ends in «sinh khởi», «sinh ra» or «sinh». Pañhā lines: whatever build_1-01B_vi's gives() produces for the same Pāli frame.

## Report (under 400 words)
For each item: what you changed (builder, rule), in which chapters, how many lines; anything you could not decide (left unchanged, with the lines). The full diff summary (files changed, lines). Checks passed.
