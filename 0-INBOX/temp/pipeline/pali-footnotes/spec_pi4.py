DURCHENS = {
    # case 1: citation after the reading
    7: ('appavajjo ༼syā. | ka.༽ appasāvajjo', 'a. ni. 4.135'),
    8: ('vipañcitaññū ༼sī.༽ vipacitaññū', 'a. ni. 4.133'),
    14: ('anāgantā ༼syā. | ka.༽ anāgantvā', 'a. ni. 4.171'),
    21: ('aṭṭhapanā ༼ka.༽ āṭhapanā', 'vibha. 891'),
    23: ('usūyā usūyanā ༼ka.༽ ussuyā ussuyanā', 'vibha. 893'),
    32: ('ehambho ༼syā. | ka.༽ ehi bho', 'ma. ni. 1.440; a. ni. 3.28'),
    33: ('patitthīyati ༼syā. | ka.༽ patiṭṭhīyati', 'a. ni. 3.25'),
    38: ('nikkujjo ༼syā.༽ nikujjo', 'a. ni. 3.30'),
    39: ('tilā taṇḍulā ༼ka.༽ tilataṇḍulā', 'a. ni. 3.30'),
    41: ('saṃsandatimeva ༼syā.༽ … ceva', 'a. ni. 3.133'),
    42: ('sandhiyatimeva ༼syā.༽ … ceva', 'a. ni. 3.133'),
    43: ('sammodatimeva ༼syā.༽ … ceva', 'a. ni. 3.133'),
    44: ('Yesaṃ kho pana so ༼sabbattha༽ yesaṃ kho pana', 'a. ni. 3.100'),
    46: ('pavattinī ༼sī.༽ pavattanī', 'a. ni. 3.26'),
    48: ('pharusavāco ༼sī.༽ pharusāvāco', 'dī. ni. 3.115'),
    51: ('yuttappaṭibhāno ༼syā.༽ yuttapaṭibhāṇo', 'a. ni. 4.132'),
    52: ('āmavaṇṇi ༼syā. | ka.༽ āmavaṇṇī', 'a. ni. 4.105'),
    55: ('sakagavacaṇḍo ༼ka. | sī.༽ sagavacaṇḍo', 'a. ni. 4.108'),
    57: ('naheva kho ༼sī.༽ neva kho', 'a. ni. 4.110'),
    63: ('kaḷopimukhā ༼sī. | syā.༽ kalopimukhā', 'ma. ni. 2.7'),
    66: ('sāyatatiyakampi ༼syā. | ka.༽ sāyaṃtatiyakampi', 'ma. ni. 2.7'),
    72: ('barihisatthāyā"ti ༼sī. | syā. | ka.༽ parihiṃsatthāyāti', 'ma. ni. 2.9'),
    77: ('ārambhajā ༼ka.༽ ārabbhajā', 'a. ni. 5.142'),
    78: ('ayaṃ ༼syā. | ka.༽ ayaṃ pana', 'a. ni. 5.141'),
    79: ('santhambhati ༼sī.༽ satthambhati', 'a. ni. 5.141'),
    80: ('ussāraṇaññeva ༼sī.༽ ussādanaṃyeva ༼syā. | ka.༽ ussādanaññeva', 'a. ni. 5.141'),
    81: ('sandhāretuṃ ༼sī. | syā.༽ santānetuṃ', 'a. ni. 5.75'),
    85: ('appicchataṃyeva ༼syā.༽ appicchaṃyeva', 'a. ni. 5.181'),
    92: ('arahattaphalasacchikiriyāya ༼syā. | ka.༽ arahattāya', 'a. ni. 8.59'),
    # case 7: commentary reading
    34: ('kaṭhalāya ༼ka.༽ kathalāya', 'kathalena (aṭṭhakathā) a. ni. 3.25'),
    84: (None, 'uhasati (aṭṭhakathā) a. ni. 5.75'),
    # case 5
    45: ('paṭiggaṇhāti ༼sī.༽ patigaṇhāti', 'rūpasiddhiṭīkāya pana sameti'),
    # case 3: "so also" tails
    24: ('kakkaratā kakkariyaṃ ༼syā.༽ kakkhaḷatā kakkhaḷiyaṃ', 'evaṃ khuddakavibhaṅgadukaniddesepi'),
    89: ('dukkhassantakaro hoti ༼sī.༽ dukkhassantaṃ karoti', 'evamuparipi'),
    90: ('sādhu ༼sī. | syā.༽ sāhu', 'evaṃ tīsu ṭhānesupi'),
    # general rule (one footnote per word): remark / "see" tails
    28: ('vipariyāsaggāho ༼sabbattha༽ vipariyesaggāho', 'padasiddhi cintetabbā'),
    60: ('dalidde ༼sī.༽ daḷidde', 'passa aṅguttaranikāye'),
}
A = 'pisuṇavāco [pisuṇāvāco] hoti'
B = 'pakkavaṇṇi [pakkavaṇṇī],'
C = 'samannāgato [passa ma. ni. 2 kandarakasutte; a. ni. 1 attantapasutte ↩️ ca] vivittaṃ'
INLINE = [
    (A, 'pisuṇavāco{F} hoti'),          # case 13a
    (B, 'pakkavaṇṇi{F},'),              # case 13a
    (C, 'samannāgato{F} ↩️ vivittaṃ'),   # case 10, ↩️ moves after the marker
]
FOOT_INLINE = {A: 'pisuṇāvāco', B: 'pakkavaṇṇī',
               C: 'passa ma. ni. 2 kandarakasutte; a. ni. 1 attantapasutte ca'}
