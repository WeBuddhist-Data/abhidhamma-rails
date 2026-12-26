import sys,os,io,builtins,runpy,hashlib
used=set(); mem={}; A=os.path.abspath; ro=builtins.open
def hook(ev,a):
    if ev=='open' and isinstance(a[0],(str,os.PathLike)):
        p=A(a[0]).replace('\\','/')
        if '-bn/' in p or 'bn-all7' in p or 'pi-7-ru/' in p: used.add(p.split('pipeline/')[-1])
sys.addaudithook(hook); sys.dont_write_bytecode=True
def op(f,mode='r',*a,**k):
    if any(c in mode for c in 'wax'):   # nothing is written: kept in memory
        b=io.StringIO() if 'b' not in mode else io.BytesIO(); k0=str(f).replace('\\','/'); c=b.close
        def close():
            if not b.closed: mem[k0]=b.getvalue()
            c()
        b.close=close; b.__exit__=lambda *x:close(); 
        class W:
            def write(s,x): return b.write(x)
            def close(s): close()
            def __enter__(s): return s
            def __exit__(s,*x): close()
            def __del__(s): close()
        return W()
    return ro(f,mode,*a,**k)
builtins.open=op; os.makedirs=lambda *a,**k:None
b=sys.argv[1]; sys.argv=[b]+sys.argv[2:]
try: runpy.run_path(b,run_name='__main__')
except SystemExit as e: print('exit',e)
except Exception as e: print('ERR',type(e).__name__,e)
import gc; gc.collect()
print('written (memory):',len(mem)); h=hashlib.sha1(''.join(k+str(mem[k]) for k in sorted(mem)).encode()).hexdigest(); print('sha',h)
same=sum(os.path.exists(k) and ro(k,encoding='utf8',newline='').read().replace('\r','')==str(v).replace('\r','') for k,v in mem.items()); print('same as on disk:',same)
print('\n'.join(sorted(x for x in used)))
