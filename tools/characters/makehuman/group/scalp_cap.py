# 두피 덮개(2026-12-13 어려운 일 17, 촬영10-2가 넘김): 가까이·누운 컷에서 머리카락 겹 틈으로 두피 살색이 보이는 것을 막는다.
# 머리카락에 덮인 머리 살(몸 면)을 그대로 베껴 살짝 띄우고 머리카락 그림을 입힌 조각 'scalp'을 모델에 더한다(무게는 몸과 같아 함께 움직임).
# python3 scalp_cap.py <in.json> <out.json>   환경 변수 DIST(머리카락이 이 거리 안에서 덮은 살만, 0.22) OFF(띄우는 거리, 0.006) ERODE(가장자리에서 줄이는 고리 수, 1)
import json,sys,os
import numpy as np
inp,out=sys.argv[1:3]
DIST=float(os.environ.get('DIST',0.22)); OFF=float(os.environ.get('OFF',0.006)); ERODE=int(os.environ.get('ERODE',1))
d=json.load(open(inp)); d['meshes']=[m for m in d['meshes'] if m['name']!='scalp']; M={m['name']:m for m in d['meshes']}; h=M['hair']; b=M['body']
HP=np.array(h['pos'],float).reshape(-1,3); HF=np.array(h['idx']).reshape(-1,3)
P=np.array(b['pos'],float).reshape(-1,3); F=np.array(b['idx']).reshape(-1,3)
SI=np.array(b['skinIndex']).reshape(-1,4); SW=np.array(b['skinWeight'],float).reshape(-1,4)
key=np.round(P*1e4).astype(np.int64); _,grp=np.unique(key,axis=0,return_inverse=True); grp=grp.ravel(); G=grp.max()+1
fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); Ng=np.zeros((G,3))
for k in range(3): np.add.at(Ng,grp[F[:,k]],fn)
Ng/=np.maximum(np.linalg.norm(Ng,axis=1),1e-12)[:,None]; Pg=np.zeros((G,3)); Pg[grp]=P
lo=HP[:,1].min(); cand=np.nonzero((Pg[:,1]>lo-0.1)&(np.abs(Pg[:,0])<HP[:,0].max()+0.1))[0]
a=HP[HF[:,0]]; e1=HP[HF[:,1]]-a; e2=HP[HF[:,2]]-a
def hit(o,dv):
  pv=np.cross(dv,e2); det=(e1*pv).sum(1); ok=np.abs(det)>1e-12; inv=np.where(ok,1/np.where(ok,det,1),0)
  tv=o-a; uu=(tv*pv).sum(1)*inv; qv=np.cross(tv,e1); vv=(qv@dv)*inv; t=(e2*qv).sum(1)*inv
  ok&=(uu>=-1e-6)&(vv>=-1e-6)&(uu+vv<=1+1e-6)&(t>-0.02)
  return t[ok].min() if ok.any() else np.inf
cov=np.zeros(G,bool)
for v in cand: cov[v]=hit(Pg[v],Ng[v])<DIST
Fg=grp[F]; E=np.concatenate([Fg[:,[0,1]],Fg[:,[1,2]],Fg[:,[2,0]]]); E=np.concatenate([E,E[:,::-1]])
for r in range(ERODE):
  un=np.zeros(G,bool); np.logical_or.at(un,E[:,0],~cov[E[:,1]]); cov&=~un
fs=F[cov[Fg].all(1)]; vs=np.unique(fs); re=np.full(len(P),-1); re[vs]=np.arange(len(vs))
Q=P[vs]+Ng[grp[vs]]*OFF
C=np.array([0,Q[:,1].mean(),Q[:,2].mean()]); ang=np.arctan2(Q[:,0]-C[0],Q[:,2]-C[2])/np.pi          # -1..1
uv=np.stack([0.5+ang*0.3,0.72-(Q[:,1]-Q[:,1].min())/max(np.ptp(Q[:,1]),1e-6)*0.4],1)            # 머리카락 그림 가운데 띠(결이 세로)
d['meshes'].append({'name':'scalp','pos':np.round(Q,5).tolist(),'uv':np.round(uv,4).tolist(),'idx':re[fs].ravel().tolist(),'tex':h['tex'],'alpha':False,'order':h.get('order',3)-1,
  'skinIndex':SI[vs].ravel().tolist(),'skinWeight':SW[vs].ravel().tolist()})
print('scalp verts',len(vs),'faces',len(fs))
json.dump(d,open(out,'w'))
