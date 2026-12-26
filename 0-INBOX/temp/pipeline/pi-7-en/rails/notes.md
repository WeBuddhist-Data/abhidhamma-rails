# pi-7 English: notes for the next agent

## How frames_en.py works now (from 1-01 on)

Running text is cut at the Pāli's own marks, and each clause goes through `clause()`. A new chapter mostly needs new words, not new frames:
- `ADJ`: a category or adjective by its stem, with `{}` for the noun, e.g. `"sukhāya vedanāya sampayutt": "{} associated with … feeling"`. That one entry covers *dhammaṃ*, *dhammo*, *dhammassa*, *khandhā*, *hetū* and so on. A stem that always takes "the" also goes in `THE`.
- `OR`: adjectives that are alternatives when they stand side by side (*vipākābyākataṃ kiriyābyākataṃ* = "resultant indeterminate or functional indeterminate"). All others stack up.
- `noun()` / `literal()`: nouns. `VERB`, `DEED`, `WHO`, `WITH`, `ONCE`: the prose. `WHEN`: openings such as *paṭisandhikkhaṇe*. `REMARK`: notes in brackets. `NUMBER`: add numbers above eighteen.
- `TOPIC`: headings without italics (the triad or pair itself). *Hetudukaṃ* in italics is "Pairs with Root"; without italics it is the root pair.
- `smooth()`: spelling slips and words the edition joins or splits. Put plain slips here, nothing else.

## Decisions

- *vatthuṃ purejātapaccayā*: the commentary explains it as "dependent on the base, which serves as that condition". Hence "through the physical base as a pre-arising condition".
- Where "…" stands for *-paccayena paccayo*, English cannot wait for its verb, so it says "is a condition for" and gives the full name at the end.
- "one" is the unnamed person; after *arahā* it is "the arahant".
- *vipāka* as a condition is "result", as a state "resultant".
- *{āruppe (sabbattha)}* = "[variant: āruppe (in all editions)]": *sabbattha* is not a source's name.
- A missing full stop at the end of a line is supplied.

## Pāli slips in 1-01

Translated as written: *atthi-vigatanti* for *atthi-avigatanti* (^7-2-451); *āsevana-atthi-vigatanti* for *natthi-vigatanti* (^7-2-576).
Spelling only, read as meant: *vippassati*, *vippassanti*, *Nadhipatipaccayā*, *naṃindriye*, *sattaṃ*, *dve khandha nissāya*, *upanissaya* (^7-2-423), *vippayuttaṃ-avigatanti*, *vipākaṃ-indriya*.

# 1-02 to 1-05

## How to add the next triads

- Add a triad's states to `TRIADS`: stem, then what follows the noun. A name with "and", "but" or "nor" in it starts with "that BE" (*BE* becomes is/are): "a state that is clung-to and subject to clinging". A short one does not: "a state productive of results". Add the heading to `TOPIC`; "The … triad is finished." and "in the … triad" then work by themselves.
- *X cittena*, *X-ā jhānā vuṭṭhahitvā*, *X-e jhāne parihīne* and *X rūpaṃ passati* take any adjective in `ADJ`.
- Notes of the type *yathā kusalattike … gaṇitā, evaṃ gaṇetabbaṃ* all go through `same_way()`; `ref()` names the thing pointed at.
- Text that breaks off in the middle of a clause: `BROKEN` and `SENSES` hold the fixed pieces, `prose()` the rest.

## Decisions

- Two states with such names are joined by "both … and …": "dependent on both a state that is defiled and subject to defilement and a state that is …". Short names (wholesome, resultant) need no "both".
- *sukhāya vedanāya sampayutta* = "associated with pleasant feeling". With two things to say after the noun: "one aggregate without roots that is associated with …", "one aggregate accompanied by pain and by body-consciousness".
- A deed done *X cittena*: before the main verb "With consciousness associated with …, one …"; after "having …", at the end of each part.
- *paccavekkhati* with no object, after "having …": "one reviews this".
- *… katvā vippaṭisārissa domanassaṃ uppajjati* = "displeasure arises in one who, having …, feels remorse".
- *kusalākusale niruddhe* / *kusalākusalaṃ* = "what is wholesome or unwholesome" (the commentary takes them one by one); *kusalākusalaṃ kammaṃ* stays "wholesome and unwholesome action", as in 1-00.
- A plural verb with nobody named, where the lines around it have the singular: "one".
- *cakkhuṃ aniccato…pe…*: English cannot wait for *vipassati*, so "sees the eye with insight as impermanent…pe…".
- *upādinnupādāniyassa ca anupādinnupādāniyassa ca kāyassa* = "both the body that is … and the body that is …" (the commentary speaks of two).
- *sajjhāyamagga* = "way of recitation"; *vācanāmagga* = "recitation pattern".

## Pāli slips

Translated as written: *dukkhāya vedanāya sampayutto* for *sukhāya* (^7-3-13); *atthi* missing in one combination (^7-U251); *anupādinnaanupādāniyo kabaḷīkāro āhāro* for *anupādinnupādāniyo* (^7-5-86); *asaṃkiliṭṭhasaṃkilesikā khandhā* with the life faculty for *asaṃkiliṭṭhaasaṃkilesikā* (^7-6-29); a stray "=19" (^7-6-21), kept.
Spelling, spacing and lost marks, read as meant: all in `smooth()`.

# 2-01 to 2-03

## How the code grew

- `TRIADS` now also holds the thinking, rapture and seeing triads. A state named without *dhammo* / *dhammassa*, or broken off inside its name (*nevadassanena nabhāvanāya…pe…*), gets its full English name: `state()`.
- Counts with several places: *anantare samanantare cuddasa* = "fourteen each for …"; *… sabbe dasa* = "ten for all of …"; *… sabbattha dasa* = "ten in every case for …".
- *purimo purimo vitakko*: `phrase()` says "each preceding instance of thinking", because thinking has no plural.
- Notes: `from_state()` (*X-mūlakā satta pañhā …*), `do_questions()` (*dasa pañhā kātabbā*), and the patterns under "going over something". Running notes without brackets are whole lines in `ONCE_ONLY`.

## Decisions

- Names that end in "the thought" are fenced off by commas, so that they are not read with what follows: "both a state with thinking and holding the thought, and a state …, are …" (`apart()`). Three of them after *paṭicca*: "dependent on X, on Y and on Z" (`on()`).
- *gotrabhussa vitakkassa ca vodānassa vitakkassa ca …*: read in pairs, "for change-of-lineage and thinking, for cleansing and thinking, …" (`receivers()`).
- *pītisahagata ca sukhasahagata ca* of one thing (aggregates, lust, consciousness, faith): "accompanied by rapture and by happiness". Of *dhammā*: "a state accompanied by rapture and a state accompanied by happiness".
- *pahīne kilese* with *dassanena / bhāvanāya pahātabbe*: "the abandoned defilements that were to be abandoned by …".
- A new sentence *… khandhe … vipassanti, assādenti* after the noble ones have been named: "one sees …", not "they".
- *chandarāga* = "lustful desire", as in pi-5 (not in the termbase). *anumajjantena gaṇetabbaṃ* = "should be gone over and counted". *pavatti* = "the course of life".

## Pāli slips

Translated as written: *dassanena pahātabbassa* for *nevadassanena nabhāvanāya pahātabbassa* (^7-9-92); a stray "…" in *kāyikaṃ… sukhaṃ* (^7-9-85).
Words left out: *dhammassa* (^7-7-72, ^7-7-73), *khandhānaṃ* (^7-8-37, "each following one").
Spelling, spacing and lost marks, read as meant: all in `smooth()`. *rāgassa..* stands for *rāgassa…* (^7-9-83), so `verify_en.py` counts one "…" more there.

# Lists broken by "…" (coordinator, after 2-03; all finished chapters rebuilt)

The Pāli word at the end of such a list governs all of it, and `gather()` now puts it first in English:
- *sīlaṃ… sutaṃ… paññaṃ upanissāya dānaṃ deti* = "relying on moral discipline… on learning… on wisdom, one gives a gift"
- *sotaṃ… ghānaṃ… vatthuṃ aniccato … vipassati* = "one sees the ear… the nose… the physical base with insight …"; the same with "enjoys" and "produces"

If your chapters have such lists with another verb, extend `gather()`. Never leave the verb on the last item only. `difflines.py` shows every finished line a change to `frames_en.py` would alter.

# 2-04 to 2-10

## How the code grew

- Names that end in *-ī / -iṃ / -issa* (*ācayagāmī*): put the stem in `IN_STEM` as well as in `TRIADS`.
- Notes: `SADIS` / `likeness()` reads nearly every "*X-sadisaṃ*" note (where, how many, "should be worked out"); `like_state()` names a state by its short form (*sekkhasadisaṃ*, *micchattasadisaṃ*); `sections_like()` reads *sahajātavāropi … paṭiccavārasadisā (vitthāretabbā)*. `remark()` also tries a note piece by piece at its commas. New single notes go into `REMARK +=`.
- *ADJ* words that stand before the noun (learner, adept, limited, exalted, measureless, inferior, middling, superior) are not in `TRIADS`; those that follow it are.
- `smooth()` tells the prose the number of a verb it has taken away: *aniccato…pe… vipassati* becomes `aniccato¹…pe…`, *vipassanti* `aniccato²…pe…`.

## Decisions

- *nevadassanena nabhāvanāya pahātabbahetuko dhammo* = "a state with no roots to be abandoned by seeing or by development". The commentary says so (*yesaṃ so natthi*): the group also holds states that have no roots at all. `adherence_en.py` therefore misses "neither by seeing" in 2-04.
- A name broken off in 2-04 (*bhāvanāya… tīṇi*) is completed as that triad's state, not as 2-03's.
- *aniccato…pe… vipassati*: the verb already stands before "with insight as impermanent…pe…", so it is not said again.
- *dānaṃ deti, sīlaṃ…pe… uposathakammaṃ…pe… jhānaṃ…pe… samāpattiṃ uppādeti*: each object gets its own verb, as in the full text ("undertakes moral discipline…pe… one carries out the observance-day duty…pe… one produces jhāna…pe… an attainment").
- *cakkhuṃ…pe… vatthuṃ ārabbha* = "with the eye…pe… the physical base as object" (`gather()`).
- *Cakkhuṃ … ¹/²* after the noble ones, in a new sentence: "one sees", as in 2-03.
- "both … and …" also with "leading to …" and "fixed in …".
- *sekkhā phalasamāpatti* in 2-06 = "the learner attainment of the fruit"; elsewhere *sekkhāya phalasamāpattiyā* stays "a learner's".
- *maggapaccavekkhaṇaṃ paccavekkhati* = "reviews the review of the path". *parāmasantassa* = "in one who misapprehends" (^7-16-38).
- *cattāripi hi visuṃ ghaṭanā natthi* (^7-11-53): the support condition has 17 questions in the condition section and 13 here; the four combined ones are missing.

## Pāli slips

- Words lost, supplied: *paccayā* (^7-10-48), *saṃsaṭṭho* (^7-10-64).
- Stray numbers, kept as they stand: *51anantarūpanissayo* (^7-10-88), *53asaññasattānaṃ* (^7-13-35).
- *sekkhā phalasamāpattiyā* for *phalasamāpatti* (^7-12-53), read as meant.
- Lists broken by a full stop (*paññaṃ. Rāgaṃ…pe…*, ^7-11-54) are read as one list. Spelling and lost marks: all in `smooth()`.

# 2-11 to 2-17

## How the code grew

- Adjectives without endings: *bahiddhā* (`adjective()`). *uppannaṃ samāpattiṃ* keeps "that has arisen" (`uppannx`); elsewhere *uppanna* = "arisen".
- `BOTH` is now a list of sets: two qualities of one thing ("aggregates with the path as object and as predominance"). Of *dhammā*, still two states.
- `asupādārūpaṃ`, `tividhānupassanā`, `paṭiccā`, `phoṭṭhabbe0` and the like are forms made by `smooth()`, not Pāli.
- `ONE`: what a named person is called afterwards (*paro* = "another person", then "the other person"). `task()` reads nearly every "*(evaṃ) X-mūlake iminā kāraṇena sattapi pañhā vibhajitabbā*" note.
- `gather()` also knows "longing for" (*patthayamāno*).

## Decisions

- The three states of 2-17 stand before the noun ("an invisible and non-impinging state"), so that they also fit "material form produced by consciousness". Two of them: "both … and …"; three: a comma before "and"; after another thing: ", and (for) invisible and …".
- *X cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ*: the adjective holds for all of it, so it goes to the last word: "… arise as invisible and impinging derived material form".
- A list that goes on after *…pe…*: *phoṭṭhabbāyatanaṃ paṭicca cakkhāyatanaṃ…pe… rasāyatanaṃ* = "dependent on the tangible base, there arise the eye base…pe… the taste base".
- *X-ārammaṇā aniccānupassanā, dukkhānupassanā, anattānupassanā* = "contemplation of impermanence, of suffering and of not-self, with an X object,".
- *vaṇṇasampadā* = "excellence of complexion": the termbase has "complexion"; the other members of the list have "excellence of …".
- *saṃsaṭṭhavāropi sampayuttavāropi arūpeyeva kātabbā* (^7-U320): "only for what is immaterial", not the formless realm.
- *iddhividhañāṇaṃ paccavekkhati, cetopariyañāṇaṃ… anāgataṃsañāṇaṃ… khandhe … vipassati*: each knowledge gets "reviews" (or "giving weight to"), not the verb that follows.

## Pāli slips

- Translated as written: *indriyaṃ* for *itthindriyaṃ* (^7-23-1); *anidassanaappaṭighe mahābhūte* for *anidassanasappaṭighe* (^7-23-7); *sanidassanasappaṭigho ca anidassanaappaṭigho ca* with the eye base, for *anidassanasappaṭigho ca* (^7-23-40, third line); *Paccayānulomaṃ* closing the negative-positive method (^7-17-26); *ajjhattārammaṇa* in the external state's answers (^7-22-6, ^7-22-7).
- Supplied: *dhammassa* (^7-17-33). A stray full stop before *Sanidassanasappaṭighañca* is left out (^7-23-2).
- Spelling and lost marks: all in `smooth()`.

# 3-01 to 3-03 (the first pairs)

## How the code grew

- `PAIRS` holds the states of a pair. `A·root` becomes "a root" or "roots", to agree with the noun. A cluster built like the taints (3-04 to 3-12: fetters, ties, floods, yokes, hindrances …): add one tuple to the loop under `PAIRS`, the noun to `KIND`, and *X dhammo*, *noX*, *X-sampayutta* and *X ceva Y ca* work by themselves. The pair's heading goes into `TOPIC`.
- `IS…` is the form of a noun used as an adjective before *dhamma*, *adhipati* or *hetū* (*āsavā hetū* = "roots that are taints"); `ceva()` joins *X ceva Y ca* and *X ceva no ca Y* into one stem with "~".
- Headings without italics are now also section names; only pairs, triads and clusters must be in `TOPIC`.
- `NAMED`: after a name that ends in a noun of its own, the next item gets its own "on", or stands between commas.
- `segments.py <chapter>` prints every new stretch of a chapter once, Pāli beside English. Read that first.

## Decisions

- *hetu dhammo* = "a state that is a root"; *nahetu dhammo* = "a state that is not a root". *hetuṃ paṭicca* = "dependent on a root".
- *sahetuka* = "with roots", but as a verb "has roots" ("a state that has roots but is not a root"). `adherence_en.py` misses "with roots" there.
- *hetu ceva sahetuko ca* = "a state that is a root and has roots"; *sahetuko ceva na ca hetu* = "that has roots but is not a root"; *nahetu sahetuko* = "that is not a root but has roots". Two such states: "both …, and …".
- Roots or taints in a row (*alobhaṃ paṭicca adoso amoho*): "dependent on non-greed, there arise non-hatred and non-delusion", so that they are not read with what comes before.
- *dānaṃ…pe… sīlaṃ…pe… uposathakammaṃ katvā*: each has its own verb; *pahīne kilese…pe… vikkhambhite kilese…pe… pubbe…pe…* too.
- *kenaci viññeyya* = "knowable by some", as the termbase has it (some kind of consciousness is meant).
- *cakkaṃ* alone = "cycle". *mūlaṃ kātabbaṃ* / *pucchitabbaṃ* = "the base should be worked out / asked about". *garukārammaṇa* = "with an object that is given weight". *agge* = "at the front".
- *tattha tattha ṭhitena* = "for one standing on each of these in turn".

## Pāli slips

- Translated as written: *nahetusahetukānaṃ* for *nahetuahetukānaṃ* (^7-24-192).
- Left out: a stray full stop in *yāva. Nahetū khandhā* (^7-24-22). Lost dashes after *Sahajātādhipati* (^7-24-22, written ":") and *Nānākkhaṇikā* (^7-26-92, read as an adjective).
- Read as meant: *sāsavañceva* for *sāsavānañceva* (^7-26-112), *āsavasampayuttañceva* for *āsavasampayutte ceva* (^7-26-116), a lost *ca* (^7-26-2, ^7-26-117). Spelling: all in `smooth()`.

# 3-04 to 3-08

## How the code grew

- `LATER` / `NOW["later"]`: clearer commas and "and on" / "and for", switched on only by lines that hold a stem in `LATER`, so that finished chapters stay as they are. **Add the stems of your pairs to `LATER`** (*kiles*, *upādān* …), and their English noun to `LONG` and to the pattern in `apart()`.
- A new cluster: one tuple in the loop under `PAIRS`, its noun in `KIND`, the noun itself, and one tuple in the loop under `TOPIC`. A noun with no plural goes into `MASS`. The single members (*kāmarāgasaññojana*) go into `TAINTS`.
- `bad.py <chapter>` shows what is not covered, with the Pāli around it. `prose.py <chapter>` prints all the lines with gifts, jhānas and so on.

## Decisions

- *parāmāsa* = "misapprehension" with no article: "a state that is (not) misapprehension", "subject to / associated with misapprehension".
- The members of a cluster: "the fetter of sensual lust", "the hindrance of sloth and torpor", "the bodily knot of insistence that this alone is true". In a row: "there arise the fetter of view and the fetter of ignorance".
- Not in the termbase: *issā* "envy", *macchariya* "stinginess", *bhavarāga* "lust for becoming", *kukkucca* "remorse" (as in pi-5).
- After a thing "accompanied by …" or "dissociated from fetters", each further thing gets its own "and", "and on" or "for": "aggregates accompanied by greed dissociated from view, and greed, and aggregates accompanied by displeasure, and aversion, are …".
- *ganthā ca noganthā ca hetū* = "roots that are knots, and roots that are not knots". (3-03 still has "taints and roots that are not taints", ^7-26-17.)
- *ārabbha kātabbā* = 'they should be worked out with "as object"'. *parivattetabbā* = "should be interchanged". *yāva asaññasattā(,) mahābhūtā* = "up to the great elements of non-percipient beings".
- *X-dukaṃ* headings all have the form "Subject-to-Hindrances Pair", though the termbase words some of them the other way round.
- *arūpaṃ* in notes = "what is immaterial"; *arūpe* = "in the formless realm".

## Pāli slips

- Translated as written: *dhammā uppajjanti* for *dhammo uppajjati* (^7-27-97); *vicikicchānīvaraṇaṃ paṭicca uddhaccanīvaraṇaṃ* without *avijjānīvaraṇaṃ* (^7-30-1); *sampayuttakānaṃ khandhānaṃ* for *ganthānaṃ* (^7-28-114, first line).
- Spelling and lost marks, read as meant: *parāmāsampayuttakānaṃ* (^7-31-76), *diṭṭhigatavippayuttaṃ lobhasahagataṃ* (^7-28-63), a stray *taṃ* (^7-28-23), a lost *pacchimānaṃ* (^7-27-20, ^7-27-74), a lost dash (^7-30-102).

# 3-09 (major intermediate pairs)

## How the code grew

- `CLEAR` / `NOW["clear"]`: a second step after `LATER`, for lines of 3-09 and later. **Add the stems of your pairs to `LATER`** (`CLEAR` is made from it), and the endings of their English names to `ENDS` ("… with an object", "… a mental factor"): what follows such a thing gets its own "and on", "and for" or second comma.
- New pairs that are not a cluster: one entry each in the second `PAIRS |=` block. `A·mental_factor` is a name of two words. `IN_STEM`, `U_STEM` for stems in *-ī* and *-ū*; *upādā* / *noupādā* have no endings.
- `WITH_FORM`: an adjective after "material form produced by consciousness" ("and coexisting with it", "but not derived").
- `BIRTH`: every "*(paṭisandhikkhaṇe dvepi kātabbā)*" note.
- Slips of this chapter and lists without marks: the `if NOW["clear"]` block in `smooth()`.

## Decisions

- *citto / nocitto dhammo* = "a state that is (not) consciousness". *cittādhipati* = "the predominance of consciousness", as in 1-00.
- *nocittasaṃsaṭṭhasamuṭṭhāna* = "that is not both mixed with and produced by consciousness": material form is produced but not mixed. The two longer names have "that is not mixed with, produced by and …".
- *ajjhattika / bāhira* = internal / external, the same English as *ajjhatta / bahiddhā* (termbase).
- *bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ (asaññasattānaṃ) ekaṃ mahābhūtaṃ*, with no marks between: "one great element that is external, or produced by nutriment or temperature(, or of non-percipient beings)".
- *… mahābhūtā kaṭattā ca rūpaṃ upādārūpaṃ*: only the last is derived, so "and derived material form produced by past action".
- *taṃ paccavekkhati assādeti abhinandati* = "one reviews this, enjoys it and delights in it".
- *tīṇiyeva moho* = "only three have delusion"; *tīsuyeva moho* = "there is delusion only in three".

## Pāli slips

- Translated as written: *sampayuttakānañca rūpānaṃ* for *khandhānaṃ* (^7-32-266); *cakkhuviññāṇasahagatā khandhā ca cakkhāyatanañca* twice (^7-32-362); material form called *cittasaṃsaṭṭhasamuṭṭhāna* (^7-32-290, ^7-32-308), which cannot be mixed with consciousness; *nocittasamaṅgissa*, *cittasampayuttasamaṅgissa* without *citta* (^7-32-72, ^7-32-164).
- Left out: a third *dhammaṃ* (^7-32-387). Read as two words: *cittasaṃsaṭṭhā* (^7-32-209). A stray full stop (^7-32-124), lost brackets (^7-32-268, ^7-32-464). Spelling: in `smooth()`.

# 3-10 and 4-01 (the last pairs)

## How the code grew

- `LAST` / `NOW["last"]`: a third step after `CLEAR`, for lines of 3-10 and 4-01. `LAST_ENDS` holds the name endings that need their own "and on", "and for" or second comma ("… with thinking", "… of the sense sphere"). **`LATER` now also matches *āvacar*, *savitakk*, *saraṇ*, *kileso* …; add the stems of your chapters to it.** `difflines.py` shows whether a finished line moves.
- `CLINGING` (members of clinging), `EVIL` (*adinnaṃ…pe… musā…pe…*: each gets its own verb), `WHOLE` (a sentence with a comma inside), `ALL` / `all_()` (a list of sections in a note).
- In notes, `@duk` in a `REMARK` pattern of 4-01 stands for the name of any pair.
- `segments.py` now also leaves out stretches that differ only in the names of these pairs.

## Decisions

- *upādāna* = "clinging", with no article and no plural: "a state that is (not) clinging". *arūpe dve upādānā* = "two kinds of clinging". *sīlabbatupādāna* (not in the termbase) = "clinging to rules and rituals", like *sīlabbataparāmāsa*.
- *kilesa* is countable: "a state that is a defilement". Listed without *ca*: "dependent on greed, there arise delusion, view, sloth, restlessness, shamelessness and fearlessness of wrongdoing". *diṭṭhi* is "view" there, elsewhere "a view".
- *nadassanena / nabhāvanāya pahātabba* = "that is not to be abandoned by seeing / by development"; *-pahātabbahetuka* = "with no roots to be abandoned by …" (as in 2-04). `adherence_en.py` misses "not … by seeing" there.
- *kāmāvacara / rūpāvacara / arūpāvacara* = "of the sense / fine-material / formless sphere". *niyyānika* "leading out", *niyata* "that is fixed", *saraṇa / araṇa* "with / without conflict".
- *pīti*, *upekkhā*, *sukha* in their own pairs: "rapture", "equanimity", "happiness"; *kāyikaṃ sukhaṃ* stays "bodily pleasure". "each preceding instance of rapture"; also "instance of clinging".
- *heṭṭhā* in notes = "earlier": the text it points to in ^7-35-124 stands before it.
- Short names: *dassanaduka* = "the abandoned-by-seeing pair", *arūpaduka* = "the formless pair" (the formless-sphere pair). *piṭṭhiduka* heads a group: "Final Pairs".
- *āmasana* = "the reference" (termbase), also for *āmasanā*. *vibhajitabba* = "should be analysed" everywhere.

## Pāli slips

- Translated as written: *āmasantassa* for *parāmasantassa* (^7-35-331, "touches on"); *pubbe suciṇṇāni* for *samudāciṇṇe* (^7-35-207); *nakāmāvacaraṃ* in the fine-material-sphere pair (^7-35-231); a stray "…" after *sukhasahagatāya* (^7-35-173).
- Supplied: *rūpaṃ* (^7-35-1, ^7-35-6), *khandho* not supplied in ^7-33-82 ("one that is resultant …"). The heading *Kāmāvacaradukaṃ* stands twice.
- Spelling, spacing and lost marks: all in `smooth()`.

# 4-02 to 4-14 (pairs with triads)

## The wording for two categories at once

- **The root pair's state stands before the noun: *hetu kusalo dhammo* = "a wholesome root state", *nahetu kusalo dhammo* = "a wholesome non-root state".** With every triad: "a root state associated with pleasant feeling", "a non-root state with a past object". `SHORT` in `frames_en.py` does it, only when the state has a second category; alone, *hetu dhammo* stays "a state that is a root". Use it in 4-15 (*kusalo hetu dhammo*) and in part 5 too. To change the wording, change `SHORT`.
- All other pairs keep their own names: a triad's word that stands before the noun goes first ("a wholesome state that is a taint", "a wholesome state that is a root and has roots"). Where both follow the noun: "a state with conflict that has a past object", "… that is associated with painful feeling".
- *vipākadhammadhammo* with another category: `smooth()` adds the word *dhammo*; `PAIR_WORD` lists what may stand before it. Add to it.
- A cluster's *ceva … ca* followed by *kusala* (or *akusala*, *abyākata*) is one state: `ceva()`.

## How the code grew

- Headings: *Xduka-Ytikaṃ* = "X Pair and Y Triad", *Zpadaṃ* = "Z Item" (`Plain`, `item()`); *Xdukakusalattikaṃ niṭṭhitaṃ* = "The X pair and wholesome triad are finished." (`closing()`). For *tikaduka*, *tikatika* and *dukaduka* extend these three.
- Notes on several sections (*sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ*, *…vāropi…pe… vitthāretabbā*): `all_sections()`. *Xdukaakusalasadisaṃ*: `part()`. *kāmāvacare ekaṃ, nakāmāvacare dve*: `counted()`. `SLIPS`: spelling slips of these chapters.
- New tools: `notes_left.py` (what is not covered, with IDs), `sents.py <chapter> [pattern]` (each new sentence once), `paren.py` (each note once), `agree.py` (verb, number and category against the Pāli), `id.py <id>` (a block in both languages), `three.sh` (verify and adherence). `book.py check` now takes over two minutes: give it a long timeout.

## Decisions

- *Xdukakusalasadisaṃ* = "the same as the wholesome item in the X pair".
- *dassane ekaṃ, nadassane dve* = "one for seeing, two for not-seeing". *X-mūlake* = "in the series based on a … state".
- ^7-44-22: *majjhimesu tīsu majjhimānulomikāyeva pañhā* = "in the middle three, only the middle question in the positive order": of those three, only *acetasiko cetasikassa* can have co-arising predominance.
- *heṭṭhuparikaṃ parivattanti* (^7-47-76) = "are interchanged, the lower with the upper".
- *kilesavippayutto saṃkilesiko* keeps 4-01's wording ("dissociated from defilements that is subject to defilement"), though the clusters say "that is dissociated from taints but subject to taints".

## Pāli slips

- Translated as written: *upekkhāsahagatañca naupekkhāsahagatañca dhammaṃ* without *akusalaṃ* (^7-47-59); *(3)* after one item with *tīṇi*, and two items numbered 11-1 in 4-04.
- Read as meant: *nīvaraṇo ca* for *ceva* (^7-42-25), *naṇitaṃ* for *gaṇitaṃ* (14 times in 4-02), *asakkho* for *asekkho* (^7-36-338), *Nahetu* / *Hetu* for *Nahetuṃ* / *Hetuṃ* (^7-36-196, ^7-36-421), *Saṃkilesasaṃkilesikaduka* for *Kilesa-* (4-12). Two commas moved out of a bracket (^7-38-22, ^7-44-22).

# 4-15 to 4-21 (triads with pairs)

## How the code grew

- Headings: *Xttika-Ydukaṃ* = "X Triad and Y Pair"; *…ādidukāni* = "X Triad, with Y Pair and the Rest" (`Plain`). Closing lines: `closing()` reads *Xttika + pair / cluster*. `ITEMS` holds the headings *Hetupadaṃ*, *Nahetupadaṃ* …
- `states.py <chapter>` prints every different state name once, Pāli beside English. For part 5, read that first.
- `agree.py` now also counts a category at the start of a sentence. `book.py check` no longer compares a heading with a closing line (*Paccanīyaṃ* = "Negative" / "The negative method.").

## Decisions

- The order of the two categories makes no difference in English: *kusalo hetu dhammo* = *hetu kusalo dhammo* = "a wholesome root state"; *aniyato saraṇo dhammo* = "a state with conflict that is not fixed", as in 4-14 (`dress()`).
- *Nahetupadaṃ* = "Not-a-Root Item" (termbase "not root item"), though the state is "a non-root state".
- *nakenaci viññeyya* = *kenaci naviññeyya* = "not knowable by some". Part 5 also has *nanakenaci viññeyya*, not yet covered (termbase: "not … by some"): it needs a wording of its own.
- *(… pañhāvārepi sabbattha vitthāro)* = "there is an expansion in every case".
- *Dassanattika* / *Dassanahetuttika* get the full names of those triads.
- *Diṭṭhiṃ paṭicca diṭṭhi na uppajjati* (^7-51-34) = "Dependent on a view, a view does not arise".

## Pāli slips

- Translated as written: *akusalassa* for *kusalassa* (^7-53-8, first line); *kusalassa* for *akusalassa* (^7-54-30, second line); two triads numbered 11 (*Sekkha-*, *Parittattika*), in 4-15 and in 4-21.
- Supplied: *paṭicca* inside *…pe…* (^7-54-104). A stray *Yathā* (^7-49-79): "in the same way".
- Read as meant: *…pe. …* for *…pe…* (^7-49-178, so `verify_en.py` reports 2 differences), *Maggādhipati nahetuṃ*, *maggādhipatiṃ nahetu* (^7-49-197), *vitthārebbaṃ* (^7-49-141), *āmammaṇe* (^7-51-14).

# 5-01 to 5-08 (triads with triads, pairs with pairs, and the negated states)

## The wording for negated states

*nakusala* is not *akusala*: it also takes in what is indeterminate (the commentary says so). `NEG` in `frames_en.py` holds every negated state, as what stands after "that is".
- **One negation:** "a state that is not wholesome", "that is not a taint", "a state not associated with pleasant feeling".
- **The opposite negated:** "a state that is not unwholesome", "not immaterial", "not free of taints".
- **Two negations, a noun:** *na nahetu* = "a state that is not a non-root"; *nanoāsava* = "not a non-taint".
- **Two negations, anything else:** "not one that is not …": *naaniyata* = "a state that is not one that is not fixed"; *nanakenaci viññeyya* = "not one that is not knowable by some".
- **"not one …" / "not a … one"** also for names of several parts ("not one that is neither learner nor adept", "not a visible and impinging one"), for "with / without …" ("not one with roots", "not one without roots"), and where the opposite already says "not": *naniyata* = "not a fixed one" (*aniyata* = "that is not fixed"), *nasaññojaniya* = "not one subject to fetters" (*asaññojaniya* = "not subject to fetters"), *nacetasika* = "not one of the mental factors".
- *na-* and *no-* are the same negation: *naāsava* = *noāsava*.
- **Two categories:** "a state that is not wholesome and not one with conflict". *nahetu* stays in front, as in part 4: "a non-root state that is not wholesome"; *nanahetu nakusala* = "a state that is not wholesome and not a non-root". `place_of()` sets the order; the order in Pāli makes no difference.
- *nahetu ceva naahetuko ca* = "that is not a root and not one without roots"; the pair *nahetu naahetuko* = "a non-root state that is not one without roots".
- Two states: "both …, and …,". With a comma before "and" only where a name has its own "and not".

## How the code grew

- `denied()` words a state with two or more categories, `both_denied()` *X ceva Y ca*; `NOW["neg"]` is on for lines with a negated state. Chapters 5-09 to 5-20 already run up to about 5 to 15 % of their lines.
- `topic()` reads the names in headings and closing lines: *vipākādittikāni*, *cūḷantaradukāni*, *āsavagocchaka*. `EDITOR`: editor's notes in braces, "[variant note: …]" (one for 5-10 is there).
- `heads.py <chapter>`: headings and closing lines. `flat.py <chapter> <pattern>`: lines in both languages. `same.py`: do two negated states share one wording?

## Decisions

- *(Sabbattha vitthāro.)* = "(There is an expansion in every case.)"
- *tikatikapaṭṭhāna* / *dukadukapaṭṭhāna* = "conditional relations of the triads and triads / pairs and pairs" (termbase).
- *akusalaṃ abyākataṃ ekaṃ khandhaṃ* = "one unwholesome or indeterminate aggregate".
- ^7-58-56 *na vattabbaṃ dhammaṃ pūretuṃ* = "to complete the state that need not be stated"; ^7-59-41 *kusalākusaladukaṃ kusalattikameva ettha vaṭṭati* = "only the wholesome-and-unwholesome pair, the wholesome triad, applies here". Both unsure.

## Pāli slips

- Translated as written: *anupādinnupādāniyo* for *anupādinnaanupādāniyo* (^7-55-24); *kusalaṃ* for *nakusalaṃ* (^7-59-49); *nasanidassanasappaṭighaṃ* for *naanidassanasappaṭighaṃ* (^7-59-90, first line); *naanāsavañceva* for *naāsavañceva* (^7-60-27); *anupādinnaanupādāniyaṃ* without *na-* (^7-61-68).
- Read as meant: *nanoasaññojano* (^7-58-37), *saññojanavippayutto* (^7-58-39), *nanahetuṃ nakusalo* (^7-59-1), *Naapaccayaṃ* (^7-59-42), *Hetuyā. Nava* (^7-61-65); a lost full stop before *ekaṃ* (^7-58-88 to ^7-58-90). Spelling: in `SLIPS`.

# 5-09 to 5-14 (the positive-negative method: wholesome, therefore not wholesome …)

*Dhammānulomapaccanīya*: the first state is stated, the one that arises is negated ("dependent on a wholesome state, a state that is not wholesome arises"). The wording of the states is that of 5-01 to 5-08. Headings and closing lines for 5-15 to 5-20 (*Dhammapaccanīyānulome*, "Negative-Positive") already work.

## How the code grew

- `tally()`: how many questions a state has, outside notes (*Akusale tīṇi*, *Kusalaṃ appaṭighena tīṇi*, *Abyākatāni tīṇi* = "Three for …"). `same_for()`: *Saṅkhataṃ sappaccayasadisaṃ*. `as_base()`: *Abyākatamūlaṃ tīṇiyeva*. `GROUPS`: *Dvigocchakāni*, *Chagocchakadukāni*, *ajjhattattikadvaya*.
- `ceva()`: *naakusalo nahetu ceva naahetuko ca naabyākato …* are now two states (they ran into one).
- Two names with "has …" or "is …" of their own, in lines with a negated state: "both a state that is a taint and is subject to taints, and a state …".
- `both.py <pattern> [max]`: how finished chapters word a Pāli pattern.

## Decisions

- *anidassanasappaṭighaṃ sappaṭighaṃ dhammaṃ* = "an invisible and impinging state that is impinging".
- *kenaci naviññeyya* negated (*nakenaci naviññeyya*) = *nanakenaci viññeyya* = "not one that is not knowable by some".
- *paccayavasena* = "by way of conditions" (termbase). It may mean "with the wording *paccayā*" instead, since these questions have *paccayā*, not *paṭicca* (^7-65-50, ^7-65-64).
- *cittasamuṭṭhānameva, ārammaṇaṃ natthi* (^7-65-1) = "only what is produced by consciousness; there is none for object": the object condition is meant.
- *Tīṇi veditakaṃ kātabbaṃ* (^7-67-33) = "Three should be understood and worked out": unsure; the word is found nowhere else.

## Pāli slips

- Translated as written: *āsavavippayuttañceva no ca āsavañca* for *āsavasampayuttañceva* (^7-64-20); *Araṇaṃ … naaraṇo* for *nasaraṇo* (^7-64-52); *nanaaraṇo* (^7-64-53, a double negation that comes to the right meaning); *nasanidassano* for *sanidassano* (^7-66-96); *Anidassanasappaṭighaṃ* for *-appaṭighaṃ* (^7-66-104); *nevavipāka-* for *nanevavipāka-* (^7-67-11); *kusalo* for *nakusalo* (^7-67-34); the heading 1-6 *hetusahetukaduka* for *nahetusahetukaduka* (5-12).
- Read as meant: *nanoanāsavo* for *naanāsavo* (^7-64-21), *nanahetu dhammo ca* (^7-64-7), *Abyākato ekaṃ* (^7-65-37), *naanupannassa* (^7-66-83), *nano āsavo ca* (^7-66-27, ^7-66-104). Supplied: *dhammassa* (^7-66-18), *dhammaṃ* (^7-66-14), a lost mark in *tīṇi hetuyā cha* (^7-67-40).

# 5-15 to 5-20 (the negative-positive method: not wholesome, therefore unwholesome …; the end of the book)

The first state is negated, the one that arises is stated ("dependent on a state that is not wholesome, an unwholesome state arises"). The wording of the states is that of 5-01 to 5-08. All 75 chapters are now built.

## How the code grew

- `base()` reads a state written as one word (*nahetunaanidassanasappaṭigha*); `based()` the notes on how many questions start from it (*X-mūlepi tīṇiyeva*).
- `topic()` reads *Xttikadvaya*; `ceva()` also *naahetukañceva na ca hetuṃ*.

## Decisions

- *gaṇitakena tīṇi* = "three, counted together". It is not in the termbase or the commentaries. The totals fit: in ^7-73-27 the four combined bases have two questions each, and 6 + 8 = 14.
- *dukamūla* = "the series based on a pair of states": two states are the base together, as in ^7-72-32 (2 + 2 + 2 = 6).
- *purimanayena* = "in the same way as before" (termbase).
- *sanidassano sanidassanasappaṭigho dhammo* = "a visible and impinging state that is visible", like the other order.
- *Saññojanādichagocchakāni* = "Six Clusters Beginning with Fetters"; *Atītattikadvayaṃ* = "Two Past Triads" (termbase).
- *Nahetu nanahetu ovattā* (^7-72-57) = "A non-root and what is not a non-root are reversed" (termbase "reversed"): unsure.
- *tiṃsamattehi bhāṇavārehi paṭṭhānaṃ* (^7-74-92): the Pāli has no verb; "Conditional Relations has about thirty recitation sections". *bhāṇavāra* as in pi-5.

## Pāli slips

- Translated as written: *Nevadassanena* for *Nanevadassanena* (^7-69-16); *anāsavañca* for *naanāsavañca* (^7-70-17); *naaniyyāniko* for *aniyyāniko* (^7-71-58); *na ca hetuṃ* for *nana ca hetuṃ* (^7-72-6); *akusalo* for *abyākato* (^7-72-9, first line); *kenaci viññeyyo* for *naviññeyyo* (^7-72-15, second line); *Akusalamūle* for *Naakusalamūle* (^7-72-32); *Nakusalaṃ* for *Naakusalaṃ* (^7-72-33, second line); a line given twice (^7-72-67); *asaṃkiliṭṭhaasaṃkilesiko* for *-saṃkilesiko* (^7-73-8, second line); *anidassanasappaṭigho* for *-appaṭigho* (^7-73-26, second line); *hetu rūpī* for *nahetu rūpī* (^7-74-11); *sārammaṇo* for *anārammaṇo* (^7-74-59, second line).
- Read as meant: *sāsavo ceva noāsavo ca* (^7-71-20), like *no ca āsavo*; a lost full stop before *nakusalaṃ* (^7-69-1) and before *tīṇi* (^7-74-14).

# Consistency pass (after 5-20; 896 different lines changed, in 30 chapters)

## How the code changed

- `LATER`, `CLEAR`, `LAST` and their `NOW[…]` flags are gone: every line now gets the clearest wording that only the last chapters had. `NOW["neg"]` stays. What the older sections above say about adding stems to them no longer applies.
- `long()`: any thing with words after its noun ("aggregates productive of results"). What follows it gets its own ", and on", ", and by", ", and for"; with "as condition / as object" and before the verb, a second comma (`apart()`).
- `types()`: *bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… (asaññasattānaṃ) ekaṃ mahābhūtaṃ paṭicca*: the noun first. A list without the noun stays as it was ("external… produced by nutriment…").
- `running()`: text that goes on after a note without a mark gets one: "(The base should be worked out.) With fetters as object, …", "(the base is abbreviated), not through …".
- Fast tools in `tmp/`: `all.py` (the whole book in half a minute), `cmp.py` (what changed, grouped), `vary.py` and `mask.py` (Pāli stretches with several English wordings, with and without the names of the states), `lint.py`.

## Decisions

- *phalaṃ…pe…* after *maggaṃ paccavekkhanti*, and *maggaṃ / phalaṃ / nibbānaṃ garuṃ katvā…pe…* after *maggā vuṭṭhahitvā*: each has its own "review".
- *kilesavippayutto saṃkilesiko* = "that is dissociated from defilements but subject to defilement" (also in 4-12). *Nahetupadaṃ* = "Non-Root Item", like "a non-root state"; `adherence_en.py` therefore misses the termbase's "not root item" 20 times in 4-15.
- ^7-32-360 *Idha atthi sabbaṭṭhāne sahajātaṃ paccayavārasadisaṃ* = "Here, for presence, co-arising is in every place the same as in the condition section".
- *nahetu sahetuko dhammo* in 5-02 keeps the wording of 3-01 ("that is not a root but has roots"), because the Pāli is the same, though its neighbour is "a root state with roots".

# Review fixes (after the consistency pass; 2,400 lines in 60 chapters)

Where an older section above says something else, this one holds. The wording is in `en-rails-formulas.md`, "After the review".

## Decisions

- *vitakka* / *vicāra* beside things "with thinking": `factor()`, `first_factor()`, `by_itself()`. What arises: "thinking arises, and so do three aggregates". Where each thing has its own "on", "for" or "through", the Pāli order stays. Elsewhere the single factor is named first: "thinking, and aggregates with thinking and holding the thought, are …".
- An accusative broken off before its relation (*dve khandhe…pe…*, *ekaṃ mahābhūtaṃ…pe…*) takes the relation that stands before it in the line: `related()`. *dve khandhā…pe…* stays bare, and so does a nominative in the analysis section.
- *mūla* in notes = "opening"; *X-mūle* = "in the series based on X"; *mūlapade* = "in the first item". No note uses "base" for *mūla* any more.
- *suddhika* = "plain"; *suddhaka* stays "pure" (termbase, ^7-25-137, ^7-35-204).
- *nocittasaṃsaṭṭhasamuṭṭhāna-…* = "not at once mixed with, …". The shape of pi-1 ("states other than those …") does not read well under a second negation ("not one other than one …").
- *na-* beside *no-*: "that is not one accompanying / coexisting with / produced by consciousness". *nakenaci viññeyya* = "not one knowable by some" only in the negative-positive method (`smooth()`); elsewhere it can stand for *kenaci naviññeyya*. *nanoparāmāsa* = "not non-misapprehension".
- "as condition" and "as object" get a comma after a name that ends in "with …" or "without …" (`aside()`), not after "associated with …".
- *ṭhitena*, *vibhajantena*, *gacchantena* in notes: the one who does the working out ("one who stops at …", "one who analyses it …").
- *gaṇitakena tīṇi* = "three, with the combined one".
- Page numbers in the Pāli ("=19", "51", "53") are left out, so `verify_en.py` reports one difference each in 1-05, 2-04 and 2-07.
- `adherence_en.py` now also misses: *ṭhitena*, *gacchantena*, *vibhajantena*, *saddhāpañcamakesu*, *vattabbaṃ*, *gacchati* (*paradāraṃ*), *kātabbaṃ* and *dassetabbo* in two notes, and *arūpe* where it means "immaterial". Their termbase entries still have the old words.

`tmp/`: `f.py` (search lines), `v.py` (every different English match), `w.py` (a block from `now.json`), `short.py` (what changed, in few words).

# The names of pi-1 (the matrix categories; after the review fixes)

The user decided on 2026-12-04 that a category has the same English name here and in the new pi-1. Where an older section says something else, this one holds.

## Decisions

- *citta* = "mind"; *viññāṇa* stays "consciousness". *X cittena* = "with a X mind"; *cittacetasikā dhammā* = "mind and mental factors" (pi-1); *cuticitta*, *upapatticitta*, *paṭisandhicitta* = "the death-mind", "the rebirth-mind", one word like "the life-continuum", because long names follow it.
- **The state is "arising from mind", the material form "mind-produced"**: *cittasamuṭṭhānaṃ rūpaṃ* = "mind-produced material form". "Material form arising from mind arises" does not read well. What is made by nutriment, temperature and past action stays "produced by …".
- *saṃsaṭṭha* is "joined" only with *citta*; the section and the relation stay "mixed".
- The impact names follow the noun ("a state that is visible and with impact", "a state with impact"). `SIGHTED` in `dress()` puts them last, with "and is", after another long name; `place_of()` and `denied()` do the same with "not one that is visible and with impact". After "produced by past action", where they would be read with the action: "that is produced by past action and is …".
- Also aligned: "undefiled", "clung to" (after the noun), "without thinking and without holding the thought", "that can / cannot be known in some ways", "a misapprehension", "a kind of clinging" (only for the state; the thing itself stays "misapprehension", "clinging"), "and also" for *ceva … ca* (`ALSO`).
- `DOES`: "a state that does not arise from mind", not "that is not arising from mind".
- Not aligned: see the names in `frames_en.py` for "resultant", "productive of results", "learner", "adept", "with roots to be abandoned", "with the path as object / root / predominance", the two triads' third "neither … nor", *nocittasaṃsaṭṭhasamuṭṭhāna-*, and the headings "Root Cluster", "Included Pair".
- *suddhaka* = "plain", like *suddhika*.
- `adherence_en.py` now also misses: *dhammā* in "mind and mental factors" (1-00), *viññeyyaṃ* where the text says "cannot be known".

`tmp/`: `go2.sh` (translate all and compare with an older run), `sub.py` (exact replacements in `frames_en.py`), `tb.py` (the termbase entries that were changed).

# The terms of pi-1 to pi-6 (after the names of pi-1)

The user asked on 2026-12-04 that this book follows the termbases of the other books; pi-1 and pi-2 come first. Where an older section above says something else, this one holds. The wording is in `en-rails-formulas.md`, "After the terms of pi-1 to pi-6"; the termbase has the same terms.

## How the code changed

- `FORMS` / `fit()`: the words in a name that agree with its noun (`BE`, `HAVE`, `PRODUCE`, `ITS` …). `single()` is `fit()`.
- `AS_RESULT`: *vipāka* is "that is a result" beside *dhamma*, "resultant" before any other noun. *vipāko* alone is "a result".
- A name that ends in "result(s)", "of the path" or "whose roots …" gets a comma before "as condition" (`aside()`). Two states of the result triad stand between commas. "that does not produce results" stands last in a list of negated names, but before "visible / invisible and …" (`denied()`).

## Decisions

- *saṃsaṭṭha* = "joined" everywhere, also the section; "mixed" is only *missaka*.
- Also aligned: "the wish to act" and "inquiry" (predominances), "faculty of life", "tangibles", "sense consciousness" (no hyphen), "in the formless world", "taint / fetter of views", "clinging to views", "taint of sensual desire", "keeps the observance day", "nurses conceit", "experiences pain", "regret" (*vippaṭisāra*), "desire and lust" (*chandarāga*), "analytical knowledge of states", "fourfold group of conditions".
- *phalasamāpatti* stays "the attainment of the fruit": pi-1 and pi-2 have "meditative attainment" only where nothing says of what.
- *maggādhipati* with *adhipati*: "predominance under the predominance of the path" (2-11).
- Not aligned: "a learner state", "an adept state" (pi-1: "states of a learner"), "produced by them" (*taṃsamuṭṭhāna*, pi-1 "arising from them") and "produced by past action" (*kaṭattā*), because they go with "mind-produced material form"; cluster and triad names in headings ("Root Cluster", "Result Triad").

`tmp/`: `pe.py` (other books' blocks by a Pāli pattern, with their English), `oldw.py` (old wordings still in `now.json`), `tbt.py` (the termbase entries that were changed).
