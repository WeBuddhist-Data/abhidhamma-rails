# Prompt: move a translation's variant readings out of the text into durchens (one book, any language)

Copy everything below the line into a new session. Fill in the values at the top first. Run it once per book, after the book's translation (and any standard-terms revision) is final, because the durchens quote the translated words.

---

Take **BOOK = `pi-N`** in **LANGUAGE = `<language name, lowercase, e.g. russian>`** (TAG = `<e.g. ru>`, track folder **TRACK = `3-TRANSFORMATIONS/Translations/<tag>-Contemporary-<Language>-Abhidhamma/`**) and move its variant readings out of the text into durchens. Work in `D:\Work\OpenPecha\abhidhamma-rails`. Windows, PowerShell 5.1; Python runs as `python -I -X utf8 -B`.

Scripts and scratch go in `0-INBOX/temp/pipeline/pi-N-<tag>-variants/`, never the system scratchpad.

## 0. Read first

- `CLAUDE.md` → `4-SYSTEM/CLAUDE.md`. `1-SOURCES/` and `4-SYSTEM/` are read-only.
- **The record of every decision:** `0-INBOX/temp/pipeline/variant-readings-record.md`. Read sections 1 and 2 and the log.
- **The model script:** `0-INBOX/temp/pipeline/pi-3-en/move_variants.py`. Read it in full. Then compare its two outputs, the end of each file:
  - `AI_translation/english/pi-3-english-plain.md` (every note);
  - `TRACK` English `pi-3-english-plain.md` (the kept notes).
- **The most recent run in another language:** Vietnamese, `0-INBOX/temp/pipeline/vi-standard-terms/variants-brief.md` and `0-INBOX/temp/pipeline/pi-1-vi-ai/variants/` (`move_variants_vi.py`, `variants.tsv`). Reuse it; it already handles the ↩️ subtitle markers and the subtitle copy.
- **The Pāli root:** `1-SOURCES/Text/pi-N.md`. Its durchens `[^dK]` (definitions at the end: `lemma ༼sigla༽ variant`) are the reference for every note.

## 1. What goes where (decided by the user, 2026-12-01 to 2026-12-04)

| File | What it gets |
|---|---|
| `AI_translation/<language>/pi-N-<language>-plain.md` (merged book file) | **Every** variant note becomes a durchen, translated. K = the Pāli root's durchen number for that note, so the two line up. |
| `TRACK/pi-N-<language>-plain.md` (what is uploaded) | **Only** the notes whose other reading means something different in this language. Renumbered 1…n in reading order. |
| `TRACK/pi-N-<language>-plain-subtitle.md` (if it exists) | Rebuilt from the track copy, one block per ↩️ piece (`0-INBOX/temp/pipeline/pi-2-subtitle-markers/make_subtitle_copy.py`). Keep its frontmatter (library ids). |
| `AI_translation/<language>/pi-N-<language>-plain-rails_split_chapters/` | Unchanged: the chapter files keep the inline brackets. After a new merge from them, run the script again. |

The filter for the track copy is a **build step in the script**, never a hand edit, so a rebuild keeps it.

### The durchen format

- The marker `[^dK]` stands right after the translated words the variant covers (the lemma). The lemma must be exactly the text just before the marker; the parser takes the span from it.
- Definitions go at the end of the book: `[^dK]: <translated lemma> ༼<editions>༽ <the other reading, translated>`. Several readings: ` ༼<editions>༽ <another reading>` again.
- Several editions inside one ༼ ༽ are divided by ` | ` (space, vertical line, space).
- An omission is `( )`, as in the Pāli root.
- Other witnesses (a sutta reference such as «ma. ni. 1.244», «aṭṭha.», «aṭṭhakathā») stay as in the Pāli root's note.
- If the book has footnotes already (Hindi, Marathi: `[^fN]`), leave a blank line between the footnote definitions and the durchen definitions.

### Translate the other reading the way the text would have

Render each other reading as our translation would have rendered it in that place: same sentence frame, same termbase words, same standard terms. Check the Pāli line and our line side by side. The translator's own label (e.g. Russian «вариант написания» / «вариант чтения», Vietnamese «khác chính tả» / «dị bản») is only a hint. Decide from the Pāli and the translation.

### Kept or dropped (track copy)

- **Kept:** the other reading gives a different meaning in this language (another word, another number of items, an omission, a different case that changes the sense).
- **Dropped:** it reads the same in this language. That covers spelling (ṇṇ / nn, doubled consonants, v / y), sandhi and compounding (paṭhamaṃ jhānaṃ / paṭhamajjhānaṃ), a prefix or an emphatic particle that the translation does not show, and number or gender that the language does not mark there.
- Give a reason for every row. When two people could reasonably decide differently, flag the row for the user.

### Edition names

Use the language's approved names. If the language has none yet, propose them and **wait for the user's approval before writing anything.**

| In the source | English | Vietnamese | Russian | Hindi | Marathi | Burmese |
|---|---|---|---|---|---|---|
| sī. | Sri Lankan edition | bản Tích Lan | шри-ланкийское издание | श्रीलंकाई संस्करण | श्रीलंकन आवृत्ती | သီရိလင်္ကာမူ |
| syā. | Thai edition | bản Thái Lan | тайское издание | थाई संस्करण | थाई आवृत्ती | ထိုင်းမူ |
| ka. / kaṃ. | Cambodian edition | bản Campuchia | камбоджийское издание | कंबोडियाई संस्करण | कंबोडियन आवृत्ती | ကမ္ဘောဒီးယားမူ |
| pī. | Pali Text Society edition | bản PTS | издание PTS | पालि टेक्स्ट सोसाइटी संस्करण | पालि टेक्स्ट सोसायटी आवृत्ती | ပါဠိစာပေအသင်းမူ |
| bahūsu | many editions | nhiều bản | многие издания | अनेक संस्करण | अनेक आवृत्त्या | မူအများ |
| sabbattha | all editions | tất cả các bản | все издания | सभी संस्करण | सर्व आवृत्त्या | မူအားလုံး |
| ? | editor's suggestion | đề nghị của người biên tập | предложение редактора | संपादक का सुझाव | संपादकाची सूचना | တည်းဖြတ်သူ၏ အကြံပြုချက် |

Approved: English, Vietnamese (2026-12-04), Russian (2026-12-05), Burmese (2026-12-07), Hindi and Marathi (2026-12-08; sī., syā., ka. as used in the pi-1 and pi-2 track copies since 2026-12-02). When the user approves another language's names, write them into this table and into section 2 of the record.

### Not part of this step: list them, don't change them

- **A bracket in a heading:** no bracket and no durchen in a heading. A spelling-only note there is removed. A reading variant there goes in the report for the user to decide.
- **Citations and editor's remarks are footnotes: not in the variants, not in the content** (user, 2026-12-05). That covers a bracket that is only a citation (e.g. «[pu. pa. mātikā 4.24; a. ni. 4.95-96]»), an editor's remark (e.g. «[ayaṃ pāṭho mātikāyaṃ natthi, …]»), and a citation or remark at the end of a variant note (e.g. «codakasseva a. ni. 8.14»). The Pāli roots get their footnotes first; the translations then follow the Pāli root's footnotes. Until this book's Pāli root has them, leave these as they are and list them with counts.
- **Item labels** stay in the language's own alphabet, as they are: English (a) (b) (c), Hindi (क) (ख), Russian (а) (б) (в). Don't convert them.

## 2. Steps

1. **Inventory.** List every bracket in the book file that has an edition siglum or «?» (pi-7: curly braces too). Match each to the Pāli root's durchen in the same block with the same lemma.
   - Write `variants.tsv` with these columns: `K, block, pali_lemma, sigla, pali_variant, <tag>_lemma, <tag>_other, same_in_<tag> (yes/no), reason`.
   - Say where the translation has a note the Pāli root does not, or the reverse.
2. **Translate** each other reading (section 1). The lemma is the exact words in our text that the marker follows.
3. **Show the user before writing:**
   - the counts;
   - 10 sample definitions for `AI_translation/`;
   - the full list of what the track copy keeps, and why each dropped note reads the same;
   - the heading brackets and the references left for later;
   - for a new language, the edition names.

   **Wait for the user's approval.** Durchen drafts need explicit approval.
4. **Script** `move_variants_<tag>.py`, built on the Vietnamese one.
   - Without `--write` it is a dry run (`--out <dir>` writes the results there for a look). With `--write` it writes the files in section 1.
   - It refuses a file that already has `[^d`.
   - It keeps the track copy's root-text transclusions, frontmatter and ↩️ markers. A ↩️ that stood inside a note goes right after the note, or where the Pāli's cut is.
5. **Run it with `--write` only after the approval**, then run the checks.

## 3. Checks (give the outputs)

- No bracket with a siglum is left in either file.
- Durchen counts: in `AI_translation/`, as many as there were notes; in the track copy, as many as were kept. Each marker is used once, each definition appears once, and the labels are in reading order.
- Outside the notes, the text is unchanged. Compare the old and new text with the brackets and markers removed: they must be identical.
- The track copy has the same segments, lines, `…pe…` and ↩️ per segment as before. The subtitle copy has the same number of blocks as before.
- The parser view: run `4-SYSTEM/scripts/parser-root-text/parser.py` read-only on a scratch copy of the track file, the way `0-INBOX/temp/pipeline/pi-2-std-terms/fn_convert.py` imports it. Write nothing in `4-SYSTEM`, and use `-B` so no `__pycache__` lands there. Every durchen's span must equal its lemma, and the segments must be unchanged.
- Add a line for this book and language to the log in `0-INBOX/temp/pipeline/variant-readings-record.md`.

## 4. Upload (a separate step, only when the user asks)

Follow `4-SYSTEM/Skills/library-upload/SKILL.md`.

- Testing first; prod only with the user's approval for that text.
- A note already in the library is changed by a **content patch** (Rule 14): sort the edits bottom to top, simulate first, show the result and wait for approval. Then send the table of contents, durchens and footnotes again.
- Never re-segment or replace an edition without asking first.
- A subtitle copy that is live (e.g. Russian pi-1 to pi-3 on prod) needs the same patch.

## 5. Rules

- No "—" / "–" unless the Pāli has one there.
- Never write "seed".
- Don't touch `1-SOURCES/` or `4-SYSTEM/`. No web.
- No git commit unless the user asks, and then without a Co-Authored-By line. Never push.
- Ask before running agents in parallel.

## Report (short)

- Counts: notes; durchens in `AI_translation/`; kept in the track copy; dropped, with the reason in one line per kind.
- Heading brackets, and the references and remarks left for later, with counts.
- The checks' outputs.
- What is not done: the upload, the commit.
