"""whole Bengali pi-6: Pāli chapters -> AI_translation/bengali/pi-6-bengali-plain-rails_split_chapters/ ; python -I -X utf8 -B build.py [OUTDIR]"""
import sys,glob,os; sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,'0-INBOX/temp/pipeline/pi-6-bn'); import bn6,lines6
O=sys.argv[1] if len(sys.argv)>1 else 'AI_translation/bengali/pi-6-bengali-plain-rails_split_chapters'; os.makedirs(O,exist_ok=True); n=0
for f in sorted(glob.glob('AI_translation/pali/pi-6_split_chapters/*.md')):
    x=bn6.N(open(f,encoding='utf-8-sig').read()).replace('\r',''); r=bn6.text(x); n+=1     # raises on any line it cannot do
    open(O+'/'+os.path.basename(f),'w',encoding='utf-8',newline='\n').write(r)
print(n,'files')
