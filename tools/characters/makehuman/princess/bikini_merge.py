# 베스 몸에 bikini.py로 짠 비키니 합치기(2026-12-13 배스노란비키니개선1): python3 bikini_merge.py <KEEPBODY princess.json> <bikini.py 출력.json> <그림.jpg> <저장.json> 0
# 마지막 값(가랑이 고르기 횟수)은 0으로 쓴다(40이면 다리 구멍 테두리가 깨짐). gown·piping·shoes 빼고 hide 면 지움
import json,sys,numpy as np
from scipy.spatial import cKDTree
src,bk,tex,dst=sys.argv[1:5];CR=float(sys.argv[5]) if len(sys.argv)>5 else 40
T=json.load(open(src));O=json.load(open(bk))
tb=[m for m in T['meshes'] if m['name']=='body'][0];ti=np.array(tb['idx']).reshape(-1,3);hid=np.zeros(len(ti),bool);h=O['hide']
for s,c in zip(h[0::2],h[1::2]):hid[s:s+c]=True
tb['idx']=ti[~hid].ravel().tolist()
m=O['meshes'][0];p=np.array(m['pos']).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3)
# 가랑이 앞: 몸 골을 따라 파이지 않게 고르게 한 면 쪽으로(밖으로만)
g=np.unique(p.round(4),axis=0,return_inverse=True)[1].ravel();n=g.max()+1
q=np.zeros((n,3));c=np.zeros(n);np.add.at(q,g,p);np.add.at(c,g,1);q/=c[:,None]
E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);E=g[E];E=np.unique(np.concatenate([E,E[:,::-1]]),axis=0)
sel=(q[:,1]<1.2)&(q[:,1]>-0.8)&(np.abs(q[:,0])<0.9)&(q[:,2]>0.0)
w=np.clip((1.2-q[:,1])/0.5,0,1)*np.clip((0.9-np.abs(q[:,0]))/0.3,0,1)*sel
bp=np.array(tb['pos']).reshape(-1,3);bt=cKDTree(bp)
r=q.copy();deg=np.zeros(n);np.add.at(deg,E[:,0],1)
for _ in range(int(CR)):
  a=np.zeros_like(r);np.add.at(a,E[:,0],r[E[:,1]]);r=r+0.5*w[:,None]*(a/np.maximum(deg,1)[:,None]-r)
d=r-q;_,j=bt.query(q);nn=q-bp[j];nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
out=(d*nn).sum(1)>0;q2=np.where(out[:,None],r,q)
p=q2[g];m['pos']=p.round(4).tolist()
fn=np.cross(q2[g[F[:,1]]]-q2[g[F[:,0]]],q2[g[F[:,2]]]-q2[g[F[:,0]]]);vn=np.zeros((n,3))
for k in range(3):np.add.at(vn,g[F[:,k]],fn)
vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;n0=np.array(m['n']).reshape(-1,3);mv=(((q2-q)**2).sum(1)>1e-8)[g];n0[mv]=vn[g][mv];m['n']=n0.round(4).ravel().tolist()
m['mat']={'double':True};m['name']='bikini';m['tex']=tex
T['meshes']=[x for x in T['meshes'] if x['name'] not in('gown','piping','shoes')]+[m]
json.dump(T,open(dst,'w'),separators=(',',':'))
print('moved',int(((q2-q)**2).sum(1).__gt__(1e-8).sum()))
