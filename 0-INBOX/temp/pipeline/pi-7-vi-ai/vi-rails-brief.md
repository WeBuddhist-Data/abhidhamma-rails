# Brief: RAILS Vietnamese translation, plain audience, pi-7 (Paṭṭhāna): chapters

## Setup
- Work in D:\Work\OpenPecha\abhidhamma-rails. Windows: Read/Write/Edit tools for files (write scripts with the Write tool at full paths under D:\Work\OpenPecha\abhidhamma-rails; never write any file from PowerShell), PowerShell for commands, every python run `python -I -X utf8 -B` (-B: no __pycache__); every search of a file uses the Grep tool on a named file (never Bash grep / sed or PowerShell Select-String); debug output to the console only. LF line endings: open(..., "w", encoding="utf-8", newline="\n").
- Write ONLY your chapter file(s) AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters\<ch>.md, plus `build_rails_<N>_vi.py` and `notes-rails-<N>.md` (N = the chapter's number prefix, e.g. 1-01, 5-20) in 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\ (and the adherence copy in rails\adh-<N>\). Never create files at the repo root (not even an empty one), outside the repo or in a system temp folder. Do not touch 1-SOURCES\ or 4-SYSTEM\, do not edit any other file (the sample, its builder, vi-rails-formulas.md, rails-coordinator-rules.md, other agents' chapters and builders), never run git (not even git status or appended to another command), never write "seed" or "unseeded". No "—" / "–" except where the Pāli has "–" at that spot. No web. Only state what a file we have shows. You cannot write report files for me: return your report as text. No python left running.
- The user approved the rails sample (preamble, 1-00-paccaya, the 1-01 preview) on 2026-11-28. Agents may run at the same time, one chapter or group each; finished chapters of other agents (build_rails_<M>_vi.py, notes-rails-<M>.md, their chapter files) must be followed for identical Pāli. An agent given a group maps its chapters in the order given, each built and verified before the next.

## FORBIDDEN
- The copyrighted reference translation: never open, grep or search 1-SOURCES\Translations\Vietnamese\ (any file), 0-INBOX\raw-data\vi-*, 0-INBOX\temp\pipeline\pi-1-vi\, pi-2-vi\, pi-3-4-vi\, pi-5-vi\, pi-6-vi\, pi-7-vi\, pi-1-th-vi\, vi-tools\.
- The Vietnamese zero-shot of THIS book: AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters\, pi-7-vietnamese-plain-zeroshot.md, and everything in 0-INBOX\temp\pipeline\pi-7-vi-ai\ outside termbase\ and rails\ (build_*_vi.py, notes-*.md, preview-1-01-vi.md, vi-zeroshot-*.md, zeroshot-coordinator-rules.md, harmonise\, rebuild_all_vi.py, merge_zeroshot_vi.py, split_*_vi.py, senses_prepare_vi.py, senses\, the other briefs); the Vietnamese side of the keyword map (pi-7-vi-ai\mapper-vi\ except *.keywords.md; AI_translation\vietnamese\pi-7-keywords-by-reference-pali-vietnamese-plain.md).
- No folder-wide searches over 0-INBOX\temp\pipeline\, 1-SOURCES\ or AI_translation\: Grep only the specific files named here.

## Read first (binding)
- AI_translation\skills\rails-verse-translator.md; 0-INBOX\temp\pipeline\vietnamese-style.md.
- 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\vi-rails-formulas.md (approved frames) and 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\rails-coordinator-rules.md (the user's decisions, rules, the family setters; re-read it before you build and before you report); the sample builder rails\build_rails_sample_vi.py (import READ-ONLY: `sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails"); import build_rails_sample_vi as S`; importing writes nothing); the approved sample files AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters\1-00-paccaya.md and rails\preview-1-01-rails-vi.md.
- Your family setter's builder and notes (rails-coordinator-rules.md, "Family setters"), once it is finished: import it with importlib (file names contain "-").
- Locked termbase: AI_translation\vietnamese\pi-7-pali-vietnamese-termbase-plain.md and 0-INBOX\temp\pipeline\pi-7-vi-ai\termbase\APPROVED.md (decision 6 lists text-level changes), plus the pi-1 … pi-6 termbase\APPROVED.md. Terms in citation form; a condition takes its case frame as the sample; add or drop «các» / «những», «có», «là» as grammar needs; never swap in a synonym. If no sense fits, use the closest sibling entry and REPORT it.
- pi-1 … pi-6 Vietnamese rails for identical Pāli (AI_translation\vietnamese\pi-N-vietnamese-plain-rails_split_chapters\; rails\find_pi123456r_vi.py <regex> prints the line for a Pāli pattern).
- Meaning only (never wording): the commentaries 1-SOURCES\Commentaries\pi-patthana-atthakatha.md, pi-patthana-mulatiika.md, pi-patthana-anutiika.md (Pāli; allowed; grep them); the English pi-7 keyword map AI_translation\english\pi-7-keywords-by-reference-pali-english-plain.md (grep by block ID). There are no English or Russian pi-7 rails.

## Source and output
- Source: AI_translation\pali\pi-7_split_chapters\<ch>.md. Output: AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters\<ch>.md.
- Build it with rails\build_rails_<N>_vi.py from fixed strings and slot functions (importing S and your family setter), so every repeat is byte-identical; the builder asserts every (pi-N) string it uses still occurs in those rails, and runs S's per-line dash / quote / NFC checks. The Paṭṭhāna repeats a few frames tens of thousands of times: parse each Pāli line into its frame and slots (categories, conditions, counts), never translate line by line by hand; a line your parser cannot place must fail the build (no silent fallback). Hand-written lines (the pañhā narratives: dāna, sīla, jhāna, abhiññā …) are allowed as an explicit table keyed by block ID.
- Expose your frames as named constants and functions (later chapters import them). New recurring strings: notes-rails-<N>.md, "Pāli = tiếng Việt" per line.

## Rules
- Block IDs exact; headings keep their #-level; each segment has the source's number of non-empty lines; one blank line between segments.
- DASH RULE: "–" only where the Pāli has one, same count per line; no ":-". "…pe…" → "…" (never «….»). Questions end with "?" with a Vietnamese question word (the Siyā question as the sample); keep the Pāli's own punctuation elsewhere where it differs and report it. Variant brackets as the sample ({…} written as [ ]).
- Translate the Pāli as written: no emendations; add nothing that is not in the Pāli and drop nothing that is (a repeated word stays); never merge sentences; only plain spelling slips and missing punctuation may be rendered as meant. Report suspected slips.
- Identical Pāli = identical Vietnamese, within your chapter, with the sample, with other finished chapters and with pi-1 … pi-6 rails (unless the termbase decides otherwise). Where two finished rails chapters disagree, follow rails-coordinator-rules.md, then the family setter, then pi-1 … pi-6, then the earlier chapter, and list the clash in your notes.
- Distinct pairs stay distinct: anantara «kế cận» / samanantara «kế cận liền ngay»; nissaya «nương tựa» / upanissaya «nương tựa mạnh mẽ»; purejāta «sinh trước» / pacchājāta «sinh sau»; sampayutta «gắn liền» / saṃsaṭṭha «hòa lẫn»; natthi «vắng mặt» / vigata «đã mất đi»; atthi «hiện diện» / avigata «chưa mất đi»; ajjhatta «ở nơi bản thân» / ajjhattika «thuộc phần bên trong»; rūpa «vật chất» / «hình sắc» (the eye's object).
- Readability for a plain reader; avoid «là là», «được được».

## Verify (all must pass)
```
python -I -X utf8 -B 0-INBOX\temp\pipeline\check_chapter_ids.py AI_translation\pali\pi-7_split_chapters AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters <ch>.md
python -I -X utf8 -B 0-INBOX\temp\pipeline\dashcheck.py <pali ch> <vietnamese ch>
python -I -X utf8 -B 0-INBOX\temp\pipeline\pi-1-vi-ai\verify_rails_vi.py <pali ch> <vietnamese ch>
```
Termbase adherence: copy your chapter (Write tool) into rails\adh-<N>\ and run `python -I -X utf8 -B 0-INBOX\temp\pipeline\termbase_adherence_vi.py AI_translation\pali\pi-7-keywords-by-reference-pali-plain.md AI_translation\vietnamese\pi-7-pali-vietnamese-termbase-plain.md 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\adh-<N>`; read misses with judgement and fix genuine ones.

## Report (under 350 words, as text)
Checks, segment count, adherence; the frames you set or imported (notes file); reuse from the sample / pi-1 … pi-6 / other chapters; termbase misfits and gaps; unsure Pāli or slips; any rule slip.
