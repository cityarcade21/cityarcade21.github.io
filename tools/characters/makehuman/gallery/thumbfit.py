# 엄지 방향 찾기 (2026-12-04 주먹 다듬기 5차): 손가락(뼈 둘레 굵기를 준 캡슐)과 겹치지 않으면서 검지·중지 둘째 마디 바깥에 얹히는 엄지 뼈 방향 3개(손 뼈 기준)를 계산한다.
# 전에는 엄지 끝 두 마디 중심선이 검지·중지 중심선에서 1~3mm 거리(손가락 속을 통과)여서 엄지가 납작하게 뭉개져 보였다.
# python3 thumbfit.py fist_bake.json  → 마지막 줄의 {"l":[...],"r":[...]}을 fight.js의 window.FIST_TD에 붙여 넣고, rebake.py로 fist_bake.json을 다시 만든다.
#   (fist_bake.json의 bones_l/r에서 손가락 뼈 위치와 엄지 마디 길이를 읽는다. 엄지 뿌리 방향 한도 A0는 그 파일에 구워진 엄지 뿌리 방향에서 잰다: 다시 돌리면 값이 조금 달라질 수 있다)
# 환경 변수(기본값이 지금 쓰는 값): PRESS=0.055(7차: 엄지가 검지에 파묻혀 보여 6차 0.075의 절반만 더 누름, 5차는 0.035. 피부가 서로 눌리는 깊이, 모델 단위 약 10cm) TIPIN=0.1(6차, 전에는 0.075. 엄지 끝을 중지 쪽으로 더 눕힘) IPS=0.14 TIPS=0(엄지 마디·끝 목표를 엄지 쪽·새끼 쪽으로 옮김) A12=38 A0=55(마디 꺾임 한도, 도)
import json, sys
import numpy as np
def segseg(p1,q1,p2,q2):
    d1=q1-p1; d2=q2-p2; r=p1-p2; a=d1@d1; e=d2@d2; f=d2@r; c=d1@r; b=d1@d2; den=a*e-b*b
    s=np.clip((b*f-c*e)/den,0,1) if den>1e-12 else 0.0
    t=(b*s+f)/e
    if t<0: t=0; s=np.clip(-c/a,0,1)
    elif t>1: t=1; s=np.clip((b-c)/a,0,1)
    return np.linalg.norm(p1+d1*s-(p2+d2*t)),s,t
def chain(B,f,s): return [np.array(B[f'{f}_{j}_{s}']) for j in ('01','02','03')]+[np.array(B[f'{f}_03_{s}_tip'])]

class R: pass
def minimize(f,x,**kw):   # 간단한 무작위 내리막 찾기(scipy 없이)
    rng=np.random.default_rng(int(abs(x).sum()*1e6)%2**31); fx=f(x); st=0.25
    while st>2e-4:
        ok=False
        for _ in range(40):
            y=x+rng.normal(0,st,len(x)); fy=f(y)
            if fy<fx: x,fx,ok=y,fy,True
        if not ok: st*=0.6
    r=R(); r.x=x; r.fun=fx; return r
BK=json.load(open(sys.argv[1])); out={}
import os
A12=float(os.environ.get('A12',38)); A0=float(os.environ.get('A0',55)); TIPIN=float(os.environ.get('TIPIN',0.1)); TI=float(os.environ.get('TI',0.5)); TM=float(os.environ.get('TM',0.5)); TIPS=float(os.environ.get('TIPS',0)); IPS=float(os.environ.get('IPS',0.14))
RT=[0.085,0.08,0.068]; RF=0.068; PRESS=float(os.environ.get('PRESS',0.055))
for s in 'lr':
    B=BK['bones_'+s]; T=chain(B,'thumb',s); L=[np.linalg.norm(T[i+1]-T[i]) for i in range(3)]; D0=[(T[i+1]-T[i])/L[i] for i in range(3)]
    Fg={f:chain(B,f,s) for f in ('index','middle','ring','pinky')}; pc=Fg['middle'][0]/2
    def fk(x):
        d=[np.array([np.sin(x[2*i])*np.cos(x[2*i+1]),np.sin(x[2*i])*np.sin(x[2*i+1]),np.cos(x[2*i])]) for i in range(3)]
        p=[T[0]]
        for i in range(3): p.append(p[-1]+d[i]*L[i])
        return p,d
    def x0():
        return np.array([v for d in D0 for v in (np.arccos(d[2]),np.arctan2(d[1],d[0]))])
    I2=(Fg['index'][1],Fg['index'][2]); M2=(Fg['middle'][1],Fg['middle'][2])
    need=RT[2]+RF-PRESS; sdir=Fg['pinky'][0]-Fg['index'][0]; sdir/=np.linalg.norm(sdir)
    def outer(seg,t):
        m=seg[0]+(seg[1]-seg[0])*t; o=m-pc; ax=(seg[1]-seg[0])/np.linalg.norm(seg[1]-seg[0]); o-=ax*(o@ax); o-=sdir*(o@sdir)*0.5; return m,o/np.linalg.norm(o)
    mi,oi=outer(I2,TI); mm,om=outer(M2,TM); tipT=mm+om*(need-TIPIN)+sdir*TIPS; ipT=mi+oi*need-sdir*IPS
    print(s,'reach ip',round(float(np.linalg.norm(ipT-T[0])),3),'max',round(L[0]+L[1],3),'ip-tip',round(float(np.linalg.norm(tipT-ipT)),3),'L3',round(L[2],3))
    def cost(x,info=False):
        p,d=fk(x); c=0; pen=0
        for i in range(3):
            for f,C in Fg.items():
                for j in range(3):
                    if i==0 and j==0 and f=='index': continue      # 엄지 뿌리와 검지 뿌리는 원래 붙어 있다
                    dist,_,_=segseg(p[i],p[i+1],C[j],C[j+1]); need=RT[i]+RF-PRESS
                    if i==2 and f=='middle': need-=TIPIN
                    if dist<need: pen+=(need-dist)**2
        c+=400*pen
        c+=30*((p[3]-tipT)@(p[3]-tipT))+30*((p[2]-ipT)@(p[2]-ipT))
        d3,s3,t3=segseg(p[2],p[3],*I2); dm=segseg(p[2],p[3],*M2)[0]; side=0
        a12=np.degrees(np.arccos(np.clip(d[0]@d[1],-1,1))); a23=np.degrees(np.arccos(np.clip(d[1]@d[2],-1,1))); a0=np.degrees(np.arccos(np.clip(d[0]@D0[0],-1,1)))
        c+=0.002*max(0,a12-A12)**2+0.002*max(0,a23-75)**2+0.0015*max(0,a0-A0)**2+0.00002*(a12**2+a23**2)
        if info: return dict(pen=pen,d_idx=d3,side=side,d_mid=dm,t3=t3,a12=a12,a23=a23,a0=a0)
        return c
    best=None; rng=np.random.default_rng(1)
    for k in range(12):
        st=x0()+(rng.normal(0,0.35,6) if k else 0)
        r=minimize(cost,st,method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-5,fatol=1e-9))
        if best is None or r.fun<best.fun: best=r
    p,d=fk(best.x); print(s,'cost',round(best.fun,5),{k:round(float(v),3) for k,v in cost(best.x,True).items()},'start cost',round(cost(x0()),3))
    out[s]=[[round(float(v),4) for v in dd] for dd in d]
print(json.dumps(out))
