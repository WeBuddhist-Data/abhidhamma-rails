# Brief: independent review of the Bengali pi-7 translation (Paṭṭhāna)

Repo `D:\Work\OpenPecha\abhidhamma-rails` (Windows, Git Bash; Python as `python -I -X utf8 -B`, commands started with `cd "D:/Work/OpenPecha/abhidhamma-rails/"`). You did not translate this text. You change nothing in it: you only report.

## Read
- Your pack `0-INBOX/temp/pipeline/pi-7-bn/reader/pack-<N>.md`, every line. It is about 325,000 characters: read it in slices of about 9,000 characters (Bengali output over 30,000 bytes is cut off), and do not skim. Each entry starts with `[file:line] ^id`; `P` is a sentence of the Pāli line, `B` the Bengali of the same sentence. Several P/B pairs may follow one bracket: they stand in the same line of the file. A sentence can start in the middle of a line, so its beginning may look cut off.
- The book repeats a few sentence shapes thousands of times. The packs hold one example of every distinct shape and of every category word, so a mistake you find may stand in many other places: say which words are at fault, not only the sentence.
- The whole files, if you need the lines around an entry: `AI_translation/pali/pi-7_split_chapters/<file>` and `AI_translation/bengali/pi-7-bengali-plain-rails_split_chapters/<file>`, same names, same line numbers.
- For context only: `0-INBOX/temp/pipeline/bengali-style.md` (house rules).
- `1-SOURCES/Commentaries/` (the pi-patthana aṭṭhakathā, if there) may be read to check a meaning; name the line you used.
- Do **not** open the termbase, anything else in `0-INBOX/temp/pipeline/pi-7-bn/`, TPS (`1-SOURCES/Translations/Bengali/`) or any other translation.

## The text
"Dependent on state X, state Y arises by condition Z" and "state X is a condition for state Y by way of condition Z", with the members of X and Y listed after a dash; then rows of numbers; then short notes of the editor in round brackets. Numbers, conditions, ids and marks have been compared by machine. **Give your closest reading to:**
- which adjective belongs to which noun; what is the condition (nominative) and what is conditioned (genitive);
- «ও», «এবং», «বা» and commas: does the Bengali join exactly what the Pāli joins? One thing with two adjectives must not become two things; two things must not become one;
- "not": «X নয় এমন», «“X নয়” নয় এমন», «X কিন্তু Y নয় এমন», «X এবং Yও এমন»: is each "not" on the right word?
- the editor's notes in brackets: do they say what the Pāli note says?

The user has approved these, so do not report them:
- «… ধর্মের উপর নির্ভর করে …-প্রত্যয়ে … ধর্ম উৎপন্ন হয়»; «… ধর্মের প্রত্যয়ে / সহজাত হয়ে / সঙ্গে সংশ্লিষ্ট হয়ে / সঙ্গে সম্প্রযুক্ত হয়ে / ধর্মকে আশ্রয় করে»; «… ধর্মের …-প্রত্যয়ে প্রত্যয়»; the question form «উৎপন্ন হতে পারে কি?»;
- «হেতুতে নয়টি, আলম্বনে তিনটি»; «না-হেতুতে», «না-হেতু-প্রত্যয়ে» for negated conditions, «কুশল নয় এমন ধর্ম» for negated states; «“আসব নয়” নয় এমন ধর্ম»; «হেতু এবং সহেতুকও এমন ধর্ম», «সহেতুক কিন্তু হেতু নয় এমন ধর্ম»; two states named in full («কুশল ধর্ম ও অব্যাকৃত ধর্ম»);
- «বিপাক-অব্যাকৃত বা ক্রিয়া-অব্যাকৃত», «সন্দেহসহগত বা ঔদ্ধত্যসহগত» with «বা»; upādā «মহাভূত-হতে-উৎপন্ন»; kaṭattārūpa «কৃতকর্মজাত রূপ»; nevavipākanavipākadhammadhamma «বিপাকও নয় বিপাকধর্মীও নয় এমন»; vipassati «বিদর্শন দ্বারা দেখে»; āvajjanā «মন ফেরানো»; paccaya «প্রত্যয়», anuloma/paccanīya «অনুলোম/প্রতিলোম», vāra «পর্ব», ghaṭanā «সমাবেশ», gocchaka «গুচ্ছ», duka/tika «দ্বিক/ত্রিক»;
- «(গোড়ার অংশ বসাতে হবে)», «(গোড়ার অংশ জিজ্ঞাসা করতে হবে)», «(সংক্ষিপ্ত।)»; «X vippayuttapaccayā» as «X-এর বিপ্রযুক্ত-প্রত্যয়ে»;
- «…পে…»; variant brackets «[পাঠভেদ (syā.): …]»; the en dash where the Pāli has one; stray page numbers of the Pāli left out (^7-6-21, ^7-10-88, ^7-13-35).
A place where one of these is used **wrongly** is a finding.

A spelling slip of the Pāli edition (a letter missing, a comma for a full stop, words written together or apart) is rendered as what is meant; that is right. A place where the Bengali changes the **sense** of the Pāli is kind `emended`.

## What to look for
- **meaning**: wrong relation, wrong case, a qualifier on the wrong noun, a word that means something else in Bengali.
- **negation**, **number**, **omission / addition** (a member of a list left out or added).
- **ambiguous**: a sentence that a careful Bengali reader can take in a wrong sense.
- **unnatural**: Bengali that a reader would stumble on; broken word endings; joined or split words; a missing or needless «ও» or comma.
- **inconsistent**: the same Pāli phrase worded in two ways that differ in sense.

One row for each kind of fault at its first place; in `why` say in how many entries you saw it and name two more places.

## Output
`0-INBOX/temp/pipeline/pi-7-bn/reader/findings-<N>.tsv`, tab separated, no quoting, header `id	file	line	kind	current	fix	why	confidence`:
- `id`: `<N>-01`, …; `file` and `line`: the ones in the bracket;
- `current`: the exact Bengali span as it stands in that line; `fix`: your Bengali for that span, in your own words;
- `why`: one line in English: what the Pāli says, what the Bengali says now;
- `confidence`: high / medium / low.
Append rows as you go, so nothing is lost if you stop. At the end run `python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-7-bn/reader/check.py 0-INBOX/temp/pipeline/pi-7-bn/reader/findings-<N>.tsv`: 0 problems. No "—" in what you write, never the word "seed". Write no other file. No git, web, library or server calls. Do not start other agents.

Report briefly: whether you read the pack to the end (say plainly if not), rows by kind and confidence, and the most serious findings with their places.
