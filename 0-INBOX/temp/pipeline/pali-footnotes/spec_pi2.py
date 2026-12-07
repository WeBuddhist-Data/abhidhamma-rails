DURCHENS = {
    # case 1: citation after the reading
    3: ('cakkhu ༼sī. | syā. | ka.༽ cakkhuṃ', 'dha. sa. 596-599'),
    45: ('odagyaṃ ༼sī.༽ odaggaṃ', 'dha. sa. 9'),
    66: ('anekadhātu nānādhātulokaṃ ༼syā.༽ anekadhātuṃ nānādhātuṃ lokaṃ', 'ma. ni. 1.148'),
    79: ('unnati unnāmo ༼syā. | ka.༽ uṇṇati uṇṇāmo', 'dha. sa. 1121'),
    85: ('aggahitattaṃ ༼sī. | ka.༽ paggahitattaṃ', 'dha. sa. 1127'),
    89: ('visaṭā ༼sī. | ka.༽ visadā', 'dha. sa. 1141'),
    94: ('katame tayo kiñcanā ༼?༽ katamāni tīṇi kiñcanāni', 'dī. ni. 3.305'),
    100: ('codiyamāno ༼sī. | syā.༽ codiyamāno', 'a. ni. 8.14'),
    101: ('codakaṃyeva ༼syā.༽ codakasseva', 'a. ni. 8.14'),
    102: ('sāpattikova ༼ka.༽ āpattikova', 'a. ni. 8.14'),
    112: ('appaṃ vā bhiyyo ༼syā. | ka.༽ appaṃ vā bhiyyo vā', 'dī. ni. 2.7'),
    113: ('rattindivo ༼ka.༽ rattidivo', 'a. ni. 3.71'),
    # case 3: evamuparipi
    9: ('pathavīdhātu ༼sī. | syā.༽ paṭhavīdhātu', 'evamuparipi'),
    23: ('veramaṇī ༼ka.༽ veramaṇi', 'evamuparipi'),
    40: ('uṭṭhapeti samuṭṭhapeti ༼syā.༽ uṭṭhāpeti samuṭṭhāpeti', 'evamuparipi'),
    55: ('gaṇanānupubbatā ༼syā.༽ gaṇanānupubbato', 'evamuparipi'),
    60: ('paṭibhānapaṭisambhidā ༼syā.༽ paṭibhāṇapaṭisambhidā', 'evamuparipi'),
    68: ('abbhaññaṃsu ༼syā.༽ abbhaññiṃsu', 'evamuparipi'),
    # case 4
    71: ('tiracchānayonigāmī"ti ༼syā.༽ tiracchānagāminīti', 'evamuparipi. aṭṭhakathā oloketabbā'),
    # case 5
    61: ('āsavo ༼sī.༽ āsavā', 'dhātuvibhaṅge pana pāṭhanānattaṃ natthi'),
    62: ('āsavo ༼sī.༽ āsavā', 'dhātuvibhaṅge pana pāṭhanānattaṃ natthi'),
    # "see the Dīghanikāya" tails (one footnote per word)
    64: ('pariye ༼sabbattha༽ paricce', 'passa dīghanikāye'),
    65: ('sammutiñāṇaṃ ༼syā.༽ sammatiñāṇaṃ', 'passa dīghanikāye'),
    # case 8
    96: ('Ūmibhayaṃ, kumbhīlabhayaṃ ༼?༽ kumbhīrabhayaṃ, kumbhīḷabhayaṃ', 'kumbha + īra + a = bhaya'),
    # cases 2 + 7: grammar witness, no edition reading left
    99: (None, 'gilānavuṭṭhito (saddanībhi) a. ni. 6.16 pāḷiyā ṭīkā passitabbā'),
}
A = '"nevasaññīnāsaññī"ti [ayaṃ pāṭho mātikāyaṃ natthi, niddese pana sabbapotthakesu dissati].'
B = '( ) [(tattha katamā bhavataṇhā)] Rūpadhātu'
INLINE = [
    (A, '"nevasaññīnāsaññī"ti{F}.'),          # case 11
    (B, '( ){F} Rūpadhātu'),                  # case 15
]
FOOT_INLINE = {
    A: 'ayaṃ pāṭho mātikāyaṃ natthi, niddese pana sabbapotthakesu dissati',
    B: '(tattha katamā bhavataṇhā)',
}
