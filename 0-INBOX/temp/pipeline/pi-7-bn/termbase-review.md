# pi-7 (Paṭṭhāna) Bengali termbase: review

Status: **approved by the user 2026-12-24 («Yes, as recommended»): the first choice in items 1 to 9. Locked with the sha256 below.**

- Termbase: `AI_translation/bengali/pi-7-pali-bengali-termbase-plain.md` (2,315 keys in small letters, which cover all 3,024 of the word list; CRLF, NFC, most frequent first), sha256 `151148a86898b2978e75cbff38df0cf2e77bf889b6d9f4bfb8468c60e41172f4`
- Source of every rendering: `0-INBOX/temp/pipeline/pi-7-bn/termbase-sources.tsv`; built by `work/build_tb.py`
- Sentence patterns and short forms: `0-INBOX/temp/pipeline/pi-7-bn/short-forms.md`

## Counts

| | Keys |
|---|---|
| the same rendering as in Bengali pi-1 to pi-6 | 556 |
| known, but another form or sense here | 45 |
| new | 1,714 |

Most new keys are house words joined (a category name, a condition, a section). The ones that are a real choice are items 1 to 9.

## Decisions for the user (first = proposed)

1. **nissaya** (about 2,050 times; ^7-U1): **আশ্রয়**, "support", so «আশ্রয়-প্রত্যয়», beside «আশ্রয় করে» for *nissāya*. Other choice: নিশ্রয় (TPS), a word a new reader does not know.
2. **upanissaya** (about 4,900 times; ^7-U1): **প্রবল-আশ্রয়**, "strong support". Other choice: উপনিশ্রয় (TPS). *pakatūpanissaya* (741) is then **স্বাভাবিক প্রবল-আশ্রয়**.
3. **atthi, natthi as names of conditions** (about 3,250 times; ^7-U1): **উপস্থিতি, অনুপস্থিতি**, "presence, absence". Other choice: অস্তি, নাস্তি (TPS). As verbs they stay আছে, নেই. *vigata, avigata* stay বিগত, অবিগত.
4. **pacchājāta** (about 2,350 times; ^7-U1): **পশ্চাৎজাত**, beside পূর্বজাত. Other choice: পশ্চাজ্জাত (TPS), the correct Sanskrit joining but hard to read.
5. **ghaṭanā** (166 times; heading ^7-1-1-1-4-54-3-0): conditions counted together: **সমাবেশ**, the schoolbook word for "combination". Other choice: ঘটনা (TPS), which every reader takes as "event".
6. **vicikicchāsahagata** (774 times; ^7-2-86): **সন্দেহসহগত**, because it stands beside ঔদ্ধত্যসহগত in the same line. Other choice: সন্দেহযুক্ত, as in pi-1.
7. **āvajjanā** (314 times; ^7-2-406): the moment when the mind turns to an object: **মন ফেরানো**, the pi-5 word for *āvaṭṭanā*. Other choice: আবর্জন (TPS), which looks like আবর্জনা, "rubbish".
8. **kaṭattā rūpa** (989 times; ^7-1-13), matter produced because a deed was done: **কৃতকর্মজাত রূপ**. Other choice: কৃতত্ব-রূপ, word for word, but not understandable.
9. **paṭiccavāra** (932 times; ^7-2-233): the section built on *paṭicca*: **নির্ভরতা পর্ব**, beside «নির্ভর করে». Other choice: প্রতীত্যবার (TPS).

## Kept from pi-1 to pi-6 (for information)

- The category names are those of the pi-1 matrix: সামান্য (paritta), আচয়গামী, গৃহীত-উপাদানীয়, মহাভূত-হতে-উৎপন্ন (upādā), দ্বন্দ্বযুক্ত / দ্বন্দ্বহীন, কোনো কিছুর দ্বারা জ্ঞাতব্য (kenaci viññeyya, 251 times).
- Pair groups: ক্ষুদ্র অন্তর দ্বিক, মহা অন্তর দ্বিক, সমাপনী দ্বিক, হেতু-গুচ্ছ. Sections: পর্ব. paccanīya: প্রতিলোম.
- āsevana: অনুশীলন (pi-5). vodāna: পবিত্রতা (pi-2, pi-5), here the mind-moment before a higher path (254 times).
- The title keeps its Pāli name, as pi-5 and pi-6 do: পট্ঠানপালি.

## Same word as before, other form or sense

| Pāli | pi-7 | Before | Why |
|---|---|---|---|
| parikamma (140) | পরিকর্ম | মালিশ (pi-5) | here the preparation for a meditative state (^7-2-423), not a massage |
| saraṇa | দ্বন্দ্বযুক্ত | শরণ (pi-5) | here the matrix word, not "refuge" |
| bāhira | বাহ্যিক | বাইরের লোক (pi-5) | here a category, not "outsider" |
| āhāra | আহার | উচ্চারণ | here the condition |
| paṇīta | প্রণীত | উত্তম (pi-5) | the pi-1 matrix name |
| domanassasahagata | দৌর্মনস্যসহগত | দৌর্মনস্য-সহগত | written like the other -সহগত words |
| āhāre, indriye, magge, jhāne, vigate … | আহারে, ইন্দ্রিয়ে … | আহার, ইন্দ্রিয় … | "in" the condition, in the counts |
| ekādasa, terasa, sattarasa … | এগারোটি, তেরোটি … | এগারো, তেরো … | counts of answers (short forms, B5) |

The remaining changes are only another case ending; see the source file, rows marked CHANGED.
