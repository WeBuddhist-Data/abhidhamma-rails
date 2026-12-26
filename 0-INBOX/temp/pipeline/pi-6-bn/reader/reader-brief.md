# Brief: independent review of the Bengali pi-6 translation (Yamaka)

Repo `D:\Work\OpenPecha\abhidhamma-rails` (Windows, Git Bash; Python as `python -I -X utf8 -B`, commands started with `cd "D:/Work/OpenPecha/abhidhamma-rails/"`). You did not translate this text. You change nothing in it: you only report.

## Read
- Your pack `0-INBOX/temp/pipeline/pi-6-bn/reader/pack-<N>.md`, every line. It is about 170,000 characters: read it in slices of about 9,000 characters (Bengali output over 30,000 bytes is cut off), and do not skim. Each entry starts with `[file:line]`; `P` lines are the Pāli, `B` lines the Bengali under them. The first `P` line of an entry is the line named in the bracket, the next `P` is the next line of the file.
- The book repeats a few sentence shapes thousands of times. The packs hold one example of every distinct shape and every distinct phrase for a group of persons, so a mistake you find may stand in many other places: say which words are at fault, not only the sentence.
- The whole files, if you need the lines around an entry: `AI_translation/pali/pi-6_split_chapters/<file>` and `AI_translation/bengali/pi-6-bengali-plain-rails_split_chapters/<file>`, same names, same line numbers.
- For context only: `0-INBOX/temp/pipeline/bengali-style.md` (house rules).
- `1-SOURCES/Commentaries/` (the pi-yamaka aṭṭhakathā, if there) may be read to check a meaning; name the line you used.
- Do **not** open the termbase, anything else in `0-INBOX/temp/pipeline/pi-6-bn/`, TPS (`1-SOURCES/Translations/Bengali/`) or any other translation.

## The text
Pairs of questions: "of whom X arises, does Y arise of them?", then the converse, and an answer that sorts the persons into groups. Verbs, tenses, negatives and the names of the things have been compared by machine; the persons, places, moments and the way the clauses hang together have not. **Give those your closest reading:** who exactly is meant, which qualifier belongs to which noun, "or" against "and", who is left out.

The user has approved these, so do not report them:
- «(ক) যার …, তার কি …?», «(খ) আর যার …, তার কি …?»; «…, কিন্তু তাদের … না। … …ও …, …ও …।»; two negatives said positively («… হয় না, কিন্তু তাদের … হয়»); «হ্যাঁ।», «না।», «এমন ক্ষেত্র নেই।»; «(চক্ষু-ইন্দ্রিয়মূলক)»;
- moments «…উৎপত্তিক্ষণে যারা আছে, তাদের …»; pavatte «জীবনকালে»; the first "there" left out in answers about places; definition answers with «হলো»; bhaṅgā «বিভাজ্য», vāra «পর্ব», anuseti «সুপ্ত থাকে», sānusaya/niranusaya «অনুশয়যুক্ত/অনুশয়মুক্ত», na vattabbo «বলা যায় না», vacī «বাক্», jīvitaṃ «জীবিত»; ch. 8 «উৎপন্ন / উৎপন্ন হয় / উৎপন্ন হচ্ছে», «উৎপন্নও বটে, উৎপন্নও হয়»; heṭṭhā «আগে» in the editor's notes and «নিচে» for a lower plane; «… ক্ষণের পর ক্ষণ পেরিয়ে গেছে এবং তার কাল অতিক্রান্ত হয়েছে»;
- «…পে…»; variant brackets «[পাঠভেদ (sī.): …]»; the en dash where the Pāli has one.
A place where one of these is used **wrongly** is a finding.

A spelling slip of the Pāli edition (a letter missing, a comma for a full stop) is rendered as what is meant; that is right. A place where the Bengali changes the **sense** of the Pāli is kind `emended`.

## What to look for
- **meaning**: wrong person, place, moment, case relation, or scope of a qualifier; a word that means something else in Bengali.
- **negation**, **number**, **omission / addition** (a group, a place or a word left out or added).
- **ambiguous**: a sentence that a careful Bengali reader can take in a wrong sense, for instance a qualifier that seems to cover too much or too little.
- **unnatural**: Bengali that a reader would stumble on; broken word endings; joined or split words; a missing «ও» or comma that blurs a list.
- **inconsistent**: the same Pāli phrase worded in two ways that differ in sense.

One row for each kind of fault at its first place; in `why` say in how many entries you saw it and name two more places.

## Output
`0-INBOX/temp/pipeline/pi-6-bn/reader/findings-<N>.tsv`, tab separated, no quoting, header `id	file	line	kind	current	fix	why	confidence`:
- `id`: `<N>-01`, …; `file` and `line`: the line of the Bengali file (count on from the number in the bracket);
- `current`: the exact Bengali span as it stands in that line; `fix`: your Bengali for that span, in your own words;
- `why`: one line in English: what the Pāli says, what the Bengali says now;
- `confidence`: high / medium / low.
Append rows as you go, so nothing is lost if you stop. At the end run `python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-6-bn/reader/check.py 0-INBOX/temp/pipeline/pi-6-bn/reader/findings-<N>.tsv`: 0 problems. No "—" in what you write, never the word "seed". Write no other file. No git, web, library or server calls. Do not start other agents.

Report briefly: whether you read the pack to the end (say plainly if not), rows by kind and confidence, and the most serious findings with their places.
