"""Read only: guides without the fixed parts. usage: guide_dump.py <from> <to>"""
import sys, re; a, b = map(int, sys.argv[1:3]); sys.path.insert(0, '0-INBOX/temp/pipeline/pi-2-en'); sys.dont_write_bytecode = True
import guide_terms as G
for d in range(a, b + 1):
    g, r = G.guide(d); g = re.sub(r'(?m)^(## .*|\*\*Pronunciation.*|\*\*Button.*|)\n', '', g); g = re.sub(r"Today.s question to carry into the chant: ", 'Q: ', g)
    print(g.replace('**In today’s passage:**', 'P:').replace("**In today's passage:**", 'P:').replace('**Why it matters:**', 'Y:').strip(), '\n')
