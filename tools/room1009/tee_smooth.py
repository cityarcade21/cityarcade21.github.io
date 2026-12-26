# Room1009 케이 기본 옷(tee: 티+반바지) 겉면 매끈하게(2026-12-22 시티배포2, 사용자 "티 반바지 매끈하게" → 반바지 시안 D, 티 시안 A).
# 예전 티를 옮겨 오며 남은 구김·혹을 Taubin 평활(λ.5/μ-.53, 같은 자리 점은 한 점으로 묶음, 끝단 고정)로 펴고 법선을 다시 계산.
# 반복 수: shorts 25, tee 400. 이미 편 파일에 다시 돌리면 더 펴지므로 원본(git show b49a5107:room1009/outfits/tee.json)에서 돌린다.
# 사용: python3 tools/room1009/tee_smooth.py <원본 tee.json> <저장 tee.json>
import json,sys,numpy as np
IT={'shorts':25,'tee':400}
def proc(m,it):
  P=np.array(m['pos'],float).reshape(-1,3);I=np.array(m['idx']).reshape(-1,3)
  _,inv=np.unique(np.round(P,4),axis=0,return_inverse=True);inv=inv.ravel();nV=inv.max()+1
  Q=np.zeros((nV,3));np.add.at(Q,inv,P);Q/=np.bincount(inv,minlength=nV)[:,None]
  F=inv[I];E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);u,c=np.unique(E,axis=0,return_counts=True)
  bd=np.zeros(nV,bool);bd[u[c==1].ravel()]=True;deg=np.zeros(nV);np.add.at(deg,u[:,0],1);np.add.at(deg,u[:,1],1)
  def lap(X):
    S=np.zeros_like(X);np.add.at(S,u[:,0],X[u[:,1]]);np.add.at(S,u[:,1],X[u[:,0]]);d=S/np.maximum(deg,1)[:,None]-X;d[bd]=0;return d
  for _ in range(it):Q=Q+.5*lap(Q);Q=Q-.53*lap(Q)
  m['pos']=[[round(a,4) for a in r] for r in Q[inv]]
  fn=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);VN=np.zeros_like(Q)
  for k in range(3):np.add.at(VN,F[:,k],fn)
  VN/=np.linalg.norm(VN,axis=1,keepdims=True)+1e-12;N=VN[inv];N0=np.array(m['n'],float).reshape(-1,3);s=np.sign((N*N0).sum(1));N*=np.where(s==0,1,s)[:,None]
  m['n']=[round(x,4) for x in N.ravel()]
S=json.load(open(sys.argv[1]))
for m in S['meshes']:proc(m,IT[m['name']])
json.dump(S,open(sys.argv[2],'w'),separators=(',',':'))
