"""examples.py: 12 before/after windows (backup-mr-plain → final chapters), with the Pāli, into examples.txt."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
B = {i: c for _, bl, _ in load(SRC) for i, c in bl}
A = {i: c for _, bl, _ in load(OUT) for i, c in bl}
P = pali_raw()
EX = [("1-1", "Katame dhammā kusalā", 0, 420, "kusala, dhamma (f→m), kāmāvacara, citta, ārammaṇa, phoṭṭhabba / phassa; first-use brackets"),
      ("1-5", "Katamā tasmiṃ samaye cetanā", 0, 400, "cetanā (m→f: कोणती / जी / असणारी), viññāṇa as «मनाद्वारे होणारे विज्ञान», sañcetanā"),
      ("1-6", "Katamaṃ tasmiṃ samaye cittaṃ", 0, 400, "citta / mano split (चित्त, मन, मानस … मन), manāyatana, manindriya, viññāṇakkhandha, dhātu (m)"),
      ("1-11", "Katamā tasmiṃ samaye cittassekaggatā", 0, 400, "ekaggatā / samādhi split (चित्ताची एकाग्रता; समाधी-इन्द्रिय, समाधीचे बळ, सम्यक समाधी), samatha"),
      ("1-58", "Ime tasmiṃ samaye", 0, 420, "plural n इन्द्रिये, धातू (m) with «धम्मांचा धातू असतो», hetu footnote"),
      ("1-381", "Katamā tasmiṃ samaye micchādiṭṭhi", 0, 420, "micchā → मिथ्या, parāmāsa → परामर्श (with bracket and footnote), saṃyojana"),
      ("1-583", "Katame dhammā abyākatā", 0, 420, "abyākata footnote; the genitive «कुशल व अकुशल धम्मांचे … विपाक» kept; kiriya"),
      ("1-967", "Katamaṃ taṃ rūpaṃ pathavīdhātu", 0, 420, "meaning fix: upādiṇṇa «ग्रहण केलेले», bahiddhā «बाहेर»; dhātu (m)"),
      ("1-1007", "Tattha katamā sakkāyadiṭṭhi", 0, 420, "meaning fix: assutavā «उपदेशाशी अनोळखी», puthujjana (m) agreement, the four modes"),
      ("1-1019", "Katame dhammā neva dassanena", 0, 520, "meaning fix: pahātabbahetukā «… हेतूंपासूनही रहित»; «उरलेले … न मोडणारे … धम्म»"),
      ("1-1343", "Tattha katamā paṭiccasamuppādakusalatā", 0, 520, "paccaya «X-च्या प्रत्ययाने», paṭiccasamuppāda, dukkhakkhandha «दुःखाच्या पुंजाची»"),
      ("1-1409", "Katame dhammā bhāvanāya", 0, 520, "siyā «काही बाबतींत», the siyā chain for धम्म (m pl), pahātabbahetukā")]
with open(HERE / "examples.txt", "w", encoding="utf-8") as f:
    for n, (i, _, a, b, why) in enumerate(EX, 1):
        f.write(f"## {n}. ^{i}: {why}\n\nPāli:   {P[i][:b]}\n\nbefore: {PB.IDRE.sub('', B[i]).strip()[:b]}\n\nafter:  {PB.IDRE.sub('', A[i]).strip()[:b+60]}\n\n")
print(open(HERE / "examples.txt", encoding="utf-8").read()[:3000])
