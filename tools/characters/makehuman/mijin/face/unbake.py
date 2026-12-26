import sys,json,numpy as np
d=json.load(open(sys.argv[1]));F=d.pop('FACEBAKE')
for m in d['meshes']:
    P=np.array(m['pos'],float).reshape(-1,3)
    for k,w in F.items():
        t=(m.get('morph') or {}).get(k)
        if t:np.subtract.at(P,np.array(t['i'],int),w*np.array(t['d'],float).reshape(-1,3))
    m['pos']=P.tolist()
json.dump(d,open(sys.argv[2],'w'));print(sys.argv[1],F)
