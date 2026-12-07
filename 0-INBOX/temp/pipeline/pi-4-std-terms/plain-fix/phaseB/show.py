import re,sys
R="/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/"
l=sys.argv[1]; pats=sys.argv[2:]
t=open(f"track-{l}-7.md",encoding="utf-8").read()
pa=open(R+"1-SOURCES/Text/pi-4.md",encoding="utf-8").read()
for p in pats:
    for m in re.finditer(r"(?m)^(.*"+re.escape(p).replace("‖","↩️")+r".*) \^([\w-]+)$",t):
        k=m.group(2); print("##",k, "head" , open(f"head-track-{l}.md",encoding="utf-8").read().count(p.replace("‖","↩️")))
        tp=m.group(1).split("↩️"); pp=re.search(r"(?m)^(.*) \^"+k+"$",pa).group(1).split("↩️")
        for i,(a,b) in enumerate(zip(tp,pp)):
            print(f" {i}: …{a.strip()[-70:]}\n    …{b.strip()[-70:]}")
