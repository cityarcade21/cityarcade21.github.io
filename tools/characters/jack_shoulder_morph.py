#!/usr/bin/env python3
"""잭 셔츠 어깨 모서리 다듬기(2026-12-08): python3 tools/characters/jack_shoulder_morph.py [T0] [T1] [횟수=6] [R0=.7] [R1=1.4]
jack_mirror.py → jack_shoulder.py(케이 묶임 옮기기) 뒤에 돌린다. 서 있는 자세(쇄골 -7·팔 -21도)로 옮긴 셔츠의 어깨 바깥 모서리와 소매 위만 매끈하게 고르고
(몸 안으로 들어가지 않게 막음), 그 차이를 suit.mph 에 적는다. 게임(index.html kayShoulder)과 카드(chars/idle.js)가 팔을 내린 만큼 섞는다.
(예전 설명, 묶임을 여기서 바꾸던 방식) 잭 셔츠 어깨 보정(2026-12-08 사용자 선택 1번): python3 tools/characters/jack_shoulder.py [T0=-0.4] [T1=1.5]
셔츠는 팔을 벌린 자세로 만들어졌고 어깨 꼭대기 점까지 위팔 뼈에 86% 묶여 있다. 서 있는 자세(쇄골 -7·팔 -21도)로 팔을 내리면
어깨 꼭대기가 관절을 축으로 바깥으로 돌아 나가고 소매는 안으로 들어가, 어깨 끝이 뾰족하고 소매 바깥이 깎여 보였다.
여기서는 서 있는 자세에서만 쓸 "완만하게 꺾이는" 모양을 따로 계산한다: 위팔 뼈 몫을 어깨 꼭대기(T0)에서 0, 소매 아래(T1)에서 원래 값이 되게
팔 방향으로 서서히 늘리고(나머지는 쇄골 몫), 그 모양과 원래 모양의 차이를 "팔을 벌린 자세 기준 이동량"으로 되돌려
chars/jack/jack_game.json 의 suit.mph 에 적는다(왼·오른 따로). 게임(index.html kayShoulder)과 카드(chars/idle.js)가 팔을 내린 만큼 섞는다.
팔을 든 자세의 묶임은 그대로다. 다시 돌려도 결과가 같다(원래 점은 안 바꿈)."""
import json,sys,math,numpy as np
arg=lambda k,d:float(sys.argv[k]) if len(sys.argv)>k else d
T0,T1=arg(1,-9),arg(2,-8)   # 기본은 묶임을 건드리지 않음(케이 묶임을 옮긴 뒤라서). 예전 방식: -.4, 1.5
IT,R0,R1,SHR,CH=int(arg(3,6)),arg(4,.7),arg(5,1.4),arg(6,1),arg(7,0)   # 어깨 모서리 둘레(R0 안 전부~R1 밖 0)를 IT번 매끈하게, 몸은 그 안에서 SHR배로 줄여 셔츠 속에 둔다   # 모델 단위(1≈11cm), 관절에서 팔 방향으로 잰 거리
CL,RAISE,FWD=-7,-21,-3          # index.html KA.jack 과 같은 값
FILES=['chars/jack/jack_game.json']
M=json.load(open(FILES[0]));BD={b['name']:b for b in M['bones']};names=[b['name'] for b in M['bones']]
X,Y,Z=[1,0,0],[0,1,0],[0,0,1]
def ax(a,deg):
    a=np.array(a,float);a/=np.linalg.norm(a);c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg));x,y,z=a
    return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
def bones(side):
    sg=1 if side=='l' else -1
    pose={'clavicle_'+side:ax(Z,sg*CL),'upperarm_'+side:ax(Y,-sg*FWD)@ax(Z,sg*RAISE)};W={}   # 뼈마다 (돌림, 옮김): 점 p → R@(p-head)+pos
    for b in M['bones']:
        h=np.array(b['head']);q=pose.get(b['name'],np.eye(3))
        if b['parent']:
            pr,pp=W[b['parent']][:2];ph=np.array(BD[b['parent']]['head']);pos=pp+pr@(h-ph);r=pr@q
        else:pos=h;r=q
        W[b['name']]=(r,pos,h)
    return W
def skin(W,P0,SI,SW):
    n=len(P0);A=np.zeros((n,3,3));T=np.zeros((n,3))
    for j in range(n):
        for k in range(4):
            w=SW[j,k]
            if w>0:r,pos,h=W[names[SI[j,k]]];A[j]+=w*r;T[j]+=w*(pos-r@h)
    return A,T
def fix(mesh):
    P0=np.array(mesh['pos'],float);n=len(P0);SI=np.array(mesh['skinIndex']).reshape(n,4);SW=np.array(mesh['skinWeight'],float).reshape(n,4);out=[]
    for side in 'lr':
        W=bones(side);A,T=skin(W,P0,SI,SW);P=np.einsum('nij,nj->ni',A,P0)+T
        J=np.array(BD['upperarm_'+side]['head']);U=np.array(BD['lowerarm_'+side]['head'])-J;U/=np.linalg.norm(U)
        t=np.clip(((P0-J)@U-T0)/(T1-T0),0,1);g=t*t*(3-2*t);ua,cv=names.index('upperarm_'+side),names.index('clavicle_'+side)
        W2=SW.copy();SI2=SI.copy()
        for j in range(n):
            for k in range(4):
                if SI[j,k]==ua and SW[j,k]>0 and g[j]<1:
                    mv=SW[j,k]*(1-g[j]);W2[j,k]-=mv
                    kk=[q for q in range(4) if SI[j,q]==cv and SW[j,q]>0]
                    if kk:W2[j,kk[0]]+=mv
                    else:q=int(np.argmin(W2[j]+(np.arange(4)==k)*9));SI2[j,q]=cv;W2[j,q]=mv;W2[j]/=W2[j].sum()
        A2,T2=skin(W,P0,SI2,W2);Q=np.einsum('nij,nj->ni',A2,P0)+T2
        # 어깨 모서리: 셔츠 어깨 꼭대기가 소매보다 불룩해, 팔을 내리면 모서리 아래가 안으로 들어가 보인다 → 모서리 둘레만 매끈하게 고른다
        Jp=W['upperarm_'+side][1];C=Jp+np.array([(1 if side=='l' else -1)*.45,.3,0]);m=np.clip((R1-np.linalg.norm(Q-C,axis=1))/(R1-R0),0,1);m=m*m*(3-2*m)
        m=m*np.clip(((1 if side=='l' else -1)*(Q[:,0]-Jp[0])+.6)/.5,0,1)   # 목 옆 어깨선은 그대로(내리면 살이 비침), 바깥 모서리와 소매 위만
        if mesh['name']=='suit' and CH:   # (시험용, 기본 끔) 가슴 사선 주름도 같이 고르면 셔츠가 안으로 들어가 살이 비쳤다
            sx=(1 if side=='l' else -1)*Q[:,0];f=lambda v,a,b:np.clip((v-a)/(b-a),0,1)
            m=np.maximum(m,CH*f(Q[:,2],.2,.7)*f(sx,.05,.5)*f(-sx,-2.3,-1.7)*f(Q[:,1],4.6,5.4)*f(-Q[:,1],-7.6,-6.9))
        if mesh['name']=='suit' and IT:
            key={};wid=np.array([key.setdefault(tuple(np.round(q,4)),len(key)) for q in P0]);nw=len(key);cnt=np.bincount(wid,minlength=nw)[:,None]
            wl=lambda V:(lambda o:(np.add.at(o,wid,V),o/cnt)[1])(np.zeros((nw,V.shape[1])))
            Qw=wl(Q);mw=wl(m[:,None])[:,0];nb=[set() for _ in range(nw)]
            for a_,b_,c_ in wid[np.array(mesh['idx']).reshape(-1,3)]:
                for u,v in ((a_,b_),(b_,c_),(c_,a_)):
                    if u!=v and np.linalg.norm(Qw[u]-Qw[v])<.9:nb[u].add(v);nb[v].add(u)
            act=[i for i in range(nw) if mw[i]>0 and nb[i]]
            for _ in range(IT):
                avg=np.array([Qw[list(nb[i])].mean(0) for i in act]);Qw[act]+=.5*mw[act][:,None]*(avg-Qw[act])
            Q=Q+(Qw-wl(Q))[wid]
            # 다듬은 셔츠가 몸 안으로 들어가지 않게: 가장 가까운 몸 점의 바깥 방향으로 MARG 만큼 떨어뜨린다
            BQ,BN=BODY[side]
            for j in np.nonzero(m>0)[0]:
                k=int(np.argmin(((BQ-Q[j])**2).sum(1)));dep=(Q[j]-BQ[k])@BN[k]
                if dep<MARG and np.linalg.norm(Q[j]-BQ[k])<.4:Q[j]=Q[j]+(MARG-dep)*BN[k]   # 가까운 몸만(잭은 셔츠 속 어깨·팔 몸이 없다)
        elif mesh['name']=='body':
            wb=lambda nm:(SW*(SI==names.index(nm))).sum(1);mb=np.clip((R1+.7-np.linalg.norm(Q-C,axis=1))/.7,0,1)*np.clip(1-wb('head')/.1,0,1)*np.clip(1-(wb('neck_01')-.5)/.3,0,1);   # 머리와 목 위쪽에 묶인 살은 그대로(얼굴이 일그러짐), 목 옆 어깨살은 같이 줄인다
            Q=Q+(mb*(1-SHR))[:,None]*(Jp+np.array([0,-.3,0])-Q)
            NB=np.einsum('nij,nj->ni',A2,np.array(mesh['n'],float).reshape(-1,3));BODY[side]=(Q.copy(),NB/np.linalg.norm(NB,axis=1)[:,None])   # 셔츠보다 넓게, 관절 조금 아래쪽으로 줄인다
        dp=Q-P;db=np.einsum('nij,nj->ni',np.linalg.inv(A),dp)
        ii=[j for j in range(n) if np.linalg.norm(db[j])>.004]
        out.append({'s':side,'i':ii,'d':[round(float(v),4) for j in ii for v in db[j]]})
        print(mesh['name'],side,'점',len(ii),'최대 이동',round(float(np.linalg.norm(dp,axis=1).max()),3))
    return out
BODY={};MARG=.17
RES={nm:fix(next(m for m in M['meshes'] if m['name']==nm)) for nm in ['body','suit']}   # 몸도 같이 옮겨 셔츠 밖으로 살이 비치지 않게
for f in FILES:
    D=json.load(open(f))
    for m in D['meshes']:
        if m['name'] in RES and any(h['i'] for h in RES[m['name']]):m['mph']=RES[m['name']]
    json.dump(D,open(f,'w'),separators=(',',':'))
