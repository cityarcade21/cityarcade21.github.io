# 가슴을 부드럽게 올리기: softlift.py <입력> <출력> <올림(cm)> [퍼짐 σ(단위 10cm)]
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); d=float(sys.argv[3])/10; sg=float(sys.argv[4]) if len(sys.argv)>4 else 0.9
names=[b['name'] for b in M['bones']]; arm=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names])
B={b['name']:b['head'] for b in M['bones']}; bd=[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(bd['pos'],float).reshape(-1,3); si=np.array(bd['skinIndex']).reshape(-1,4); sw=np.array(bd['skinWeight'],float).reshape(-1,4); aw=(arm[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
for s in (1,-1):
    ch=np.nonzero((aw<0.05)&(P[:,1]>B['spine_03'][1])&(P[:,1]<B['upperarm_l'][1])&(s*P[:,0]>0.3)&(s*P[:,0]<1.3))[0]; a=P[ch[P[ch,2].argmax()]]
    r2=(P[:,0]-a[0])**2+(P[:,1]-a[1])**2
    front=np.clip((P[:,2]-0.2)/0.5,0,1)          # 몸 앞쪽만
    side=np.clip(s*P[:,0]/0.15+0.5,0,1)           # 반대쪽 가슴은 건드리지 않게
    w=np.exp(-r2/sg**2)*front*side*(1-np.clip(aw/0.3,0,1))
    P[:,1]+=d*w
bd['pos']=P.reshape(np.array(bd['pos']).shape).tolist(); json.dump(M,open(sys.argv[2],'w'))
