import sys,os,time,urllib.request,urllib.parse
S=sys.argv[1]
for L in sys.argv[2:]:
  for line in open(L):
    n,k,u=line.split(None,2);u=u.strip()
    f=os.path.join(S,'cloth',n,os.path.basename(u).replace('%20','_'))
    os.makedirs(os.path.dirname(f),exist_ok=True)
    if os.path.exists(f) and os.path.getsize(f)>0:
        h=open(f,'rb').read(300)
        if b'429 Too Many' not in h and not h.lstrip().startswith(b'<html'): continue
    for t in range(8):
        try:
            r=urllib.request.urlopen(u.replace(' ','%20'),timeout=90);d=r.read()
            if b'429 Too Many' in d[:300]:raise Exception('429')
            open(f,'wb').write(d);break
        except Exception as e:
            if '404' in str(e):print('404',n,u,flush=True);break
            time.sleep(3*(t+1))
    else:print('FAIL',n,u,flush=True)
    time.sleep(0.4)
print('DONE',flush=True)
