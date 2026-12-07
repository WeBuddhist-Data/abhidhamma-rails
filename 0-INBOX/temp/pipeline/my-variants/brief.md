# Brief: Burmese variant readings and footnotes (fill the inventory tables)

Work in `D:\Work\OpenPecha\abhidhamma-rails` (Windows; Bash tool is Git Bash; Python as `python -I -X utf8 -B`).
Read first: `AI_translation/variants-to-durchens-prompt.md` (the method), `0-INBOX/temp/pipeline/pali-footnotes/decisions.md`
(what the Pāli root made of each note), `0-INBOX/temp/pipeline/burmese-style.md` (Burmese rules) and
`0-INBOX/temp/pipeline/my-std-terms/standard-terms.md` (the standard Buddhist terms now used in the Burmese).

## The situation

The Burmese plain translation `AI_translation/burmese/pi-N-burmese-plain.md` still has every note of the Pāli inline in
square brackets (pi-7 also curly braces), e.g. `ခိုင်မြဲစွာ စွဲကိုင်ခြင်း [ပါဌ်ကွဲ (Sī., Syā.): paṭiggāho]` or a translated
citation `[“သံယုတ္တနိကာယ်” 1.171]`. The Pāli root `1-SOURCES/Text/pi-N.md` now has these notes out of the text: durchens
`[^dK]` (edition readings, definition `lemma ༼sigla༽ other reading`) and footnotes `[^fN]` (citations, remarks, tails).
`inventory.py` has already matched each Burmese note to its Pāli markers (no mismatch in any book). The script
`move_variants_my.py N` writes the files from the filled table. **Your job is only to fill the table.**

## The table: `0-INBOX/temp/pipeline/my-variants/inv-pi-N.tsv`

Tab-separated, one row per Burmese note, in reading order. Read-only columns: `block`, `idx` (n-th note of the block),
`pali_keys` (`d12`, `f3`, `d12 f3`, or `heading`), `pali_old_bracket` (the Pāli note before the conversion), `pali_defs`
(the Pāli definitions now), `pali_before` (Pāli text before the marker), `my_bracket` (the Burmese note), `my_before`
(Burmese text before the note), `en_ai_block_notes` / `en_track_block_notes` (English durchens/footnotes of the same block
in the English book file / English track copy: a reference for meaning, and for which notes English keeps).

Fill these five columns (no tabs, no line breaks inside a field; edit the file with a Python script that reads and writes
it with `csv.QUOTE_NONE`, or carefully by hand; keep every other column and the row order exactly):

1. **my_lemma** (rows with a `d` key): the exact Burmese words, just before the note, that render the Pāli lemma (the
   part of the `dK` definition before ` ༼`). Copy them character for character from the end of `my_before` (it must be
   a suffix of the text before the note, ignoring the space before the bracket; may span several words; no ↩️). Usually
   1 to 4 words. For an omission note (Pāli lemma in parentheses, reading `( )`), the lemma is the Burmese parenthesised
   clause. Leave empty for rows with only `f` keys and for `heading` rows.
2. **my_other** (rows with a `d` key): the other reading(s) in Burmese, one per `༼…༽` group of the Pāli definition, in
   the same order, separated by ` ; `. Render each the way our translation would have rendered the other Pāli word in
   that place: same sentence frame, the termbase words (`AI_translation/burmese/pi-N-pali-burmese-termbase-plain.md`),
   the standard terms. Only the words of the lemma are replaced, not the whole sentence. If the other reading means
   exactly the same in Burmese (spelling, doubled consonants, sandhi, a particle Burmese does not show, number or gender
   Burmese does not mark), write the lemma itself. An omission is `( )`. Never sigla or edition names (the script adds
   them), never Roman Pāli, never a dash `—`/`–`.
3. **same_in_my**: `yes` if every reading in my_other equals my_lemma (the track copy drops the note), else `no`.
   English's choice (in `en_track_block_notes`: kept there = different in English) is a strong hint; differ only with a
   reason. The Burmese label in `my_bracket` (ပါဌ်ကွဲ "reading" / စာလုံးပေါင်းကွဲ "spelling") is only a hint.
4. **reason**: one short English sentence for d rows (why same or different), and for anything unusual.
5. **my_footnote** (rows with an `f` key): the Burmese footnote text, no brackets. The Burmese note usually already holds
   it translated: take that wording (for a `dK fN` row take only the part after the variant reading, i.e. the tail:
   citation, «likewise further on», remark). Use the standard terms (e.g. ဝေဒနာ, သညာ, ခန္ဓာ, not ခံစားမှု, မှတ်သိမှု,
   အစုအဝေး) and keep the Burmese way of citing (book names in “…” as in the note). Where the Pāli footnote holds a reading
   from a sutta or the commentary (e.g. `sadaraṃ (saṃ. ni. 2.64)`), translate that reading into Burmese and keep the
   source as the note gives it. Check the meaning against the Pāli footnote in `pali_defs`; if the Burmese note
   mistranslated it, write the correct Burmese and say so in reason.

`heading` rows: leave every column empty (the note is taken out of the heading, no durchen).

## Check your work (must pass before you finish)

    python -I -X utf8 -B 0-INBOX/temp/pipeline/my-variants/move_variants_my.py N --out 0-INBOX/temp/pipeline/my-variants/dry-N

It must print no `TABLE:` problems, `notes left 0`, markers = definitions once each in order (True), lines and ↩️ per
segment as before, and "text as before without notes/markers" equal for every segment. A "differs" line usually means
the lemma does not end exactly where the note was (wrong lemma, or a space/punctuation between): fix the lemma. Then
look at the 10 first definitions it prints and at a few written blocks in `dry-N/` to see that each marker stands
right after its lemma. Never run it with `--write`. Do not edit any other file in the vault.

## Rules

- `1-SOURCES/`, `4-SYSTEM/`, the Burmese text files: read only. Write only the tsv files and scratch in `0-INBOX/temp/pipeline/my-variants/`.
- No web. No git commands that change anything. No "—"/"–". Never write "seed".

## Report (short)

Per book: rows filled; durchens same / different in Burmese (counts) and the ones where you differ from English with
why; footnotes where you corrected the Burmese note's meaning; anything you could not decide (list block + key); the
dry-run summary lines.
