# Brief: RAILS Vietnamese translation, plain audience, pi-7 (Paṭṭhāna): SAMPLE

## Setup
- Work in D:\Work\OpenPecha\abhidhamma-rails. Windows: Read/Write/Edit tools for files (write scripts with the Write tool at full paths under D:\Work\OpenPecha\abhidhamma-rails; never write any file from PowerShell), PowerShell for commands, every python run `python -I -X utf8 -B` (-B: no __pycache__); every search of a file uses the Grep tool on a named file (never Bash grep / sed or PowerShell Select-String); debug output to the console only. LF line endings.
- Write ONLY the outputs listed below plus helper scripts in 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\. Never create files at the repo root (not even an empty one), outside the repo or in a system temp folder. Do not touch 1-SOURCES\ or 4-SYSTEM\, do not edit any pi-1 … pi-6 file, never run git (not even git status), never write "seed" or "unseeded". No web. Only state what a file we have shows. You cannot write report files for me: return your report as text. No python left running.
- This sample (preamble 3 lines, 1-00-paccaya 149 lines, and the opening of 1-01-kusalattika up to ^7-2-60: 55 lines) is what the user reviews before the rest of the book is translated. It sets every frame the later agents will copy: the 24 conditions and their definitions, the dependent-arising (Paṭiccavāra) sentence, the counts, the modes.

## FORBIDDEN
- The copyrighted reference translation: never open, grep or search 1-SOURCES\Translations\Vietnamese\ (any file), 0-INBOX\raw-data\vi-*, 0-INBOX\temp\pipeline\pi-1-vi\, pi-2-vi\, pi-3-4-vi\, pi-5-vi\, pi-6-vi\, pi-7-vi\, pi-1-th-vi\, vi-tools\.
- The Vietnamese zero-shot of THIS book (translate FRESH from the Pāli): AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters\, pi-7-vietnamese-plain-zeroshot.md, preview-1-01-vi.md, and everything in 0-INBOX\temp\pipeline\pi-7-vi-ai\ outside termbase\ and rails\ (build_*_vi.py, notes-*.md, vi-zeroshot-*.md, zeroshot-coordinator-rules.md, harmonise\, rebuild_all_vi.py, merge_zeroshot_vi.py, split_*_vi.py, senses_prepare_vi.py, senses\, the other briefs).
- The Vietnamese side of the keyword map: 0-INBOX\temp\pipeline\pi-7-vi-ai\mapper-vi\ (all of it except the *.keywords.md files) and AI_translation\vietnamese\pi-7-keywords-by-reference-pali-vietnamese-plain.md. The senses file's values reach you only through the termbase.
- No folder-wide searches over 0-INBOX\temp\pipeline\, 1-SOURCES\ or AI_translation\: Grep only the specific files named here.

## Read first
- AI_translation\skills\rails-verse-translator.md. Follow it.
- 0-INBOX\temp\pipeline\vietnamese-style.md: register, typography (“…” outer / ‘…’ inner), the strict DASH RULE, structure, review lessons, core terms (sati = «sự tỉnh thức», never «chánh niệm»).
- **The approved Vietnamese pi-1 … pi-6 rails** (user-approved and reviewed): AI_translation\vietnamese\pi-N-vietnamese-plain-rails_split_chapters\ (N = 1 … 6) and their formula files 0-INBOX\temp\pipeline\pi-N-vi-ai\rails\vi-rails-formulas.md. Where pi-7 has the same Pāli as pi-1 … pi-6, reuse their Vietnamese unless the pi-7 termbase decides otherwise; report each difference. Find matches with 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\find_pi123456r_vi.py (`<regex> [books 123456] [max_hits] [maxchars]`: it greps the Pāli in AI_translation\pali\pi-N_split_chapters\ and prints the same non-empty line of the Vietnamese rails). The Paṭṭhāna's conditions appear in the pi-1 mātikā and in pi-5 / pi-6 passages.
- For meaning only (never wording): the commentaries 1-SOURCES\Commentaries\pi-patthana-atthakatha.md, pi-patthana-mulatiika.md, pi-patthana-anutiika.md (Pāli; allowed; grep them, don't read them whole) for the definitions of the 24 conditions and hard readings; the English pi-7 keyword map AI_translation\english\pi-7-keywords-by-reference-pali-english-plain.md (grep by block ID). There are no English or Russian pi-7 rails.
- Where any model disagrees with the pi-7 Vietnamese termbase, the termbase wins.

## Inputs
- **Source:** AI_translation\pali\pi-7_split_chapters\preamble.md, 1-00-paccaya.md, 1-01-kusalattika.md (lines 1 … 55, up to and including ^7-2-60).
- **Locked termbase (authoritative, user-approved 2026-11-28):** AI_translation\vietnamese\pi-7-pali-vietnamese-termbase-plain.md, `pali: {english tag: tiếng Việt; …}`, plus 0-INBOX\temp\pipeline\pi-7-vi-ai\termbase\APPROVED.md (the user's decisions; §6 lists text-level changes, mostly for later chapters) and the pi-1 … pi-6 decisions in their termbase\APPROVED.md.
  - Look up each Pāli word; pick the sense by its tag. A compound without an entry is built from its members' entries.
  - Terms are in citation form: a condition's term is its name «điều kiện X»; in a sentence it takes its case frame (Xpaccayena «bằng điều kiện X», Xpaccayā «do điều kiện X», naXpaccayā «không do điều kiện X», count-line locative «trường hợp điều kiện X», the bare name inside a run of conditions, as below). A noun keeps its nominaliser where it stands as a noun; inside a phrase or as a modifier use the bare word; add or drop «các» / «những», «có», «là», «điều», classifiers as Vietnamese grammar needs. Never swap in a synonym.
  - If no sense fits, use the closest sibling entry and REPORT it.
- **Approved pi-7 frames (user decisions 2026-11-27 / 28; copy verbatim):**
  - Homage «Kính lễ Đức Thế Tôn, bậc A-la-hán, bậc Tự Giác Ngộ Hoàn Toàn» (pi-1 … pi-6); `# Abhidhammapiṭake` «# Tạng Vi Diệu Pháp»; `## Paṭṭhānapāḷi` «## Các quan hệ điều kiện»; Paṭṭhānapakaraṇaṃ «Các quan hệ điều kiện»; Tikapaṭṭhānaṃ «Các quan hệ điều kiện theo bộ ba» (Duka- «… theo bộ đôi», Dukatika- «… theo bộ đôi với bộ ba», Tikaduka- «… theo bộ ba với bộ đôi», Tikatika- «… theo bộ ba với bộ ba», Dukaduka- «… theo bộ đôi với bộ đôi»).
  - The 24 conditions: hetu gốc rễ, ārammaṇa đối tượng, adhipati chủ đạo, anantara kế cận, samanantara kế cận liền ngay, sahajāta cùng sinh, aññamañña lẫn nhau, nissaya nương tựa, upanissaya nương tựa mạnh mẽ, purejāta sinh trước, pacchājāta sinh sau, āsevana thực hành, kamma nghiệp, vipāka quả của nghiệp, āhāra dưỡng chất, indriya năng lực, jhāna tầng thiền, magga con đường, sampayutta gắn liền, vippayutta không gắn liền, atthi hiện diện, natthi vắng mặt, vigata đã mất đi, avigata chưa mất đi. Xpaccayo «điều kiện X»; in the definitions «A dhammā B dhammānaṃ Xpaccayena paccayo» = «A làm điều kiện bằng điều kiện X cho B» (paccayo «làm điều kiện»; aññamaññaṃ «cho nhau»).
  - Headings: Paccayuddeso «Phần nêu đề mục các điều kiện»; Paccayaniddeso «Phần giải thích các điều kiện»; Pucchāvāro «Mục hỏi»; Niddesavāro «Mục giải thích»; Vibhaṅgavāro «Mục phân tích»; Saṅkhyāvāro «Mục đếm số»; Paṭiccavāro «Mục về sự tùy thuộc», Sahajātavāro «… sự cùng sinh», Paccayavāro «… sự làm điều kiện», Nissayavāro «… sự nương tựa», Saṃsaṭṭhavāro «… sự hòa lẫn», Sampayuttavāro «… sự gắn liền», Pañhāvāro «Mục hỏi đáp»; Kusalattikaṃ «Bộ ba về thiện»; Kusalapadaṃ «Thuật ngữ thiện» (Akusala- / Abyākata- / Kusalābyākata- / Akusalābyākata- «Thuật ngữ bất thiện / không xác định về mặt đạo đức / thiện và không xác định về mặt đạo đức / bất thiện và không xác định về mặt đạo đức»); modes Dhammānulome «Chiều thuận theo hiện tượng», Paccayānulomaṃ «Chiều thuận theo điều kiện», Paccayapaccanīyaṃ «Chiều nghịch theo điều kiện», Paccayānulomapaccanīyaṃ «Chiều thuận rồi nghịch theo điều kiện», Paccayapaccanīyānulomaṃ «Chiều nghịch rồi thuận theo điều kiện», Anulomaṃ «Chiều thuận», Paccanīyaṃ «Chiều nghịch»; Ekamūlakaṃ «Chuỗi một điều kiện» (Dumūlakaṃ «Chuỗi hai điều kiện» …); Suddhaṃ «Đơn thuần»; count groups Dukaṃ «Bộ đôi», Tikaṃ «Bộ ba» … Dvādasakaṃ «Bộ mười hai». Headings follow the source's case (the pi-7 map: lower case in running text, the first letter capitalised at the start of a heading line).
  - The dependent-arising sentence (family A): «Kusalaṃ dhammaṃ paṭicca kusalo dhammo uppajjati hetupaccayā» = «Tùy thuộc vào hiện tượng thiện mà hiện tượng thiện sinh khởi do điều kiện gốc rễ.» (paṭicca «tùy thuộc vào», uppajjati «sinh khởi»; the question «… uppajjeyya … ?» = «Phải chăng tùy thuộc vào hiện tượng thiện mà hiện tượng thiện có thể sinh khởi do điều kiện gốc rễ?»). The explanation after the Pāli "–" keeps the dash at the same spot.
  - Count lines: «Hetuyā nava» = «Trường hợp điều kiện gốc rễ có chín» (the locative «trường hợp», numerals as Vietnamese numbers); inside a run of conditions the names are bare and «các điều kiện» is said once («Trường hợp các điều kiện gốc rễ, cùng sinh, … và chưa mất đi có ba»).
  - Time words without «vào» (user): okkantikkhaṇe «khoảnh khắc nhập thai», paṭisandhikkhaṇe «khoảnh khắc kết nối tái sinh»; kiñci kāle «có lúc».
  - saṃkhittaṃ «đã được tóm lược» («(Saṃkhittaṃ.)» = «(Đã được tóm lược.)»); vitthāretabbaṃ «nên được trình bày chi tiết»; …pe… «…» (never «.…» / «….»).
  - Categories: kusala «thiện», akusala «bất thiện», abyākata «không xác định về mặt đạo đức», dhamma «hiện tượng», khandha «khối», mahābhūta «yếu tố cơ bản», vatthu «chỗ dựa», cittasamuṭṭhāna «do tâm sinh ra», kaṭattārūpa «vật chất do nghiệp đã tạo sinh ra», upādārūpa «vật chất phái sinh», vipāka «quả của nghiệp», kiriyābyākata «không xác định về mặt đạo đức mang tính chức năng», cittacetasikā «tâm và các yếu tố đồng hành với tâm», taṃsampayuttaka «gắn liền với nó».
  - Variant brackets as in pi-1 … pi-6: «[dị bản (Ka.): X]» (form variant), «[khác chính tả (…): X]» for spelling-only variants.
  - These are approved frames, not wording to vary: recast only where the termbase says otherwise; report every place where you depart from them and why.
- **Audience:** AI_translation\audience_profile\plain.md

## What to produce
1. AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters\preamble.md, 1-00-paccaya.md (create the folder).
2. 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\preview-1-01-rails-vi.md: the Vietnamese of 1-01-kusalattika lines 1 … 55 (through ^7-2-60), same segment layout; the 1-01 agent takes it over. It is not a chapter file: verify it with your own script against those 55 Pāli lines (ids, segment count, dashes, NFC, labels).
3. 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\vi-rails-formulas.md: every recurring frame and fixed string of the sample, plus the approved frames above ("Pāli = tiếng Việt", one per line), which chapters 1-01 … 5-20 must use verbatim. Mark each string taken unchanged from pi-1 … pi-6 rails with "(pi-1)" … "(pi-6)".
4. 0-INBOX\temp\pipeline\pi-7-vi-ai\rails\build_rails_sample_vi.py: builds the three outputs from fixed strings exposed as constants and slot helpers (CONDITIONS, condition forms by case, the definition frame, the dependent-arising sentence with category slots, the question frame, count lines, headings, modes, categories) that later agents import; importing must not rewrite outputs (`if __name__ == "__main__":`). It asserts at build time that every (pi-N) string still occurs in those rails files, and offers per-line dash / quote / NFC checks.

## Rules
- **Block IDs:** exact, at the end of the last line of each segment, in the same order. **Headings:** keep their #-level. **Segments:** the source's number of non-empty lines; one blank line between segments.
- **DASH RULE (user):** "–" only where the Pāli has "–", same spot, same count on every line. Never add one; no ":-".
- **Punctuation:** statements end with "."; questions with "?" and a Vietnamese question word; keep the Pāli's own punctuation where it differs and report it.
- **Translate the Pāli as written** (user rule): no emendations, add nothing that is not in the Pāli, drop nothing that is (a repeated word stays); never merge sentences; only plain spelling slips and missing punctuation may be rendered as meant. Report suspected slips.
- **Formulas:** identical Pāli gets identical Vietnamese, within the sample and with the pi-1 … pi-6 Vietnamese rails.
- **Distinct pairs:** anantara «kế cận» vs samanantara «kế cận liền ngay»; nissaya «nương tựa» vs upanissaya «nương tựa mạnh mẽ»; purejāta «sinh trước» vs pacchājāta «sinh sau»; sampayutta «gắn liền» vs saṃsaṭṭha «hòa lẫn»; natthi «vắng mặt» vs vigata «đã mất đi»; atthi «hiện diện» vs avigata «chưa mất đi»; rūpa «vật chất» vs «hình sắc» (the eye's object); plus the pi-1 … pi-6 pairs.
- **Readability for a plain reader:** natural Vietnamese; recast where a literal string reads badly, keeping every term. Avoid a doubled «là».

## Verify (all must pass)
For preamble.md and 1-00-paccaya.md:
```
python -I -X utf8 -B 0-INBOX\temp\pipeline\check_chapter_ids.py AI_translation\pali\pi-7_split_chapters AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters <file>.md
python -I -X utf8 -B 0-INBOX\temp\pipeline\dashcheck.py <pali> <vietnamese>
python -I -X utf8 -B 0-INBOX\temp\pipeline\pi-1-vi-ai\verify_rails_vi.py <pali> <vietnamese>
```
and your own check of the 1-01 preview. Then termbase adherence:
```
python -I -X utf8 -B 0-INBOX\temp\pipeline\termbase_adherence_vi.py AI_translation\pali\pi-7-keywords-by-reference-pali-plain.md AI_translation\vietnamese\pi-7-pali-vietnamese-termbase-plain.md AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters
```
Read the misses with judgement and fix the genuine ones.

## Report (under 450 words, as text)
- Checks passed; segment counts; adherence results.
- 12-15 key formulas as "Pāli = tiếng Việt" (the definitions of a few conditions, the Paṭiccavāra sentence and question, a count line, the headings).
- Strings reused from pi-1 … pi-6 rails and any place where the pi-7 termbase made you differ (from those rails or from the approved frames above).
- Termbase misfits (term, segment, why, what you wrote) and terms the termbase lacks.
- Unsure Pāli or source slips.
