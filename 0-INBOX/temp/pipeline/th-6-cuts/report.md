# Thai pi-6: subtitle cuts moved (2026-12-27)

Changed: `1-SOURCES/Translations/Thai/th-6-thai_tipitaka.md` and its subtitle copy. Only the places of the cuts and the block links changed. The words, spaces, lines and headings are the same as in the committed files. Both texts were re-uploaded to prod the same day (15:10 to 15:54) and compared: the same as the files.

| | before | now |
|---|---|---|
| cuts that stand off their Pali phrase | 1,871 | 234 |
| pieces that begin with the "not so" (ก็หาไม่) of the piece before, so that piece says the opposite | 859 | 14 |
| pieces over 260 letters | 23 | 13 |
| cuts in the main file | 13,916 | 13,800 |

## Lines that stood in the wrong block (31 places)

The Thai line was linked to the block before or after its own. Now with its own Pali:

- Moved forward: 6-1-68 to 69, 71 to 72, 74 to 75, 88 to 89, 94 to 95, 95 to 96; 6-3-140 to 141; 6-6-81 to 82; 6-7-294 to 295; 6-8-78 to 79; 6-10-251 to 252, 272 to 273, 331 to 332, 404 to 405, 431 to 432
- Moved back: 6-1-91 to 90; 6-6-119 to 118; 6-8-71 to 70, 100 to 99; first line of 6-10-8, 9, 13, 17, 18, 20, 22, 24, 30 to the block before; 6-10-163 to 162; 6-10-293 to 292 (paragraphs ๘๘๑ to ๘๘๔)
- 6-10-354 to 366: the Thai leaves out the Pali 355 to 365. The text before [๑๐๗๗] is 354, from [๑๐๗๗] on it is 366.

Because the Thai has no text of its own for 6-6-119 and 6-10-355 to 365, their 47 Pali pieces have no Thai in the subtitle copy. In the main file their links stand together with 118 and 354.

## Where the Thai writes out what the Pali shortens

In about 35 blocks of chapter 10 the Thai has a whole question pair (mostly สัทธินทรีย์) where the Pali has …pe…. These Thai pieces now all show with the Pali question that has the …pe…, so the Pali stays on screen longer there.

## What is left (234 cuts)

- 212: the Thai has no space at the right place (152 next sentence shown early, 57 "but" clause, 3 "not so"). A cut there would need a new space in the text.
- 22: the Thai itself differs from the Pali (a sentence left out or in another order: 6-5-114, 6-7-32, 6-7-329, 6-8-115, 6-10-302, 6-10-349 and others), or the check is wrong about the cut. These are listed in `left.txt`, with 8 more that only a count of the sentences points to (5 of those are in 6-10-293, which was read and is in step).

## Scripts

`move.py` reads the files as they were before (git c10651e7) and writes `main.md` and `sub.md` here; `send.sh` is the upload. `recheck.py` counts, `verify.py` compares the files in `1-SOURCES` with those at c10651e7, `late.py` counts the "not so" pieces.
