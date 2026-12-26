import sys,json,numpy as np
g=lambda f:json.load(open(f));o,d=g(sys.argv[1]),g(sys.argv[2]);A=lambda j,n:np.array(next(m for m in j['meshes'] if m['name']==n)['pos'],float).reshape(-1,3)
b0,b1=A(o,'body'),A(d,'body');mo=next(m for m in o['meshes'] if m['name']=='body')['morph']['mouth-compression'];D=np.abs(np.array(mo['d']).reshape(-1,3)).sum(1);i=np.array(mo['i'])[D>D.max()*.4]
s=(b1[i]-b0[i]).mean(0)
for m in d['meshes']:
    if m['name'] in('teeth','tongue'):m['pos']=(np.array(m['pos'],float).reshape(-1,3)+s+[0,0,-float(sys.argv[3])]).tolist()
json.dump(d,open(sys.argv[2],'w'))
