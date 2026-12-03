# pi-1 / pi-2 back-port proposal from the pi-3 decisions (2026-12-02)

**A proposal only. Nothing in `../pi-1-std-terms/`, `../pi-2-std-terms/`, the termbases in use, the texts or the track
copies has changed.** The pi-3 decisions (`decisions.md`) give some Pāli words a form that the approved pi-1 / pi-2 files
do not have. Per item: what would change in pi-1 and pi-2 if the user approves. The pi-3 keys concerned are in
`decided-backport-hi.tsv` / `decided-backport-mr.tsv`, matched by Pāli key (review-terms.md #14). Rows marked "another
sense" there need no change.

| item | pi-1 | pi-2 | change |
|---|---|---|---|
| D30 *sampayutta* / *vippayutta* | 50 entries per language (जुड़ा / अलग; the mātikā titles «वेदना से जुड़ा» …) | 102 entries per language | सम्प्रयुक्त / विप्रयुक्त (invariant; the agreement of जुड़ा / जुड़ी / जुड़े, जोडलेला … goes) |
| D30 *saṅgahita* | – (pi-1 *saṅgaho* «वर्गीकरण» is another sense) | 4 entries («वर्गीकृत», *atītaṃsena saṅgahitaṃ*) | «… में संगृहीत» / «…त संगृहीत» |
| D33 *maccu* | – | 1 entry («मरण») | मृत्यु / मृत्यू (or reopen D26 for मरण in all three books) |
| D34 *naya* | *nayo* «विधि» / «पद्धत», and the headings *Catukkanayo* … | – | नय (m) |
| *Uddeso* (Marathi) | «संक्षिप्त निवेदन» | – | रूपरेषा, as the Hindi रूपरेखा |
| the pi-2 decisions | `../pi-2-std-terms/pi1-backport-proposal.md` (D15b, D20, D22 …; in pi-3 pi-2's forms win in 17 Hindi / 26 Marathi senses) | – | as proposed there |

**How:** at each book's next pass, after approval: run `build_std.DEC_HR3` / `DEC_MR3` (D30, D34) and the D33 rule on
the approved pi-1 / pi-2 termbases, rehash them in their `APPROVED.md`, then rework the text in step 3. Counts of the
text wording are left to that pass (the approved texts are not read here).
