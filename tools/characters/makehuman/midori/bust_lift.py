# 가슴을 살짝 올리기: python3 lift.py <in.json> <out.json> <올림 dy> [반지름 R=0.75]
import sys,json,numpy as np
M=json.load(open(sys.argv[1]));dy=float(sys.argv[3]);R=float(sys.argv[4]) if len(sys.argv)>4 else .75
names=[b['name'] for b in M['bones']];out=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names]);B={b['name']:b['head'] for b in M['bones']}
bd=[m for m in M['meshes'] if m['name']=='body'][0];P=np.array(bd['pos'],float).reshape(-1,3)
si=np.array(bd['skinIndex']).reshape(-1,4);sw=np.array(bd['skinWeight'],float).reshape(-1,4);aw=(out[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
ch=np.nonzero((aw<.05)&(P[:,1]>B['spine_03'][1])&(P[:,1]<B['upperarm_l'][1])&(np.abs(P[:,0])>.3)&(np.abs(P[:,0])<1.3))[0];ap=P[ch[P[ch,2].argmax()]]
c=np.array([abs(ap[0]),ap[1]-.15,ap[2]-.3])
for m in M['meshes']:
  if m['name'] in('eyes','brows','lashes','hair'):continue
  Q=np.array(m['pos'],float).reshape(-1,3);d=np.hypot(np.abs(Q[:,0])-c[0],(Q[:,1]-c[1])*1.1)
  w=np.exp(-(d/R)**2*2)*np.clip((Q[:,2]-(c[2]-.2))/.4,0,1)
  if 'skinIndex' in m:
    si=np.array(m['skinIndex']).reshape(-1,4);sw=np.array(m['skinWeight'],float).reshape(-1,4);w*=1-np.clip((out[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)*3,0,1)
  Q[:,1]+=dy*w;m['pos']=np.round(Q,4).ravel().tolist() if np.ndim(m['pos'])==1 or not isinstance(m['pos'][0],list) else np.round(Q,4).tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'))
