# 가슴을 바꾼 몸(mound.py 결과)에 이미 만든 원피스를 맞추기(요정10, 2026-12-11):
#   python3 -I dressfit.py <옛 몸 모델(mannequin 결과)> <새 몸 모델(mound 결과)> <옷 입은 모델(f.json)> <출력.json>
# dress.py는 뼈대 붙이기 전의 몸으로 옷을 만들어 mound 결과와 맞지 않는다. 그래서 가로 단면마다 옛 몸·새 몸의 팽팽한 둘레(볼록 껍질) 반지름을 재고,
# 그 차이만큼 옷 점을 안팎으로 옮긴다(팽팽한 천 dress.py HULLK=1과 같은 생각). 옷이 새 몸 둘레보다 GAP(0.02) 안쪽이면 밖으로 민다.
# 출력의 몸은 새 몸의 점 자리를 쓰고 피부 그림은 옷 입은 모델 것을 그대로 둔다.
import sys,json,os,numpy as np
E=lambda k,d: float(os.environ.get(k,d))
Mo,Mn,M=[json.load(open(a)) for a in sys.argv[1:4]]; dst=sys.argv[4]
bd=lambda X,n='body':[m for m in X['meshes'] if m['name']==n][0]
names=[b['name'] for b in Mo['bones']]; arm=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names])
b0=bd(Mo); Po=np.array(b0['pos'],float).reshape(-1,3); Pn=np.array(bd(Mn)['pos'],float).reshape(-1,3)
si=np.array(b0['skinIndex']).reshape(-1,4); sw=np.array(b0['skinWeight'],float).reshape(-1,4); aw=(arm[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
mv=np.linalg.norm(Pn-Po,axis=1)>1e-5; ylo,yhi=Po[mv,1].min()-0.3,Po[mv,1].max()+0.3; tor=aw<E('AW',.3)
zc=Po[tor&(Po[:,1]>ylo)&(Po[:,1]<yhi),2].mean(); NU=144; TH=np.linspace(-np.pi,np.pi,NU,endpoint=False); YS=np.arange(ylo,yhi,0.05); dir_=np.stack([np.sin(TH),np.cos(TH)],1)
def hull(p):
    p=p[np.lexsort((p[:,1],p[:,0]))]; cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); lo=[]; up=[]
    for q in p:
        while len(lo)>1 and cr(lo[-2],lo[-1],q)<=0: lo.pop()
        lo.append(q)
    for q in p[::-1]:
        while len(up)>1 and cr(up[-2],up[-1],q)<=0: up.pop()
        up.append(q)
    return np.array(lo[:-1]+up[:-1])
def radii(P):
    R=np.zeros((len(YS),NU))
    for i,y0 in enumerate(YS):
        m=tor&(np.abs(P[:,1]-y0)<E('SL',.16)); q=np.stack([P[m,0],P[m,2]-zc],1); q=np.concatenate([q,q*[-1,1]]); h=hull(q); a=h; b=np.roll(h,-1,0); e=b-a
        den=dir_[:,None,0]*e[None,:,1]-dir_[:,None,1]*e[None,:,0]; den=np.where(np.abs(den)<1e-12,1e-12,den)
        t=(a[None,:,0]*e[None,:,1]-a[None,:,1]*e[None,:,0])/den; u=(a[None,:,0]*dir_[:,None,1]-a[None,:,1]*dir_[:,None,0])/den
        t=np.where((t>0)&(u>=-1e-9)&(u<=1+1e-9),t,np.inf); R[i]=t.min(1)
    return R
Ro,Rn=radii(Po),radii(Pn); D=Rn-Ro
def blur(A,sa,sv):
    k=np.arange(-8,9); g=np.exp(-k*k/(2*sa*sa)); g/=g.sum(); B=sum(w*np.roll(A,int(o),1) for o,w in zip(k,g)); g=np.exp(-k*k/(2*sv*sv)); g/=g.sum(); n=len(B); return sum(w*B[np.clip(np.arange(n)+int(o),0,n-1)] for o,w in zip(k,g))
D=blur(D,E('BA',2.0),E('BV',2.5)); Rs=blur(Rn,E('BA',2.0),E('BV',2.5))
def samp(G,th,y):
    fi=np.clip((y-YS[0])/0.05,0,len(YS)-1); i0=np.floor(fi).astype(int); i1=np.minimum(i0+1,len(YS)-1); a=fi-i0
    fj=((th+np.pi)/(2*np.pi)*NU)%NU; j0=np.floor(fj).astype(int)%NU; j1=(j0+1)%NU; c=fj-np.floor(fj)
    return (G[i0,j0]*(1-c)+G[i0,j1]*c)*(1-a)+(G[i1,j0]*(1-c)+G[i1,j1]*c)*a
dr=bd(M,'dress'); Q=np.array(dr['pos'],float).reshape(-1,3); th=np.arctan2(Q[:,0],Q[:,2]-zc); r=np.hypot(Q[:,0],Q[:,2]-zc)
w=np.clip((Q[:,1]-ylo)/0.25,0,1)*np.clip((yhi-Q[:,1])/0.25,0,1); r2=r+w*samp(D,th,Q[:,1]); r2=r2+w*np.maximum(0,samp(Rs,th,Q[:,1])+E('GAP',.035)-r2)
Q[:,0]=np.sin(th)*r2; Q[:,2]=zc+np.cos(th)*r2; dr['pos']=Q.round(4).tolist(); bd(M)['pos']=Pn.tolist()
json.dump(M,open(dst,'w')); print('dressfit y %.2f~%.2f zc %.2f max out %.3f max in %.3f moved %d'%(ylo,yhi,zc,(r2-r).max(),(r2-r).min(),int((np.abs(r2-r)>1e-3).sum())))
