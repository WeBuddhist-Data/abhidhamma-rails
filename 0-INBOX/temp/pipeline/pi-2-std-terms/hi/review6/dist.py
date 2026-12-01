import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); p, op = load(PALI)
L = "ऀ-ॣॱ-ॿ"
def hc(rx, s): return len(re.findall(rx, s))
PAIRS = {
 "samādhi/समाधि": (r"samādh|samāhit", rf"समाधि|समाहित"),
 "ekaggatā/एकाग्रता": (r"ekagg|ekodi", rf"एकाग्रता|एकाग्र"),
 "phassa/स्पर्श": (r"phass", rf"(?<![{L}])स्पर्श"),
 "phoṭṭhabba/स्प्रष्टव्य": (r"phoṭṭhabb", r"स्प्रष्टव्य"),
 "cetanā/चेतना": (r"cetan", r"चेतना"),
 "viññāṇa/विज्ञान": (r"viññāṇ", r"विज्ञान"),
 "hetu/हेतु": (r"hetu|hetū", r"हेतु"),
 "mūla/मूल": (r"mūl", r"मूल"),
}
for name, (pr, hr) in PAIRS.items():
    ph = hp = 0; bad = []
    for i in on:
        for k, (pl, nl) in enumerate(zip(lines(p[i][1]), lines(n[i][1]))):
            pl2 = re.sub(r"\[[^\]]*\]", "", pl); nl2 = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", nl)
            a = len(re.findall(pr, pl2, re.I)); c = len(re.findall(hr, nl2))
            if (a == 0) != (c == 0): bad.append((i, k, a, c))
    print(name, "lines with one side zero:", len(bad), bad[:12])
