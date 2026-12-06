# 엉덩이 크기 시안(2026-12-06 케이 11). python3 glute.py 모델.json [양=0.25]  (모델 단위, 1=10cm. 같은 파일을 고침, 한 번만)
# 반바지 뒤쪽에서 가장 튀어나온 점을 좌우 엉덩이 꼭대기로 잡고, 그 안쪽(몸속 CIN만큼) 점에서 바깥으로 민다. 가우스 폭 SIG.
# 몸·반바지·티셔츠에 같은 공간 변형을 주므로 이음매가 벌어지지 않는다. 아래쪽 주름(엉덩이 밑선)은 덜 밀어 처져 보이지 않게(LOW).
import json,sys,os,numpy as np
E=lambda k,d: float(os.environ.get(k,d)); A=float(sys.argv[2]) if len(sys.argv)>2 else 0.25
SIG=E('SIG',1.0); CIN=E('CIN',1.2); LOW=E('LOW',0.6)
M=json.load(open(sys.argv[1])); g=lambda n: next(m for m in M['meshes'] if m['name']==n)
S=np.array(g('shorts')['pos'])
cs=[]
for sd in (1,-1):
    k=np.where((S[:,0]*sd>0.2)&(S[:,1]>0.3)&(S[:,1]<0.95))[0]; cs.append(S[k[np.argmin(S[k,2])]])
m=(np.abs(cs[0])+np.abs(cs[1]))/2; m[2]=-m[2] if cs[0][2]<0 else m[2]   # 면이 적은 모델은 좌우 꼭대기가 어긋나 좌우 평균으로 맞춤
cs=[np.array([m[0],m[1],m[2]]),np.array([-m[0],m[1],m[2]])]; print('꼭대기(좌우 맞춤)',cs[0].round(2))
for nm in ['body','shorts','tee']:
    me=g(nm); P=np.array(me['pos']); D=np.zeros_like(P)
    for p in cs:
        cin=p+np.array([0,0,CIN]); d=P-cin; r=np.linalg.norm(d,axis=1,keepdims=True); u=d/np.maximum(r,1e-6)
        w=np.exp(-np.sum((P-p)**2,1)/(2*SIG**2)); w*=np.where(P[:,1]<p[1],np.exp(-((p[1]-P[:,1])/SIG)**2*(1-LOW)*3),1)
        w*=(P[:,2]<p[2]+CIN*0.9)   # 앞쪽(배)은 건드리지 않음
        D+=u*(A*w)[:,None]
    me['pos']=np.round(P+D,5).tolist(); print(nm,'최대 이동',np.linalg.norm(D,axis=1).max().round(3))
json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))
