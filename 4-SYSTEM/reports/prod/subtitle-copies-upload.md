# Subtitle copies — upload record (prod)

Environment: **prod** (`library-prod.webuddhist.com`)
Date: 2026-12-03, about 07:00–07:07
Tool: `library-upload` skill, `library.py text push --env prod --only text,edition,toc --yes --confirm prod`
Approval: the person in chat ("now can you upload it to the production"; later "Yes, record and send" for the pi-2 fix below)

Only prod ids are in this record. The testing upload is recorded separately in
[`../testing/subtitle-copies-upload.md`](../testing/subtitle-copies-upload.md).

## What was sent

| Note | Title | Content | Segments | Parts sent |
|------|-------|---------|----------|------------|
| `1-SOURCES/Text/pi-1-subtitle.md` | Dhammasaṅgaṇīpāḷi (subtitles) | 443,856 chars | 4,333 | text, edition, table of contents |
| `1-SOURCES/Text/pi-2-subtitle.md` | Vibhaṅgapāḷi (subtitles) | 727,102 chars | 6,746 | text, edition, table of contents |

Not sent (by decision): durchens, footnotes, translations, audio.

## Ids on prod

Source: `4-SYSTEM/ledgers/prod/texts.json`. Prod is the frontmatter environment, so the same ids
were also written into each note's frontmatter.

| Note | text_id | edition_id | toc_id |
|------|---------|------------|--------|
| pi-1-subtitle | `aESli4ftWbfCasKi38G6L` | `3HVgyHTqmKI7lKjECtbsh` | `0j1kIGRP6VTF7ugwcfIAj` |
| pi-2-subtitle | `T44X59xi9Yb2Yyw4IPmLJ` | `7r4F04nq476FNYalLJO9e` | `0pYfD8J5NjVnwhjd9yvMb` |

## Steps

1. `status` on prod: both notes `new`.
2. Dry run for each note: POST text, POST edition, POST table of contents. The counts matched the
   testing upload.
3. **pi-1-subtitle:** all three POSTs succeeded; 4,333 segments read back.
4. **pi-2-subtitle:** the text POST succeeded. The edition POST returned
   `HTTP 504 … 504 Gateway Time-out (nginx/1.24.0)`. Nothing was retried or resent.
   - `status` then showed `edition-mismatch: edition None is not among []`.
   - A read-only poll of `GET /v2/texts/T44X59xi9Yb2Yyw4IPmLJ` showed the edition
     `7r4F04nq476FNYalLJO9e` at 07:04:00, about two minutes after the POST.
   - A read-only comparison against
     `4-SYSTEM/scripts/parser-root-text/output/pi-2-subtitle/pi-2-subtitle.edition.json` found the
     content identical (727,102 chars), 6,746 segments, the same references in the same order, and
     identical line spans and segment types.
   - With the person's OK, the edition_id was recorded in the prod ledger and in the note's
     frontmatter, using the tool's own ledger and frontmatter writers. Then
     `push --only toc --yes --confirm prod` sent the table of contents.

## Why the 504

The edition POST for pi-2 (the larger text) takes the server longer than the nginx gateway in
front of it waits. The tool itself waits 300 s; the gateway gives up first, but the server still
finishes. The same happened on testing.

## Verify afterwards

`verify --env prod` on both notes: the only flag left is `durchens-missing` (pi-1: 68 in the note;
pi-2: 117 in the note; none on prod). Durchens were left out on purpose.

## Frontmatter lines the tool added

pi-1-subtitle:
```yaml
text_id: aESli4ftWbfCasKi38G6L
edition_id: 3HVgyHTqmKI7lKjECtbsh
toc_id: 0j1kIGRP6VTF7ugwcfIAj
```

pi-2-subtitle:
```yaml
text_id: T44X59xi9Yb2Yyw4IPmLJ
edition_id: 7r4F04nq476FNYalLJO9e
toc_id: 0pYfD8J5NjVnwhjd9yvMb
```

---

## Second round: pi-3 and pi-4 (2026-12-03, about 07:28)

Approval: the person in chat ("upload pi3 to pi7 to the prod if it went smoothly on the testing").
On testing, pi-3 and pi-4 had text, edition and table of contents recorded in the testing ledger.
pi-5, pi-6 and pi-7 had a text but no edition recorded, so they were **not** sent to prod.

| Note | Title | Content | Segments | Parts sent |
|------|-------|---------|----------|------------|
| `1-SOURCES/Text/pi-3-subtitle.md` | Dhātukathāpāḷi (subtitles) | 144,875 chars | 1,423 | text, edition, table of contents |
| `1-SOURCES/Text/pi-4-subtitle.md` | Puggalapaññattipāḷi (subtitles) | 127,774 chars | 1,195 | text, edition, table of contents |

| Note | text_id | edition_id | toc_id |
|------|---------|------------|--------|
| pi-3-subtitle | `xvpWrUNC3msJNrTagm2Co` | `yZKSuJ9O2pAfJD6Ljv17C` | `7Sl5VroKBn9Qw4DNwW6qM` |
| pi-4-subtitle | `4kOhGtTywx0WlV69cILgC` | `ldPQznDlTa3DdxxvbFdZM` | `5gVyVkJiyKUqzGFtDWPwe` |

Steps: `status` showed both `new`. The dry runs matched the parser outputs. Both pushes
succeeded with no errors, and every segment was read back (1,423 and 1,195). The tool wrote the
same three ids into each note's frontmatter.

`verify --env prod` (pi-1 to pi-4): the only flag is `durchens-missing` (pi-3: 11 in the note;
pi-4: 92), left out on purpose.

---

## Third round: pi-1 translation subtitle copies (2026-12-03, 08:25–08:46)

Approval: the person in chat ("Yes, go ahead" to uploading the four pi-1 translation subtitle
copies, recording an edition_id after a 504 if it matched the note). On testing, every edition
and alignment request for these four had returned 504, but all of them landed and verified.

Each translation is segmented like pi-1-subtitle (4,333 segments) and was sent as a translation of
pi-1-subtitle (`translation_of: aESli4ftWbfCasKi38G6L`), with an alignment of 4,333 pairs (this
text → root) to pi-1-subtitle's prod edition `3HVgyHTqmKI7lKjECtbsh`.

| Note | Language | Content | text_id | edition_id | toc_id |
|------|----------|---------|---------|------------|--------|
| `1-SOURCES/Translations/Thai/th-1-thai_tipitaka-subtitle.md` | Thai | 460,903 chars | `3jLbwO9yQrYovbWvi84hn` | `R2WnBcDLtnXxoGR8xhG39` | `o8iaHsn7F3ci7JTvEtnWE` |
| `3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/en-dhammasangani-ai-subtitle.md` (now `pi-1-english-plain-subtitle.md`) | English | 583,199 chars | `gy3gEvX5nxlvr10Ey3QH2` | `jmEnobZUU91yucW0YSoW1` | `Y7G1NOA2FRTaeYuUuVNUC` |
| `3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain-subtitle.md` | Hindi | 531,061 chars | `mPKjcSomaU7QQas16Le2b` | `jMfBXf76IMTMETbHKQHb7` | `yEoQB68TWGAYIDGQbTNae` |
| `3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain-subtitle.md` | Marathi | 524,813 chars | `lDgMQdK8MkYYjTH4PyRDN` | `Gk0RU5pnYtpzvW40neXVK` | `S32wHF7lDo4q6phuoVWoA` |

The tool wrote these same three ids into each note's frontmatter.

### What happened

- **Two sessions started the same upload.** Both sessions had the person's go-ahead. The other
  session started Thai, Marathi, Hindi, English at 08:23:56 and stopped at about 08:25 while still on
  Thai. Its run created the Thai text, edition and table of contents. This session's Thai run
  (08:25:20) found those and sent only the alignment. A read-only check found exactly one Thai
  subtitle text on prod, so there is **no duplicate**. The Thai edition was compared with the note
  read-only: content (460,903 chars), all 4,333 references in order, line spans and types identical.
- **Editions:** English, Hindi and Marathi edition POSTs succeeded on prod with no 504; every
  segment was read back. No edition_id had to be recorded by hand.
- **Alignments:** every alignment PUT returned `504 Gateway Time-out (nginx/1.24.0)`. None was
  resent. A read-only poll of the alignment pairs saw all 4,333 pairs arrive each time:

  | Translation | 504 at about | 4,333 pairs seen at |
  |-------------|--------------|---------------------|
  | Thai | 08:26 | 08:29:27 |
  | English | 08:33 | 08:34:36 |
  | Hindi | 08:37 | 08:40:23 |
  | Marathi | 08:43 | 08:45:58 |

- `aligned_to_edition_id` is **not recorded** in the ledger or the frontmatter, because the tool
  records it only when the PUT returns normally. `status` and `verify` still compare the live pairs
  with the note and find them equal.

### Verify afterwards

`translation verify --env prod` on the four: Thai and English `ok`. Hindi and Marathi: only
`durchens-missing` (8 in the note) and `footnotes-missing` (81 in the note), left out on purpose
(the same as on testing). pi-1-subtitle on prod lists exactly these four translations.

---

## Fourth round: pi-2 translation subtitle copies (2026-12-03, 09:35–11:15)

Approval: the person in chat ("testing went fine, upload the pi-2 translations to prod"; "Yes,
record and send" for Thai's edition; "Yes, record if matching" for the others). English, Hindi and
Marathi were held until the other session confirmed testing complete and verified (09:40).

Each translation is a translation of pi-2-subtitle (`translation_of: T44X59xi9Yb2Yyw4IPmLJ`) and
is aligned with 6,746 pairs (this text → root) to pi-2-subtitle's prod edition
`7r4F04nq476FNYalLJO9e`. The Thai copy keeps 39 paragraphs whole, because their piece counts differ
from the Pāḷi. Each of those is aligned to all its Pāḷi pieces, so Thai has 6,215 segments against
6,746 pairs.

| Note | Language | Content | Segments | text_id | edition_id | toc_id |
|------|----------|---------|----------|---------|------------|--------|
| `1-SOURCES/Translations/Thai/th-2-thai_tipitaka-subtitle.md` | Thai | 785,582 chars | 6,215 | `XGZ2i29IN5IgvBeKRxKn4` | `EFwkPWvN0f58z46Mhcx3d` | `MqaYxHCCI411lV7f0dIT2` |
| `3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-2-english-plain-zeroshot-subtitle.md` (now `pi-2-english-plain-subtitle.md`) | English | 1,076,824 chars | 6,746 | `3FvazdST0AeiL1AvE8wXD` | `I41E17b1lMVteGaZwDWty` | `nBWvjCMpoJzbaGjnA5kg7` |
| `3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain-subtitle.md` | Hindi | 960,291 chars | 6,746 | `qanP6aPPFfxp9NSqGnE9G` | `yCDR8sKxGtWXJ1orPbiC2` | `mNc4v2qjyg2unFXRQ9zMv` |
| `3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-2-marathi-plain-subtitle.md` | Marathi | 959,093 chars | 6,746 | `46JjKZrUKoH4ciJPjog0E` | `A1yVxC3c54ylyuXm5rvVc` | `HStR1XeK4ci1Yxf96Mi4r` |

The tool wrote `text_id` and `toc_id` into each note's frontmatter. `edition_id` was written by the
tool's own ledger and frontmatter writers after the match check below.

### What happened

- **Every edition POST returned `504 Gateway Time-out`.** None was resent. Each edition appeared on
  prod within about 2 minutes. Each was compared read-only with the parser output (content, all
  segment references in order, line spans, segment types): all four identical. Only then was the
  edition_id recorded in the prod ledger and the note's frontmatter, and the table of contents and
  alignment sent.
- **Every alignment PUT returned 504.** None was resent. All 6,746 pairs were seen on prod:

  | Translation | edition appeared | alignment 504 at about | 6,746 pairs seen at |
  |-------------|------------------|------------------------|---------------------|
  | Thai | 09:37:45 | 09:45 | by 10:23 (network drop on this machine 09:46–10:20) |
  | English | 10:27:21 | 10:29 | 10:51:38 |
  | Hindi | 10:55:04 | 10:57 | 11:02:45 |
  | Marathi | 11:06:11 | 11:08 | 11:13:51 |

- `aligned_to_edition_id` is not recorded, because the tool records it only when the PUT returns
  normally. `verify` compares the live pairs with the note.

### Verify afterwards

`translation verify --env prod` on the four: Thai and English `ok`. Hindi and Marathi: only
`durchens-missing` (Hindi 162, Marathi 189 in the note), left out on purpose. pi-2-subtitle on prod
lists exactly these four translations.

## Fifth round: pi-1 Tibetan subtitle copy (2026-12-04, 07:24–07:30)

Sent straight to prod on the person's instruction ("if everything looks good then you can directly
upload to the production"); not uploaded to testing first. The note is an AI draft that nobody has
reviewed (see its `source_description`). Before the upload, four frontmatter fields were added,
matching the other AI translations: `translator: Rails [op:Xz6QQW6yYdR111UgnnxJk]`,
`category_id: MZUUxphQ0yFwLBon3Vng8`, `license: public`, `source: https://webuddhist.com`.
Without `license` and `source` the linter blocked the note.

Tool: `library.py translation push --env prod --only text,edition,toc,alignment --yes --confirm prod`.
Aligned to pi-1-subtitle's edition `3HVgyHTqmKI7lKjECtbsh`.

| Note | Language | Content | Segments | text_id | edition_id | toc_id |
|------|----------|---------|----------|---------|------------|--------|
| `3-TRANSFORMATIONS/Translations/bo-Tibetan-Abhidhamma/bo-1-dhammasangani-ai-subtitle.md` | Tibetan | 547,903 chars | 4,333 | `J97Xu0U1ntNA2qhZ3wsmS` | `ardqFsBP0GTbpEjwqkVfm` | `JsOu04C9LbNtafbzCE6Vq` |

The tool wrote all three ids into the note's frontmatter and the prod ledger.

### What happened

- Text, edition (4,333 segments read back) and table of contents went through normally.
- **The alignment PUT returned `504 Gateway Time-out`** at about 07:27. It was not resent. Polled
  read-only once a minute: 0 pairs at 07:27:19 and 07:28:19, all 4,333 pairs at 07:29:35.
- `aligned_to_edition_id` is not recorded (the PUT did not return normally); `verify` compares the
  live pairs with the note.

### Verify afterwards

`translation verify --env prod`: `ok`, no flags.

## Sixth round: pi-2 Tibetan subtitle copy (2026-12-04, 07:53–08:05)

Sent straight to prod on the person's instruction ("Yes, upload pi-2 Tibetan", following the pi-1
Tibetan upload); not uploaded to testing first. The note is an AI draft that nobody has reviewed
(see its `source_description`). The same four frontmatter fields as for pi-1 Tibetan were added:
`translator: Rails [op:Xz6QQW6yYdR111UgnnxJk]`, `category_id: MZUUxphQ0yFwLBon3Vng8`,
`license: public`, `source: https://webuddhist.com`.

Tool: `library.py translation push --env prod --only text,edition,toc,alignment --yes --confirm prod`.
Aligned to pi-2-subtitle's edition `7r4F04nq476FNYalLJO9e`.

| Note | Language | Content | Segments | text_id | edition_id | toc_id |
|------|----------|---------|----------|---------|------------|--------|
| `3-TRANSFORMATIONS/Translations/bo-Tibetan-Abhidhamma/bo-2-vibhangapali-subtitle.md` | Tibetan | 933,848 chars | 6,746 | `98aXcDV0nDzcy2DjJm77D` | `oZ0goIXJtPctH5cFu9End` | `x9goy2bs8LuBD1vhDNZk4` |

### What happened

- **The edition POST returned `504 Gateway Time-out`.** It was not resent. The edition appeared at
  07:56:23 and was compared read-only with the parser output: 933,848/933,848 chars, 6,746/6,746
  segments, content, references, line spans and types all identical. Only then was its edition_id
  recorded in the prod ledger and the note's frontmatter (the tool's own writers), and the table of
  contents and alignment sent.
- **The alignment PUT returned 504** at about 07:58. It was not resent. Polled read-only once a
  minute: 0 pairs until 08:02:31, all 6,746 pairs at 08:03:59.
- `aligned_to_edition_id` is not recorded (the PUT did not return normally); `verify` compares the
  live pairs with the note.

### Verify afterwards

`translation verify --env prod`: `ok`, no flags.

## Seventh round: pi-3 Hindi subtitle copy (2026-12-04, 08:43–08:45)

Built and sent straight to prod on the person's instruction ("lets upload hindi translation for the
pi-1 to pi3 subtitles" … "to prod"); not uploaded to testing first. The pi-1 and pi-2 Hindi subtitle
copies were already on prod and up to date, so only pi-3 was new.

Built from `pi-3-hindi-plain.md` with `0-INBOX/temp/pipeline/pi-1-subtitle/build_subtitle_translation.py`
(`--root-source 1-SOURCES/Text/pi-3.md --root-subtitle 1-SOURCES/Text/pi-3-subtitle.md`):
519 units, all split piece for piece, none kept whole; every content piece of pi-3-subtitle aligned
(the only uncovered id is the book heading `^0`); the script's whole-file check (text equals the
track's text without markers) passed.

Tool: `library.py translation push --env prod --only text,edition,toc,alignment --yes --confirm prod`.
Aligned to pi-3-subtitle's edition `yZKSuJ9O2pAfJD6Ljv17C`.

| Note | Language | Content | Segments | text_id | edition_id | toc_id |
|------|----------|---------|----------|---------|------------|--------|
| `3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-3-hindi-plain-subtitle.md` | Hindi | 174,232 chars | 1,423 | `JgTBuHnSp5HfKAIEovGlL` | `xrjQGn7T8wsH6uDtK7MaM` | `7kfmS1SEDDpSVc7tWahsE` |

All four requests returned normally (no 504); 1,423 pairs read back, so the tool also recorded
`aligned_to_edition_id`. `translation verify --env prod`: `ok`, no flags.

Note: a standard-terms rework of pi-3 Hindi is in progress in `0-INBOX/temp/pipeline/pi-3-std-terms/`
(commit adb29475). When it replaces the track text, this copy needs rebuilding and patching.

## Eighth round: pi-3 Marathi, English and Thai subtitle copies (2026-12-04, 09:45–09:49)

Built and sent straight to prod on the person's instruction ("Yes, upload to prod"), for the chanting
stream (Hindi, Marathi, English, Thai and Burmese under the Pāli for pi-1 to pi-3); not uploaded to
testing first. Built with `0-INBOX/temp/pipeline/pi-1-subtitle/build_subtitle_translation.py` against
pi-3-subtitle: each 519 units, all split piece for piece, none kept whole, every content piece aligned
(only the book heading `^0` uncovered), whole-file check passed.

Tool: `library.py translation push --env prod --only text,edition,toc,alignment --yes --confirm prod`.
Aligned to pi-3-subtitle's edition `yZKSuJ9O2pAfJD6Ljv17C`.

| Note | Language | Content | Segments | text_id | edition_id | toc_id |
|------|----------|---------|----------|---------|------------|--------|
| `3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-3-marathi-plain-subtitle.md` | Marathi | 186,297 chars | 1,423 | `DtV1BpOtgJe2Db8u7e3Jw` | `AXAFXK4d3Hue7cuin8XM6` | `zzZM3cUWSl6CyyP94YZ2Y` |
| `3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-3-english-plain-subtitle.md` | English | 183,701 chars | 1,423 | `5Dte5R3NozY0GV9XQKzAX` | `YVg2QiFXuUVMTdKmiMsie` | `nGRkpaPB13FJ6xxLfBg3l` |
| `1-SOURCES/Translations/Thai/th-3-thai_tipitaka-subtitle.md` | Thai | 119,807 chars | 1,423 | `I2uAM9SsdiTxgjSkRx1jA` | `NN9wj2VJrLILFWaOa4kMT` | `JRTuaVXE6dRteiUgpW1QE` |

All requests returned normally (no 504); 1,423 pairs read back for each, so `aligned_to_edition_id`
is recorded. `translation verify --env prod`: all three `ok`, no flags.

Note: pi-3 Marathi is also part of the standard-terms rework in `0-INBOX/temp/pipeline/pi-3-std-terms/`;
when it replaces the track text, this copy needs rebuilding and patching.

## Burmese language added to prod (2026-12-04, about 09:50)

On the person's instruction ("lets add the burmese language code so that we can upload the
translations"): `POST /v2/languages {"code": "my", "name": "burmese"}` on prod returned
`{"code": "my", "name": "burmese"}`; the list now has 17 languages. The pi-1 to pi-3 Burmese
subtitle copies are built (`3-TRANSFORMATIONS/Translations/my-Contemporary-Burmese-Abhidhamma/`)
but not uploaded: the upload tool's linter still uses its cached list
(`4-SYSTEM/scripts/linter-root-text/languages.py`, 2026-11-20), because it fetches `/v2/languages`
without a key and the library answers 401.

## Ninth round: pi-1 to pi-3 Burmese subtitle copies (2026-12-04, 09:57–10:15)

On the person's instruction ("Yes, go ahead"), after Burmese was added to prod. First the upload
tool's cached language list `4-SYSTEM/scripts/linter-root-text/languages.py` was rewritten with the
linter's own writer (`constants._write_languages_file`) from the live prod list, read with the prod
key: the only change is `my` / `burmese` added and the timestamp. Nothing on the server changed.

Built from the Burmese track notes with `build_subtitle_translation.py` against each book's subtitle
root: no unit kept whole, every content piece aligned (only `^0` uncovered). The copies' text equals
the track notes' text, which equals `AI_translation/burmese/pi-N-burmese-plain.md`.

| Note | Content | Segments | text_id | edition_id | toc_id |
|------|---------|----------|---------|------------|--------|
| `…/my-Contemporary-Burmese-Abhidhamma/pi-1-burmese-plain-subtitle.md` | 709,109 chars | 4,333 | `ULak7CYJictC1QqFSQfud` | `Kssny69IKRbZgzWptKO69` | `VPe7F5g8emjh1ODTdgEVU` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-2-burmese-plain-subtitle.md` | 1,281,218 chars | 6,746 | `BbgpSnaAjQyKwW98Hlk93` | `ShUQfz8gauS7xtTHiRXZY` | `5ydGdCHNewhJhmORnbhT2` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-3-burmese-plain-subtitle.md` | 202,748 chars | 1,423 | `egDpBmRXdtGdm44KS1l83` | `QcDox3knaNINz5qElBObW` | `LV7XDdXo467T7aaFIMOzl` |

Aligned to pi-1-subtitle `3HVgyHTqmKI7lKjECtbsh`, pi-2-subtitle `7r4F04nq476FNYalLJO9e` and
pi-3-subtitle `yZKSuJ9O2pAfJD6Ljv17C`.

- **pi-3:** all requests returned normally; 1,423 pairs read back.
- **pi-1:** alignment PUT returned 504 at about 10:00, not resent; all 4,333 pairs seen at 10:03:17.
- **pi-2:** edition POST returned 504, not resent; the edition appeared at 10:06:43 and was identical
  to the note (1,281,218 chars, 6,746 segments, content, references, spans and types), and only then
  recorded. Alignment PUT returned 504, not resent; all 6,746 pairs seen at 10:14:14.
- `translation verify --env prod`: all three `ok`, no flags. On prod each text has language `my`;
  99.6–99.7% of its letters are Myanmar script.

**Open:** the Burmese text carries inline spelling-variant notes in roman Pāli,
`[စာလုံးပေါင်းကွဲ (Sī., Syā.): …]`: 44 in pi-1, 64 in pi-2, 2 in pi-3. In the Hindi and Marathi copies
such variants are durchens, outside the text; here they are part of the text and show in subtitles.

## Tenth round: pi-1 to pi-3 Russian and Vietnamese subtitle copies (2026-12-04, 14:13–14:46)

On the person's instruction (Tibetan pi-3 first if it exists, then Russian and Vietnamese). There is no
Tibetan translation of pi-3 in the vault (`bo-Tibetan-Abhidhamma/` holds pi-1 and pi-2 only), so
nothing was uploaded for it.

Built from the AI track notes (`ru-Contemporary-Russian-Abhidhamma/pi-N-russian-plain.md`,
`vi-Contemporary-Vietnamese-Abhidhamma/pi-N-vietnamese-plain.md`) with `build_subtitle_translation.py`
against each book's subtitle root: no unit kept whole, every content piece aligned (only `^0`
uncovered). Apart from the transclusion lines, which point at the subtitle root, the copies' text
equals the track notes' text. The human Vietnamese translation (Tịnh Sự, `1-SOURCES/Translations/Vietnamese/`)
was not used: the track notes record it as copyrighted, a reviewer reference only.

| Note | Content | Segments | text_id | edition_id | toc_id |
|------|---------|----------|---------|------------|--------|
| `…/ru-Contemporary-Russian-Abhidhamma/pi-1-russian-plain-subtitle.md` | 668,253 chars | 4,333 | `VpyQAhEiLv6YuugnUoqR2` | `tX8jPqaXa6DBoDEd9bELX` | `rmKPeGtAFUeY5tiR8BBCQ` |
| `…/ru-Contemporary-Russian-Abhidhamma/pi-2-russian-plain-subtitle.md` | 1,097,612 chars | 6,746 | `trNIVRf4tIPYNTfcVwdF5` | `gimjgHakWRoD14kb7e1Ip` | `9LfiMWyExDQ5qdz3LT0em` |
| `…/ru-Contemporary-Russian-Abhidhamma/pi-3-russian-plain-subtitle.md` | 217,472 chars | 1,423 | `HDfsfJdVhYqeTNiXM7z3A` | `Y3mvyTy4WXCF5KkV4IBW1` | `KK0XAHJQ0EKUGefigkkE7` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-1-vietnamese-plain-subtitle.md` | 641,496 chars | 4,333 | `UDluQvuJXywkkD8vVlHFZ` | `9nKemQXBzgOpro8uAKZSN` | `bCDctujpYPdM3ohQpBrby` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-2-vietnamese-plain-subtitle.md` | 1,113,466 chars | 6,746 | `Mkw7v1Um0YQ4TFIdE0Zg0` | `AR9oiZ3kTyXi60exNb3fJ` | `WsWxkMR5y6QjCch7fL38I` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-3-vietnamese-plain-subtitle.md` | 250,794 chars | 1,423 | `wdEX9tshNqnBxYdFQS5av` | `81c3ZSiNUXM7j5hWaUxn5` | `3HMAyUxXhVCXhtbg6KcUU` |

Aligned to pi-1-subtitle `3HVgyHTqmKI7lKjECtbsh`, pi-2-subtitle `7r4F04nq476FNYalLJO9e` and
pi-3-subtitle `yZKSuJ9O2pAfJD6Ljv17C`; pair counts read back: 4,333, 6,746 and 1,423 each.

- **pi-3 (both):** all requests returned normally.
- **pi-1 (both):** alignment PUT returned 504, not resent; all 4,333 pairs seen about two minutes later.
- **pi-2 (both):** edition POST returned 504, not resent; each edition appeared about two minutes later,
  was identical to the note (content, references, spans and types) and only then recorded. Alignment
  PUT returned 504, not resent; all 6,746 pairs seen within about seven minutes.
- `translation verify --env prod`: all six `ok`, no flags. On prod the texts have language `ru` and `vi`.

**Open:** like the Burmese copies, the text carries inline variant notes in roman Pāli
(`[вариант написания (Syā.): …]` / `[вариант чтения …]`, `[khác chính tả (Syā.): …]` / `[dị bản …]`):
Russian 65 / 108 / 4 and Vietnamese 64 / 106 / 9 in pi-1 / pi-2 / pi-3. They show in subtitles; the
decision on Burmese (durchens and/or footnotes) applies here too.

## Bengali language added to prod (2026-12-05, about 10:20)

On the person's instruction ("add bn to the languages list and upload", then "Yes, prod"):
`POST /v2/languages {"code": "bn", "name": "bengali"}` on prod returned
`{"code": "bn", "name": "bengali"}`; the list now has 18 languages. The linter's cached list
`4-SYSTEM/scripts/linter-root-text/languages.py` was rewritten with `constants._write_languages_file`
from the live prod list, read with the prod key: the only change is `bn` / `bengali` and the timestamp.
The key in `WEBUDDHIST_API_KEY` is rejected by prod (401); `LIBRARY_PROD_API_KEY` was passed to the
tool as `PROD_API_KEY`.

## Eleventh round: pi-1 to pi-3 Bengali subtitle copies (2026-12-05, 10:20–10:50)

Same approval. Built from the Bengali track notes
(`bn-Contemporary-Bengali-Abhidhamma/pi-N-bengali-plain.md`, Gemini 4 Carbon, term-locked, TPS passage
as reference-only context with a copy guard) with `build_subtitle_translation.py` against each book's
subtitle root: no unit kept whole, every content piece aligned (only `^0` uncovered). The copyrighted
TPS Bengali translation (`1-SOURCES/Translations/Bengali/`) was not uploaded.

Tool: `library.py translation push --env prod --only text,edition,toc,alignment --yes --confirm prod`.

| Note | Content | Segments | text_id | edition_id | toc_id |
|------|---------|----------|---------|------------|--------|
| `…/bn-Contemporary-Bengali-Abhidhamma/pi-1-bengali-plain-subtitle.md` | 425,396 chars | 4,333 | `rBj9WvFKpUDVIzXDrjZZe` | `rj1cW7F19ISVvSun0Ks15` | `rI6aqLQc5Sli72TbMRowX` |
| `…/bn-Contemporary-Bengali-Abhidhamma/pi-2-bengali-plain-subtitle.md` | 721,786 chars | 6,746 | `nZbGFmbmdPkv9ajD8yVJS` | `wSmYTgesRGQNc2rafE6Ii` | `MMlY9U7IkOr8CePYtO7VM` |
| `…/bn-Contemporary-Bengali-Abhidhamma/pi-3-bengali-plain-subtitle.md` | 154,896 chars | 1,423 | `EHI9hfAX7KKh0qm53fZrt` | `TSBpGGjcMrVB66npHKcYb` | `gKUQsynHk5DWLOWLFRDcT` |

Aligned to pi-1-subtitle `3HVgyHTqmKI7lKjECtbsh`, pi-2-subtitle `7r4F04nq476FNYalLJO9e` and
pi-3-subtitle `yZKSuJ9O2pAfJD6Ljv17C`; pair counts read back: 4,333, 6,746 and 1,423.

- **pi-3:** all requests returned normally.
- **pi-1:** alignment PUT returned 504, not resent; all 4,333 pairs seen at 10:27:57.
- **pi-2:** edition POST returned 504, not resent; the edition appeared at 10:27:56, was identical to the
  note (content, 6,746 references, line spans and types) and, with the person's OK ("Yes, finish
  pi-2"), was recorded with the tool's own frontmatter and ledger writers. Then
  `push --only toc,alignment --yes --confirm prod`: table of contents sent; alignment PUT returned 504,
  not resent; all 6,746 pairs seen at 10:48:36.
- pi-1 and pi-2 have no `aligned_to_edition_id` in the frontmatter (the tool writes it only when the
  PUT itself returns); the alignments are on prod.
- `translation verify --env prod`: all three `ok`, no flags. On prod the texts have language `bn`.
