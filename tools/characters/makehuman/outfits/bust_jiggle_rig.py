# 가슴 출렁임용 뼈 달기(시안): breast_l / breast_r 뼈를 가슴 살의 주 뼈 밑에 추가하고 가슴 점 가중치를 나눠 준다.
# python3 jiggle_rig.py 나눈몸(base_sub).json 모양바꾼몸.json 출력.json   (나눈 몸의 원래 자리로 가슴 영역을 잰다)
import json,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from garment import Body
E=lambda k,d: float(os.environ.get(k,d))
B=Body(json.load(open(sys.argv[1]))); P=B.P; M=json.load(open(sys.argv[2])); b=next(m for m in M['meshes'] if m['name']=='body'); P2=np.array(b['pos'],float)
trunk=~B.isarm&~B.ishead; ap=P[(np.abs(P[:,0])<1.6)&(P[:,1]>3.3)&(P[:,1]<5.0)&trunk]; ap=ap[np.argmax(ap[:,2])]
c=np.array([abs(ap[0]),ap[1],ap[2]-0.45]); Q=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1); d=np.linalg.norm(Q-c,axis=1)
sm=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
be=sm((1.0-d)/0.38)*sm((P[:,2]-c[2]-0.03)/0.2)*trunk*E('WMAX',0.9)
if E('MIDX',0)>0: be*=sm(np.abs(P[:,0])/E('MIDX',0))   # 가운데(앞 끈 등)는 덜 움직이게: MIDX 폭(기본 0 = 그대로, 2026-12-11 마녀7)
SI=np.array(b['skinIndex']).reshape(-1,4); SW=np.array(b['skinWeight'],float).reshape(-1,4)
names=[x['name'] for x in M['bones']]; k=be>0.3; par=np.bincount(SI[k,0],weights=SW[k,0],minlength=len(names)).argmax(); print('parent',names[par],'verts',int((be>0.01).sum()))
for s,sg in (('l',1),('r',-1)):
    sel=(be>0.01)&(P[:,0]*sg>0); core=sel&(be>0.6); head=P2[core].mean(0); head[2]=P2[core][:,2].min(); tip=P2[sel][np.argmax(P2[sel][:,2])]
    M['bones'].append({'name':'breast_'+s,'parent':names[par],'head':[round(float(x),4) for x in head],'tail':[round(float(x),4) for x in tip]}); bi=len(M['bones'])-1
    for i in np.nonzero(sel)[0]:
        w=SW[i]*(1-be[i]); j=int(np.argmin(w)); w[j]=be[i]; SI[i,j]=bi; SW[i]=w/w.sum()
b['skinIndex']=SI.ravel().tolist(); b['skinWeight']=np.round(SW,4).ravel().tolist()
json.dump(M,open(sys.argv[3],'w'),separators=(',',':'))
