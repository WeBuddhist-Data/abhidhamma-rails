"""Second pass of the approved standard terms: pi-2 termbase decisions (2026-12-05).

Each key (headword|sense index) gets the new term: changed in place in the decisions file that already holds it (stamp
«standard terms second pass 2026-12-05» appended to the reason), else added to decisions-standard.tsv. The decision
files are copied once to backup-pre-second-pass/termbase/ and every run starts from that copy (rerunnable).
Then: python -I -X utf8 -B ../../termbase_assemble.py 2 vietnamese vi-ai plain
Log: second-pass-tb.tsv (key, file, old, new).
"""
import os, glob, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.join(HERE, "..", "termbase")
BAK = os.path.join(HERE, "backup-pre-second-pass", "termbase")
STAMP = "standard terms second pass 2026-12-05"

NEW = {
    # manasikāra «tác ý»
    "manasikāro|0": "tác ý", "ayoniso manasikāro|0": "tác ý không khôn ngoan", "manasikāra|0": "tác ý",
    "manasikārā|0": "tác ý", "amanasikārā|0": "không tác ý", "saññāmanasikārā|0": "tưởng và tác ý",
    "kāmasahagatā saññāmanasikārā|0": "tưởng và tác ý có dục lạc câu hành",
    # anuttara / sauttara
    "sauttaro|0": "hữu thượng", "sauttarā|0": "hữu thượng", "sauttaraṃ|0": "hữu thượng",
    "sauttaraṃ vā cittaṃ|0": "hoặc … tâm hữu thượng", "sauttaraṃ citta|0": "tâm hữu thượng",
    "Sauttarā paññā|0": "tuệ hữu thượng", "anuttarā|0": "vô thượng", "anuttaraṃ|0": "vô thượng",
    "anuttaraṃ vā cittaṃ|0": "hoặc … tâm vô thượng", "anuttaraṃ citta|0": "tâm vô thượng",
    "anuttarā paññā|0": "tuệ vô thượng",
    # araṇa / saraṇa
    "saraṇo|0": "hữu tranh", "saraṇā|0": "hữu tranh", "saraṇaṃ|0": "hữu tranh", "araṇo|0": "vô tranh",
    "araṇā|0": "vô tranh", "Araṇāti|0": "vô tranh", "saccā araṇā|0": "đế vô tranh",
    # citta dyads
    "cittasaṃsaṭṭhā|0": "hòa với tâm", "cittasaṃsaṭṭhaṃ|0": "hòa với tâm", "khandhā cittasaṃsaṭṭhā|0": "uẩn hòa với tâm",
    "visaṃsaṭṭho|0": "phi hòa", "sahabhu|0": "đồng sinh tồn", "sahabhuno|0": "đồng sinh tồn", "sahabhū|0": "đồng sinh tồn",
    "ānuparivatti|0": "tùng tâm thông lưu", "ānuparivattino|0": "tùng tâm thông lưu",
    "rūpaṃ cittasamuṭṭhānaṃ|0": "sắc có tâm làm sở sinh", "samuṭṭhānaṃ|0": "có … làm sở sinh",
    "samuṭṭhānā|0": "có … làm sở sinh", "saṃsaṭṭhā|0": "hòa", "saṃsaṭṭhaṃ|0": "hòa", "saṃsaṭṭha|0": "hòa",
    "viññeyyā|0": "biết được", "viññeyyo|0": "biết được", "ārammaṇameva|0": "chắc chắn … cảnh", "Sakkāya|0": "thân",
    # kenaci viññeyya «có tâm biết được»
    "kenaci viññeyyo|0": "có tâm biết được", "kenaci na viññeyyo|0": "có tâm không biết được",
    "kenaci|0": "có tâm … biết được",
    # sārammaṇa «hữu cảnh»
    "sārammaṇā|0": "hữu cảnh", "sārammaṇārammaṇā|0": "lấy những gì hữu cảnh làm cảnh",
    "Sārammaṇānārammaṇavāro|0": "Mục về những gì hữu cảnh và vô cảnh",
    # nimitta «tướng», anattā «vô ngã», gihī «cư sĩ», saṅkhata «hữu vi»
    "nimittaṃ|0": "tướng", "nimitta|0": "tướng chung", "taṃ nimittaṃ āsevitvā|0": "thực hành tướng ấy",
    "taṃ nimittaṃ āsevati|0": "thực hành tướng ấy", "anattā|0": "vô ngã", "anattānaṃ|0": "cái vô ngã",
    "gihīhi|0": "cư sĩ", "saṅkhatāni|0": "điều hữu vi", "saṅkhatametaṃ|0": "một điều hữu vi",
    # mixed within / across books
    "nekkhamma|0": "ly dục", "upakkileso|0": "tùy phiền não", "akammañño|0": "không thích dụng",
    "asantuṭṭhassa|0": "người không tri túc",
    "ānupassī|0": "thường quán", "kāyānupassī|0": "thường quán thân", "cittānupassī|0": "thường quán tâm",
    "vedanānupassī|0": "thường quán các thọ", "dhammānupassī|0": "thường quán các pháp",
    "kāye kāyānupassī|0": "thân … thường quán thân", "vedanāsu vedanānupassī|0": "thọ … thường quán các thọ",
    "dhammesu dhammānupassī|0": "pháp … thường quán các pháp", "kāyānupassī viharati|0": "sống thường quán thân",
    "vedanānupassī viharati|0": "sống thường quán các thọ", "cittānupassī viharati|0": "sống thường quán tâm",
    "dhammānupassī viharati|0": "sống thường quán các pháp",
    # 0-occurrence scan
    "attānudiṭṭhi|0": "ngã kiến", "bahussutoti|0": "người đa văn", "piṇḍapātika|0": "hạnh thường đi bát",
    "piṇḍapātikattaṃ|0": "hạnh thường đi bát", "bhesajja|0": "y dược", "tathāgatabalāni|0": "Như Lai lực",
    "adhipaññāya|0": "tăng thượng tuệ", "Adhisīle paññā|0": "tuệ trong tăng thượng giới",
    "adhipaññāya paññā|0": "tuệ trong tăng thượng tuệ", "sutamayā paññā|0": "văn tuệ", "Cintāmayā paññā|0": "tư tuệ",
    # wording review (a)
    "kāmaguṇesu|0": "dục lạc", "kāmaguṇehi|0": "dục lạc", "nirodhataṇhā|0": "ái đối với sự chấm dứt",
    "phoṭṭhabbataṇhā|0": "xúc ái",
    # termbase only: match the text
    "pañcavokāra|0": "ngũ uẩn hữu", "catuvokāra|0": "tứ uẩn hữu", "ekavokāra|0": "nhất uẩn hữu",
    "āsekkhaṃ|0": "vô học", "āsekkha|0": "vô học", "Vibhaṅgapakaraṇaṃ|0": "Bộ Phân Tích",
}


def main():
    os.makedirs(BAK, exist_ok=True)
    files = sorted(glob.glob(os.path.join(TB, "decisions*.tsv")))
    for f in files:
        b = os.path.join(BAK, os.path.basename(f))
        if not os.path.exists(b):
            shutil.copyfile(f, b)
    NL, data = {}, {}
    for f in files:
        name = os.path.basename(f)
        raw = open(os.path.join(BAK, name), "rb").read().decode("utf-8")
        NL[name] = "\r\n" if "\r\n" in raw else "\n"  # the decision files are CRLF: keep their line ends
        data[name] = raw.split(NL[name])
    done, log = set(), []
    for name, lines in data.items():
        for i, l in enumerate(lines):
            if not l.strip() or l.startswith("#"):
                continue
            p = l.split("\t")
            k = p[0].strip()
            if k in NEW:
                assert k not in done, k
                done.add(k)
                if p[1].strip() != NEW[k]:
                    log.append((k, name, p[1], NEW[k]))
                    p[1] = NEW[k]
                    p[2:] = [(p[2] + "; " if len(p) > 2 and p[2] else "") + STAMP]
                    lines[i] = "\t".join(p)
    std = data["decisions-standard.tsv"]
    while std and std[-1] == "":
        std.pop()
    for k, v in NEW.items():
        if k not in done:
            std.append(f"{k}\t{v}\t{STAMP}")
            log.append((k, "decisions-standard.tsv (new)", "", v))
    std.append("")
    for name, lines in data.items():
        with open(os.path.join(TB, name), "w", encoding="utf-8", newline="") as fo:
            fo.write(NL[name].join(lines))
    with open(os.path.join(HERE, "second-pass-tb.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write("key\tfile\told\tnew\n")
        for x in log:
            fo.write("\t".join(x) + "\n")
    print("senses changed:", len(log), "| in place:", sum(1 for x in log if "(new)" not in x[1]),
          "| added:", sum(1 for x in log if "(new)" in x[1]))


if __name__ == "__main__":
    main()
