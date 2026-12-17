#!/usr/bin/env python3
"""잭 셔츠 어깨를 케이 어깨처럼(2026-12-08 사용자 요청 "어깨가 부자연스러움, 케이 어깨 참조"): python3 tools/characters/jack_shoulder.py [R0=1.7] [R1=2.7]
잭 셔츠는 어깨 꼭대기 점까지 위팔 뼈에 86% 묶여 있어, 팔을 내리면 어깨 모서리가 통째로 돌아 각지고 소매 바깥이 깎여 보였다.
케이는 같은 뼈대인데 어깨 꼭대기가 쇄골 40%·목 30%·위팔 15%쯤으로 고르게 묶여 있어 둥글게 접힌다.
잭 셔츠의 어깨 둘레 점마다, 같은 자리(어깨 관절 기준, 어깨 너비·팔 길이 비율로 맞춤)의 케이 티셔츠·몸 점 4개의 뼈 묶임을 가져와 바꾼다.
관절에서 R0 안은 전부 케이 것, R1 밖은 원래 것(모델 단위, 1≈11cm). jack_mirror.py 를 돌린 바로 뒤에 한 번 돌린다(chars/jack/jack_game.json 을 고쳐 씀)."""
import json,sys,numpy as np
arg=lambda k,d:float(sys.argv[k]) if len(sys.argv)>k else d
R0,R1=arg(1,1.7),arg(2,2.7);DST='chars/jack/jack_game.json'
D=json.load(open(DST));K=json.load(open('chars/kay/hero_game.json'))
jn=[b['name'] for b in D['bones']];kn=[b['name'] for b in K['bones']];jb={b['name']:np.array(b['head']) for b in D['bones']};kb={b['name']:np.array(b['head']) for b in K['bones']}
sw=lambda n:n[:-2]+('_r' if n.endswith('_l') else '_l') if n[-2:] in('_l','_r') else n
fix=lambda n:'spine_03' if n.startswith('breast') else n          # 잭에 없는 뼈
KP=[];KW=[]
for m in K['meshes']:
    if m['name'] not in('tee','body'):continue
    P=np.array(m['pos']);n=len(P);SI=np.array(m['skinIndex']).reshape(n,4);SW=np.array(m['skinWeight']).reshape(n,4)
    for i in range(n):
        if P[i,0]>-.4:KP.append(P[i]-kb['upperarm_l']);KW.append({fix(kn[SI[i,k]]):SW[i,k] for k in range(4) if SW[i,k]>0})
KP=np.array(KP)
arm=lambda b:np.linalg.norm(b['lowerarm_l']-b['upperarm_l']);cla=lambda b:b['upperarm_l'][0]-b['clavicle_l'][0]
SL,SM=arm(jb)/arm(kb),cla(jb)/cla(kb);SY=(jb['neck_01'][1]-jb['upperarm_l'][1])/(kb['neck_01'][1]-kb['upperarm_l'][1])   # 팔 길이·어깨 너비·어깨~목 높이 비율
suit=next(m for m in D['meshes'] if m['name']=='suit');P=np.array(suit['pos']);n=len(P);SI=np.array(suit['skinIndex']).reshape(n,4);SW=np.array(suit['skinWeight'],float).reshape(n,4);cnt=0
for j in range(n):
    for side,sg in(('l',1),('r',-1)):
        v=(P[j]-jb['upperarm_'+side])*np.array([sg,1,1]);d=np.linalg.norm(v)
        if d>=R1:continue
        t=np.clip((R1-d)/(R1-R0),0,1);t=t*t*(3-2*t);q=np.array([v[0]/(SL if v[0]>0 else SM),v[1]/SY,v[2]/SY])
        dd=np.linalg.norm(KP-q,axis=1);near=np.argsort(dd)[:4];w={}
        for i in near:
            f=1/(dd[i]+.05)
            for nm,x in KW[i].items():
                nm=nm if side=='l' else sw(nm);w[nm]=w.get(nm,0)+f*x
        s=sum(w.values());mix={jn.index(nm):t*x/s for nm,x in w.items()}
        for k in range(4):
            if SW[j,k]>0:mix[SI[j,k]]=mix.get(SI[j,k],0)+(1-t)*SW[j,k]
        top=sorted(mix.items(),key=lambda z:-z[1])[:4];s=sum(x for _,x in top);top+=[(0,0)]*4
        for k in range(4):SI[j,k]=top[k][0];SW[j,k]=round(top[k][1]/s,4)
        cnt+=1
suit['skinIndex']=[int(x) for x in SI.flatten()];suit['skinWeight']=[float(x) for x in SW.flatten()]
for m in D['meshes']:m.pop('mph',None)
json.dump(D,open(DST,'w'),separators=(',',':'));print('케이 묶임으로 바꾼 점',cnt,'비율 팔',round(SL,2),'어깨',round(SM,2),'높이',round(SY,2))
