# Translations aligned to the original roots — upload record (prod)

Environment: **prod** (`library-prod.webuddhist.com`)
Date: 2026-12-06, 17:16–18:06 IST
Tool: `library-upload` skill, `library.py translation push --env prod --only text,edition,toc,alignment --yes --confirm prod`
Approval: the person in chat ("you can upload to the prod the translations that were only present in the subtitles but not in the original text").

## Why

The translations shown on the YouTube live subtitles were on prod only as subtitle copies (aligned to `pi-N-subtitle`). Readers asked where to find them. The person decided that every translation must also be on prod **aligned to the original roots** (`pi-N.md`), and that the subtitle cut points must not go into those uploads.

## Before

Read-only `translation status --env prod` on every original-aligned translation:

- Already on prod against the originals (31): English, Hindi, Marathi, Thai (pi-1 to pi-7) and Buddha Jayanti Sinhala (pi-1 to pi-3). 24 match; 7 have small drift (contributions field on English pi-1/pi-7; the pi-6/pi-7 table-of-contents order — see below).
- Missing (26): Bengali pi-1–3, Burmese pi-1–7, Russian pi-1–6, modern Sinhala pi-1–3, Vietnamese pi-1–7.
- `pi-2-english-plain-zeroshot.md` carries the same prod ids as `pi-2-english-plain.md` (an older duplicate); not pushed.

## Subtitle markers

The ↩️ markers sit inside lines (the commits that added them changed no line counts) and the parser's `_clean_text` drops " ↩️". Every one of the 26 notes has exactly the root's blocks and the root's line structure per block. All 26 parsed editions hold 0 markers.

## What was sent

Each note: text, edition, table of contents, and an alignment to the ORIGINAL root edition (pi-1 `VYail1lkMeu0V2IDqxRlm`, pi-2 `KAoqSlcxrqMtx3VRwmnPX`, pi-3 `ygJ9vnhenIaGvUeIfRJ9i`, pi-4 `4bCOP5KnJqlcTxSBZXYA3`, pi-5 `WjnE60LMIzQETFlXoh9Hd`, pi-6 `vYtNelE9z5AWQ0jAv82cC`, pi-7 `03TkdCHL1y2qqnI0aVBNG`).

| Note | text_id | edition_id | toc_id |
|------|---------|------------|--------|
| `…/bn-Contemporary-Bengali-Abhidhamma/pi-1-bengali-plain.md` | `h5BJhYJxnW4f4jOtsEKN6` | `JHghIUqhdeIPFy4bqRcm9` | `KZPhJULolqw0MG4nMiBCk` |
| `…/bn-Contemporary-Bengali-Abhidhamma/pi-2-bengali-plain.md` | `r8KmxVuoKwSwMBLxnvqGV` | `MEE2k7l6F2od2lc9PDFkg` | `SLJg3LESoQcoCKBiJ3jZZ` |
| `…/bn-Contemporary-Bengali-Abhidhamma/pi-3-bengali-plain.md` | `HG40YitHEjjcMLBNzANiL` | `mzWZTtexoLG8okb4Jfig9` | `013xtQJK2E3l4L7epKWay` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-1-burmese-plain.md` | `1BZsCUjYSZCpzLAKsDHgR` | `PoSvKHzPDDeXa1AahU5PH` | `EJW5luOgeDJUdmvyz8zOM` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-2-burmese-plain.md` | `9D11JfCclIGnqvpkWjRTf` | `jOUMWxombEgNfFNj6Zyij` | `kBZ5ngllT8t6TLXyEXsXm` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-3-burmese-plain.md` | `Mgf5QPUT0wplQhmtiEQuh` | `FJF2ZI29A7lTpsuaEkRvh` | `HUWtGNDvxg6X9SonU9y2r` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-4-burmese-plain.md` | `EryDIny3ell2GojVvMcmU` | `CxTyUM6fdQlv0mNM9O8Md` | `wbRHzyHnZRdBA2zi0Vxm4` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-5-burmese-plain.md` | `hU4qVfesG8rItuTCMtDgF` | `CYWLdEL2vV8Fk5R2XJZUj` | `lXaugLOJ0H0k9UsvHLyvR` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-6-burmese-plain.md` | `Vv8AkIrZLJ8o4gpDVFvet` | `fDDG0krryJHqnYeqPNSrT` | `HYsIqmAdQ1j1yYemciA4S` |
| `…/my-Contemporary-Burmese-Abhidhamma/pi-7-burmese-plain.md` | `wB4klnbXYtIomApzjqgPs` | `6mnr71j9d4jUCbL1Jx4b4` | `kO8K1gTMwcwEjDf3GUafD` |
| `…/ru-Contemporary-Russian-Abhidhamma/pi-1-russian-plain.md` | `o3zvAscnLOQxXjjmxM9qN` | `VfqokJ2s124WfBnoABgsr` | `Uj0A4Fih3i2pK42LahKf0` |
| `…/ru-Contemporary-Russian-Abhidhamma/pi-2-russian-plain.md` | `nsHkK0WPS2t5uvNiPFFQc` | `XnOmkfS2hMjQFOMoZKu2L` | `JXys7JfFNUstgzUTRonIN` |
| `…/ru-Contemporary-Russian-Abhidhamma/pi-3-russian-plain.md` | `El3AU0uLpKLutkvkXUwSj` | `a0C77DKCpZevIG0FMcRZO` | `1G0gDIjtR6ydiGzQbcsKq` |
| `…/ru-Contemporary-Russian-Abhidhamma/pi-4-russian-plain.md` | `2J6R9Js8KWQDQAthwvkT4` | `ficAU92xfHtIoXlx15HuZ` | `SDPNpgr95YJ10FiH6SGwO` |
| `…/ru-Contemporary-Russian-Abhidhamma/pi-5-russian-plain.md` | `QhB3SSKwQIlnrwTaOhpXb` | `Wvap8BU3AVprjkCROtQEu` | `Iv0INhJjSKeFWaHPlXhhi` |
| `…/ru-Contemporary-Russian-Abhidhamma/pi-6-russian-plain.md` | `A1eJfWteY7UieANwIqfJT` | `hGnZneytF7aMZtUrzy5Ey` | `1VvjVEQidtUQNMYgs76lC` |
| `…/si-Contemporary-Sinhala-Abhidhamma/pi-1-sinhala-plain.md` | `meMwUYYKAY85yP569L10Z` | `41UbkFhjH42aoEDp2SvrI` | `tKnJnKQLJweNBhbT3fcZG` |
| `…/si-Contemporary-Sinhala-Abhidhamma/pi-2-sinhala-plain.md` | `A0gv7sgVlyMWna8K6hJUc` | `bukKONElkSCgaBjVEBKXH` | `qF6gBwTAwqJbSXjyrrz0z` |
| `…/si-Contemporary-Sinhala-Abhidhamma/pi-3-sinhala-plain.md` | `9sPJR3w06jDQYTKdhugcK` | `IvAORWJ3sRsom0XBqH3bG` | `VARgDr1ZYoAgsVrRM8PR8` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-1-vietnamese-plain.md` | `vdSwRV9BRRI1r3ljCzIpB` | `2uWtIs6WrIoXPJ7rFtTlz` | `dXmE3Tpeod7n3ndFSVbbk` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-2-vietnamese-plain.md` | `HnxFFq8Hd6PkeF2vgtyI8` | `btPjWk2tRFlmJvxNtNDOt` | `Lt9xzzmTyMUAh1dVnpyaN` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-3-vietnamese-plain.md` | `rdivDAUq2zCuSJR7ronhZ` | `OaHFNL2wVy1AZTQomr2Vw` | `KFZZffCrmIciYIa0Bf5TZ` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-4-vietnamese-plain.md` | `dOlsrxTXd1Ikdhrt4rmQe` | `yEsNJL4vaB0HrChdMCNKh` | `IfRojZOzSVoZz3OXYg1IK` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-5-vietnamese-plain.md` | `SBHdlS4BWYVSIhFk2WP19` | `Btp8FQyH16PwLeDoS9TOj` | `lCLttHuc1xpe8wZ1pq1Kg` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-6-vietnamese-plain.md` | `on3hitZRUP8KvIYd89FD7` | `sROFBKaWJ9lEYW1MSjpTh` | `SMFNdiRErhWWqbUNS4RSD` |
| `…/vi-Contemporary-Vietnamese-Abhidhamma/pi-7-vietnamese-plain.md` | `v7f65Y4uoyc00j1w8Q9KJ` | `lI7D0whDxyxa8GjHZ0pJ5` | `1x03KxayZ82hXsCOqjDKX` |

## What happened

- 24 notes: every request returned normally.
- **pi-7-burmese-plain and pi-7-vietnamese-plain** (6.7 MB and 6.5 MB, 8,079 segments): the edition POST returned `504 Gateway Time-out`; not resent. Both editions appeared on prod and were compared read-only with the parser output: content, all 8,079 references in order, line spans and segment types identical. Only then were the edition_ids recorded with the tool's own ledger and frontmatter writers.
  - Then `push --only toc,alignment`: Burmese table of contents sent; Burmese alignment PUT returned 504, not resent, and appeared on prod later. Vietnamese table-of-contents POST hit a client read timeout; the table of contents appeared on prod (`1x03KxayZ82hXsCOqjDKX`, same 8,170 sections) and was recorded with the tool's writers. Vietnamese alignment PUT returned 504 twice (the PUT replaces the whole alignment, so the resend could not duplicate) and appeared on prod at 18:06.
  - Neither pi-7 note has `aligned_to_edition_id` in the frontmatter (the tool writes it only when the PUT itself returns); both alignments are on prod.

## Verify afterwards

`translation verify --env prod` on all 26: 22 `ok`. The 4 others (pi-6 and pi-7 Burmese and Vietnamese) show only `toc-differs`.

**`toc-differs` on pi-6 and pi-7 is the server's ordering, not missing content.** Section by section, prod has every section of the note with the same titles and spans; the only difference is the order of sibling headings that share the same start and end (zero-width headings at the same spot). The older English, Hindi and Marathi pi-6/pi-7 uploads show the same flag for the same reason. `update --only toc` would only resend the same table of contents.
