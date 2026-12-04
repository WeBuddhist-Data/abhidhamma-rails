p=r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review\r11_parse.py'
s=open(p,encoding='utf-8').read()
s=s.replace("a0=re.sub(r'\\s*\\^\\S+$','',a);","a0=re.sub(r'\\s*\\^\\S+$','',a).replace('….','…');")
s=s.replace("""    x=re.sub(r'(assa|aṃ|o|ā|uno|ussa|ūnaṃ|uṃ|iṃ|issa|ino|ī|ū|u|i|āya|a)$','*',x)
""","""    x=re.sub(r'(assa|aṃ|o|ā|ussa|uṃ|issa|iṃ|ū|u|ī|i|āya|a)(?= |$)','*',x)
""")
s=s.replace("""    if 'ca ' in""","""    if 'ca ' in""")
open(p,'w',encoding='utf-8',newline='\n').write(s)
