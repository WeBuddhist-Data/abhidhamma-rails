"""Run once (user, 2026-12-05): the guides' quotes from the old pi-2 text, and the guides and skill that name the old pi-2 files."""
import sys
P='3-TRANSFORMATIONS/Plans/Daily-Tipitaka/en/'; T='3-TRANSFORMATIONS/Translations/'; K=T+'en-Contemporary-English-Abhidhamma/'
NEW='pi-2-english-plain.md'; day=lambda d: f'{P}days/day-{d:03d}.md'
E={day(80):[('"This is called the aggregate of form."','"This is called the aggregate of material form."',1)],
 day(83):[('"As a single category: perception is associated with contact."','"The aggregate of perception is classified in one way – it is associated with contact."',1)],
 day(86):[('"the dyad-rooted section."','"Rooted in the Pairs."',1)],
 day(90):[('"The dyad-rooted section"','"Rooted in the Pairs"',1)],
 day(91):[('"the Abhidhamma Method."','"Classification by the Abhidhamma."',1)],
 day(92):[('of feeling and perception it "cannot rightly be said" that they are associated with feeling.','two aggregates "cannot be counted" as associated with any kind of feeling.',1)],
 day(136):[('"above, below, across, everywhere"','"above, below, and across"',1),('"abundant, expanded, measureless, without hostility, without ill will"','"abundant, exalted, measureless, without hostility, and without malice"',1)],
 day(154):[('"I am worse."','"I am inferior."',2)],
 day(155):[('"First there is anger, afterwards resentment."','"First there is anger, later there is resentment."',1)],
 day(158):[('"there is no fault in sense pleasures,"','"there is no fault in sensual pleasures,"',1)],
 day(162):[('"There is a self for me" and "There is no self for me."','"I have a self" and "I have no self."',1)],
 P+'requirements.md':[('`en-vibhanga-ai.md` for Book II','`'+NEW+'` for Book II',1)],
 T+'About Translations.md':[('and Book II so far (`en-vibhanga-ai.md`, Khandhavibhaṅga only)','and Book II (`'+NEW+'`)',1)],
 '4-SYSTEM/Skills/daily-tipitaka-day/SKILL.md':[('`en-vibhanga-ai.md`','`'+NEW+'`',2)],
 '4-SYSTEM/reports/prod/subtitle-copies-upload.md':[(K+'pi-2-english-plain-zeroshot-subtitle.md` |',K+'pi-2-english-plain-zeroshot-subtitle.md` (now `pi-2-english-plain-subtitle.md`) |',1)]}
E[P+'schedule.md']=[('\n### Plan 7 — Days 94–95','''
> ✅ **2026-12-05 — all of Book II comes from one translation.** §4 of days 078–173 is now verbatim from `en-Contemporary-English-Abhidhamma/pi-2-english-plain.md`, which replaced the earlier English texts of this book (`en-vibhanga-ai.md`, `pi-2-english-plain-zeroshot.md`). The blocks above describe those earlier texts.

### Plan 7 — Days 94–95''',1)]
E[K+'requirements.md']=[('(e.g. `pi-1-english-plain.md`, `en-vibhanga-ai.md`, …)','(e.g. `pi-1-english-plain.md`, `'+NEW+'`, …)',1)]
out={}
for f,ps in E.items():
    t=open(f,'rb').read().decode('utf-8'); nl='\r\n' if '\r\n' in t else '\n'; t=t.replace('\r\n','\n')
    for a,b,n in ps:
        if t.count(a)!=n: sys.exit(f'{f}: {t.count(a)} of {n}: {a[:90]}')
        t=t.replace(a,b)
    if f==K+'requirements.md':
        L=t.split('\n'); i=next(k for k,l in enumerate(L) if l.startswith('| II — Vibhaṅga')); j=i
        while L[j].startswith('| II — Vibhaṅga'): j+=1
        L[i:j]=['| II — Vibhaṅga | all | `'+NEW+'` | `^2-1` – `^2-1044` | 078–173 | draft |']; t='\n'.join(L)
        a=t.index('**Blocking dependency.**'); b=t.index('Day numbering note (2026-08-05)')
        t=t[:a]+'**Book II is complete (December 2026).** `'+NEW+'` replaced the earlier English texts of this book: `en-vibhanga-ai.md` (the first two chapters) and `pi-2-english-plain-zeroshot.md` (a first draft without a termbase).\n\n'+t[b:]
        a=t.index('**A draft exists but must not be used.**'); b=t.index('The rails are no longer the binding constraint')
        t=t[:a]+'Never substitute draft-grade material to close a gap in this plan. A missing day is recoverable; a published day in the wrong voice has to be found and redone.\n\n'+t[b:]
    out[f]=t.replace('\n',nl)
for f,t in out.items(): open(f,'wb').write(t.encode('utf-8')); print('ok',f)
