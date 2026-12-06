# K 가슴 키우고 가운데로 모으기(공간 변형 방식): 가슴 밑면 중심 c를 기준으로 S배 키우고 t만큼 옮긴 뒤, 둘레는 부드럽게 0으로.
# 가슴이 아닌 살(가슴판)은 원래 몸 표면 위에서만 미끄러지게 되돌려 몸통 윤곽이 안 변한다. 가운데 선은 넘지 않게 눌러 맞닿게.
# python3 bust2.py base.json 출력.json    S: 크기 배, TX: 안쪽으로, TY: 위(+)/아래(-), MORPH=파일: morph 형식으로도 저장
import json,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from garment import Body
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); B=Body(M); P=B.P.copy(); N0=B.N
S=E('S',1.25); SZ=E('SZ',1.6); TX=E('TX',0.1); TY=E('TY',-0.03); R0=E('R0',0.62); R1=E('R1',R0+1.8*(S-1)+0.2); G=E('G',0.03)
trunk=~B.isarm&~B.ishead
ap=P[(np.abs(P[:,0])<1.6)&(P[:,1]>3.3)&(P[:,1]<5.0)&trunk]; ap=ap[np.argmax(ap[:,2])]; BX,BY=abs(ap[0]),ap[1]
u=np.abs(P[:,0]); sg=np.where(P[:,0]>=0,1.,-1.); y=P[:,1]; z=P[:,2]
# 가슴 없는 가슴판(높이 h = 그 위로 솟은 정도)
ell=((u-BX)/0.8)**2+((y-BY)/np.where(y>BY,0.9,0.75))**2
kn=trunk&(z>0)&(ell>1.25)&(u<2.0)&(y>2.8)&(y<6.0)
kx=np.stack([u[kn],y[kn]],1); _,ki=np.unique(np.round(kx,3),axis=0,return_index=True)
plate=RBFInterpolator(kx[ki],z[kn][ki],kernel='thin_plate_spline',smoothing=0.002)
zp=plate(np.stack([u,y],1)); h=np.where(trunk&(z>0.2)&(ell<1.6),np.maximum(z-zp,0),0)
c=np.array([BX+E('CX',0),BY+E('CY',0),ap[2]-E('DEPTH',0.45)])
Q=np.stack([u,y,z],1); d=np.linalg.norm(Q-c,axis=1)
sm=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
w=sm((R1-d)/(R1-R0))*sm(z/0.6)*sm((E('XO',2.1)-u)/0.35)*trunk
t=np.array([-TX,TY,E('TZ',0)])
D=Q-c; D[:,2]=np.maximum(D[:,2],0)   # 가슴 밑면보다 뒤쪽 살은 뒤로 밀지 않음
Q2=Q+w[:,None]*(D*np.array([S-1,S-1,SZ-1])+t)
om=np.maximum(1-sm((z-c[2]-E('ZW',0.05))/E('ZWW',0.12)),sm((d-1.0)/0.3)) if E('OMZ',1)>0 else sm((d-RB*0.85)/(RB*0.3))
# 가슴판 살은 가운데 선 가까이에서 안쪽으로 덜 끌려가게(가운데에 점이 몰려 생기는 흠 방지)
dx=Q2[:,0]-u; Q2[:,0]=u+dx*((1-om**4)+om**4*sm(u/E('MIDW',0.4)))
# 봉긋하게: 가슴 점을 공(중심 cs, 반지름 RR) 쪽으로 당겨 둥글게(ROUND 0~1)
RO=E('ROUND',0)
if RO>0:
    cs=c+t+np.array([0,E('RCY',0),E('RCZ',0)]); RR=E('RR',0.5*(0.65*S+0.45*SZ))
    be=w*sm((z-c[2]-0.03)/0.15); V=Q2-cs; L=np.linalg.norm(V,axis=1)+1e-9
    Q2=Q2+(RO*be)[:,None]*(cs+V/L[:,None]*RR-Q2)
    gq=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); NGq=gq.max()+1; Fq=gq[B.F]
    eq=np.concatenate([Fq[:,[0,1]],Fq[:,[1,2]],Fq[:,[2,0]]]); eq=np.unique(np.sort(eq,1),axis=0); eq=eq[eq[:,0]!=eq[:,1]]
    msk=(sg>0)[eq[:,0]]==(sg>0)[eq[:,1]] if False else np.ones(len(eq),bool)
    sgn3=np.stack([sg,np.ones(len(P)),np.ones(len(P))],1)
    for _ in range(int(E('RELAX',0))):
        X=Q2*sgn3; Pg=np.zeros((NGq,3)); Pg[gq]=X; acc=np.zeros((NGq,3)); cnt=np.zeros(NGq)
        np.add.at(acc,eq[:,0],Pg[eq[:,1]]); np.add.at(acc,eq[:,1],Pg[eq[:,0]]); np.add.at(cnt,eq[:,0],1); np.add.at(cnt,eq[:,1],1)
        avg=(acc/np.maximum(cnt,1)[:,None])[gq]*sgn3
        Q2=Q2+(avg-Q2)*(0.5*be)[:,None]
        V=Q2-cs; L=np.linalg.norm(V,axis=1)+1e-9; Q2=Q2+(RO*be)[:,None]*(cs+V/L[:,None]*RR-Q2)
# 가슴판 살은 원래 표면으로 되돌림(가장 가까운 원래 가슴판 점의 접평면)
RB=E('RB',0.72); wall=trunk&((d>RB) if E('OMZ',1)<=0 else ((z-c[2]<0.05)|(d>1.0))); tr=cKDTree(Q[wall]); Nm=N0*np.stack([sg,np.ones(len(P)),np.ones(len(P))],1)
mv=(w>1e-4)&(om>0)
_,j=tr.query(Q2[mv]); qj=Q[wall][j]; nj=Nm[wall][j]
off=((Q2[mv]-qj)*nj).sum(1); Q2[mv]-=(om[mv]*off)[:,None]*nj
# 가운데 선: 넘지 않게 부드럽게 눌러 붙임
x2=Q2[:,0]; k=w>1e-4; x2[k]=G*np.logaddexp(0,x2[k]/G)-G*np.log(2)*np.exp(-np.maximum(x2[k],0)/G)   # u=0은 0에 남음
P2=np.stack([sg*Q2[:,0],Q2[:,1],Q2[:,2]],1); P2[~k]=P[~k]
# 늘어난 면의 모난 곳을 둥글게: 가슴 점만 이웃 평균으로 살짝(같은 자리 점은 묶어서)
gw=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); NG=gw.max()+1; Fg=gw[B.F]
ed=np.concatenate([Fg[:,[0,1]],Fg[:,[1,2]],Fg[:,[2,0]]]); ed=np.unique(np.sort(ed,1),axis=0); ed=ed[ed[:,0]!=ed[:,1]]
sw=(w*np.maximum(sm((z-c[2]-0.02)/0.1),E('LAPW',0)))[:,None]*E('LAP',0.5)
for _ in range(int(E('LAPN',3))):
    Pg=np.zeros((NG,3)); Pg[gw]=P2; acc=np.zeros((NG,3)); cnt=np.zeros(NG)
    np.add.at(acc,ed[:,0],Pg[ed[:,1]]); np.add.at(acc,ed[:,1],Pg[ed[:,0]]); np.add.at(cnt,ed[:,0],1); np.add.at(cnt,ed[:,1],1)
    avg=(acc/np.maximum(cnt,1)[:,None])[gw]; x0=np.abs(P2[:,0]).copy(); P2=P2+(avg-P2)*sw
    mid=(u<1e-4); P2[mid,0]=0
print('c',np.round(c,2),'R1',round(R1,2),'moved',int(k.sum()),'max move',round(float(np.linalg.norm(P2-P,axis=1).max()),2))
F=B.F; fn=np.cross(P2[F[:,1]]-P2[F[:,0]],P2[F[:,2]]-P2[F[:,0]]); N=np.zeros_like(P2)
for i in range(3): np.add.at(N,F[:,i],fn)
g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g.max()+1,3)); np.add.at(a,g,N); N=a[g]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
b=B.mesh; Nb=np.array(b['n'],float).reshape(-1,3); s=sm(w/0.03)[:,None]; Nn=Nb*(1-s)+N*s; Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-12
cl=k&(np.abs(P2[:,0])<E('MIDN',0.05)); Nn[cl,0]*=0.3; Nn[cl]/=np.linalg.norm(Nn[cl],axis=1)[:,None]+1e-12
b['pos']=np.round(P2,5).tolist(); b['n']=np.round(Nn,3).ravel().tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'))
