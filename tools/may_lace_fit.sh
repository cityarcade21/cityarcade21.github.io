#!/bin/bash
# 메이 회색 레이스 속옷 다시 만들기(2026-12-26 메이11). 저장소 뿌리에서: bash tools/may_lace_fit.sh
#  원본 = tools/characters/makehuman/mayparker/lace_src.json (자료실 2805 Satin Underware Top + 2806 Bottom, CC0, cloth_lib/mh2outfit.py로 Room1009 케이 몸에 맞춘 것)
#  ① 면을 SUB번 잘게 나눔(거친 옷 면이 둥근 살을 가로질러 살이 뚫고 나옴) ② ROOM=1 fit_other.py로 메이 몸에 옮김(MIN 살에서 띄우는 높이, HEMR 가장자리 둘레 살은 숨기지 않음: 물결 사이로 살이 보여야 함)
#  ③ tools/may_lace_shape.py로 모양 다듬기(브라 밑띠·팬티 옆 천) ④ tools/may_lace.py로 레이스 그림(chars/mayparker/uni/lace_top.png·lace_bot.png)
set -e
python3 - <<'P'
import json,os,numpy as np
d=json.load(open('tools/characters/makehuman/mayparker/lace_src.json'))
# 끈 넓히기(사용자 사진: 넓은 어깨끈·옆 띠): 자료실 끈은 1mm 굵기 대롱 → 살에 붙는 납작한 띠로. 섬(uv로 이어진 조각) 넓이가 작은 것이 끈
CEN=np.array([0,4.6,.3])
for m in d['meshes']:
    P=np.array(m['pos'],float);F=np.array(m['idx']).reshape(-1,3);par=list(range(len(P)))
    def find(a):
        while par[a]!=a:par[a]=par[par[a]];a=par[a]
        return a
    for f in F:par[find(f[0])]=find(f[1]);par[find(f[1])]=find(f[2])
    root=np.array([find(i) for i in range(len(P))])
    for r in np.unique(root):
        ix=np.where(root==r)[0];fs=F[np.isin(F[:,0],ix)];ar=np.linalg.norm(np.cross(P[fs[:,1]]-P[fs[:,0]],P[fs[:,2]]-P[fs[:,0]]),axis=1).sum()/2
        if ar>.5:continue
        Q=P[ix];ext=np.ptp(Q,axis=0);horiz=ext[1]<.5   # 가로로 도는 띠(등 띠·팬티 옆)냐 세로 어깨끈이냐
        half=(.06 if 'top' in m['name'] else .035) if horiz else .05   # 등 띠 1.2cm, 팬티 옆 끈 0.7cm, 어깨끈 1cm
        if len(ix)<20 and 'top' in m['name']:half=.04   # 컵 사이 이음
        N_=np.zeros_like(Q)
        for k,p in enumerate(Q):
            dd=np.linalg.norm(Q-p,axis=1);ring=Q[dd<.05];c=ring.mean(0);nb=Q[dd<.45]
            ax=np.linalg.svd(nb-nb.mean(0))[2][0];rad=c-(CEN if not horiz else np.array([0,c[1],0]));rad/=np.linalg.norm(rad)+1e-9
            ac=np.cross(ax,rad);ac/=np.linalg.norm(ac)+1e-9;a=(p-c)@ac;rr=max(1e-4,np.abs((ring-c)@ac).max())
            N_[k]=c+ac*a/rr*half+rad*((p-c)@rad)*.3
        P[ix]=N_
    m['pos']=P.round(4).tolist()
for _ in range(int(os.environ.get('SUB',2))):
    for m in d['meshes']:
        P=[list(p) for p in m['pos']];U=[list(u) for u in m['uv']];SI=np.array(m['skinIndex']).reshape(len(P),-1).tolist();SW=np.array(m['skinWeight']).reshape(len(P),-1).tolist();K=len(SI[0])
        F=np.array(m['idx']).reshape(-1,3);mid={};nf=[]
        def md(a,b):
            k=(min(a,b),max(a,b))
            if k not in mid:
                mid[k]=len(P);P.append([(x+y)/2 for x,y in zip(P[a],P[b])]);U.append([(x+y)/2 for x,y in zip(U[a],U[b])])
                acc={}
                for v in(a,b):
                    for i,w in zip(SI[v],SW[v]):
                        if w>0:acc[i]=acc.get(i,0)+w/2
                it=sorted(acc.items(),key=lambda x:-x[1])[:K];s=sum(w for _,w in it) or 1;it+=[(0,0)]*(K-len(it))
                SI.append([int(i) for i,_ in it]);SW.append([round(w/s,4) for _,w in it])
            return mid[k]
        for a,b,c in F.tolist():
            ab,bc,ca=md(a,b),md(b,c),md(c,a);nf+=[a,ab,ca,ab,b,bc,ca,bc,c,ab,bc,ca]
        m['pos']=P;m['uv']=U;m['idx']=nf;m['skinIndex']=sum(SI,[]);m['skinWeight']=sum(SW,[])
json.dump(d,open('room1009/outfits/lace.json','w'),separators=(',',':'));print('나눈 뒤 면',[len(m['idx'])//3 for m in d['meshes']])
P
ROOM=1 MIN=${MIN:-.085} HEMR=${HEMR:-99} python3 tools/fit_other.py mayparker lace | tail -1
mv chars/mayparker/outfits/r_lace.json chars/mayparker/outfits/lace.json; rm room1009/outfits/lace.json
python3 -c "
import json;p='chars/mayparker/outfits/lace.json';d=json.load(open(p))
for m in d['meshes']:
    if m['name'].startswith('lace'):m['sheer']=True   # 시스루: 반투명으로 그림(구멍 사이로 살이 비침). 살을 숨기지 않으므로(HEMR 99) 옷 뒷면이 비칠 일 없음
json.dump(d,open(p,'w'),separators=(',',':'))"
for n in lacetop lacebot; do python3 tools/snug.py chars/mayparker/maybare_game.json chars/mayparker/outfits/lace.json $n ${MAXH:-.1}; done   # 가장자리가 살에서 뜨는 곳을 살 가까이로
python3 tools/may_lace_shape.py   # 가로 끈 지우고 브라 밑띠·팬티 옆 천을 새로 짬, 컵·팬티 고르게 폄
T=$(mktemp -d); python3 tools/may_lace.py chars/mayparker/outfits/lace.json $T | tail -2
mv $T/lace_lacetop.png chars/mayparker/uni/lace_top.png; mv $T/lace_lacebot.png chars/mayparker/uni/lace_bot.png; rmdir $T
python3 tools/may_lace_color.py   # 색 바꾼 그림(흰색·베이지·블랙·레드·파스텔 핑크·파스텔 블루)
