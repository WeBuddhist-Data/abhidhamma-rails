# Brief: Vietnamese zero-shot of pi-7 (Paṭṭhāna), ONE chapter or ONE part of a chapter

Work in D:\Work\OpenPecha\abhidhamma-rails. Windows: Read/Write tools for files (write scripts with the Write tool at their full paths under D:\Work\OpenPecha\abhidhamma-rails, never via a shell redirect or from PowerShell), PowerShell for commands, `python -I -X utf8 -B` (-B: no __pycache__). LF line endings: open(..., "w", encoding="utf-8", newline="\n"). Write ONLY your own output file (chapter file, or part file), plus `build_<N>_vi.py` and `notes-<N>.md` inside 0-INBOX\temp\pipeline\pi-7-vi-ai\ (N = your file's number prefix, e.g. 1-02, 3-01; for a part add the letter: 1-01A). Never create any file at the repo root (not even an empty one; a relative path in a PowerShell command lands there), outside the repo or in a system temp folder. Do not touch 1-SOURCES\ or 4-SYSTEM\, do not edit any other file (other agents' outputs, builders and notes, the sample, the preview, the terms file, the coordinator rules), never run git (not even git status), never write "seed" or "unseeded" in any file. No web access. You cannot write report files for me: return your report as text.

The user approved the sample (preamble, 1-00-paccaya, the 1-01 preview) on 2026-11-23 as proposed: book title «Các quan hệ điều kiện». **Up to five agents work at the same time.** The coordinator may send you messages with frames other agents settled: follow them.

## FORBIDDEN (copyrighted reference translation)
Never open, grep or search: 1-SOURCES\Translations\Vietnamese\ (any file), 0-INBOX\raw-data\vi-*, 0-INBOX\temp\pipeline\pi-1-vi\, pi-2-vi\, pi-3-4-vi\, pi-5-vi\, pi-6-vi\, pi-7-vi\, pi-1-th-vi\, vi-tools\. No web lookups. No folder-wide searches over 0-INBOX\temp\pipeline\, 1-SOURCES\ or AI_translation\ (that includes AI_translation\pali\pi-7_split_chapters\ as a whole): Grep only the specific files named here or your own source file, never a whole folder.

## Read first (binding)
- 0-INBOX\temp\pipeline\vietnamese-style.md: style, DASH RULE, “…” / ‘…’, core terms, verify commands.
- 0-INBOX\temp\pipeline\pi-7-vi-ai\zeroshot-coordinator-rules.md: the user's decisions, the parts plan, which agent sets which frame family, and shared frames. Re-read it before you build and before you report.
- 0-INBOX\temp\pipeline\pi-7-vi-ai\vi-zeroshot-terms.md (READ-ONLY): title, division and section headings, the 24 conditions, body frames, distribution phrases, counts, terms (approved). Copy them verbatim.
- The approved sample and its builder (READ-ONLY; import, do not edit): AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters\1-00-paccaya.md and 0-INBOX\temp\pipeline\pi-7-vi-ai\preview-1-01-vi.md, built by 0-INBOX\temp\pipeline\pi-7-vi-ai\build_sample_vi.py (`sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"); import build_sample_vi as B`; importing writes nothing). Use its constants and checks. probe_headings_vi.py lists 1-01 headings the sample does not yet cover.
- **Frame-setter outputs** named in the coordinator rules (build_1-01A_vi.py / notes-1-01A.md, build_1-01B_vi.py / notes-1-01B.md, …) once they exist: import / copy their frames for identical Pāli. If you are yourself the setter of a family, settle that family's frames carefully and list every one in your notes file.
- Cross-book Vietnamese (user-approved, reviewed): pi-1 … pi-6 rails (AI_translation\vietnamese\pi-N-vietnamese-plain-rails_split_chapters\), termbases (AI_translation\vietnamese\pi-N-pali-vietnamese-termbase-plain.md) and the user's decisions (0-INBOX\temp\pipeline\pi-N-vi-ai\termbase\APPROVED.md; pi-1-vi-ai\vi-core-terms.md). The triplets and pairs of the mātikā and their members are all in pi-1 (and pi-2): reuse their Vietnamese; pi-7-vi-ai\find_pi123456r_vi.py prints the line for a Pāli pattern.
- AI_translation\skills\zeroshot-translator.md and AI_translation\audience_profile\plain.md.
- Cross-check of meaning and structure only (translate FROM THE PĀLI): the English pi-7 zero-shot AI_translation\english\pi-7-english-plain-zeroshot_split_chapters\<ch>.md (by block ID; no English rails, no Russian pi-7); the commentary 1-SOURCES\Commentaries\pi-patthana-atthakatha.md (Pāli; allowed) for hard readings.

## Source and output
- Whole chapter: source AI_translation\pali\pi-7_split_chapters\<ch>.md, output AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters\<ch>.md (same filename; the folder exists).
- Part of a chapter: source 0-INBOX\temp\pipeline\pi-7-vi-ai\parts\pali\<ch>-<P>.md, output 0-INBOX\temp\pipeline\pi-7-vi-ai\parts\vi\<ch>-<P>.md (same line count; blank lines where the Pāli has them).
- Generate it with a builder (pi-7-vi-ai\build_<N>_vi.py, importing build_sample_vi and, where they exist, the frame-setter builders) using fixed strings for every repeated frame, so every repeat is byte-identical. The Paṭṭhāna is generated text: build the frames from slots (conditions, categories, counts) rather than translating line by line, but read every line you emit against its Pāli. Importing your builder must not write anything (`if __name__ == "__main__":`). The builder asserts every string it takes from pi-1 … pi-6 still occurs in those rails files and runs the sample's per-line dash / quote / NFC / id checks.
- A NEW recurring term or formula you settle goes into notes-<N>.md, "Pāli = tiếng Việt" per line.

## Rules
- Identical Pāli = identical Vietnamese, within your file, with the sample and preview, with other finished pi-7 files and with pi-1 … pi-6 Vietnamese.
- Core: dhamma = hiện tượng (the Teaching = Giáo Pháp); paccaya «điều kiện»; the 24 condition names exactly as in build_sample_vi; paṭicca «tùy thuộc vào»; khandha «khối»; mahābhūta «yếu tố cơ bản»; vatthu «chỗ dựa»; sati = sự tỉnh thức (never «chánh niệm»). Take the exact category members from pi-1 / pi-2.
- Labels (Ka) … (Ja) = (a) (b) (c) (d) (đ) (e) (g) (h). Variant brackets "[khác chính tả (…): <Pāli>]" for spelling-only variants, "[dị bản (…): <Pāli>]" otherwise. "…pe…" → "…" (never «….»). Digits and numbering stay, including «(3)», «(1)».
- **DASH RULE:** "–" exactly where the Pāli has "–", same count per line; never add one; no ":-". Questions end with "?" and use a Vietnamese question word. Avoid a doubled «là».
- **Quotes:** nesting as the Pāli shows, outer “…” inner ‘…’; report any repair.
- Translate the Pāli as written (user rule): no emendations, add nothing that is not in the Pāli, drop nothing (a repeated word stays; an abbreviated line stays abbreviated); only plain spelling slips and missing punctuation may be rendered as meant. Report suspected slips.
- Readability for a plain reader: each frame must say plainly what depends on what, and by which condition.

## Verify your file (all must pass before you report)
- Whole chapter: `python -I -X utf8 -B 0-INBOX\temp\pipeline\check_chapter_ids.py AI_translation\pali\pi-7_split_chapters AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters <ch>.md` prints OK. Part: `… check_chapter_ids.py 0-INBOX\temp\pipeline\pi-7-vi-ai\parts\pali 0-INBOX\temp\pipeline\pi-7-vi-ai\parts\vi <ch>-<P>.md` prints OK.
- `python -I -X utf8 -B 0-INBOX\temp\pipeline\dashcheck.py <pali file> <vietnamese file>`: equal line counts, 0 dash mismatches, 0 extra em-dashes.
- `python -I -X utf8 -B 0-INBOX\temp\pipeline\pi-1-vi-ai\verify_rails_vi.py <pali file> <vietnamese file>` prints OK.
- The builder's asserts pass.

## Final report (short, as text, under 350 words)
- Checks passed, segment count.
- Key new frames / terms (also in your notes file) as "Pāli = tiếng Việt", and what you reused from the sample / setters / pi-1 … pi-6.
- Pāli you were unsure about or that looks like a source slip (translated as written).
