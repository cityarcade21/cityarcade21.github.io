# 치마가 걷기·앉기에서 다리 따라 갈라져 반바지처럼 보이는 것 고치기 2탄(2026-12-06 어려운 일 5).
# 까닭: 치마 점이 허벅지 뼈에 묶여 있으면 밑단이 다리마다 따로 기울어 반바지 가랑이처럼 보인다(skirtweight.py로 좌우를 섞어도 평균일 뿐이라 그대로).
# 고침 ①: 골반 자식으로 치마 도움 뼈 skirt_f(앞판)·skirt_b(뒤판)를 뼈 목록 맨 뒤에 붙이고, 치마 점의 허벅지 묶음값을 이 두 뼈(옆선은 자기 쪽 허벅지)로 옮긴다.
#         포즈를 줄 때 skirt_f = 두 허벅지 중 더 앞으로 간 쪽, skirt_b = 더 뒤로 간 쪽을 따라 돌린다(사진 도구는 yuki/skirtbones.js, 게임은 같은 몇 줄을 걷기 코드에).
# 고침 ②: 치마 속 몸 면은 지워져 있어(허벅지 위쪽~골반이 없음) 치마가 다리에서 뜨면 구멍이 보인다. 그래서 예전 치마(다리를 따르는 것)의 아래쪽을
#         살짝 안으로 줄인 어두운 안감(속바지처럼 보임)으로 같은 메시에 남긴다. 색은 점 색(col)으로 어둡게.
# python3 yuki/skirtbones.py 입력.json 출력.json
#   CAND=1|2|3|4 (아래 표. 따로 주려면 같은 이름의 환경 변수)
#   SIDE   0~1  옆선이 자기 쪽 허벅지를 따르는 정도(0이면 앞판·뒤판 두 뼈만 → 앞으로 나간 허벅지 바깥쪽이 뚫음, 쓰지 말 것)
#   BACKK  0~1  다리를 앞으로 들 때(앉기) 뒤판이 따라가는 정도. 1이면 허벅지에 감김(지금과 같음), 0이면 뒤판은 그대로 늘어짐
#   EDGE   앞판↔뒤판이 바뀌는 폭(0.2 좁게 ~ 1 넓게), S0 옆선 폭(0 넓게 ~ 0.9 좁게)
#   LINING 1이면 안감을 넣음(0이면 안 넣음), LCOL 안감 밝기(0~1), LIN 안감을 안으로 줄이는 두께
# 여러 번 돌려도 된다(안감을 떼고, 도움 뼈 묶음값을 허벅지 몫으로 되돌린 뒤 다시 만든다. 단 두 번째부터는 안감이 다리를 따르지 않으므로 원래 파일에서 다시 만드는 쪽이 좋다).
import json,sys,os,numpy as np
CANDS={'1':dict(BACKK=1),'2':dict(BACKK=0.6),'3':dict(BACKK=0.3),'4':dict(BACKK=0)}
C=dict(SIDE=1,BACKK=1,EDGE=0.6,S0=0.45,LINING=1,LCOL=0.3,LIN=0.05);C.update(CANDS.get(os.environ.get('CAND',''),{}))
for k in C:
    if k in os.environ:C[k]=float(os.environ[k])
M=json.load(open(sys.argv[1]));B=M['bones'];names=[b['name'] for b in B]
th=B[names.index('thigh_l')]['head'];PY=th[1]            # 엉덩이 관절 높이
for nm in ('skirt_f','skirt_b'):
    if nm not in names:
        B.append({'name':nm,'parent':'pelvis','head':[0.0,th[1],th[2]],'tail':[0.0,th[1]-1.5,th[2]+(0.5 if nm=='skirt_f' else -0.5)]});names.append(nm)
m=next(x for x in M['meshes'] if x['name']=='shorts')
if m.get('lining'):                                        # 예전에 붙인 안감 떼기
    n0=m['lining'];I=np.array(m['idx']).reshape(-1,3);m['idx']=I[(I<n0).all(1)].ravel().tolist()
    m['pos']=m['pos'][:n0];m['uv']=m['uv'][:n0];m['skinIndex']=m['skinIndex'][:n0*4];m['skinWeight']=m['skinWeight'][:n0*4];m.pop('col',None);m.pop('lining')
P=np.array(m['pos']);n=len(P);si=np.array(m['skinIndex']).reshape(-1,4);sw=np.array(m['skinWeight'],float).reshape(-1,4);I=np.array(m['idx']).reshape(-1,3)
W=np.zeros((n,len(names)))
for j in range(4):np.add.at(W,(np.arange(n),si[:,j]),sw[:,j])
L,R,F,K,PE=[names.index(x) for x in ('thigh_l','thigh_r','skirt_f','skirt_b','pelvis')]
W0=W.copy()                                                # 안감은 지금 묶음값(다리를 따름) 그대로
if W0[:,[F,K]].sum()>0:                                    # 이미 도움 뼈에 묶인 모델이면 그 몫을 좌우 허벅지로 되돌림
    fk=W0[:,[F,K]].sum(1);W0[:,[F,K]]=0;W0[:,L]+=fk*(P[:,0]>=0);W0[:,R]+=fk*(P[:,0]<0)
t=W[:,[L,R,F,K]].sum(1)                                    # 다리를 따르는 몫(높이에 따라 0~1). 이 값은 그대로 두고 누구를 따를지만 바꾼다
lo=P[:,1]<P[:,1].min()+0.3;xr=np.abs(P[lo,0]).max();z0,z1=P[lo,2].min(),P[lo,2].max();zc=(z0+z1)/2;zr=(z1-z0)/2
a=np.arctan2(P[:,0]/xr,(P[:,2]-zc)/zr);c=np.cos(a);s=np.abs(np.sin(a))   # 둘레 각도: 앞 0, 옆 ±90도, 뒤 180도
sm=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
f=sm((c+C['EDGE'])/(2*C['EDGE']));g=C['SIDE']*sm((s-C['S0'])/(1-C['S0']))
Y0,Y1=PY-0.35,PY+0.25;r=sm((Y1-P[:,1])/(Y1-Y0))             # 관절보다 위(배·엉덩이)는 앞판·뒤판을 덜 따르게(안 그러면 배 쪽 천이 접혀 어두운 얼룩이 생김)
W[:,[L,R,F,K]]=0
W[:,L]=t*g*(P[:,0]>=0);W[:,R]=t*g*(P[:,0]<0);W[:,F]=t*(1-g)*f*r;W[:,K]=t*(1-g)*(1-f)*r;W[:,PE]+=t*(1-g)*(1-r)
col=np.ones(n);uv=np.array(m['uv'])
if C['LINING']:
    keep=(P[I,1]<Y0).all(1);vi=np.unique(I[keep]);mp=-np.ones(n,int);mp[vi]=n+np.arange(len(vi))
    Q=P[vi].copy();k=1-C['LIN']/np.maximum(np.hypot(Q[:,0],Q[:,2]-zc),0.3);Q[:,0]*=k;Q[:,2]=zc+(Q[:,2]-zc)*k   # 가운데 축 쪽으로 조금 줄임
    Q[:,1]=np.maximum(Q[:,1],P[:,1].min()+0.12)            # 밑단은 조금 위에서 끊음(접힌 단도 한 줄로)
    P=np.vstack([P,Q]);W=np.vstack([W,W0[vi]]);uv=np.vstack([uv,uv[vi]]);col=np.concatenate([col,np.full(len(vi),C['LCOL'])]);I=np.vstack([I,mp[I[keep]]])
    m['lining']=n;m['col']=np.round(col,3).tolist()
o=np.argsort(-W,axis=1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True)
m['pos']=np.round(P,5).tolist();m['uv']=uv.tolist();m['idx']=I.ravel().tolist()
m['skinIndex']=o.ravel().tolist();m['skinWeight']=np.round(w,4).ravel().tolist()
M['skirt']={'backK':C['BACKK']}                            # 포즈 코드가 읽는 값
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'));print('치마 점',n,'+ 안감',len(P)-n,'면',len(I),'뼈',len(names),C)
