# Brief: Pāli→Vietnamese keyword mapping, pi-7 (Paṭṭhāna): SAMPLE

Work in D:\Work\OpenPecha\abhidhamma-rails. Windows: Read/Write/Edit tools for files (write scripts with the Write tool at full paths under D:\Work\OpenPecha\abhidhamma-rails; never write files from PowerShell), PowerShell for commands, `python -I -X utf8 -B` (-B: no __pycache__). Write ONLY inside 0-INBOX\temp\pipeline\pi-7-vi-ai\mapper-vi\, with LF line endings. Never create files at the repo root (not even an empty one), outside the repo or in a system temp folder. Do not touch 1-SOURCES\ or 4-SYSTEM\, do not edit the translation, never run git (not even git status or appended to another command), never write "seed". No web. You cannot write report files for me: return your report as text.

This sample is what the user reviews before the remaining chapters are mapped (one agent at a time, one chapter or part each). It carries the approved pi-1 … pi-6 conventions into pi-7 and sets what the later agents copy, above all for the Paṭṭhāna's recurring frame words: the 24 conditions in their four forms (Xpaccayo «điều kiện X», Xpaccayena paccayo «làm điều kiện bằng điều kiện X cho …», Xpaccayā «do điều kiện X», naXpaccayā «không do điều kiện X»), paṭicca «tùy thuộc vào», uppajjati / uppajjanti «sinh khởi», paccayā (family C «lấy … làm điều kiện»), the vāra names (paṭicca-, sahajāta-, paccaya-, nissaya-, saṃsaṭṭha-, sampayutta-, pañhāvāra), the count words and count lines (hetuyā nava «trường hợp điều kiện gốc rễ có chín»), anuloma / paccanīya and their combinations, saṃkhittaṃ «đã được tóm lược», the category words (kusala, akusala, abyākata, khandha «khối», mahābhūta «yếu tố cơ bản», vatthu «chỗ dựa», cittasamuṭṭhāna, kaṭattārūpa, upādārūpa …), and the section headings.

## Sample parts
- preamble (3 keyword lines), 1-00-paccaya (66 lines): whole parts.
- 1-01-kusalattika: the first 150 keyword lines only (they cover the Paṭiccavāra frames). Output: mapper-vi\1-01-kusalattika.sample.mapped.md (the later 1-01 agent continues from line 151 and copies these 150 lines unchanged).

## FORBIDDEN (copyrighted reference translation)
Never open, grep or search: 1-SOURCES\Translations\Vietnamese\ (any file), 0-INBOX\raw-data\vi-*, 0-INBOX\temp\pipeline\pi-1-vi\, pi-2-vi\, pi-3-4-vi\, pi-5-vi\, pi-6-vi\, pi-7-vi\, pi-1-th-vi\, vi-tools\. No folder-wide searches over 0-INBOX\temp\pipeline\, 1-SOURCES\ or AI_translation\: Grep only the specific files named here.

## Read first (binding)
- AI_translation\skills\keyword-equivalence-mapper.md (the skill you execute); 0-INBOX\temp\pipeline\vietnamese-style.md.
- **The user-approved map conventions:** 0-INBOX\temp\pipeline\pi-1-vi-ai\mapper-vi\vi-map-conventions.md, pi-2-vi-ai\mapper-vi\vi-map-conventions-pi2.md, pi-3-vi-ai\mapper-vi\vi-map-conventions-pi3.md, pi-4-vi-ai\mapper-vi\vi-map-conventions-pi4.md, pi-5-vi-ai\mapper-vi\vi-map-conventions-pi5.md, pi-5-vi-ai\mapper-vi\map-coordinator-rules.md, pi-6-vi-ai\mapper-vi\vi-map-conventions-pi6.md and pi-6-vi-ai\mapper-vi\map-coordinator-rules.md. Binding for pi-7: value form (frame words «các» / «những», existential «có», predicate «là» dropped; nominalisers kept as the text has them), discontinuous values with " … ", compounds and members, fragments that lost a negative prefix = the positive Vietnamese word, `(no direct equivalent)` only as defined there, two-word keywords valued in the Vietnamese order as it stands, the presence check counting translated editorial brackets and variant labels as text.
- The pi-6 tooling: 0-INBOX\temp\pipeline\pi-6-vi-ai\mapper-vi\map_common_vi.py, map_sample_vi.py, check_parts_vi.py (and any crosscheck script there). Import them READ-ONLY (`sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-6-vi-ai\mapper-vi")`); their path constants point at pi-6, so write a pi-7 common module (below) that reuses the functions and tables with pi-7 paths. Importing must not rewrite any pi-1 … pi-6 output (hash the earlier mapped files and keyword maps before and after).
- The pi-1 … pi-6 Vietnamese keyword maps (AI_translation\vietnamese\pi-N-keywords-by-reference-pali-vietnamese-plain.md): same Pāli with the same Vietnamese = same value.
- Meaning cross-check only: AI_translation\english\pi-7-keywords-by-reference-pali-english-plain.md (grep by block ID). No Russian.

## Per part
- Keywords (Pāli): 0-INBOX\temp\pipeline\pi-7-vi-ai\mapper-vi\<part>.keywords.md, `[id] kw1, kw2, …`.
- Vietnamese translation: AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters\<part>.md: final for this step (harmonised); do not edit it. The TRANSLATION FILE is the truth (pi-7-vi-ai\build_sample_vi.py, vi-zeroshot-terms.md, zeroshot-coordinator-rules.md and the notes-*.md files help explain it).
- Pāli source, for context: AI_translation\pali\pi-7_split_chapters\<part>.md.
- Output: mapper-vi\<part>.mapped.md (1-01: 1-01-kusalattika.sample.mapped.md): same lines, same order, same Pāli keywords in the same order, each `pāli=tiếng Việt`.

## Also write (for the later agents)
- mapper-vi\map_common_vi.py (pi-7): pi-7 paths; reuses the pi-6 functions and tables; build_part(), verify(). Chapter stems have hyphenated numbers (1-01, 5-20): later agents' modules will be map_<N>_vi.py with N = 1-01 etc., loaded with importlib.
- mapper-vi\vi-map-conventions-pi7.md: only what pi-7 adds or changes (the condition words in their four forms, paṭicca, uppajjati, paccayā, the vāra names, the count words, anuloma / paccanīya, saṃkhittaṃ, the categories; and, as proposals for the later chapters, how to value the combined categories «hiện tượng vừa … vừa …», the negated categories «hiện tượng không phải loại …», the pañhā frame «làm điều kiện bằng điều kiện X cho …», «chủ đạo theo đối tượng» etc.), so later agents read pi-1 … pi-6 + this file.
- mapper-vi\map_sample_vi.py: your table plus per-segment overrides for the sample, exposing a FORMULAS table that later agents import for the recurring frame words.
- mapper-vi\check_parts_vi.py (pi-7 paths; as pi-6's; it must accept the 1-01 sample file).

## Rules (user-approved)
- For each keyword, the word or phrase in THAT segment's Vietnamese that carries its meaning, copied as it stands there, in the approved value form.
- Keep keywords exactly as given. Never add, drop, merge or reorder.
- `(no direct equivalent)` only as the conventions define it.
- Compare each segment for real; identical formulaic segments get identical mappings.
- No ", " inside a value.

## Verify
`python -I -X utf8 -B 0-INBOX\temp\pipeline\pi-7-vi-ai\mapper-vi\check_parts_vi.py preamble 1-00-paccaya 1-01-kusalattika.sample`: structural `bad []` per part and the presence check (every value found in that segment's Vietnamese; exceptions listed with reasons). Earlier books' mapped files hash-unchanged. No python process left running.

## Report (under 400 words, as text)
Per part: line count, verifier result, number of (no direct equivalent), presence result. What pi-7 adds to the conventions (the frame-word values). 10-15 example mappings for review. Genuinely unclear mappings, and anything the user should decide.
