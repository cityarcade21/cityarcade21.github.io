# 눈썹 모양 바꾸기(2026-12-18 유진2, 사용자 "표정 덜 사납게" → 눈썹이 바깥으로 올라간 각진 모양이라 사나워 보임)
# python3 -I brow_shape.py <유진.json> <저장.json> <아치 높이> <꼬리 기울기> [섞는 정도 0~1, 기본 1]
#   눈썹 조각(brows) 점을 위아래로만 옮겨 가운데 줄을 '머리(안쪽 끝)는 그대로, 아치 높이×sin(π·t) + 꼬리 기울기×t'로 맞춤(t: 안쪽 0 → 바깥 1, 1 = 10cm)
#   높이: 안쪽 끝 + 원래 최고점까지의 45%
#   예: 둥근 일자 .012 0 / 완전 일자 0 0 / 순한 처진 꼬리 .01 -.02 / 낮은 둥근 아치 .025 -.01. 옮긴 뒤 얼굴 면에서 뜬 높이(z)는 몸 표면을 따라 다시 맞춤
import sys,json,numpy as np
INP,OUT=sys.argv[1:3];AR,TL=float(sys.argv[3]),float(sys.argv[4]);MIX=float(sys.argv[5]) if len(sys.argv)>5 else 1.   # MIX: 지금 눈썹 0 ~ 새 모양 1(사용자 '지금과 A 중간' = .5)
d=json.load(open(INP));M={m['name']:m for m in d['meshes']}
B=np.array(M['body']['pos'],float).reshape(-1,3);W=np.array(M['brows']['pos'],float).reshape(-1,3);nest=isinstance(M['brows']['pos'][0],list)
I=np.array(M['body']['idx']).reshape(-1,3);C=B[I].mean(1)
sel=(C[:,1]>W[:,1].min()-.3)&(C[:,1]<W[:,1].max()+.3)&(C[:,2]>W[:,2].min()-.4)&(np.abs(C[:,0])<W[:,0].max()+.3);T=B[I[sel]]
def zat(P):   # 앞에서 본 얼굴 면의 z(삼각형 위 정확한 높이, 가장 앞쪽 면)
    z=np.full(len(P),np.nan)
    a,b,c=T[:,0],T[:,1],T[:,2];v0=b[:,:2]-a[:,:2];v1=c[:,:2]-a[:,:2];den=v0[:,0]*v1[:,1]-v1[:,0]*v0[:,1]
    for i,p in enumerate(P):
        v2=p[:2]-a[:,:2];u=(v2[:,0]*v1[:,1]-v1[:,0]*v2[:,1])/den;v=(v0[:,0]*v2[:,1]-v2[:,0]*v0[:,1])/den;ok=(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)
        if ok.any():z[i]=(a[ok,2]+u[ok]*(b[ok,2]-a[ok,2])+v[ok]*(c[ok,2]-a[ok,2])).max()
    return z
off=W[:,2]-zat(W)
for sg in(1,-1):
    s=W[:,0]*sg>0;X=np.abs(W[s,0]);x0,x1=X.min(),X.max();t=(X-x0)/(x1-x0)
    bins=np.clip((t*10).astype(int),0,9);c=np.array([W[s,1][bins==i].mean() for i in range(10)])
    tc=(np.arange(10)+.5)/10;cy=np.interp(t,tc,c)
    tgt=c[0]+.45*(c.max()-c[0])+AR*np.sin(np.pi*t)+TL*t   # 높이는 원래 머리와 최고점 사이(머리에 맞추면 눈썹이 눈에 붙음)
    W[np.where(s)[0],1]+=(tgt-cy)*MIX
    print('쪽',sg,'원래 바깥끝 높이 차 %.1fmm 최고 %.1fmm'%((c[-1]-c[0])*100,(c.max()-c[0])*100))
W[:,2]=zat(W)+np.maximum(off,.002)   # 원래 뜬 높이 그대로(살 속에 있던 점은 0.2mm 위로)
M['brows']['pos']=[[round(v,5) for v in q] for q in W.tolist()] if nest else [round(v,5) for v in W.ravel().tolist()]
json.dump(d,open(OUT,'w'))
