f = r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review\r3_clauses.py'
s = open(f, encoding='utf-8').read()
i = s.index(' 2: [], 3: []}')
s = s[:i] + ''' 2: [('N', r'không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý cũng không có gốc rễ nào cần dứt bỏ bằng sự tu tập'), ('D', r'có gốc rễ cần dứt bỏ bằng sự thấy chân lý'), ('B', r'có gốc rễ cần dứt bỏ bằng sự tu tập')],
 3: [('N', r'không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ'), ('A', r'dẫn đến sự tích lũy'), ('P', r'dẫn đến sự giảm trừ')]}''' + s[i+len(' 2: [], 3: []}'):]
i = s.index(' 2: [], 3: []}')
s = s[:i] + ''' 2: [('N', r'[Nn]evadassanena nabhāvanāya pahātabbahetuk\\w*'), ('D', r'[Dd]assanena pahātabbahetuk\\w*'), ('B', r'[Bb]hāvanāya pahātabbahetuk\\w*')],
 3: [('N', r'[Nn]evācayagāmināpacayagām\\w*'), ('P', r'[Aa]pacayagām\\w*'), ('A', r'[Āā]cayagām\\w*')]}''' + s[i+len(' 2: [], 3: []}'):]
s = s.replace("e = re.search(r'(?:avicār|vicāramatt|pahātabb|gām|gāmihetuk|hetuk)(\\w*)$', w)", "e = re.search(r'(?:avicār|vicāramatt|hetuk|pahātabb|gām)(?!.*(?:hetuk))(\\w*)$', w)")
open(f, 'w', encoding='utf-8', newline='\n').write(s)
