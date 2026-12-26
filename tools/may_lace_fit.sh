#!/bin/bash
# 메이 회색 레이스 속옷 다시 만들기(2026-12-26 메이11). 저장소 뿌리에서: bash tools/may_lace_fit.sh
#  원본 = tools/characters/makehuman/mayparker/lace_src.json (자료실 2805 Satin Underware Top + 2806 Bottom, CC0, cloth_lib/mh2outfit.py로 Room1009 케이 몸에 맞춘 것)
#  ① 면을 SUB번 잘게 나눔(거친 옷 면이 둥근 살을 가로질러 살이 뚫고 나옴) ② ROOM=1 fit_other.py로 메이 몸에 옮김(MIN 살에서 띄우는 높이, HEMR 가장자리 둘레 살은 숨기지 않음: 물결 사이로 살이 보여야 함)
#  ③ tools/may_lace.py로 레이스 그림(chars/mayparker/uni/lace_top.png·lace_bot.png)
set -e
python3 - <<'P'
import json,os,numpy as np
d=json.load(open('tools/characters/makehuman/mayparker/lace_src.json'))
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
ROOM=1 MIN=${MIN:-.055} HEMR=${HEMR:-.13} python3 tools/fit_other.py mayparker lace | tail -1
mv chars/mayparker/outfits/r_lace.json chars/mayparker/outfits/lace.json; rm room1009/outfits/lace.json
python3 -c "
import json;p='chars/mayparker/outfits/lace.json';d=json.load(open(p))
for m in d['meshes']:
    if m['name'].startswith('lace'):m['cut']=True   # 오려 낸 옷: 깊이를 쓰는 재질(반투명이면 옷 뒷면이 앞에 비침)
json.dump(d,open(p,'w'),separators=(',',':'))"
for n in lacetop lacebot; do python3 tools/snug.py chars/mayparker/maybare_game.json chars/mayparker/outfits/lace.json $n ${MAXH:-.07}; done   # 가장자리가 살에서 뜨는 곳을 살 가까이로
T=$(mktemp -d); python3 tools/may_lace.py chars/mayparker/outfits/lace.json $T | tail -2
mv $T/lace_lacetop.png chars/mayparker/uni/lace_top.png; mv $T/lace_lacebot.png chars/mayparker/uni/lace_bot.png; rmdir $T
