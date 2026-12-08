"""석촌호수 물을 다시 하나로 잇는다(2026-12-07 사용자 선택: 송파대로 밑 굴다리로 물길과 산책로를 잇기, 시안 docs/mockups/jamsil_underpass.html ①).
build_osm_map.py는 송파대로 밑 물길을 지우려고 '차도 폭+4.5m 띠'로 호수를 잘랐는데, 띠 방향을 주성분으로 잡다가 차도와 직각(호수 길이 방향)으로 잘라
서호·동호가 저마다 길쭉하게 두 쪽으로 갈라지고 가운데 45m 땅 띠가 생겼다(물 조각 2개 = 띠 남쪽 조각·북쪽 조각, 조각마다 서호 쪽·동호 쪽 두 덩이).
여기서는 띠를 다시 물로 채우고, 두 호수 사이(송파대로 밑)에는 폭 25m 물길을 낸다(띠 양쪽에서 10m씩 안쪽). 섬 고리는 그대로 둔다.
쓰는 법: python3 tools/jamsil/join_lake.py cities/jamsil/map.js  (한 번만. 이미 합쳤으면 멈춘다)"""
import json,sys,math
P=sys.argv[1];s=open(P,encoding='utf-8').read();head,body=s.split('window.CITY_MAP=',1);D=json.loads(body.rstrip().rstrip(';'))
W=D['water']
if len(W)!=2:sys.exit('water pieces %d (already joined?)'%len(W))
R=[[(w[0][i],w[0][i+1]) for i in range(0,len(w[0]),2)] for w in W]
# 띠의 자른 선: 남쪽 조각(R[0])에서 가장 긴 변의 방향. 법선 n 쪽이 남쪽 조각
def longest(r):
    return max(range(len(r)),key=lambda i:math.hypot(r[(i+1)%len(r)][0]-r[i][0],r[(i+1)%len(r)][1]-r[i][1]))
i=longest(R[0]);a,b=R[0][i],R[0][(i+1)%len(R[0])];L=math.hypot(b[0]-a[0],b[1]-a[1]);tx,tz=(b[0]-a[0])/L,(b[1]-a[1])/L;nx,nz=-tz,tx
dd=lambda p:p[0]*nx+p[1]*nz
if dd(R[0][(i+5)%len(R[0])])<dd(a):nx,nz=-nx,-nz
cS=dd(a)
on=lambda p,c:abs(dd(p)-c)<6   # 0.6m
# 북쪽 자른 선 높이: 북쪽 조각에서 가장 긴 변
j=longest(R[1]);cN=dd(R[1][j])
print('band d',round(cS/10,1),round(cN/10,1),'width m',round(abs(cS-cN)/10,1))
def lobes(r,c):   # 자른 선 위를 따라가는 변(두 끝 모두 선 위)에서 끊어 덩이로 나눈다. 덩이는 선 위 점으로 시작·끝
    n=len(r);k0=next(k for k in range(n) if on(r[k],c) and on(r[k-1],c))   # 자른 변 바로 뒤 = 덩이 시작
    out=[[]]
    for s_ in range(n):
        p=r[(k0+s_)%n];out[-1].append(p)
        if on(p,c) and on(r[(k0+s_+1)%n],c) and s_<n-1:out.append([])
    return [l for l in out if len(l)>2]
S_=lobes(R[0],cS);N_=lobes(R[1],cN)
t=lambda p:p[0]*tx+p[1]*tz
print('lobes south',[(len(l),round(t(l[0])/10),round(t(l[-1])/10)) for l in S_],'north',[(len(l),round(t(l[0])/10),round(t(l[-1])/10)) for l in N_])
assert len(S_)==2 and len(N_)==2,'lobe count'
# 덩이 짝: 자른 선 위 두 끝의 t 범위가 겹치는 남·북 덩이가 같은 호수
rng=lambda l:(min(t(l[0]),t(l[-1])),max(t(l[0]),t(l[-1])))
pair=[(s1,max(N_,key=lambda n1:min(rng(s1)[1],rng(n1)[1])-max(rng(s1)[0],rng(n1)[0]))) for s1 in S_]
# 고리: 남A → (띠 건넘) 북A → 물길 북쪽 가장자리 → 북B → (띠 건넘) 남B → 물길 남쪽 가장자리 → 처음
# 덩이 방향은 원래 고리 방향 그대로. 남 덩이 끝점과 같은 호수 북 덩이 시작점이 띠를 사이에 둔 짝이 되게 순서를 맞춘다
(sA,nA),(sB,nB)=pair
if abs(t(sA[-1])-t(sB[0]))<abs(t(sA[0])-t(sB[-1])):(sA,nA),(sB,nB)=(sB,nB),(sA,nA)   # sA는 끝이 호수 바깥 끝(두 호수 사이 목에서 먼 쪽)인 덩이
off=100   # 10m
sgn=1 if cS>cN else -1   # n이 남쪽을 가리키므로 북쪽 선에서 +n이 띠 안쪽
inN=lambda p,s=sgn:(p[0]+s*nx*off,p[1]+s*nz*off);inS=lambda p,s=sgn:(p[0]-s*nx*off,p[1]-s*nz*off)
ring=sA+nA+[inN(nA[-1]),inN(nB[0])]+nB+sB+[inS(sB[-1]),inS(sA[0])]
ring=[(round(p[0]),round(p[1])) for p in ring]
def area(r):return sum(r[k][0]*r[(k+1)%len(r)][1]-r[(k+1)%len(r)][0]*r[k][1] for k in range(len(r)))/2
def xs(a,b,c,d):
    o=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]);return o(a,b,c)*o(a,b,d)<0 and o(c,d,a)*o(c,d,b)<0
n=len(ring);bad=sum(1 for k in range(n) for m in range(k+2,n) if not(k==0 and m==n-1) and xs(ring[k],ring[(k+1)%n],ring[m],ring[(m+1)%n]))
print('ring points',n,'area m2',round(abs(area(ring))/100),'self-cross',bad)
assert bad==0,'ring crosses itself'
D['water']=[[[v for q in ring for v in q]]+W[0][1:]+W[1][1:]]
open(P,'w',encoding='utf-8').write(head+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
