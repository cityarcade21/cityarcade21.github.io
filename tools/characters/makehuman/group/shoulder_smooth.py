# 어깨 피부 무게 부드럽게(2026-12-13 신체오류수정1): 두 팔을 들면 겨드랑이~가슴 윗부분에 날카로운 주름이 생기는 것을 줄인다.
# 위팔·쇄골·윗몸(spine_03·spine_02) 사이 무게가 좁은 띠에서 갑자기 바뀌는 곳을 몸 면을 따라 고르게 편다. 다른 뼈(가슴·목 등) 무게는 그대로.
# python3 shoulder_smooth.py <in.json> <out.json> [반복=N] [세기=K] [넓힘=R]   (환경 변수 N K R로도)
import json,sys,os
import numpy as np
inp,out=sys.argv[1],sys.argv[2]
N=int(os.environ.get('N',sys.argv[3] if len(sys.argv)>3 else 30)); K=float(os.environ.get('K',sys.argv[4] if len(sys.argv)>4 else 0.5)); R=int(os.environ.get('R',sys.argv[5] if len(sys.argv)>5 else 3))
d=json.load(open(inp)); names=[b['name'] for b in d['bones']]; bi={n:i for i,n in enumerate(names)}
SET=[bi[n] for n in ['spine_02','spine_03','clavicle_l','clavicle_r','upperarm_l','upperarm_r'] if n in bi]
ARM=[bi[n] for n in ['upperarm_l','upperarm_r','clavicle_l','clavicle_r'] if n in bi]
for m in d['meshes']:
  if m['name']!='body': continue
  P=np.array(m['pos'],float).reshape(-1,3); n=len(P)
  SI=np.array(m['skinIndex']).reshape(-1,4); SW=np.array(m['skinWeight'],float).reshape(-1,4)
  W=np.zeros((n,len(names)))
  for j in range(4): np.add.at(W,(np.arange(n),SI[:,j]),SW[:,j])
  # 같은 자리 점(uv 이음매) 묶기
  key=np.round(P*1e4).astype(np.int64); _,grp=np.unique(key,axis=0,return_inverse=True); grp=grp.ravel(); G=grp.max()+1
  Wg=np.zeros((G,len(names))); cnt=np.bincount(grp,minlength=G).astype(float)
  np.add.at(Wg,grp,W); Wg/=cnt[:,None]
  F=grp[np.array(m['idx']).reshape(-1,3)]
  E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); E=np.concatenate([E,E[:,::-1]]); E=E[E[:,0]!=E[:,1]]
  E=np.unique(E,axis=0)
  deg=np.bincount(E[:,0],minlength=G).astype(float)
  # 범위: 팔·쇄골 무게와 윗몸 무게가 섞인 띠 + R고리 넓힘, 가장자리는 약하게
  arm=Wg[:,ARM].sum(1); mix=(arm>0.02)&(arm<0.98)
  mask=mix.astype(float)
  for r in range(R):
    nb=np.zeros(G); np.maximum.at(nb,E[:,0],mask[E[:,1]]); mask=np.maximum(mask,nb*(0.7))
  sub=Wg[:,SET].copy(); tot=sub.sum(1)
  for it in range(N):
    acc=np.zeros_like(sub); np.add.at(acc,E[:,0],sub[E[:,1]]); avg=acc/np.maximum(deg,1)[:,None]
    sub=sub+(K*mask)[:,None]*(avg-sub)
    s=sub.sum(1); sub*= (tot/np.maximum(s,1e-9))[:,None]
  Wg[:,SET]=sub
  Wv=Wg[grp]
  # 큰 것 4개만, 합 1
  top=np.argsort(-Wv,1)[:,:4]; tw=np.take_along_axis(Wv,top,1); tw/=np.maximum(tw.sum(1,keepdims=True),1e-9)
  m['skinIndex']=top.ravel().astype(int).tolist(); m['skinWeight']=np.round(tw.ravel(),5).tolist()
  print('body verts',n,'smoothed',int((mask>0).sum()),'of',G)
json.dump(d,open(out,'w'))
