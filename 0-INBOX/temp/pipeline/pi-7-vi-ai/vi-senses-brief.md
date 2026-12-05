# Brief: word-sense-grouper, Pāli→Vietnamese, pi-7 (Paṭṭhāna)

Work in D:\Work\OpenPecha\abhidhamma-rails. Windows: Read/Write/Edit tools for files (write scripts with the Write tool at their full paths; never write any file from PowerShell, not even a temporary list), PowerShell for commands, every python run `python -I -X utf8 -B` (-B: no __pycache__); every search of a file uses the Grep tool (never Bash grep / sed or PowerShell Select-String); debug output to the console only. Write ONLY your own files (named below), plus helper scripts named after your part, in 0-INBOX\temp\pipeline\pi-7-vi-ai\senses\, with LF line endings. Never create files at the repo root (not even an empty one), outside the repo or in a system temp folder. Do not touch 1-SOURCES\ or 4-SYSTEM\, do not edit any pi-1 … pi-6 file, never run git (not even git status or appended to another command), never write "seed". No web. You cannot write report files for me: return your report as text. Make sure no python process of yours is left running when you report.

## FORBIDDEN (copyrighted reference translation)
Never open, grep or search: 1-SOURCES\Translations\Vietnamese\ (any file), 0-INBOX\raw-data\vi-*, 0-INBOX\temp\pipeline\pi-1-vi\, pi-2-vi\, pi-3-4-vi\, pi-5-vi\, pi-6-vi\, pi-7-vi\, pi-1-th-vi\, vi-tools\. No folder-wide searches over 0-INBOX\temp\pipeline\, 1-SOURCES\ or AI_translation\: Grep only the specific files named here.

## Read first
- AI_translation\skills\word-sense-grouper.md, and follow it exactly.
- 0-INBOX\temp\pipeline\vietnamese-style.md (core terms, pairs that must stay distinct).
- **The approved Vietnamese runs of pi-1 … pi-6 (binding where pi-7 has the same headword in the same sense):**
  - AI_translation\vietnamese\pi-6-pali-word-vietnamese-senses-plain.md, pi-5-…, pi-4-…, pi-3-…, pi-2-… and pi-1-… (grep each headword; 626 of pi-7's 2,314 headwords have a line in one of them, 26 of the 104 sample headwords). Reuse their tag wording and splits where the Vietnamese values match (pi-6, then pi-5 … pi-1); add senses only for values they do not have.
  - 0-INBOX\temp\pipeline\pi-6-vi-ai\senses\senses-conventions.md, pi-5-vi-ai\…, pi-4-vi-ai\…, pi-3-vi-ai\…, pi-2-vi-ai\… and pi-1-vi-ai\senses\senses-conventions.md (split/merge conventions and family tags: variants of one Vietnamese expression with/without «sự», a classifier, a tense/aspect word or «có» are ONE sense).
  - 0-INBOX\temp\pipeline\pi-6-vi-ai\senses\senses_tool_vi.py (build|verify|todo|show|words|prior|reuse|sample) and pi-6 decisions-sample.txt (the decisions format).
  - 0-INBOX\temp\pipeline\pi-1-vi-ai\termbase\APPROVED.md … pi-6-vi-ai\termbase\APPROVED.md (the user's term decisions).
- **There is no pi-7 English senses file.** The English keyword map (AI_translation\english\pi-7-keywords-by-reference-pali-english-plain.md, grep by block ID) gives meaning hints only; column 2 of your input carries its top values.
- The pi-7 keyword-map conventions (why one Pāli word has several Vietnamese values): 0-INBOX\temp\pipeline\pi-7-vi-ai\mapper-vi\vi-map-conventions-pi7.md, map-coordinator-rules.md, notes-map-*.md (grep), crosscheck-values.tsv (190 keywords with more than one value).

## Input
0-INBOX\temp\pipeline\pi-7-vi-ai\senses\agg-part<K>.tsv (K = 1..10, 232 headwords each, part 10: 226; the sample uses agg-sample.tsv: the first 90 rows of part 1 plus the next 14 multi-value rows, 104 rows, last headword «kammaṃ»). One line per Pāli headword (case merged, order = first appearance in the map; the quote particle «nti», mapped only as (no direct equivalent), is not a headword):
`headword <TAB> en≈ English hints <TAB> vietnamese_value=count[example ids] | … <TAB> NDE=<count>`
Column 2 is only a HINT.

## Output
senses\part<K>-senses.md (the sample: sample-senses.md), same headwords, same order, one line each:
`pali: {english sense tag: tiếng Việt a / tiếng Việt b; tag2: tiếng Việt c}`

## Guidance
- EVERY headword needs a real English tag: a short gloss of the meaning, with the grammatical role where useful. Never copy a Vietnamese value or the bare English hint as the tag. A script may draft tags from a table you write, but you write that table yourself, headword by headword (copying a pi-1 … pi-6 Vietnamese tag for the same headword and sense is fine).
- Variants of ONE Vietnamese expression go in ONE sense, joined with " / ", most frequent first (with/without nominaliser, classifier, aspect word, «có», «khi» / «sau khi» on participles and gerunds, letter case).
- **The Paṭṭhāna's form variants of one condition are ONE sense:** the map gives a condition word the value of its form and position (map-coordinator-rules.md, user decisions): Xpaccayā «do điều kiện X» in sentences / «điều kiện X» in a heading; naXpaccayā «không do điều kiện X» / «phần không do điều kiện X» in a heading; a heading fragment «điều kiện X» / the bare stem «X» inside a ghaṭanā run (Nissaya «nương tựa» / «điều kiện nương tựa»; Kamma «nghiệp» / «điều kiện nghiệp»); Xpaccaye «trường hợp điều kiện X». These are one meaning (the condition X) in different frames: one sense, the variants as " / " candidates, most frequent first. Likewise a category with «thuật ngữ» / «phần về những gì» before it in a note (akusalaṃ «bất thiện» / «thuật ngữ bất thiện») and a member with or without «là» (hetu «gốc rễ»).
- Synonyms for the SAME meaning go in ONE sense as candidates (the termbase step picks one).
- Split only for genuinely different meanings. Candidate splits in pi-7, for the sample to decide: rūpaṃ «vật chất» (matter) vs «hình sắc» (visible form, the object of the eye); katvā «thực hành» (doing: uposathakammaṃ katvā) vs «lấy … làm» (taking as: garuṃ katvā); Anulomaṃ «chiều thuận» (the forward mode of counting) vs «sự thuận theo» (conformity, the anuloma moment); Natthi / Atthi «không có» / «có» (the verb) vs «điều kiện vắng mặt» / «điều kiện hiện diện» (the condition); Hetudukaṃ «bộ đôi về gốc rễ» (the root pair, a chapter) vs «bộ đôi khởi đầu bằng điều kiện gốc rễ» (a count pair starting with the root condition); Sahajāta «cùng sinh» (the condition) vs «mục về sự cùng sinh» (the vāra); adhipati «yếu tố chủ đạo» (the dominant factor) vs «chủ đạo» / «điều kiện chủ đạo»; sukha «hạnh phúc» (sukhasahagata) vs «dễ chịu» (the feeling). Earlier books' splits stay (their senses-conventions.md). When unsure, look at the segments by their example ids in AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters\ and AI_translation\pali\pi-7_split_chapters\ (grep the named chapter file).
- Values containing " … " are kept as written; each is one candidate.
- A single candidate must not contain "; " or "/" except as the separator " / ". If an attested value contains " / ", write it with " và " and note it. A value with a colon (5-16 «sáu nhóm: nhóm về xiềng xích và các mục khác») is kept as written.
- NDE occurrences are excluded; don't add "(no direct equivalent)".

## Sample only: also write (for the later parts)
- senses\senses-conventions.md: only what pi-7 adds or changes against the pi-6 … pi-1 Vietnamese conventions, with the tags of the recurring pi-7 headword families: the 24 conditions in all their forms (Xpaccayo, -paccayena, -paccayā, naXpaccayā, -paccaye, heading fragments, bare stems in ghaṭanā runs) and the decision on which of them are one sense; the vāra names (paṭicca-, sahajāta-, paccaya-, nissaya-, saṃsaṭṭha-, sampayutta-, pañhāvāra); the count words (ekaṃ … catuvīsa, -kaṃ count groups Dvādasakaṃ / Bāvīsakaṃ …, hetuyā nava); anuloma / paccanīya and their combinations; the section headings (Tikapaṭṭhānaṃ, Kusalattikaṃ, Hetudukaṃ, -padaṃ, -gocchakaṃ, dukatika / tikaduka …); the categories (kusala, akusala, abyākata, vipāka, kiriyā, khandha, mahābhūta, vatthu, cittasamuṭṭhāna, kaṭattārūpa, upādārūpa …), combined «vừa … vừa …» and negated «không phải loại …»; the pañhā vocabulary (dānaṃ, sīlaṃ, uposathakammaṃ, paccavekkhati, assādeti, abhinandati …).
- senses\senses_tool_vi.py: the pi-6 tool adapted to pi-7 paths, `build|verify|todo|show|words|sample --part K` (K = 1..10), and `prior` printing the pi-6, pi-5, pi-4, pi-3, pi-2 and pi-1 Vietnamese senses lines for the headwords of a part (no pi-7 English senses). Write your decisions to senses\decisions-sample.txt and build with it.

## Parts 1-10 (after the sample is approved): binding
Use senses\senses-conventions.md and senses_tool_vi.py READ-ONLY (call, don't edit; in PowerShell write `-` for "any value"). Write decisions to senses\decisions-part<K>.txt and build with the tool. Part 1 contains the sample headwords: copy their decisions from decisions-sample.txt unchanged. The same headword family gets the same tag wording as in the sample. For every headword that pi-1 … pi-6 Vietnamese has, run `prior` and keep that tag where the Vietnamese values match.

## Verify (skill step 6) with the tool
Headword list equals the input's, same order, no duplicates; every attested Vietnamese value appears under its headword (allowing " / "→" và "); no tag equals its value; every line parses as `hw: {tag: v / v; tag: v}`. Print counts and differences.

## Report (under 400 words, as text)
Headword count and verification result; how many headwords have more than one sense; how many senses have more than one candidate; how many lines reuse a pi-1 … pi-6 Vietnamese tag; the conventions you settled; 10-15 example lines for review (including the multi-sense ones); anything genuinely unclear.
