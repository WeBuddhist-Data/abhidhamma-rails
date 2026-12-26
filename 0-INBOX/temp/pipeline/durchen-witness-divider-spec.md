# Durchen witnesses: the divider " | " (draft spec for the frontend, 2026-12-01)

## The note format (unchanged)

A durchen's text is:

```
<lemma> ༼<witnesses>༽ <variant>[ ༼<witnesses>༽ <variant> …][ <editor's remark>]
```

- **`<lemma>`**: the base reading. Its span is what the annotation covers.
- **`༼<witnesses>༽`**: who reads the variant. There is one group per different reading.
- **`<variant>`**: that reading.
- **The editor's remark**, if there is one, is plain text after the last variant (e.g. «evamuparipi», «a. ni. 8.14»).

### Omissions and insertions: «( )»

- **«( )» means "nothing here".** It is the source's own sign for an absent reading (U+0028, a space, U+0029).
- **As the variant, it marks an omission:** the witness leaves the lemma out.
  - Example: «(ettakā assā haññantu yaññatthāya) ༼sī.༽ ( )» means the Sri Lankan edition doesn't have the clause.
  - The lemma span covers the clause with its parentheses.
- **As the lemma, it marks an insertion:** the base text has nothing at that point, and the witness adds the variant.
  - Example: «( ) ༼?༽ (āmantā)» means the editor suggests adding «(āmantā)».
- **A suggestion for the display:** show «( )» as an empty-reading chip, e.g. "omitted", rather than as two brackets.
- **A durchen records only a difference:** that a witness leaves something out, or has something else. "The same in another text" is never part of a note.

## The change: how to split `<witnesses>`

- **The divider is exactly `" | "`**: a space, U+007C VERTICAL LINE, then a space.
  - Split the text between ༼ and ༽ on `" | "`, trim each piece, and drop empty pieces.
  - Show one chip per piece.
- **A witness may contain spaces:** «ma. ni. 1.244», «Sri Lankan edition», «थाई संस्करण» are each ONE witness.
- **A `|` without a space on both sides is not a divider.**
- **No divider means one witness:** «༼ma. ni. 1.244༽» is one chip. Do **not** split on spaces any more.

Examples:

| Note | Chips |
|---|---|
| `nevasekkhanāsekkhā ༼sī. \| syā.༽ nevasekkhānāsekkhā` | sī. · syā. |
| `yampidaṃ ༼syā.༽ yamidaṃ ༼ma. ni. 1.244༽ yampitaṃ` | syā. (yamidaṃ); ma. ni. 1.244 (yampitaṃ) |
| `nibbattate ༼sī. \| syā. \| saṃ. ni. 1.235༽ nibbattatī ༼pī. \| ka.༽ nibbattati` | sī. · syā. · saṃ. ni. 1.235 (nibbattatī); pī. · ka. (nibbattati) |
| `ལ་ ༼སྣར། \| པེ།༽ ལས་` | སྣར། · པེ། |
| `… ༼श्रीलंकाई संस्करण \| थाई संस्करण༽ …` | श्रीलंकाई संस्करण · थाई संस्करण |

## Notes already written with spaces (migration)

- **Who has them:**
  - The Tibetan vaults write «༼སྣར། པེ།༽».
  - The Pāli roots (abhidhamma-rails, pi-1..7) write «༼sī. syā.༽».
- **What happens until they are rewritten:** under the new rule each such group shows as ONE chip, «སྣར། པེ།» or «sī. syā.». It is still readable and nothing is lost, but it is not split.
- **The plan:** the vaults rewrite their notes to `" | "` (a script per vault), then re-sync the durchens. There is no content change.

## Why `" | "`

- **The comma** is used inside references («saṃ. ni. 4.259, 263»).
- **The semicolon** lists references («mahāva. 15; saṃ. ni. 5.1081»).
- **The full stop** ends an abbreviation («sī.»).
- **The slash** reads as "or".
- **The space** is inside multi-word witnesses.
- **`|`** occurs in none of the scripts in use. The Tibetan shad (U+0F0D) and the Devanagari danda (U+0964) are different characters. Requiring a space on both sides makes it unmistakable.
