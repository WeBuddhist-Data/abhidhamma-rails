"""library_own_ledger.py, but short internet drops are waited out (up to 15 minutes a call).
Reads are repeated after any network error; writes only when the address could not be looked up or the connection was refused before sending: the request never left."""
import sys,time,runpy; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist.api import Client,ApiError
call=Client.call; UNSENT=('getaddrinfo failed','WinError 10061','WinError 10065','WinError 10051')
def patient(self,method,path,body=None,*a,**k):
    end=time.time()+900
    while True:
        try: return call(self,method,path,body,*a,**k)
        except ApiError as x:
            m=str(x)
            if x.status is not None or 'network error' not in m or time.time()>end or not (method=='GET' or any(u in m for u in UNSENT)): raise
            print(time.strftime('           %H:%M:%S'),'connection lost at',method,path[:70],'- trying again in 15 s',flush=True); time.sleep(15)
Client.call=patient
# usage: PROD_LEDGERS=<copy> python patient.py 0-INBOX/temp/pipeline/prod-check/library_own_ledger.py translation replace …
if __name__=='__main__': sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')
