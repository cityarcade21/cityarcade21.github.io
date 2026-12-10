"""석촌호수로18길(Seokchonhosu-ro 18-gil) 차도를 W m로 넓히고, 길에 붙은 건물을 길 쪽에서 깎는다.
2026-12-10 잠실11, 사용자 선택 3(7m → 12m): GS25·팔팔감자탕 사이 골목이 실제보다 좁아서.
깎기: 길 조각마다 건물 무게중심이 조각 범위(앞뒤 3m 여유) 안에 있고 벽이 가운데 선에서 W/2+0.5m 안이면,
가운데 선과 나란한 반평면으로 잘라 W/2+0.5m 밖만 남김. 남은 넓이가 원래의 35% 미만이거나 20㎡ 미만이면 건물을 뺌.
쓰는 법: python3 tools/jamsil/widen_18gil.py cities/jamsil/map.js [폭m=12]"""
import json,sys,math
P=sys.argv[1];W=float(sys.argv[2]) if len(sys.argv)>2 else 12
s=open(P,encoding='utf-8').read();head,body=s.split('window.CITY_MAP=',1);D=json.loads(body.rstrip().rstrip(';'))
N=D['nodes'];nm=D['names'].index('Seokchonhosu-ro 18-gil')
node=lambda i:(N[2*i],N[2*i+1])
segs=[]
for e in D['edges']:
    if e[4]!=nm:continue
    e[2]=int(W*10)
    pts=[node(e[0])]+[(e[k],e[k+1]) for k in range(7,len(e)-1,2)]+[node(e[1])]
    segs+=list(zip(pts,pts[1:]))
R=(W/2+.5)*10
def area(q):return abs(sum(q[i][0]*q[i-1][1]-q[i-1][0]*q[i][1] for i in range(len(q))))/2
def halfclip(q,nx,nz,c):
    out=[]
    for i in range(len(q)):
        a,b=q[i-1],q[i];da=nx*a[0]+nz*a[1]-c;db=nx*b[0]+nz*b[1]-c
        if da>=0 and db>=0:out.append(b)
        elif da>=0 and db<0:t=da/(da-db);out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
        elif da<0 and db>=0:t=da/(da-db);out+= [(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t),b]
    return out
def simp(q):   # 겹친 점·거의 일직선(12° 미만) 점 빼기 → 깎인 벽 조각을 한 면으로
    ch=True
    while ch and len(q)>3:
        ch=False
        for i in range(len(q)):
            a,b,c=q[i-1],q[i],q[(i+1)%len(q)];ux,uz,vx,vz=b[0]-a[0],b[1]-a[1],c[0]-b[0],c[1]-b[1];la,lb=math.hypot(ux,uz),math.hypot(vx,vz)
            if la<3 or lb<3 or abs(ux*vz-uz*vx)/(la*lb)<math.sin(math.radians(12)) and ux*vx+uz*vz>0:q=q[:i]+q[i+1:];ch=True;break
    return q
keep=[];cut=0;drop=[]
for bi,r in enumerate(D['bld']):
    q=[(r[i],r[i+1]) for i in range(1,len(r),2)];A0=area(q);ch=False
    for a,b in segs:
        dx,dz=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dz)
        if L<1:continue
        ux,uz=dx/L,dz/L;cx=sum(p[0] for p in q)/len(q);cz=sum(p[1] for p in q)/len(q)
        t=(cx-a[0])*ux+(cz-a[1])*uz
        if t<-30 or t>L+30:continue
        nx,nz=-uz,ux;side=(cx-a[0])*nx+(cz-a[1])*nz
        if side<0:nx,nz,side=-nx,-nz,-side
        c0=a[0]*nx+a[1]*nz
        if min(p[0]*nx+p[1]*nz for p in q)-c0>=R:continue
        q=halfclip(q,nx,nz,c0+R);ch=True
        if len(q)<3:break
    if ch:
        if len(q)<3 or area(q)<A0*.35 or area(q)<2000:drop.append((bi,r[0]/10,round(A0/100)));continue
        q=simp(q)
        cut+=1;r=[r[0]]+[v for p in q for v in (round(p[0]),round(p[1]))]
    keep.append((bi,r))
print('road edges',sum(1 for e in D['edges'] if e[4]==nm),'width',W,'buildings cut',cut,'dropped',len(drop),drop)
bc=D.get('bcode')
D['bld']=[r for _,r in keep]
if isinstance(bc,list) and len(bc)>=len(D['bld'])+len(drop):D['bcode']=[bc[i] for i,_ in keep]
open(P,'w',encoding='utf-8').write(head+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
