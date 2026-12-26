"""states.py <chapter> ...: every different state (or pair of states) of a chapter, Pali | English, once. The quickest way to read names made of two categories."""
import pathlib
import re
import sys

sys.dont_write_bytecode = True
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
args = sys.argv[1:]
sys.argv = ['book.py', 'none']
import frames_en as F  # noqa: E402

seen = set()
for c in args:
    f = next((H.parents[4] / 'AI_translation/pali/pi-7_split_chapters').glob(c + '-*'))
    print('=====', c)
    for raw in f.read_text(encoding='utf-8-sig').splitlines():
        if raw[:1] == '#':
            continue
        for s in re.findall(r"[^.…()–]+", raw):
            m = (re.match(r"\s*(.*?dhammaṃ(?: ca)?) (?:paṭicca|paccayā|saṃsaṭṭho|saṃsaṭṭhā|nissāya) (.*?dhamm(?:o|ā)) uppajj", s)
                 or re.match(r"\s*()(.*dhamm(?:o|ā)) .*dhammassa", s))
            for k, case in ((m[1], 'acc'), (m[2], 'nom')) if m else ():
                if k and k.lower() not in seen:
                    seen.add(k.lower())
                    F.line(s.strip() + '.')  # sets NOW for this line
                    t = F.smooth(k)
                    print(k, '|', F.np(t[0].lower() + t[1:], case))
