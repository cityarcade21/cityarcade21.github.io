#!/usr/bin/env python3
"""Room1009 케이 자료실 옷(room1009/outfits/mh/*.json)에서, 옷 앞면에 온전히 덮였는데 옷과 가까워(GAP 안) 비칠 수 있는 가슴 높이 몸 앞면을 숨김 목록(hide)에 더함.
(2026-12-23 페이블36, 사용자 사진: mh2762 가슴이 옷을 뚫음 → 가슴 크기 맞춤(body_fit) 뒤 남은 작은 살 점)
쓰는 법: python3 tools/room1009/mh_hide_bust.py 2762 1239 …   (다시 돌려도 됨)
 - 덮였는지: 옷 앞면 점으로 만든 칸(0.1) 높이판에서 그 면의 세 점 둘레 9칸이 모두 옷으로 차 있을 때만(목선·앞트임 가장자리는 안 숨김)
"""
import json,sys,numpy as np
R='room1009/outfits/';Y0,Y1,GAP,Q=3.3,5.0,.12,10
b=[m for m in json.load(open(R+'base.json'))['meshes'] if m['name']=='body'][0]
B=np.array(b['pos'],float).reshape(-1,3);I=np.array(b['idx']).reshape(-1,3)
for n in sys.argv[1:]:
    f=R+'mh/%s.json'%n;d=json.load(open(f));G={}
    for m in d['meshes']:
        P=np.array(m['pos'],float).reshape(-1,3);T=np.array(m['idx']).reshape(-1,3)
        # 옷 면을 촘촘히 찍어(면 안쪽 점 포함) 칸마다 가장 앞 z
        for u,v in [(i/12,j/12) for i in range(13) for j in range(13-i)]:
            S=P[T[:,0]]*(1-u-v)+P[T[:,1]]*u+P[T[:,2]]*v
            for x,y,z in S[(S[:,2]>0)&(S[:,1]>Y0-.3)&(S[:,1]<Y1+.3)]:
                k=(round(x*Q),round(y*Q))
                if G.get(k,-9)<z:G[k]=z
    def cov(p):
        zs=[G.get((round(p[0]*Q)+a,round(p[1]*Q)+c)) for a in(-1,0,1) for c in(-1,0,1)]
        return None if any(z is None for z in zs) else G[(round(p[0]*Q),round(p[1]*Q))]
    hid=np.zeros(len(I),bool);h=d.get('hide',[])
    for i in range(0,len(h),2):hid[h[i]:h[i]+h[i+1]]=True
    add=0
    for t,(a,c,e) in enumerate(I):
        if hid[t]:continue
        tri=B[[a,c,e]]
        if tri[:,2].min()<.6 or tri[:,1].min()<Y0 or tri[:,1].max()>Y1 or abs(tri[:,0]).max()>1.6:continue
        zs=[cov(p) for p in tri]
        if any(z is None for z in zs):continue
        if all(z-p[2]<GAP for z,p in zip(zs,tri)):hid[t]=True;add+=1
    out=[];t=0
    while t<len(hid):
        if hid[t]:
            s=t
            while t<len(hid) and hid[t]:t+=1
            out+=[s,t-s]
        else:t+=1
    d['hide']=out;json.dump(d,open(f,'w'),separators=(',',':'),ensure_ascii=False);print(n,'숨긴 면 +%d, 모두 %d'%(add,int(hid.sum())))
