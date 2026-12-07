import re,sys
t=open(sys.argv[1],encoding="utf-8").read()
for k,m in enumerate([m for m in re.finditer(r"\[(?!\^)([^\]]*)\]",t) if "पाठभेद" in m.group(1)],1):
    if k in [int(x) for x in sys.argv[2].split(",")]:
        print(k, repr(t[m.start()-70:m.start()]), "||", t[m.end():m.end()+15].replace("\n"," "))
