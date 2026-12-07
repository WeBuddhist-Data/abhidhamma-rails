# Layer 2: named compounds that the official translation writes as one
# standard term. (Pāli key stem, official Burmese term)
T = [
    # aggregates
    ("rūpakkhandh", "ရူပက္ခန္ဓာ"), ("vedanākkhandh", "ဝေဒနာက္ခန္ဓာ"), ("saññākkhandh", "သညာက္ခန္ဓာ"),
    ("saṅkhārakkhandh", "သင်္ခါရက္ခန္ဓာ"), ("viññāṇakkhandh", "ဝိညာဏက္ခန္ဓာ"),
    # sense bases
    ("cakkhāyatan", "စက္ခာယတန"), ("sotāyatan", "သောတာယတန"), ("ghānāyatan", "ဃာနာယတန"),
    ("jivhāyatan", "ဇိဝှါယတန"), ("kāyāyatan", "ကာယာယတန"), ("manāyatan", "မနာယတန"),
    ("rūpāyatan", "ရူပါယတန"), ("saddāyatan", "သဒ္ဒါယတန"), ("gandhāyatan", "ဂန္ဓာယတန"),
    ("rasāyatan", "ရသာယတန"), ("phoṭṭhabbāyatan", "ဖောဋ္ဌဗ္ဗာယတန"), ("dhammāyatan", "ဓမ္မာယတန"),
    # elements
    ("cakkhuviññāṇadhāt", "စက္ခုဝိညာဏဓာတ်"), ("sotaviññāṇadhāt", "သောတဝိညာဏဓာတ်"),
    ("ghānaviññāṇadhāt", "ဃာနဝိညာဏဓာတ်"), ("jivhāviññāṇadhāt", "ဇိဝှါဝိညာဏဓာတ်"),
    ("kāyaviññāṇadhāt", "ကာယဝိညာဏဓာတ်"), ("manoviññāṇadhāt", "မနောဝိညာဏဓာတ်"),
    ("cakkhudhāt", "စက္ခုဓာတ်"), ("sotadhāt", "သောတဓာတ်"), ("ghānadhāt", "ဃာနဓာတ်"),
    ("jivhādhāt", "ဇိဝှါဓာတ်"), ("kāyadhāt", "ကာယဓာတ်"), ("manodhāt", "မနောဓာတ်"),
    ("rūpadhāt", "ရူပဓာတ်"), ("saddadhāt", "သဒ္ဒဓာတ်"), ("gandhadhāt", "ဂန္ဓဓာတ်"),
    ("rasadhāt", "ရသဓာတ်"), ("phoṭṭhabbadhāt", "ဖောဋ္ဌဗ္ဗဓာတ်"), ("dhammadhāt", "ဓမ္မဓာတ်"),
    ("kāmadhāt", "ကာမဓာတ်"), ("arūpadhāt", "အရူပဓာတ်"), ("ākāsadhāt", "အာကာသဓာတ်"),
    ("viññāṇadhāt", "ဝိညာဏဓာတ်"), ("asaṅkhatadhāt", "အသင်္ခတဓာတ်"),
    # consciousness and contact
    ("cakkhuviññāṇ", "စက္ခုဝိညာဏ်"), ("sotaviññāṇ", "သောတဝိညာဏ်"), ("ghānaviññāṇ", "ဃာနဝိညာဏ်"),
    ("jivhāviññāṇ", "ဇိဝှါဝိညာဏ်"), ("kāyaviññāṇ", "ကာယဝိညာဏ်"), ("manoviññāṇ", "မနောဝိညာဏ်"),
    ("cakkhusamphass", "စက္ခုသမ္ဖဿ"), ("sotasamphass", "သောတသမ္ဖဿ"), ("ghānasamphass", "ဃာနသမ္ဖဿ"),
    ("jivhāsamphass", "ဇိဝှါသမ္ဖဿ"), ("kāyasamphass", "ကာယသမ္ဖဿ"), ("manosamphass", "မနောသမ္ဖဿ"),
    # faculties
    ("cakkhundriy", "စက္ခုန္ဒြေ"), ("sotindriy", "သောတိန္ဒြေ"), ("ghānindriy", "ဃာနိန္ဒြေ"),
    ("jivhindriy", "ဇိဝှိန္ဒြေ"), ("kāyindriy", "ကာယိန္ဒြေ"), ("manindriy", "မနိန္ဒြေ"),
    ("itthindriy", "ဣတ္ထိန္ဒြေ"), ("purisindriy", "ပုရိသိန္ဒြေ"), ("jīvitindriy", "ဇီဝိတိန္ဒြေ"),
    ("sukhindriy", "သုခိန္ဒြေ"), ("dukkhindriy", "ဒုက္ခိန္ဒြေ"), ("somanassindriy", "သောမနဿိန္ဒြေ"),
    ("domanassindriy", "ဒေါမနဿိန္ဒြေ"), ("upekkhindriy", "ဥပေက္ခိန္ဒြေ"), ("saddhindriy", "သဒ္ဓိန္ဒြေ"),
    ("vīriyindriy", "ဝီရိယိန္ဒြေ"), ("satindriy", "သတိန္ဒြေ"), ("samādhindriy", "သမာဓိန္ဒြေ"),
    ("paññindriy", "ပညိန္ဒြေ"), ("anaññātaññassāmītindriy", "အနညာတညဿာမီတိန္ဒြေ"),
    ("aññindriy", "အညိန္ဒြေ"), ("aññātāvindriy", "အညာတာဝိန္ဒြေ"),
    # powers
    ("saddhābal", "သဒ္ဓါဗိုလ်"), ("vīriyabal", "ဝီရိယဗိုလ်"), ("satibal", "သတိဗိုလ်"),
    ("samādhibal", "သမာဓိဗိုလ်"), ("paññābal", "ပညာဗိုလ်"), ("hiribal", "ဟိရီဗိုလ်"),
    ("ottappabal", "ဩတ္တပ္ပဗိုလ်"), ("ahirikabal", "အဟိရိကဗိုလ်"), ("anottappabal", "အနောတ္တပ္ပဗိုလ်"),
    # enlightenment factors
    ("satisambojjhaṅg", "သတိသမ္ဗောဇ္ဈင်"), ("dhammavicayasambojjhaṅg", "ဓမ္မဝိစယသမ္ဗောဇ္ဈင်"),
    ("vīriyasambojjhaṅg", "ဝီရိယသမ္ဗောဇ္ဈင်"), ("pītisambojjhaṅg", "ပီတိသမ္ဗောဇ္ဈင်"),
    ("passaddhisambojjhaṅg", "ပဿဒ္ဓိသမ္ဗောဇ္ဈင်"), ("samādhisambojjhaṅg", "သမာဓိသမ္ဗောဇ္ဈင်"),
    ("upekkhāsambojjhaṅg", "ဥပေက္ခာသမ္ဗောဇ္ဈင်"),
    # path factors
    ("sammādiṭṭh", "သမ္မာဒိဋ္ဌိ"), ("sammāsaṅkapp", "သမ္မာသင်္ကပ္ပ"), ("sammāvāc", "သမ္မာဝါစာ"),
    ("sammākammant", "သမ္မာကမ္မန္တ"), ("sammāājīv", "သမ္မာအာဇီဝ"), ("sammāvāyām", "သမ္မာဝါယာမ"),
    ("sammāsat", "သမ္မာသတိ"), ("sammāsamādh", "သမ္မာသမာဓိ"),
    ("micchādiṭṭh", "မိစ္ဆာဒိဋ္ဌိ"), ("micchāsaṅkapp", "မိစ္ဆာသင်္ကပ္ပ"),
    ("micchāvāyām", "မိစ္ဆာဝါယာမ"), ("micchāsamādh", "မိစ္ဆာသမာဓိ"),
    # truths
    ("dukkhasacc", "ဒုက္ခသစ္စာ"), ("samudayasacc", "သမုဒယသစ္စာ"), ("nirodhasacc", "နိရောဓသစ္စာ"),
    ("maggasacc", "မဂ္ဂသစ္စာ"),
    # named defilements and others
    ("diṭṭhigat", "ဒိဋ္ဌိဂတ"), ("sakkāyadiṭṭh", "သက္ကာယဒိဋ္ဌိ"),
    ("arūparāg", "အရူပရာဂ", "ရုပ်မရှိသော ဘဝကို တပ်မက်သော ရာဂ"),
    ("rūparāg", "ရူပရာဂ", "သိမ်မွေ့သော ရုပ်ဘဝကို တပ်မက်သော ရာဂ"),
    ("kāmataṇh", "ကာမတဏှာ"), ("arūpataṇh", "အရူပတဏှာ"), ("rūpataṇh", "ရူပတဏှာ"),
    ("vibhavataṇh", "ဝိဘဝတဏှာ"), ("bhavataṇh", "ဘဝတဏှာ"),
    ("kāmacchand", "ကာမစ္ဆန္ဒ"), ("thinamiddh", "ထိနမိဒ္ဓ"),
    ("cittuppād", "စိတ္တုပ္ပါဒ်"), ("dibbacakkh", "ဒိဗ္ဗစက္ခု"),
    ("asaṅkhat", "အသင်္ခတ"), ("saṅkhat", "သင်္ခတ"),
    ("kabaḷīkār", "ကဗဠီကာရ"), ("upādārūp", "ဥပါဒါရုပ်"),
]
