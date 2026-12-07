# Pāli roots: notes to footnotes, case by case

Scan: `inventory.py` → `inventory.txt`. Locator: `locate.py pi-N dK …` (line, block id, context).
The general rule (user, 2026-12-05): citations and editor's remarks are footnotes, not in the durchens or the content; what tipitaka.app shows inline stays inline.

| # | Case | Count | Decision |
|---|---|---|---|
| 1 | Variant with a citation (`yuttappaṭibhāno ༼syā.༽ yuttapaṭibhāṇo a. ni. 4.132`) | 44 (pi-2 12, pi-4 31, pi-5 1) | Split: the reading stays in the durchen, the citation becomes a footnote marked on the same words (`…[^dK][^fN]`). User, 2026-12-05. |
| 2 | Citation with "passitabbaṃ" (see …) | 4 (pi-2 d99; pi-5 d130, d149, d155) | Footnote ("see …", d155 "but see …"); the readings stay in the durchen. pi-2 d99's grammar witness (saddanībhi) is case 7. User, 2026-12-05. |
| 3 | evamuparipi / "so also in N places" | 19 (all one reading) | Footnote on the same word, marker right after the durchen marker (`passati[^d110][^f5]`, `[^f5]: evamuparipi`). The footnote is kept or dropped together with its durchen in track copies (build rule). Not in brackets in the durchen: the front end lists each edition's reading on its own line, so a tail would attach to the last edition only. A note with two readings and such a tail: show the user, don't guess. User, 2026-12-05. |
| 4 | "Consult the commentary" / "check the other triads" | 6 (pi-2 d71; pi-5 d46–d49; pi-7 d19) | Like case 3: footnote on the same word, kept or dropped with its durchen. pi-2 d71's two tails (evamuparipi. aṭṭhakathā oloketabbā) go in one footnote. User, 2026-12-05. |
| 5 | Editor's judgement or comparison | 8 | pending |
| 6 | Parallel passage as the witness inside ༼ ༽ | ~25 (pi-5) | A sutta passage is not an edition: its reading becomes a footnote in the edition's own order, `reading (source) remark`, e.g. pi-5 d60 → `sarajaṃ[^fN]`, `[^fN]: sadaraṃ (saṃ. ni. 2.64) tadeva yuttataraṃ`, no durchen left. Mixed notes are split: editions stay in the durchen, the sutta's reading goes to the footnote (d20 → `yampidaṃ ༼syā.༽ yamidaṃ` + `yampitaṃ (ma. ni. 1.244)`; d146 → `nibbattate ༼sī. \| syā.༽ nibbattatī ༼pī. \| ka.༽ nibbattati` + `nibbattatī (saṃ. ni. 1.235)`). A footnote with no durchen beside it goes through the variant filter in track copies (kept if the meaning differs). User, 2026-12-05. |
| 5 (with 6) | pi-5 d60's tail «tadeva yuttataraṃ» | | Goes with the sutta reading in its footnote (above). The other 7 case 5 tails (pi-2 d61, d62; pi-4 d45; pi-5 d81; pi-6 d13, d25, d32): footnote on the same word, kept or dropped with its durchen, like case 3. User, 2026-12-05. |
| 7 | Commentary or grammar as the witness | 5 (pi-2 d99; pi-4 d34, d84; pi-5 d29, d113) | Like case 6: the reading becomes a footnote `reading (aṭṭhakathā)`; mixed notes are split (pi-4 d34 → `kaṭhalāya ༼ka.༽ kathalāya` + `kathalena (aṭṭhakathā) a. ni. 3.25`). User, 2026-12-05. pi-2 d99's «saddanībhi» is a slip for Saddanīti: keep the Pāli as written, render as meant in translations (rule: translate the source as written). |
| all | **One footnote per word** | | Everything in a note that is not an edition reading (citation, sutta or commentary reading, remark) goes into one footnote on the same word, in the edition's own order; its marker stands right after the durchen marker. User, 2026-12-05. |
| 8 | Grammar explanation (pi-2 d96) | 1 | Footnote `kumbha + īra + a = bhaya`, kept or dropped with its durchen (`kumbhīlabhayaṃ ༼?༽ kumbhīrabhayaṃ, kumbhīḷabhayaṃ`). User, 2026-12-05. To check later: the lemma «Ūmibhayaṃ, kumbhīlabhayaṃ» looks one word too wide; compare with tipitaka.app and show the user. |
| 9 | Citation on its own, inline | ~141 (pi-5, pi-4 1) | Footnote; the marker replaces the bracket in the same place (`…"ti[^fN].`). A ↩️ inside a bracket moves to just after it (`…"ti[^fN]; ↩️ "…`); 78 brackets have one. pi-5 ^5-22 (citation at the paragraph start): the marker goes on the quote it cites, `"atthi puggalo attahitāya paṭipanno,"[^fN]`. The translations' spelling of references: later. User, 2026-12-05. |
| 10 | Citation with a comment, inline | ~20 (pi-5) | One footnote holding the citation and its comment (`saṃ. ni. 4.416, thokaṃ pana visadisaṃ`; `ma. ni. 2.282 ghaṭikārasuttaṃ nissāya pucchati`), placed like case 9. User, 2026-12-05. |
| 11 | Editor's remark, inline | ~16 | Footnote where the remark stands (`…"nevasaññīnāsaññī"ti[^fN].`; pi-7 ^7-64-14 `…hetupaccayā.)[^fN] (3)`: only the {…} becomes a footnote, the round-bracket sentence and "(3)" stay inline, as on tipitaka.app). A remark at a segment's very start goes after the first word (^5-1 `Puggalo[^fN]`), because a marker at the start falls on the boundary with the previous segment and the parser strips a leading space. **These really stand in front:** every such footnote is listed in `front-position.tsv`, to be moved to the front when the library can attach a footnote to a segment's start. User, 2026-12-06. |
| 12 | Speaker labels (pi-5) | 7 | Like case 11: footnote after the first word (`Dukkhe[^fN]`, `[^fN]: paravādīpucchālakkhaṇaṃ`). Five stand at a line start inside a several-line block (^5-344, ^5-345), which the parser makes one span per line, so a marker there would fall on the line boundary. All 7 listed in `front-position.tsv`. User, 2026-12-06. |
| 13a | Bare reading in brackets, no siglum (pi-4 ^4-136 [pisuṇāvāco], ^4-159 [pakkavaṇṇī]) | 2 | Footnote like cases 6 and 7: `pisuṇavāco[^fN]`, `[^fN]: pisuṇāvāco`. Spelling only, so in translations it reads the same: the variant filter drops it from the track copies; `AI_translation/` keeps every note (existing rule). User, 2026-12-06. |
| 13b | Editor's question about a count, pi-7 «{hetuyā aṭṭha?}» (^7-66-73, ^7-66-82, ^7-69-24) | 3 | Footnote where the brace stands: `…hetuyā aṭṭhārasa[^fN].`, `[^fN]: hetuyā aṭṭha?`. Not the usual «(?)» suggestion form (all other 35 «?» notes are «reading (?)», which are `༼?༽` durchens); a bare question about the count, like the pi-7 count remark in case 11. Translated as a remark and kept in track copies. User, 2026-12-06. |
| 14 | Variant in a heading (pi-1 ^1-1-3-1-0 [arūpajjhānāni (sī. syā.)]) | 1 | The parser drops markers from heading titles, so the bracket is taken out of the heading and recorded in `heading-notes.tsv`, to be put back as a durchen when headings can hold notes. Spelling only; not moved to the closing line of ^1-268, where the editor has no note. User, 2026-12-07. |
| 15 | Missing text supplied (pi-2 ^2-916 `( ) [(tattha katamā bhavataṇhā)]`) | 1 | Footnote like case 13a (no witness named, no «(?)»): `( )[^fN]`, `[^fN]: (tattha katamā bhavataṇhā)`; the marker goes after «( )», which is content. Its twin on the next line stays the `༼?༽` durchen d93, because the source marks that one «(?)». Adds a sentence, so kept in track copies. User, 2026-12-07. |
| 16 | Round-bracket instructions and counts (pi-6 15, pi-7 284; plus thousands of bare counts «(3)» in pi-7) | | Inline, unchanged: they are the edition's own text (instructions for expanding abbreviations, and counts), and translations translate them as text. pi-2's item labels «(1. Ka)» and the round brackets inside square-bracket notes (cases 2, 10) are not part of this case. User, 2026-12-07. On tipitaka.app all are plain text in the paragraph, no "*" pop-up: pi-7 ^7-9-12 = https://tipitaka.app/deva/ap-pat-2-8-3-7#p975 (§12); pi-7 ^7-2-441 = https://tipitaka.app/deva/ap-pat-1-6-54-3#p1597 (§441, «(सविपाकं – ५)» at the paragraph's end); pi-6 ^6-5-90 = https://tipitaka.app/deva/ap-yam-1-5-19-2#p4372 (its own paragraph); bare count «(३)» = https://tipitaka.app/deva/ap-pat-5-10-14-1#p2533. Checked 2026-12-07. |

## Conversion of 1-SOURCES/Text (2026-12-07)

Applied with `apply.py` + `spec_pi2.py` … `spec_pi7.py` (pi-5/6/7 by agents), checked with `check.py` (footnote markers 1..N in order, defs = markers, durchen markers = defs, no `[ ]`/`{ }` note left, ↩️ count unchanged). Subtitle copies (pi-1..4) carry identical note lists. Files are now LF (the repo stores LF). Durchens are not renumbered: a removed durchen leaves a gap.

| Book | Footnotes | Durchens removed |
|---|---|---|
| pi-1 | 0 (heading note only, case 14) | |
| pi-2 | 27 | d99 |
| pi-3 | 1 | |
| pi-4 | 40 | d84 |
| pi-5 | 230 | d14, 16, 19, 27, 29, 43, 60, 74, 83, 99, 124–127, 138, 147, 148, 161, 163, 173 |
| pi-6 | 8 | |
| pi-7 | 8 | |

Tails not named above, done by the "one footnote per word" rule (for the user to check): pi-2 d64, d65 «passa dīghanikāye»; pi-3 d3 «vibha. dukapañhāpucchakepi»; pi-4 d24 «evaṃ khuddakavibhaṅgadukaniddesepi», d28 «padasiddhi cintetabbā», d60 «passa aṅguttaranikāye», d90 «evaṃ tīsu ṭhānesupi»; pi-5 d3 «ṭīkā oloketabbā», d12 «evaṃ anantaravārattayepi», d23, d78, d110 «evamuparipi», d50–d53, d56, d57 «anulomapañhoyeva», d54, d55, d58, d59 «purimapañhehi saṃsandetabbaṃ» (d55 spelt «purimañhehi», kept); pi-6 d3, d18 «evamuparipi», d23 «puggalokāsavārepi» (the siglum closes after «ye» in the original); pi-7 d16 «evamuparipi».

Fixed in passing: pi-5 ^5-707 line 3780 `kusalā[^f173]" ti` → `kusalā[^f173]"ti` (the space was the gap of the removed bracket; the original is `kusalā" [kusalaṃ (ma. ni. 2.104)] ti`).

Decided after the conversion (user, 2026-12-07):
- pi-5 ^5-652: the ↩️ that stood inside the front bracket is dropped (`Na[^f162] vattabbaṃ…`): fewer lines in a segment is fine, the content patch handles it. pi-5 now has 5522 ↩️ (was 5523).
- pi-5 d129 (^5-546): durchen keeps both readings, the tail is a footnote: `mātughātakammassa[^d129][^f148]`, `[^f148]: tathā pitughātaarahantaghātakammassātipadesu`. pi-5 now has 231 footnotes (later ones renumbered).

- pi-5 d131 (^5-604, the uddāna closing the second paṇṇāsaka): kept as a durchen, unchanged. Both readings are other wordings of the verse, no remark; tipitaka.app https://tipitaka.app/deva/ap-kvu-18-11-105#p2390 shows `नियामसङ्गहगतानिसंसता च निरोधोति *.` with the "*" pop-up holding the same two readings (sī. syā. ka. / pī.).

Open:
- Later checks: pi-2 d100 and pi-3 d3 (reading equals the lemma), pi-2 d96's lemma width.

## Testing patch (2026-12-07, user: "Patch testing", "Yes, send")

- Content in place (`update --only content`): pi-2 2, pi-2-subtitle 2, pi-4 3, pi-4-subtitle 4, pi-5 182, pi-7 5 edits, all deletions of bracket text; content and line spans read back equal. Log: `testing-content-run.txt`.
- Table of contents: pi-1 and pi-1-subtitle (heading ^1-1-3-1-0 without the bracket); new toc ids on testing cKJJ1CvLuzap52VokSuXW, jmWJhDFdRQJW3d3gWVx6O (frontmatter keeps prod's ids).
- Durchens synced and footnotes posted on pi-2..pi-7 (main editions): durchens 116 / 11 / 91 / 153 / 39 / 22, footnotes 27 / 1 / 40 / 231 / 8 / 8, all read back. Log: `testing-annotations-run.txt`.
- Status afterwards: pi-1..pi-5 `ok`. Left as they were: subtitle copies without durchens/footnotes (by the earlier decision, see 4-SYSTEM/reports/testing/subtitle-copies-upload.md); pi-6 and pi-7 toc-differs = same sections in another order (pi-6 confirmed before this patch; not touched).

## Subtitle copies, prod patch, pi-6/pi-7 order (2026-12-07, user: subtitle copies get durchens/footnotes on testing too; "do prod as well")

- Testing: durchens pushed on pi-1..4-subtitle (68 / 116 / 11 / 91), footnotes on pi-2..4-subtitle (27 / 1 / 40). Log: `testing-run-2.txt`.
- Prod: the same content edits (198 deletions, read back equal; `prod-content-run.txt`), pi-1 and pi-1-subtitle toc (frontmatter toc_id written by the tool: pi-1 OAXypWHbK6vIONZxY3zSN, pi-1-subtitle CDBVdHBxVoLhVBqX8xMKz), durchens synced on pi-2..7 and pushed on the four subtitle copies, footnotes on pi-2..7 and pi-2..4-subtitle (`prod-annotations-run.txt`).
- Status afterwards, testing and prod: 9 of 11 `ok`; pi-6 and pi-7 `toc-differs`.
- pi-6/pi-7 toc-differs is not fixable by re-posting: the differing sections are sibling headings with nothing between them (e.g. pi-6 `#### (Ka) uddeso`, `#### Mūlavāro`, `#### Kusalā dhammā`, all span 46–46). Zero-width sections with the same start are ties, and the server orders ties its own way (not the order posted). Re-posting pi-6 on testing only reshuffled them: testing now differs from prod in 8 positions. pi-7's testing re-post timed out but landed (one toc, all sections). Not re-posted on prod. Needs a backend fix (keep the posted order for ties) or a different heading structure.
- User, 2026-12-07: "we will fix this later" — pi-6/pi-7 table-of-contents order left as it is for now.

## English pi-1..4 (2026-12-07)
- Done locally with `en_footnotes.py` (see variant-readings-record.md log). Not uploaded, not committed.
- Testing (user: "Yes, send"): English pi-2, pi-2-subtitle, pi-4: content 2 / 2 / 1 deletions in place (read back equal), durchens synced (9 / 9 / 11), footnotes 5 / 5 / 3; status ok on all three. Log: en-testing-run.txt. Prod not sent.
