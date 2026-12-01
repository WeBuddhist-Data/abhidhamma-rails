"""Reviewer: gloss/rendering mismatches for viññāṇa/cetanā and paṭicca."""
import sys, re
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-std-terms/review')
from tb import FILES, load
for lang in ('hi', 'mr'):
    for i, k, s, l in load(FILES[lang][1]):
        if not k:
            continue
        for g, r in s:
            if re.search(r'conscious|cognis|cogniz', g) and re.search(r'चेतन', r):
                print('C', lang, i, k, '|', g[:70], '|', r)
            if re.search(r'volition|intention|intend', g) and re.search(r'विज्ञान', r):
                print('V', lang, i, k, '|', g[:70], '|', r)
            if re.search(r'mutual', g) or re.search(r'परस्पर', r):
                print('P', lang, i, k, '|', g[:70], '|', r)
