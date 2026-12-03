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
