# 메이 레이스 속옷(chars/mayparker/outfits/lace.json)을 미진 몸에 옮겨 입히기 (2026-12-26 미진5, 사용자 "메이의 레이스속옷 흰색 입어보기")
# 저장소 뿌리에서: python3 tools/mijin_lace.py [저장.json]   (기본 chars/mijin/outfits/lace.json)
#  메이·미진 몸은 살 그림 자리(uv)가 같다 → 옷 점마다 가장 가까운 메이 몸 삼각형 위 자리와 살에서 뜬 높이를 재고, 미진 몸의 같은 자리에 같은 높이로 놓는다.
#  살에서 멀리 뜬 점(컵 사이 이음·리본)은 이웃과 이동량을 고르게. 살에서 뜨는 높이는 메이에서 재던 값에 맞춘다(가장 낮게는 LOW). 뼈 무게는 미진 몸의 그 자리 것.
#  그림: 윗옷은 미진용(chars/mijin/lace_top_<색>.png — 컵 아래 와이어 선을 미진 몸에 맞춰 다시 그은 것, tools/mijin_lace_fit.sh), 아랫옷 흰색은 메이 것을 같이 씀
import json,sys,os,numpy as np
from scipy.spatial import cKDTree
OUT=sys.argv[1] if len(sys.argv)>1 else 'chars/mijin/outfits/lace.json';LOW=float(os.environ.get('LOW',.03));STRAP=float(os.environ.get('STRAP',.04));SM=int(os.environ.get('SM',30))
M=json.load(open('chars/mayparker/maybare_game.json'));J=json.load(open('chars/mijin/mijin_game.json'));O=json.load(open('chars/mayparker/outfits/lace.json'))
assert [b['name'] for b in M['bones']]==[b['name'] for b in J['bones']]
A=lambda m,k,n:np.array(m[k],float).reshape(-1,n)
kb=M['meshes'][0];tb=J['meshes'][0];kp,ku,tp,tu=A(kb,'pos',3),A(kb,'uv',2),A(tb,'pos',3),A(tb,'uv',2);kt=np.array(kb['idx']).reshape(-1,3);tt_=np.array(tb['idx']).reshape(-1,3)
d,j=cKDTree(tu).query(ku);assert d.max()<1e-3,d.max();j=j.ravel()
def vnorm(p,t):                                           # 같은 자리 점을 합친 법선
  _,inv=np.unique(p.round(3),axis=0,return_inverse=True);inv=inv.ravel();fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);n=np.zeros((inv.max()+1,3))
  for c in range(3):np.add.at(n,inv[t[:,c]],fn)
  n=n[inv];return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
kN=vnorm(kp,kt);tN=vnorm(tp,tt_);mp=tp[j];mN=tN[j]         # 메이 몸 점 → 미진 몸 자리·법선
TW=np.zeros((len(tp),len(J['bones'])));ti=np.array(tb['skinIndex']).reshape(len(tp),-1);tw=A(tb,'skinWeight',ti.shape[1])
for c in range(ti.shape[1]):np.add.at(TW,(np.arange(len(tp)),ti[:,c]),tw[:,c])
mW=TW[j]
cen=kp[kt].mean(1);tc=cKDTree(cen)
def bind(x):                                              # 가장 가까운 메이 몸 삼각형 위 자리
  _,c=tc.query(x,k=24);tr=kt[c];a,b,c_=kp[tr[...,0]],kp[tr[...,1]],kp[tr[...,2]]
  v0,v1,v2=b-a,c_-a,x[:,None]-a;d00=(v0*v0).sum(-1);d01=(v0*v1).sum(-1);d11=(v1*v1).sum(-1);d20=(v2*v0).sum(-1);d21=(v2*v1).sum(-1);den=d00*d11-d01*d01+1e-12
  v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;B=np.stack([1-v-w,v,w],-1).clip(0);B/=B.sum(-1,keepdims=True)
  P=B[...,0:1]*a+B[...,1:2]*b+B[...,2:3]*c_;m=np.linalg.norm(x[:,None]-P,axis=-1).argmin(1);r=np.arange(len(x));return tr[r,m],B[r,m]
n=6;bw=np.array([((a+.33)/n,(c+.33)/n,1-(a+.33)/n-(c+.33)/n) for a in range(n) for c in range(n-a)])   # 미진 몸 면 위 촘촘한 점(밀어낼 때 높이 재기)
Q=np.einsum('kj,fjd->fkd',bw,tp[tt_]).reshape(-1,3);QN=np.einsum('kj,fjd->fkd',bw,tN[tt_]).reshape(-1,3);QN/=np.linalg.norm(QN,axis=1,keepdims=True)+1e-9;tq=cKDTree(Q)
for m in O['meshes']:
  x=A(m,'pos',3);tr,B=bind(x);mix=lambda a:(a[tr]*B[...,None]).sum(1);un=lambda a:a/(np.linalg.norm(a,axis=1,keepdims=True)+1e-9)
  Pk=mix(kp);Nk=un(mix(kN));off=x-Pk;sd=(off*Nk).sum(1);tan=off-sd[:,None]*Nk;far=np.linalg.norm(off,axis=1)
  y=mix(mp)+sd[:,None]*un(mix(mN))+tan;D=y-x
  _,inv=np.unique(x.round(3),axis=0,return_inverse=True);inv=inv.ravel();t=inv[np.array(m['idx']).reshape(-1,3)]
  E=np.unique(np.concatenate([t[:,[0,1]],t[:,[1,0]],t[:,[1,2]],t[:,[2,1]],t[:,[0,2]],t[:,[2,0]]]),axis=0);nn=inv.max()+1;cnt=np.zeros(nn);np.add.at(cnt,inv,1);deg=np.zeros(nn);np.add.at(deg,E[:,0],1);deg=np.maximum(deg,1)
  def sm(v,it,w=None):
    u=np.zeros((nn,v.shape[1]));np.add.at(u,inv,v);u/=cnt[:,None];ww=None if w is None else (np.bincount(inv,w,nn)/cnt)[:,None]
    for _ in range(it):
      a=np.zeros_like(u);np.add.at(a,E[:,0],u[E[:,1]]);a/=deg[:,None];u=.5*u+.5*a if ww is None else u+ww*(a-u)
    return u[inv]
  D=sm(D,SM,((far-.1)/.25).clip(.15,1));y=x+D             # 살에 붙은 점은 조금만, 뜬 점은 많이 고르게(가장자리 톱니·이음 꺾임 막기)
  tg=np.clip(sd,LOW,.35)                                    # 살에서 뜨는 높이는 메이에서 재던 그대로(옆 띠·어깨끈은 메이에서 4~6mm로 붙어 있음. 한꺼번에 MIN으로 띄우면 겨드랑이 아래 띠가 네모나게 떠 보임)
  st=np.zeros(len(x),bool);st[m.get('laceSatin',[])]=True;tg[st]=np.minimum(tg[st],STRAP)   # 새틴 끈(어깨끈)은 살에 더 붙임: 메이에서 어깨 위 1cm까지 떠 있어, 미진 어깨 위로 끈이 고리처럼 솟아 보임
  hug=np.zeros(len(x),bool)
  if m['name']=='lacebot' and os.environ.get('HUG'):hug[:]=True;tg=np.minimum(tg,float(os.environ['HUG']))   # 아랫옷을 살에 붙임(마른 몸에서 가랑이 끝·앞판이 떠 틈이 보이는 것 막기, 2026-12-27 미진6)
  for _ in range(10):                                      # 그보다 살에 가까우면 밖으로, 2mm 넘게 더 뜨면(살에 붙던 점만) 안으로
    dq,q=tq.query(y);h=((y-Q[q])*QN[q]).sum(1);need=(tg-h)*(dq<.8);need=np.where(need>0,need,np.where((need<-.02)&(far<.2),need+.02,0));need=np.where((st|hug)&(tg-h<0),tg-h,need);v=need[:,None]*QN[q];y=y+.5*v+.5*sm(v,1)
  dq,q=tq.query(y);h=((y-Q[q])*QN[q]).sum(1);print(m['name'],'점',len(y),'살에서 높이 최소 %.3f 중간 %.3f 최대 %.3f'%(h.min(),np.median(h),h.max()),'(메이에서 중간 %.3f)'%np.median(sd))
  W=mix(mW);k4=np.argsort(-W,1)[:,:4];w4=np.take_along_axis(W,k4,1);w4/=w4.sum(1,keepdims=True)
  if os.environ.get('DBG'):np.savez(os.environ['DBG']+m['name'],x=x,y=y,sd=sd,h=h,far=far,dom=np.argmax(W,1),idx=np.array(m['idx']))
  m['pos']=y.round(4).tolist();m['skinIndex']=k4.ravel().tolist();m['skinWeight']=w4.round(4).ravel().tolist();m['tex']='lace_top_white.png' if m['name']=='lacetop' else '../mayparker/uni/lace_bot_white.png'
O['base']='mijin_game.json';O['hide']=[];os.makedirs(os.path.dirname(OUT),exist_ok=True);json.dump(O,open(OUT,'w'),separators=(',',':'))
