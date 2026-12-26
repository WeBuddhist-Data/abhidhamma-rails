import os,sys,re; os.environ['BOOK']='5'; from lib import *
P=blocks(PALI); N=blocks(OUT/'main.md'); w=int(sys.argv[1]); h=lambda t:(t if len(t)<=2*w else t[:w]+' ⟪…⟫ '+t[-w:]).replace('\n',' / ')
for i in sys.argv[2:]: print(f'■ {i}\n  P: {h(strip(P[i]))}\n  T: {h(re.sub(" ?↩️","",strip(N[i])))}')
