DURCHENS = {
    # case 3: evamuparipi
    16: ('Ācayagāmī ༼sī. | syā.༽ ācayagāmi', 'evamuparipi'),
    20: ('Ākāsānañcāyatanaṃ ༼syā.༽ ākāsānañcāyatanakiriyaṃ', 'evamuparipi tīsu ṭhānesu'),
    # case 4
    19: ('tasseva ༼?༽ nevasaññānāsaññāyatanassa', 'aññesu tikesu oloketabbaṃ'),
}
A = ('nakusalaṃ {ito paṭṭhāya yāva ajjhattārammaṇattikā sabbapotthakesu akusalābyākatapadāni na dissanti, '
     '↩️ vedanāttika sanidassanattikesu viya nanu tehipi bhavitabbaṃ} dhammaṃ')
B = 'hetupaccayā.) {ayaṃ saṅkhyā vicāretabbā, nalokiyanalokuttaradhammo nāma natthi} (3)'
C1 = 'hetuyā aṭṭhārasa {hetuyā aṭṭha?}.'
C2 = 'hetuyā terasa {hetuyā aṭṭha?}.'
C3 = 'hetuyā dasa {hetuyā aṭṭha?}.'
INLINE = [
    (A, 'nakusalaṃ{F} ↩️ dhammaṃ'),       # case 11, ↩️ moves after the marker
    (B, 'hetupaccayā.){F} (3)'),          # case 11, ^7-64-14
    (C1, 'hetuyā aṭṭhārasa{F}.'),         # case 13b, ^7-66-73
    (C2, 'hetuyā terasa{F}.'),            # case 13b, ^7-66-82
    (C3, 'hetuyā dasa{F}.'),              # case 13b, ^7-69-24
]
FOOT_INLINE = {
    A: 'ito paṭṭhāya yāva ajjhattārammaṇattikā sabbapotthakesu akusalābyākatapadāni na dissanti, '
       'vedanāttika sanidassanattikesu viya nanu tehipi bhavitabbaṃ',
    B: 'ayaṃ saṅkhyā vicāretabbā, nalokiyanalokuttaradhammo nāma natthi',
    C1: 'hetuyā aṭṭha?', C2: 'hetuyā aṭṭha?', C3: 'hetuyā aṭṭha?',
}
