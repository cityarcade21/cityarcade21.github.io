#!/usr/bin/env python3
# MakeHuman 사용자 자료실 포즈(BVH, 기본 뼈대 163개)를 우리 게임 뼈대(game_engine 53개) 값으로 옮긴다. 2026-12-14
# 쓰는 법: python3 bvh2pose.py <포즈.bvh> → 표준 출력에 {"q":[뼈마다 x,y,z,w ...],"a":{뼈:[방향 x,y,z]}} 한 줄
#   q = 뼈의 세계 돌림(쉬는 자세에서 얼마나 돌았나, 순서는 BONES), a = 그 뼈가 가리켜야 할 방향(다음 관절 쪽).
#   적용은 tools/characters/group_photo.html 의 poseMH: 인물마다 쉬는 자세의 뼈 방향이 조금씩 달라 a 로 다시 맞춘다.
# 두 뼈대 모두 쉬는 자세의 뼈 돌림이 0이고 같은 MakeHuman 기본 몸이라, 세계 돌림을 그대로 옮기면 된다.
import sys,os,math,json
BONES=['Root','pelvis','thigh_l','calf_l','foot_l','ball_l','thigh_r','calf_r','foot_r','ball_r','spine_01','spine_02','spine_03','clavicle_l','clavicle_r','upperarm_l','lowerarm_l','hand_l','upperarm_r','lowerarm_r','hand_r','neck_01','head']
FING=[('thumb',1),('index',2),('middle',3),('ring',4),('pinky',5)]
for f,_ in FING:
    for k in '123':
        for s in 'lr': BONES.append('%s_0%s_%s'%(f,k,s))
# 게임 뼈 → (돌림을 가져올 기본 뼈 [,섞을 뼈], 방향 시작 관절, 방향 끝 관절)
MAP={'pelvis':(['root'],None,None),'spine_01':(['spine04'],None,None),'spine_02':(['spine03'],None,None),'spine_03':(['spine01'],None,None),
     'neck_01':(['neck02'],None,None),'head':(['head'],None,None)}
for s,S in (('l','L'),('r','R')):
    MAP['thigh_'+s]=(['upperleg02.'+S],'upperleg01.'+S,'lowerleg01.'+S)
    MAP['calf_'+s]=(['lowerleg01.'+S,'lowerleg02.'+S],'lowerleg01.'+S,'foot.'+S)
    MAP['foot_'+s]=(['foot.'+S],'foot.'+S,'toe2-1.'+S)
    MAP['ball_'+s]=(['toe2-1.'+S],None,None)
    MAP['clavicle_'+s]=(['shoulder01.'+S],'clavicle.'+S,'upperarm01.'+S)
    MAP['upperarm_'+s]=(['upperarm02.'+S],'upperarm01.'+S,'lowerarm01.'+S)
    MAP['lowerarm_'+s]=(['lowerarm01.'+S,'lowerarm02.'+S],'lowerarm01.'+S,'wrist.'+S)
    MAP['hand_'+s]=(['wrist.'+S],'wrist.'+S,'finger3-1.'+S)
    for f,n in FING:
        for k in (1,2,3):
            MAP['%s_0%d_%s'%(f,k,s)]=(['finger%d-%d.%s'%(n,k,S)],'finger%d-%d.%s'%(n,k,S),('finger%d-%d.%s'%(n,k+1,S)) if k<3 else '@end')
def qmul(a,b):
    ax,ay,az,aw=a;bx,by,bz,bw=b
    return (aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx, aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz)
def qaxis(ax,deg):
    h=math.radians(deg)/2;s=math.sin(h);return (s if ax=='X' else 0,s if ax=='Y' else 0,s if ax=='Z' else 0,math.cos(h))
def qrot(q,v):
    x,y,z,w=q;vx,vy,vz=v
    tx=2*(y*vz-z*vy);ty=2*(z*vx-x*vz);tz=2*(x*vy-y*vx)
    return (vx+w*tx+y*tz-z*ty, vy+w*ty+z*tx-x*tz, vz+w*tz+x*ty-y*tx)
def qslerp(a,b,t):
    d=sum(x*y for x,y in zip(a,b))
    if d<0:b=tuple(-x for x in b);d=-d
    if d>.9995:q=tuple(x+(y-x)*t for x,y in zip(a,b))
    else:
        th=math.acos(d);sa=math.sin((1-t)*th)/math.sin(th);sb=math.sin(t*th)/math.sin(th);q=tuple(sa*x+sb*y for x,y in zip(a,b))
    n=math.sqrt(sum(x*x for x in q));return tuple(x/n for x in q)
def load(path):
    t=open(path,'rb').read().decode('latin-1');i=t.find('MOTION');head,mot=t[:i],t[i:]
    J=[];stack=[];pend=-1
    for ln in head.splitlines():
        w=ln.split()
        if not w:continue
        if w[0] in('ROOT','JOINT'):J.append({'name':' '.join(w[1:]),'parent':([s for s in stack if s>=0] or [-1])[-1],'off':(0,0,0),'ch':[],'end':None});pend=len(J)-1
        elif w[0]=='End':pend=-2
        elif w[0]=='{':stack.append(pend)
        elif w[0]=='}':stack.pop()
        elif w[0]=='OFFSET':
            v=tuple(float(x) for x in w[1:4])
            if stack[-1]==-2:J[[s for s in stack if s>=0][-1]]['end']=v
            else:J[stack[-1]]['off']=v
        elif w[0]=='CHANNELS':J[stack[-1]]['ch']=w[2:]
    L=[l for l in mot.splitlines() if l.strip()];k=[i for i,l in enumerate(L) if l.strip().startswith('Frame Time')][0]
    rows=[[float(x) for x in l.split()] for l in (L[k+1],L[-1])]
    return J,rows,len(L)-k-1
def solve(J,row):
    # 관절마다 세계 돌림·자리(쉬는 자세 = 돌림 0)
    W=[];P=[];c=0
    for j in J:
        q=(0,0,0,1);tr=[0,0,0]
        for ch in j['ch']:
            v=row[c];c+=1
            if ch.endswith('rotation'):q=qmul(q,qaxis(ch[0],v))
            else:tr['XYZ'.index(ch[0])]=v
        p=j['parent']
        if p<0:W.append(q);P.append(j['off'])   # 뿌리의 옮김은 버린다(땅에 닿게 세우는 것은 사진 도구가 함)
        else:W.append(qmul(W[p],q));o=qrot(W[p],j['off']);P.append(tuple(P[p][k]+o[k] for k in range(3)))
    return W,P
def convert(path,frame=0):
    J,rows,nf=load(path)
    names=[j['name'] for j in J]
    if 'upperarm01.L' not in names:
        names=[n.lstrip('_') for n in names]
        if 'upperarm01.L' not in names:return None
    idx={n:i for i,n in enumerate(names)}
    row=rows[frame]
    if nf>2 and frame==0 and max(abs(a-b) for a,b in zip(rows[0],rows[1]))>1:   # 여러 프레임인데 처음이 쉬는 자세면 마지막 것을 쓴다
        rot0=sum(abs(x) for x in rows[0][6:]);
        if rot0<1:row=rows[1]
    W,P=solve(J,row)
    R,_=solve(J,[0]*len(row))
    hi=idx['head'];up=[_[hi][k]-_[0][k] for k in range(3)]
    zup=abs(up[2])>abs(up[1])
    cv=(lambda v:(v[0],v[2],-v[1])) if zup else (lambda v:tuple(v))
    cq=(lambda q:(q[0],q[2],-q[1],q[3])) if zup else (lambda q:tuple(q))
    # 몸 방향 맞추기: 선 자세·앉은 자세는 앞(+z)을 보게, 누운 자세는 몸이 옆으로 길게 놓이고 가슴이 카메라 쪽을 보게 y축으로 돌린다
    ROT=(0,0,0,1)
    if os.environ.get('KEEPYAW')!='1':
        pq=cq(W[idx['root']]);sp=cv(tuple(P[hi][k]-P[0][k] for k in range(3)));n=math.sqrt(sum(x*x for x in sp));sp=tuple(x/n for x in sp)
        if abs(sp[1])>.55:
            f=qrot(pq,(0,0,1))
            if sp[1]<0:f=qrot(cq(W[idx['spine01']]),(0,0,1))
            ang=math.atan2(f[0],f[2]) if math.hypot(f[0],f[2])>.3 else 0
        else:
            ang=math.atan2(-sp[2],sp[0]) if sp[0]>=0 else math.atan2(sp[2],-sp[0])   # 몸 길이 방향을 x축에 가까운 쪽으로
            c=qrot(qaxis('Y',-math.degrees(ang)),qrot(cq(W[idx['spine01']]),(0,0,1)))
            if c[2]<-.3:ang+=math.pi
        ROT=qaxis('Y',-math.degrees(ang))
        cv0,cq0=cv,cq;cv=lambda v:qrot(ROT,cv0(v));cq=lambda q:qmul(ROT,cq0(q))
    out={'q':[],'a':{}}
    for b in BONES:
        m=MAP.get(b)
        if not m or m[0][0] not in idx:out['q']+=[0,0,0,1] if b=='Root' else [9,9,9,9];continue   # 9: 부모를 그대로 따름
        q=W[idx[m[0][0]]]
        if len(m[0])>1 and m[0][1] in idx:q=qslerp(q,W[idx[m[0][1]]],.5)
        out['q']+=[round(x,4) for x in cq(q)]
        if m[1] and m[1] in idx:
            a=P[idx[m[1]]]
            if m[2]=='@end':
                e=J[idx[m[1]]]['end'];
                if not e:continue
                o=qrot(W[idx[m[1]]],e);d=o
            elif m[2] in idx:bb=P[idx[m[2]]];d=tuple(bb[k]-a[k] for k in range(3))
            else:continue
            n=math.sqrt(sum(x*x for x in d))
            if n>1e-6:out['a'][b]=[round(x/n,4) for x in cv(d)]
    # 쉬는 자세의 기본 뼈대 방향(확인용)과 머리 높이
    return out
if __name__=='__main__':
    r=convert(sys.argv[1]);print(json.dumps(r,separators=(',',':')))
