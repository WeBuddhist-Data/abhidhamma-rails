"""Read only: the inside cuts with most text left on the wrong side after the move. usage: rest.py 5|6 from to"""
import json,sys; from check import *
b=sys.argv[1]; P,X,Z=B(f'1-SOURCES/Text/pi-{b}.md'),B(f'0-INBOX/temp/pipeline/phrase-check/burmese/trial/pi-{b}.md'),B(T%b)
for m,i,j,mv,old in json.load(open(f'0-INBOX/temp/pipeline/phrase-check/burmese/trial/rest-{b}.json'))[int(sys.argv[2]):int(sys.argv[3])]:
    print(f'{m} (before {old}) ^{i} {j+1} {"moved" if mv else "kept"}\n  P   …{P[i].p[j][-90:]} ‖ {P[i].p[j+1][:90]}\n  now …{X[i].p[j][-110:]} ‖ {X[i].p[j+1][:120]}')
