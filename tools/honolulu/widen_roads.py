"""호놀룰루 좁은 길 넓히기 (2026-12-06 사용자 요청: "차가 한 대밖에 못 지나가서 2대 지나갈 수 있게")
사용: python3 tools/honolulu/widen_roads.py cities/honolulu   (지도를 다시 만들면 build_honolulu.py 다음, add_terrain.py 앞에 돌린다)
하는 일: map.js edges의 폭(e[2], 0.1m)을 양방향 길은 최소 TWO m, 일방통행은 최소 ONE m로. 더 넓은 길은 그대로(여러 번 돌려도 같음)
  공통 도구(tools/city/build_osm_city.py)는 동네 길을 6~7m로 만들어, 게임 차(폭 약 2.6m)가 마주 오는 차와 비켜 가기 어렵다
  넓힌 길 안으로 들어간 건물 꼭짓점은 길 가장자리 밖(+0.5m)으로 밀어낸다(넓히기 전부터 걸쳐 있던 건물은 그대로)
"""
import json,sys,glob,math
import numpy as np
OUT=sys.argv[1];TWO=10.0;ONE=8.0
src=open(OUT+'/map.js').read();i0=src.index('window.CITY_MAP=')
head=src[:i0];D=json.loads(src[i0+len('window.CITY_MAP='):].rstrip().rstrip(';'))
nodes=D['nodes'];N=[(nodes[i]/10,nodes[i+1]/10) for i in range(0,len(nodes),2)]
segs=[];ch=0
for e in D['edges']:
    w=e[2]/10;nw=max(w,ONE if e[3] else TWO)
    if nw>w: ch+=1;e[2]=round(nw*10)
    pts=[N[e[0]]]+[(e[k]/10,e[k+1]/10) for k in range(7,len(e),2)]+[N[e[1]]]
    for a,b in zip(pts,pts[1:]): segs.append((a,b,w/2,nw/2))
# 건물과 겹침 세기(꼭짓점이 길 반폭 안에 들어가는 건물)
S=np.array([[a[0],a[1],b[0],b[1],o,n] for a,b,o,n in segs])
def inside(px,pz,hwcol):
    ax,az,bx,bz=S[:,0],S[:,1],S[:,2],S[:,3];dx,dz=bx-ax,bz-az;L2=dx*dx+dz*dz+1e-9
    t=np.clip(((px-ax)*dx+(pz-az)*dz)/L2,0,1);d=np.hypot(px-ax-t*dx,pz-az-t*dz);return bool((d<S[:,hwcol]-0.3).any())
def push(px,pz):
    ax,az,bx,bz=S[:,0],S[:,1],S[:,2],S[:,3];dx,dz=bx-ax,bz-az;L2=dx*dx+dz*dz+1e-9
    t=np.clip(((px-ax)*dx+(pz-az)*dz)/L2,0,1);qx=ax+t*dx;qz=az+t*dz;d=np.hypot(px-qx,pz-qz)
    bad=np.where((d<S[:,5]-0.3)&(d>=S[:,4]-0.3))[0]   # 넓혀서 새로 들어간 곳만
    for _ in range(3):
        if not len(bad): break
        k=bad[np.argmin(d[bad]-S[bad,5])];ux,uz=(px-qx[k],pz-qz[k]);l=math.hypot(ux,uz)
        if l<1e-6: ux,uz,l=-(dz[k]),dx[k],math.hypot(dx[k],dz[k])
        px,pz=qx[k]+ux/l*(S[k,5]+0.5),qz[k]+uz/l*(S[k,5]+0.5)
        t=np.clip(((px-ax)*dx+(pz-az)*dz)/L2,0,1);qx=ax+t*dx;qz=az+t*dz;d=np.hypot(px-qx,pz-qz);bad=np.where((d<S[:,5]-0.3)&(d>=S[:,4]-0.3))[0]
    return px,pz
moved=0
for f in glob.glob(OUT+'/tiles/*.json'):
    T=json.load(open(f));chg=False
    for b in T['b']:
        c=b[2:]
        for i in range(0,len(c),2):
            x,z=c[i]/10,c[i+1]/10;nx,nz=push(x,z)
            if (nx,nz)!=(x,z): c[i],c[i+1]=round(nx*10),round(nz*10);chg=True;moved+=1
        b[2:]=c
    if chg: open(f,'w').write(json.dumps(T,separators=(',',':')))
print('넓힌 길',ch,'/',len(D['edges']),'| 밀어낸 건물 꼭짓점',moved)
open(OUT+'/map.js','w').write(head+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
