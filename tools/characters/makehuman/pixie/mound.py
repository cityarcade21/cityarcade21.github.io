# 가슴을 새로 올리기(요정9, 2026-12-11): python3 -I mound.py <마네킹 모델.json> <출력.json>
# dome.py가 벌어지고 처져 보인 세 가지 까닭을 고친 도구다.
#   ① 옛 가슴을 지우고(가슴 밑 몸통 면을 둘레 살로부터 되살림) 그 위에 새 봉우리를 높이 지도로 올린다 → 옛 가슴 끝의 볼록함이 비탈에 남지 않는다.
#      촘촘한 가슴 끝 점들은 새 꼭대기 자리로 옮겨 심는다(펼친 몸통 면 위에서 미끄러뜨림).
#   ② 밑선은 새 봉우리의 아래 반지름(RYD)으로 정해진다 → 옛 처진 윤곽이 남지 않는다.
#   ③ 봉우리 밑면이 가운데 선을 넘어가면(RXI > SC) 두 봉우리가 가운데에서 만나 골이 생긴다 → 따로 채우기가 필요 없다.
# 좌표: 몸통을 세로 축 둘레의 통으로 보고 펼친다. s=가운데 선에서 옆으로 잰 길이, y=높이. 단위 약 10cm.
# 값(환경변수):
#   (아래 값은 정면에서 본 가로 u·세로 y 기준)
#   SC 밑면 중심의 가로 자리(0.6)  YC 밑면 중심 높이=옛 가슴 끝 높이에서 위로(0.15)
#   RXI 안쪽 반지름(0.6) RXO 바깥 반지름(0.6) RYU 위 반지름(0.75) RYD 아래 반지름(0.5)
#   AX 꼭대기를 밑면 중심에서 바깥(+)/안(-)으로(0) AY 꼭대기를 위로(0.05)
#   H 가슴뼈 앞면보다 앞으로 나온 높이(0.4)
#   AL·BL 아래쪽 옆모습, AU·BU 위쪽 옆모습: 높이=(1-ρ^A)^B. (2,0.5)=공 조각, (2,1)=포물선, (2,2)=종, (1,1)=원뿔
#   BACK 덩어리가 몸통에 묻힌 깊이(0.25, 클수록 둘레가 또렷) TILT 바닥 판 기울기(0.3) CV 바닥 판이 옆으로 갈수록 뒤로 휘는 정도(0.15) KL·KU 덩어리와 몸통이 만나는 선의 부드러움 아래·위(0.04, 0.12)
#   MIDK 가운데 선 높이 배율(1=그대로, 작을수록 골 깊게) MIDW 그 폭(0.15)
#   SMN·SMK 마무리 고르기(4, 0.5)  FLAT=1이면 봉우리 없이 지우기만(몸통 면 확인용)
# 몸(body)에만 적용한다. mannequin.py 다음에 돌린다. 옷은 그 뒤에 다시 만들 것.
import sys,json,os,numpy as np
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); dst=sys.argv[2]
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
names=[b['name'] for b in M['bones']]; arm=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names])
B={b['name']:b['head'] for b in M['bones']}; bd=[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(bd['pos'],float).reshape(-1,3); I=np.array(bd['idx']).reshape(-1,3)
si=np.array(bd['skinIndex']).reshape(-1,4); sw=np.array(bd['skinWeight'],float).reshape(-1,4); aw=(arm[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9); tw=sm(1-aw/0.5)
u=np.abs(P[:,0]); sg=np.where(P[:,0]>=0,1.,-1.); y=P[:,1]; z=P[:,2]
# 옛 가슴 끝
ch=np.nonzero((aw<0.05)&(y>B['spine_03'][1])&(y<B['upperarm_l'][1])&(u>0.3)&(u<1.3))[0]; ap=ch[z[ch].argmax()]
band=(aw<0.05)&(np.abs(y-y[ap])<0.8); Z0=(z[band].max()+z[band].min())/2
phi=np.arctan2(u,z-Z0); r=np.hypot(u,z-Z0)
# 옛 가슴 자리(펼친 면에서 타원)와 둘레 살
RB=float(np.median(r[band&(phi<0.25)])); s=phi*RB; a0=np.array([s[ap],y[ap]])
def ell(qs,qy,c,ri,ro,ru,rd):
    ds=qs-c[0]; dy=qy-c[1]; return np.hypot(ds/np.where(ds<0,ri,ro),dy/np.where(dy>0,ru,rd))
e0=ell(s,y,a0,E('XI',.5),E('XO',.85),E('XU',.85),E('XD',.7))
front=sm((2.0-phi)/0.3)
ring=np.nonzero((aw<0.05)&(e0>=1)&(phi<2.0)&(y>a0[1]-1.9)&(y<a0[1]+1.75))[0]
key=np.unique(np.round(P[ring],4),axis=0,return_index=True)[1]; ring=ring[key]
rs=np.random.RandomState(1); ring=ring[rs.permutation(len(ring))[:650]]
X=np.stack([s[ring],y[ring]],1); V=r[ring]; mir=X[:,0]<0.5; X=np.concatenate([X,X[mir]*[-1,1]]); V=np.concatenate([V,V[mir]])
def K(A,Bp):
    d2=((A[:,None,:]-Bp[None,:,:])**2).sum(-1); return 0.5*d2*np.log(np.maximum(d2,1e-12))
n=len(X); A=np.zeros((n+3,n+3)); A[:n,:n]=K(X,X)+E('LAM',2e-3)*np.eye(n); A[:n,n:]=np.c_[np.ones(n),X]; A[n:,:n]=A[:n,n:].T
co=np.linalg.solve(A,np.r_[V,0,0,0])
def wall(qs,qy):
    Q=np.stack([qs,qy],1); out=np.zeros(len(Q))
    for i in range(0,len(Q),4000): q=Q[i:i+4000]; out[i:i+4000]=K(q,X)@co[:n]+co[n]+q@co[n+1:]
    return out
# 새 봉우리
SC,YC=E('SC',.6),a0[1]+E('YC',.15); c1=np.array([SC,YC]); RI,RO,RU,RD=E('RXI',.6),E('RXO',.6),E('RYU',.75),E('RYD',.5)
a1=c1+np.array([E('AX',0),E('AY',.05)]); H=E('H',.4)
# 촘촘한 점 옮겨 심기: 옛 가슴 끝 → 새 꼭대기
near=(e0<2.6)&(phi<2.3)&(np.abs(y-a0[1])<2.6); idx=np.nonzero(near)[0]
dist=np.hypot(s[idx]-a0[0],y[idx]-a0[1]); wv=sm((E('RW',1.5)-dist)/(E('RW',1.5)-0.25))*tw[idx]*front[idx]
s1=s.copy(); y1=y.copy(); s1[idx]=np.maximum(s[idx]+(a1[0]-a0[0])*wv,np.minimum(s[idx],s[idx]*0.3+0.0)); y1[idx]=y[idx]+(a1[1]-a0[1])*wv
W=np.zeros(len(P)); W[idx]=sm((1.35-e0[idx])/0.35)*tw[idx]*front[idx]
wl0=np.zeros(len(P)); wl1=np.zeros(len(P)); wl0[idx]=wall(s[idx],y[idx]); wl1[idx]=wall(s1[idx],y1[idx])
res=(1-W)*(r-wl0)                       # 가슴이 아닌 살의 굴곡은 그대로 가져간다
def rho(qs,qy):
    lo=np.zeros(len(qs)); hi=np.ones(len(qs)); out=ell(qs,qy,c1,RI,RO,RU,RD)>=1
    for it in range(34):
        m=(lo+hi)/2; cm=c1[None,:]+(1-m)[:,None]*(a1-c1)[None,:]; f=ell(qs,qy,cm.T,RI,RO,RU,RD)-m; hi=np.where(f<0,m,hi); lo=np.where(f<0,lo,m)
    return np.where(out,1.0,(lo+hi)/2)
ph1=s1/RB; rw=np.where(near,wl1+res,r); U2=rw*np.sin(ph1); Z2=Z0+rw*np.cos(ph1); h=np.zeros(len(P))
if not E('FLAT',0):
    # 새 봉우리는 정면에서 본 (u,y) 위의 높이 지도다. 바닥 판은 가슴뼈 앞면(가운데 선의 몸통 면)에서 BACK만큼 뒤, 옆으로 갈수록 CV만큼 뒤로 휜다.
    # 몸통 면이 옆으로 꺼지는 자리까지 판이 메워 주므로 가슴이 넓고 둥글게 읽힌다(몸통 면에 수직으로만 올리면 좁은 뿔처럼 보였음).
    uu=U2[idx]; yy=y1[idx]; rr=rho(uu,yy); dy=yy-a1[1]; dn=np.hypot(uu-a1[0],dy)+1e-9; up=sm(0.5+0.5*dy/dn)
    ea=E('AL',2)+(E('AU',2)-E('AL',2))*up; eb=E('BL',.6)+(E('BU',1.0)-E('BL',.6))*up
    zs=Z0+wall(np.zeros(len(idx)),yy); za=Z0+wall(np.zeros(1),a1[1:])[0]; zb=za+E('TILT',.3)*(zs-za)-E('BACK',.25)-E('CV',.15)*uu**2   # TILT 1=바닥 판이 가슴뼈 비탈을 따라감(위가 꺼져 처져 보임), 0=곧은 판(위가 차오름)
    T=zb+(H+E('BACK',.25))*np.clip(1-rr**ea,0,1)**eb          # 몸통에 BACK만큼 묻힌 둥근 덩어리. H는 가슴뼈 앞면보다 앞으로 나온 높이
    edge=np.clip(1-rr**E('EN',8),0,1)**E('EB',.7)
    kk=E('KL',.04)+(E('KU',.12)-E('KL',.04))*up; d=T-Z2[idx]         # 덩어리와 몸통 면을 부드럽게 합친다(아래는 또렷하게 KL, 위는 완만하게 KU)
    h[idx]=np.maximum((d+np.sqrt(d*d+kk*kk))/2-kk*kk/(4*(np.abs(d)+kk)),0)*edge*(E('MIDK',1)+(1-E('MIDK',1))*sm(uu/E('MIDW',.15)))*tw[idx]*sm((E('UMAX',1.3)-uu)/0.25)   # 옆구리 가파른 면은 올리지 않는다(구겨짐)
Z2=Z2+h
P2=np.where(near[:,None],np.stack([sg*np.maximum(U2,0),y1,Z2],1),P); P2[u<1e-4,0]=0
# 마무리 고르기(같은 자리 점은 하나로 묶어서)
g=np.unique(np.round(P,5),axis=0,return_inverse=True)[1].ravel(); F=g[I]; ed=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); ed=np.unique(np.sort(ed,1),axis=0); ed=ed[ed[:,0]!=ed[:,1]]
w=np.zeros(g.max()+1); np.maximum.at(w,g,np.maximum(W,sm(h/(0.1*H+1e-9)))); w*=E('SMK',.5)
for it in range(int(E('SMN',4))):
    G=np.zeros((g.max()+1,3)); G[g]=P2; acc=np.zeros_like(G); cnt=np.zeros(len(G)); np.add.at(acc,ed[:,0],G[ed[:,1]]); np.add.at(acc,ed[:,1],G[ed[:,0]]); np.add.at(cnt,ed[:,0],1); np.add.at(cnt,ed[:,1],1)
    G=G+(acc/np.maximum(cnt,1)[:,None]-G)*w[:,None]; P2=G[g]; P2[u<1e-4,0]=0
bd['pos']=P2.reshape(np.array(bd['pos']).shape).tolist(); json.dump(M,open(dst,'w'))
rr_=np.abs(wall(X[:,0],X[:,1])-V)
print('mound old apex s,y',np.round(a0,2),'new apex',np.round(a1,2),'RB %.2f Z0 %.2f'%(RB,Z0),'ring',len(ring),'fit err %.3f'%rr_.max(),'wall at old apex %.2f (was %.2f)'%(wall(a0[:1],a0[1:])[0],r[ap]),'moved',int((np.abs(P2-P).max(1)>1e-3).sum()),'front z %.2f'%P2[near][:,2].max())
