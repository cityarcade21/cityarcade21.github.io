import sys,json,numpy as np
d=json.load(open(sys.argv[1]));w=float(sys.argv[3]);b=float(sys.argv[4])
for m in d['meshes']:
    P=np.array(m['pos'],float).reshape(-1,3)
    if m['name']=='body':
        t=m['morph']['mouth-open'];D=np.array(t['d'],float).reshape(-1,3);np.add.at(P,np.array(t['i'],int),-w*D)
    if m['name'] in('teeth','tongue'):P[:,2]-=b
    m['pos']=P.tolist()
json.dump(d,open(sys.argv[2],'w'))
