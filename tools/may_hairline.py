# 메이 포니테일 이마 머리선(2026-12-18 메이9, 사용자 C 선택: 모서리 둥글게 + .07 내림, 경계 .06 흐리게). 저장소 뿌리에서 python3 tools/may_hairline.py → chars/mayparker/_hl/에 B·C·D 후보. 확정 C는 uni/bodybare_pony.jpg로 복사함(이 파일은 원본 bodybare_pony.jpg를 읽으므로 확정 뒤 다시 돌리지 말 것)
import json,numpy as np,sys
from PIL import Image
D='chars/mayparker/';M=json.load(open(D+'maybare_pony_game.json'))
src=np.array(Image.open(D+'uni/bodybare_pony.jpg').convert('RGB')).astype(float);S=src.shape[0]
rng=np.random.default_rng(3);STR=rng.random(4096)   # 머리카락 결(x 방향 줄무늬)
def curve(x,drop,peak):
  ax=np.abs(x);y=8.36-drop-0.9*x*x-6*np.maximum(ax-.38,0)**2
  return y-peak*np.exp(-(x/.07)**2)+0*ax
def make(name,drop,peak,w):
  A=src.copy();acc=np.zeros(A.shape[:2])
  for m in M['meshes']:
    if m['name'] not in('body','head2'):continue
    P=np.array(m['pos']);U=np.array(m['uv']);F=np.array(m['idx']).reshape(-1,3);C=P[F].mean(1)
    sel=(C[:,2]>.55)&(C[:,1]>7.6)&(np.abs(C[:,0])<.75)
    for f in F[sel]:
      uv=np.array([(U[i][0]*S,(1-U[i][1])*S) for i in f]);p=P[f]
      x0,y0=np.floor(uv.min(0)).astype(int);x1,y1=np.ceil(uv.max(0)).astype(int)
      xs,ys=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));q=np.stack([xs.ravel()+.5,ys.ravel()+.5],1)
      T=np.array([uv[1]-uv[0],uv[2]-uv[0]]).T
      if abs(np.linalg.det(T))<1e-9:continue
      l=np.linalg.solve(T,(q-uv[0]).T).T;b=np.c_[1-l.sum(1),l];ok=(b>=-.02).all(1)
      if not ok.any():continue
      b=b[ok];X=b@p;px=xs.ravel()[ok]%S;py=ys.ravel()[ok]%S
      j=STR[(np.round((X[:,0]+1)*900)).astype(int)%4096]   # 가닥마다 머리선 들쭉날쭉
      yh=curve(X[:,0],drop,peak)-(j-.5)*w*.8
      a=np.clip((X[:,1]-yh)/w+.5,0,1);a=a*a*(3-2*a)*(.8+.2*j)
      acc[py,px]=np.maximum(acc[py,px],a)
  hc=np.array([84,56,38.]);A=A*(1-acc[...,None])+hc*acc[...,None]
  Image.fromarray(A.clip(0,255).astype(np.uint8)).save(D+f'_hl/bp_{name}.jpg',quality=92)
  N=json.loads(json.dumps(M))
  for m in N['meshes']:m['tex']=('_hl/bp_'+name+'.jpg' if m['name'] in('body','head2') else m['tex']);m['tex']='../'+m['tex']
  json.dump(N,open(D+f'_hl/pony_{name}.json','w'),separators=(',',':'))
for name,drop,peak,w in [('B',0,0,.05),('C',.07,0,.06),('D',.12,.05,.06)]:make(name,drop,peak,w);print(name)
N=json.loads(json.dumps(M))
for m in N['meshes']:m['tex']='../'+m['tex']
json.dump(N,open(D+'_hl/pony_A.json','w'),separators=(',',':'))
