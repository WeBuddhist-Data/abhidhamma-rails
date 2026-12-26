"""Fill notes.tsv for Russian pi-7 (step 10.2 of translation-pipeline) from notes-empty.tsv; may be run again.
D: root key -> (lemma, other or None = same as the lemma, reason)."""
import pathlib, sys, unicodedata
N = lambda s: unicodedata.normalize("NFC", s)
H = pathlib.Path(__file__).resolve().parent
SP, GR, CP = "spelling only, reads the same", "another number, gender or ending; Russian says the same", "joined or separate words; the same"
D = {
 "d1": ("условием по типу корня", None, "with the closing particle iti; the same"), "d2": ("в какое-то время", None, GR), "d3": ("съедаемая", None, SP),
 "d4": ("в мире без форм", None, SP), "d5": ("устранённые омрачения", None, CP), "d6": ("подавленные омрачения", None, CP), "d7": ("относящееся к другому моменту", None, SP),
 "d8": ("ряд на основе отсутствия условия корня", None, GR),
 "d9": ("болтает попусту", "говорит грубые слова, болтает попусту", "adds «speaks harshly»; kept in English, Hindi, Burmese, Bengali"),
 "d10": ("относящееся к другому моменту", None, SP),
 "d11": ("следует посчитать и здесь каждый ряд целиком", "следует взять и здесь каждый ряд целиком", "«to be taken» for «to be counted»; kept in English, Hindi, Burmese, Bengali"),
 "d12": ("действие является для результата действий", "является для результата действий", "«for the result of action» for «action … for the result»; kept in English, Hindi, Burmese, Bengali"),
 "d13": ("следует составить перерождение", None, GR), "d14": ("И без непосредственного предшествования", None, GR), "d15": ("относящееся к другому моменту", None, SP), "d16": ("ведущее к накоплению", None, SP),
 "d17": ("не относящееся ни к обучающимся, ни к завершившим обучение", "не относящееся ни к обучающимся, ни к завершившим обучение ; не относящееся ни к обучающимся, ни к завершившим обучение", SP),
 "d18": ("для него самого", "для первого медитативного погружения", "names the jhāna; kept in English, Hindi, Burmese, Bengali"),
 "d19": ("для самой этой сферы", "для сферы ни восприятия, ни невосприятия", "names the base; kept in English, Hindi, Burmese, Bengali"),
 "d20": ("Сфера бесконечного пространства", "Функциональная сфера бесконечного пространства", "only the functional one; kept in English, Hindi, Burmese, Bengali"),
 "d21": ("помеха вялости и сонливости", None, SP), "d22": ("вялость", None, SP)}
FT = {"f1": "Так же и далее.", "f2": "Следует свериться с другими тройками.", "f3": "Так же и далее, в трёх местах.",
 "f4": "Отсюда и вплоть до тройки об имеющем внутренний объект слова «неблагой» и «этически неопределённый» не встречаются ни в одной книге; разве не должны они быть и здесь, как в тройке о чувстве и в тройке о видимом и способном к соударению?",
 "f5": "Это число следует проверить; явления, которое не было бы ни мирским, ни надмирским, не существует.", "f6": "При корне восемь?", "f7": "При корне восемь?", "f8": "При корне восемь?"}
lines = (H/"notes-empty.tsv").read_text(encoding="utf-8").rstrip("\n").split("\n"); head = lines[0].split("\t")
rows = [dict(zip(head, l.split("\t"))) for l in lines[1:]]; bad, used = [], set()
for r in rows:
    for k in r["root_keys"].split():
        used.add(k)
        if k[0] == "d":
            lemma, other, why = D[k]
            r.update(lemma=N(lemma), other=N(other or lemma), same="yes" if other is None or " ; " in other else "no", reason=why)
            if not r["before"].rstrip().endswith(N(lemma)): bad.append((k, "lemma not before the note", r["before"][-60:]))
        else: r["footnote"] = N(FT[k])
bad += [("not used", k) for k in list(D)+list(FT) if k not in used]
if bad: sys.exit("\n".join(map(str, bad)))
(H/"notes.tsv").write_text("\n".join(["\t".join(head)] + ["\t".join(r[c] for c in head) for r in rows]) + "\n", encoding="utf-8", newline="\n")
print(len(rows), "rows filled")
