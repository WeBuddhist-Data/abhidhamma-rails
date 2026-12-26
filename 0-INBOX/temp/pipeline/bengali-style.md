# Bengali plain translations: shared style rules (pi-4 and later books)

Status: approved by the user on 2026-12-20 with the pi-4 termbase (decisions listed in `pi-4-bn/termbase-review.md`, section "Approved 2026-12-20"); binding for pi-4 and later books. Built from the track contract, the pi-1..3 Bengali text as reviewed and fixed on 2026-12-20, and the Hindi and Burmese style files.

Audience and register come from the track: `3-TRANSFORMATIONS/Translations/bn-Contemporary-Bengali-Abhidhamma/requirements.md` (NIV model, "optimal equivalence") and `AI_translation/audience_profile/plain.md`. The track's `audience.md` is still an unfilled template. Priority: understanding > accuracy > readability > consistency. Add nothing that is absent from the Pāli.

## Sources
- Translate FROM THE PĀLI only: `AI_translation/pali/pi-N_split_chapters/`.
- Terms: the locked termbase of the book (`AI_translation/bengali/pi-N-pali-bengali-termbase-plain.md`). It takes its words from the pi-1..3 termbases first, then from single terms of the TPS Bengali translation, then our own.
- TPS (`1-SOURCES/Translations/Bengali/bn-N-tps.md`) is copyrighted and reference only. Single terms may be taken from it through the termbase; never a sentence, a clause or a phrasing. Do not open it while translating.
- Cross-check of meaning only (never wording): the English plain translation and the finished Hindi or Burmese track of the same book.

## Language and register
- Contemporary standard written Bengali in the চলিত register (never সাধু: write করে, হয়, তাদের, not করিয়া, হইয়া, তাহাদের). Pan-regional: avoid idioms that only Kolkata or only Dhaka readers know.
- Reading level about class 8 to 9: short sentences, concrete verbs, active voice where the Pāli allows it. A long Pāli clause may become two Bengali sentences, but only inside its own line (the line count is fixed, see Structure).
- When two words say the same thing, prefer the everyday one; use a তৎসম word where it is the normal Bengali word or the established Buddhist term (ভিক্ষু, অর্হৎ, স্কন্ধ, আয়তন, বেদনা).
- Analytical formulas keep their parallel form: when the Pāli repeats a clause five times, the Bengali repeats the same Bengali clause five times. Identical Pāli formulas get identical Bengali.
- **Honorifics (approved 2026-12-20):** plain verb forms (করে, হয়, জানে, অবস্থান করে) and plain pronouns (সে, তার) for every ordinary subject: a person, a monk, an arahant, a learner, every person type of the book. Honorific verb forms (করেন, জানেন, অবস্থান করেন) and pronouns (তিনি, তাঁর) only where the subject is the Buddha (Bhagavā, Tathāgata, Satthā, sammāsambuddha) or a paccekabuddha (paccekasambuddha, paccekabuddha), and, from 2026-12-22 (user), the Bodhisatta (বোধিসত্ত্ব করেছিলেন, যান, প্রবেশ করেন). (pi-2 keeps «যথাভূত প্রকৃষ্টরূপে জানেন» for the Tathāgata; the review changed the honorific slips elsewhere to plain forms.)
- Technical terms: the termbase rendering, every time, in every inflection. Do not leave a Pāli word in Bengali script that the termbase does not give (the review found ঝান for jhāna: it is ধ্যান).

## Typography
- A statement ends with «।». A question ends with «?». «;» and «,» as in normal Bengali prose.
- **Quotes:** “…” outer, ‘…’ inner, as in most of pi-1 and pi-2 («একেই “নামরূপ” বলা হয়।»). The Pāli writes straight "…": they become curly quotes. pi-2 still mixes straight and curly quotes; do not copy that.
- **DASH RULE (user, strict):** an en dash (U+2013) or em dash (U+2014) only where the Pāli line has one, at the same spot and with the same count on every line. Never add one anywhere else, even where Bengali prose would use a dash, and no colon plus hyphen. pi-1 and pi-2 have hundreds of added dashes (the review fixed many of them); do not take them as a model. Rephrase with a comma, «অর্থাৎ», or a new sentence instead. The pi-4 Pāli has 233 en dashes and no em dash.
- **Short forms:**

  | Pāli | Bengali |
  |---|---|
  | «…pe…», «…Pe…» | «…পে…» (as in pi-1..3) |
  | any other «…» | «…» at the same spot |

- **Numerals:** Bengali digits in the text: the Pāli «(1)» becomes «(১)», «(54)» becomes «(৫৪)» (pi-2 writes «(১)»). Numbers written as Pāli words become Bengali number words (dasa দশ, cattālīsaṃ চল্লিশ). Block IDs and footnote labels keep their ASCII digits.
- **Variant and citation brackets (approved 2026-12-20, skill Rule 7):** while translating, they stay inline, in square brackets, at their place in the line, with the same count of «[» per line as the Pāli. Keep the sigla and the variant's Pāli in Roman script and translate only the label: «[পাঠভেদ (sī.): …]» when a word differs, «[বানানভেদ (syā.): …]» for a spelling-only difference. The sigla stay in lower case as the Pāli prints them (sī., syā., ka.; pi-4 decision list O6, approved 2026-12-20). Citations such as «a. ni. 4.135» stay as in the Pāli. They become notes at the notes step of the pipeline, not before.
- **য় encoding:** write য় as U+09AF U+09BC (য + nukta), never the single code point U+09DF. The same for ড় (U+09A1 U+09BC) and ঢ় (U+09A2 U+09BC). Counted in the pi-1..3 bodies: pi-1 165 precomposed against 9648 decomposed, pi-2 923 against 13461, pi-3 75 against 2390. The decomposed form is the commoner one and is the Unicode NFC form that `check_translation.py` requires (U+09DF is a composition exclusion, so NFC never produces it). Run every output through NFC.

## Structure (hard rules)
- Every block ID stays exactly as in the source, at the end of the last line of its segment, in the same order.
- Headings keep their #-level.
- Each segment has exactly the source's number of non-empty lines, one blank line between segments, no double blank lines.
- Identical Pāli formulas get identical Bengali: build question frames and closing formulas in a script with fixed strings.
- Book frame as in pi-1..3: «# অভিধর্ম পিটকে», homage «সেই ভগবান অর্হৎ সম্যকসম্বুদ্ধকে নমস্কার।». Book title heading (approved 2026-12-20): «## পুদ্গলপ্রজ্ঞপ্তিপালি», a book name like বিভঙ্গপালি / ধাতুকথাপালি; the colophon names the book পুদ্গলপ্রজ্ঞপ্তি. In the running text and the chapter headings puggala stays ব্যক্তি (puggalapaññatti ব্যক্তি-প্রজ্ঞপ্তি).

## Core terms (from the reviewed pi-1..3 termbases; use them in every book)
- dhamma (phenomenon, state) = ধর্ম; dhamma as "nature, quality" in pāpadhammo, kalyāṇadhammo = স্বভাব; -dhammo "subject to" = -ধর্মী (বিনাশধর্মী, পরিহানিধর্মী). Note: the track's requirements.md still says ঘটনা for dhamma; pi-1..3 use ধর্ম and this file follows the text.
- khandha স্কন্ধ; rūpa রূপ; vedanā বেদনা; saññā সংজ্ঞা; saṅkhāra সংস্কার; viññāṇa বিজ্ঞান; āyatana আয়তন; dhātu ধাতু; sacca সত্য; indriya ইন্দ্রিয়.
- citta চিত্ত; cetasika চৈতসিক; cetanā চেতনা; phassa স্পর্শ; ārammaṇa আলম্বন; hetu হেতু; nāma নাম.
- kusala কুশল; akusala অকুশল; abyākata অব্যাকৃত (meaning "neither wholesome nor unwholesome", never "neutral").
- saddhā শ্রদ্ধা; vīriya বীর্য; sati স্মৃতি; samādhi সমাধি; paññā প্রজ্ঞা; hiri লজ্জা; ottappa ভয় (kept, approved 2026-12-20); ahirika নির্লজ্জতা; anottappa নির্ভয়তা; sampajañña সম্প্রজ্ঞান.
- lobha লোভ; dosa দ্বেষ; moha মোহ; taṇhā তৃষ্ণা; upādāna উপাদান; āsava আসব; saṃyojana সংযোজন; kilesa ক্লেশ; avijjā অবিদ্যা; uddhacca ঔদ্ধত্য; kukkucca কৌকৃত্য; byāpāda ব্যাপাদ.
- magga মার্গ; phala ফল; paṭipadā প্রতিপদা; jhāna ধ্যান; samudaya সমুদয়; nirodha নিরোধ.
- puggala ব্যক্তি; ariya আর্য; puthujjana পৃথগ্জন; sekkha / asekkha শৈক্ষ্য / অশৈক্ষ্য; arahant অর্হৎ; bhikkhu ভিক্ষু; sāvaka শ্রাবক; Tathāgata তথাগত; Bhagavā ভগবান.
- duka / tika দ্বিক / ত্রিক; mātikā মাতিকা; naya পদ্ধতি.
- Fixed choices from the review: upasampajja লাভ করে; sammappadhāna সম্যক-প্রধান; satipaṭṭhāna স্মৃতি-উপস্থান; bojjhaṅga সম্বোধ্যঙ্গ; passaddhi প্রশান্তি; phoṭṭhabba স্পর্শযোগ্য; upādinna গৃহীত; saṃvara / saṃyama সংবর / সংযম; sampayutta সম্প্রযুক্ত (never সংযুক্ত); pahātabba পরিত্যাজ্য (never প্রহাতব্য); katihi means "how many" (never কিসের); X-cetovimutti X-চিত্তবিমুক্তি, and the bare cetovimutti চিত্তবিমুক্তি (approved 2026-12-20). Headings: duka দ্বিক, tika ত্রিক, catukka চতুষ্ক, pañcaka পঞ্চক, chakka ছক্ক (kept, approved 2026-12-20), sattaka সপ্তক.

## Lessons from the pi-1..3 review (apply from the start)
- **Synonym lists get distinct words.** Each Pāli synonym in a list gets its own Bengali word; two members never share a word unless the Pāli repeats it. Examples fixed in the review: kopa / pakopa কোপ / প্রকোপ; gāha / abhinivesa গ্রহণ / অভিনিবেশ; ṭhiti / saṇṭhiti স্থিতি / সংস্থিতি; sevanā / bhajanā সঙ্গ / ভজনা (all seven books since 2026-12-24); sodheti / parisodheti শোধন করে / পরিশোধন করে; upapanno / sampanno / samannāgato উপপন্ন / সম্পন্ন / সমন্বিত; virati / paṭivirati / veramaṇī বিরতি / প্রতিবিরতি / বিরমণ.
- **Negated "no X" is not written with অ-.** Where the Pāli denies a class (na hetu, "what is not X"), write «X নয় এমন» or «X নয়», not a new অ-X word that a reader takes for a separate term. Established terms of the termbase (অকুশল, অব্যাকৃত, অশৈক্ষ্য, অনিয়ত) stay as they are.
- **Close pairs stay apart, one word each, never swapped:** vicikicchā সন্দেহ vs kaṅkhā সংশয় (since 2026-12-24); mettā মৈত্রী vs abyāpāda অব্যাপাদ; vīriya বীর্য vs vāyāma প্রচেষ্টা; sevanā সঙ্গ vs bhajanā ভজনা (pi-4 approved 2026-12-20: keeping company with a person is সঙ্গ, so sevitabbo সঙ্গ করা উচিত, sevati সঙ্গ করে, nisevanā নিবিড় সঙ্গ, saṃsevanā ঘনিষ্ঠ সঙ্গ); kukkucca কৌকৃত্য vs uddhacca ঔদ্ধত্য; ajjhosāna আসক্তি vs nikanti অভিলাষ; abhijjhā অভিধ্যা vs lobha লোভ.
- **abyākata** is "neither wholesome nor unwholesome" (অব্যাকৃত), never "neutral" (নিরপেক্ষ) and never the neutral feeling.
- **Translate the source as written.** No emendation of the Pāli. A plain spelling slip is rendered as meant; anything more is rendered as it stands.
- **Spelling** (the largest group of review fixes): use the termbase spelling of each word exactly (নিয্যানিক, লঘু, সম্প্রযুক্ত), and check each new word against a dictionary spelling.
- **Nothing dropped, nothing doubled.** Every member of a Pāli list appears once (the review found omitted list members, and doubled words such as «চার মহাভূতের মহাভূত-হতে-উৎপন্ন» and a tadekajjhaṃ said twice).
- **One class is one phrase.** Do not split one Pāli compound class into two with «ও».
- **No paraphrase of a technical name** (the review found a gocchaka, গুচ্ছ, paraphrased): use the termbase name.
- **Heading and body agree:** a heading uses the same word as the body it names.
- **No word outside the termbase** for a keyword; if the termbase lacks a needed sense, note it and ask, do not improvise.
- **Plain verbs, not honorifics,** for ordinary subjects (see Register).
- Judgement calls the review left open, used here as defaults: hoti হয় (not থাকে); ito bahiddhā «এর বাইরের»; āhāraṃ āhāreti «আহার গ্রহণ করে»; dūre / santike as a parallel pair «দূরে / নিকটে».

## Verify (must pass)
```
python -I -X utf8 -B 4-SYSTEM/Skills/translation-pipeline/scripts/check_translation.py <pali_split_dir> <bengali_split_dir> --mark "…pe…=…পে…"
python -I -X utf8 -B 4-SYSTEM/Skills/translation-pipeline/scripts/termbase_adherence.py AI_translation/pali/pi-N-keywords-by-reference-pali-plain.md <termbase> <bengali_split_dir>
```
Equal block IDs and line counts, the same count of «…পে…», other «…», dashes and «[» per line, NFC, and no termbase misses left unexplained.

## Words approved for all seven books (2026-12-24)

These replace any older word above. The full list with reasons is `bn-all7/decisions-bengali-all7.md` (sections A, B, S and C applied, D kept).

- kaṅkhā সংশয়; aññāṇa অজ্ঞতা; paṇīta উত্তম; pahīna পরিত্যক্ত; upapatti পুনর্জন্ম; viveka নির্জনতা; sakkāra সমাদর; sampajāna সম্প্রজ্ঞানী; vineyya দূর করে
- ācaya / apacaya সঞ্চয় / ক্ষয়; ācayagāmī সঞ্চয়গামী, apacayagāmī ক্ষয়গামী
- samāpanna (সমাপত্তিতে) প্রবিষ্ট; samaṅgī -সমন্বিত (ব্যক্তি)
- sārammaṇa / anārammaṇa সালম্বন / অনালম্বন; appītika প্রীতিহীন
- ekavokāra, catuvokāra, pañcavokāra এক-স্কন্ধ, চার-স্কন্ধ, পাঁচ-স্কন্ধ; nevasaññānāsaññā নৈবসংজ্ঞা-নাসংজ্ঞা; ākiñcañña আকিঞ্চন্য
- sāmisa / nirāmisa ভোগ-আশ্রিত / ভোগ-অনাশ্রিত; āmisapaṭisanthāra বস্তুগত আপ্যায়ন
- viññeyya «দ্বারা জ্ঞাতব্য»; na vattabba «বলা যায় না – … বলেও, … বলেও»; antavā / anantavā সসীম / অসীম
- sevanā: with a person সঙ্গ, a path অনুসরণ, a dwelling ব্যবহার; musāvāda মিথ্যাবাক্য; pharusa কর্কশ; samphappalāpa বৃথা প্রলাপ
- manoviññāṇa মনো-বিজ্ঞান, manoviññāṇadhātu মনো-বিজ্ঞানধাতু; «সঙ্গে», not «সাথে»
