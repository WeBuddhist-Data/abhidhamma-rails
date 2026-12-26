# pi-7 (Paṭṭhāna) Russian termbase: review

Status: **approved by the user 2026-12-24 («Yes, as recommended»): the first choice in items 1 to 10. Locked with the sha256 below.**

- Termbase: `AI_translation/russian/pi-7-pali-russian-termbase-plain.md` (2,315 keys in small letters, which cover all 3,024 of the word list; CRLF, NFC, most frequent first), sha256 `64b97bdcd4e54553b8a86e421865f2e988eabfa8ecf0fc9b9662b054ff999cab`
- Source of every rendering: `termbase-sources.tsv`; built by `build_tb.py` from `ru1.txt` to `ru4.txt`; checked by `check_tb.py`
- Sentence patterns and short forms: `short-forms.md`

## Counts

| | Keys |
|---|---|
| the same rendering as in Russian pi-1 to pi-6 | 493 |
| known, but another form or sense here | 133 |
| new | 1,689 |

Most new keys are house words joined (a category name, a condition, a section). The ones that are a real choice are items 1 to 10.

## Decisions for the user (first = proposed)

1. **The 24 conditions in the main sentence** (*hetupaccayā*, 8,231 times; ^7-2-53): **«в силу условия корня»**, "by force of the root condition". Other choice: «по условию корня», shorter, but in everyday Russian «по условию» means "under the terms". As a name: «условие корня».
2. **Negated conditions** (*nahetuyā*, *nahetupaccayā*; ^7-2-103): **«без корня», «без условия корня»**. Other choice: «не-корень» («при не-корне», «в силу условия не-корня»), closer in form, hard to read with the longer names («при не-непосредственном предшествовании»).
3. **nissaya, upanissaya, pakatūpanissaya** (2,188, 1,836 and 741 times; ^7-U1, ^7-2-423): **опора, сильная опора, естественная сильная опора**. Other choice for upanissaya: «решающая опора».
4. **atthi, natthi as names of conditions** (^7-U1): **наличие, отсутствие**; *vigata, avigata*: **исчезновение, неисчезновение**. Other choice: существование, несуществование, too close to *bhava* (существование).
5. **purejāta, pacchājāta** (3,736 and 2,346 times; ^7-U1): **предшествующее возникновение, последующее возникновение**, beside «совозникновение» of pi-5. Other choice: «предвозникновение, послевозникновение», shorter, but not Russian words.
6. **kaṭattā rūpa** (989 times; ^7-1-13), matter produced because a deed was done: **«материальная форма, порождённая совершёнными действиями»**, beside «порождённая умом». Other choice: «возникшая вследствие совершённых действий» (pi-1, ^1-1393), longer.
7. **āvajjanā** (314 times; ^7-2-406), **bhavaṅga** (78), **tadārammaṇatā** (46), three moments of the mind process: **обращение ума** (as in pi-5), **непрерывность жизни**, **сохранение того же объекта**. Other choice for bhavaṅga: «поток жизни», but «поток» is already *ogha*.
8. **ghaṭanā** (184 times; heading ^7-1-1-1-4-54-3-0), conditions counted together: **сочетание**. Other choice: «соединение», too close to «соединённый» (*saṃsaṭṭha*).
9. **Section names** (heading ^7-1-1-1-4-2-1-0 and others): paṭiccavāra **раздел о зависимости**, sahajātavāra **о совозникновении**, paccayavāra **об условии**, nissayavāra **об опоре**, saṃsaṭṭhavāra **о соединённости**, sampayuttavāra **о связанности**, pañhāvāra **раздел разбора вопросов**, vibhaṅgavāra **раздел подробного разбора**, saṅkhyāvāra **раздел подсчёта**. Triads and pairs as in pi-2: «Тройка о благом», «Пара об имеющем корни».
10. **The title Paṭṭhāna** (^7-0): **«Отношения обусловленности»**. Other choice: «Условные отношения», which a reader takes as "relative" or "hypothetical".

## Kept from pi-1 to pi-6 (for information)

- The category names are those of the pi-1 matrix: охваченный цеплянием и служащий его объектом (*upādinnupādāniya*), предопределённо ведущий к ложному (*micchattaniyata*), сопряжённый с борьбой / свободный от борьбы (*saraṇa / araṇa*), относящийся к внутреннему (*ajjhattika*) beside внутренний (*ajjhatta*), познаваемый тем или иным видом сознания (*kenaci viññeyya*).
- anuloma, paccanīya of the questions: утвердительная, отрицательная форма (pi-6). As a moment of the mind (*anulomaṃ gotrabhussa*): приспособление; gotrabhu: смена рода; vodāna: очищение (pi-2, pi-5).
- «условие по типу корня», «сделать главным» (*garuṃ katvā*), āsevana повторение, anantara непосредственное предшествование, samanantara непосредственная смежность: pi-5, ^5-711 to ^5-717.

## Same word as before, other form or sense

| Pāli | pi-7 | Before | Why |
|---|---|---|---|
| vatthu | телесная основа | основа (pi-5) | here always the bodily seat of the mind; plain «основа» is also *mūlaka* |
| parikamma | подготовка | растирание (pi-5) | the preparation for a meditative state (^7-2-423), not a massage |
| anuloma | утвердительный | прямой порядок (pi-5) | the mode of the questions, as in pi-6 |
| cāga | щедрость | отказ (pi-2) | here one of the good qualities beside faith and learning (^7-2-423) |
| micchattaniyata, sammattaniyata | предопределённо ведущий к ложному / к правильному | определившийся в сторону … (pi-5) | the pi-1 matrix name |
| nissāya | опираясь на | в зависимости от (pi-1) | must differ from *paṭicca* (^7-2-329) |

The remaining changes are only number, case or part of speech; see the source file, rows marked CHANGED.
