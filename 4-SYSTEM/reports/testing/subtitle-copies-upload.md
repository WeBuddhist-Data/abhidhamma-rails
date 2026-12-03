# Subtitle copies — upload record (testing)

Environment: **testing** (`testing.library.webuddhist.com/api`)
Date: 2026-12-03 (testing ledger last written 06:45)
Tool: `library-upload` skill, `library.py text push --env testing --only text,edition,toc`

Only testing ids are in this record. The prod upload is recorded separately in
[`../prod/subtitle-copies-upload.md`](../prod/subtitle-copies-upload.md). The notes' frontmatter holds
**prod's** ids, not these.

## What was sent

| Note | Title | Content | Segments | Parts sent |
|------|-------|---------|----------|------------|
| `1-SOURCES/Text/pi-1-subtitle.md` | Dhammasaṅgaṇīpāḷi (subtitles) | 443,856 chars | 4,333 | text, edition, table of contents |
| `1-SOURCES/Text/pi-2-subtitle.md` | Vibhaṅgapāḷi (subtitles) | 727,102 chars | 6,746 | text, edition, table of contents |

Not sent (by decision): durchens, footnotes, translations, audio.

## Ids on testing

Source: `4-SYSTEM/ledgers/testing/texts.json`

| Note | text_id | edition_id | toc_id |
|------|---------|------------|--------|
| pi-1-subtitle | `ERRLnO43KWnZaLy9fHUdc` | `kWjbJBRuNg4hP3CXwFPSl` | `5J8KUDMLfryPOuTVO9R7r` |
| pi-2-subtitle | `GkspPupRsuF0AzNZas51w` | `RZ6LbhFqgD17lipj9qzb8` | `o5t2Rah6cR7ciGJWcUJMU` |

## Problems

- **pi-2-subtitle, edition POST:** `504 Gateway Time-out` (nginx). The server finished creating
  the edition after the gateway gave up. The tool had no edition_id in its ledger and reported
  `edition-mismatch`. The edition_id was then recorded in the testing ledger, and the table of
  contents was sent. *(Reported by the session that ran the testing upload; not re-checked here.)*

## Afterwards

The person checked both copies on testing and said "everything looks good".
