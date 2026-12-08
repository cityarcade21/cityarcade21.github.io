#!/usr/bin/env python3
"""잭 옷(셔츠·바지) 좌우 맞추기(2026-12-08 사용자 요청 "왼팔과 오른팔이 다르게 생김"): python3 tools/characters/jack_mirror.py [keep=r|l]
게임용 옷은 삼각형을 줄이면서 좌우가 서로 다른 모양이 되었다(소매 굵기·주름·팔꿈치 윤곽이 다름).
옷을 몸 가운데(x=0)에서 자르고 한쪽(기본: 잭의 오른쪽 = 화면에서 왼쪽)만 남겨 거울로 뒤집어 반대쪽을 만든다. 그림 자리(uv)와 뼈 묶임도 같이 뒤집는다.
한 번 돌리면 suit.sym 에 남긴 쪽을 적고, 다시 돌리면 건너뛴다. 돌린 뒤에는 jack_shoulder.py 를 다시 돌려야 한다(점 번호가 바뀜)."""
import json,sys
KEEP=sys.argv[1] if len(sys.argv)>1 else 'r';SG=-1 if KEEP=='r' else 1;EPS=1e-4
FILES=['chars/jack/jack_game.json','tools/characters/makehuman/jack/game/jack_game.json']
D=json.load(open(FILES[0]));names=[b['name'] for b in D['bones']];m=next(x for x in D['meshes'] if x['name']=='suit')
if m.get('sym'):print('이미 맞춤:',m['sym']);sys.exit()
def sw(n):return n[:-2]+('_r' if n.endswith('_l') else '_l') if n[-2:] in('_l','_r') else n
SWAP=[names.index(sw(n)) for n in names]
n=len(m['pos']);V=[{'p':list(m['pos'][i]),'uv':list(m['uv'][i]),'w':{m['skinIndex'][i*4+k]:m['skinWeight'][i*4+k] for k in range(4) if m['skinWeight'][i*4+k]>0}} for i in range(n)]
ins=lambda v:v['p'][0]*SG>=-EPS
cut={}
def mid(a,b):                                     # 가운데 면과 만나는 점(그림 자리·뼈 묶임은 비례로 섞음)
    k=(min(a,b),max(a,b))
    if k not in cut:
        A,B=V[a],V[b];t=A['p'][0]/(A['p'][0]-B['p'][0]);w={}
        for src,f in((A,1-t),(B,t)):
            for i,x in src['w'].items():w[i]=w.get(i,0)+x*f
        w=dict(sorted(w.items(),key=lambda q:-q[1])[:4]);s=sum(w.values())
        V.append({'p':[0.0]+[A['p'][c]+(B['p'][c]-A['p'][c])*t for c in(1,2)],'uv':[A['uv'][c]+(B['uv'][c]-A['uv'][c])*t for c in(0,1)],'w':{i:x/s for i,x in w.items()}});cut[k]=len(V)-1
    return cut[k]
T=[]
for t in range(0,len(m['idx']),3):
    tri=m['idx'][t:t+3];poly=[]
    for i in range(3):
        a,b=tri[i],tri[(i+1)%3]
        if ins(V[a]):poly.append(a)
        if ins(V[a])!=ins(V[b]) and abs(V[a]['p'][0])>EPS and abs(V[b]['p'][0])>EPS:poly.append(mid(a,b))
    for i in range(1,len(poly)-1):T.append([poly[0],poly[i],poly[i+1]])
used=sorted({i for t in T for i in t});new={};P=[];
for i in used:
    v=V[i]
    if abs(v['p'][0])<=EPS:v['p'][0]=0.0
    new[i]=len(P);P.append(v)
mir={}
for i in used:
    v=V[i]
    if v['p'][0]==0.0:mir[i]=new[i];continue
    mir[i]=len(P);P.append({'p':[-v['p'][0],v['p'][1],v['p'][2]],'uv':v['uv'],'w':{SWAP[b]:x for b,x in v['w'].items()}})
idx=[]
for a,b,c in T:idx+=[new[a],new[b],new[c],mir[a],mir[c],mir[b]]
si=[];wt=[]
for v in P:
    it=list(v['w'].items())+[(0,0)]*4
    for b,x in it[:4]:si.append(b);wt.append(round(x,4))
out={'pos':[[round(c,5) for c in v['p']] for v in P],'uv':[[round(c,5) for c in v['uv']] for v in P],'idx':idx,'skinIndex':si,'skinWeight':wt,'sym':KEEP}
print('점',n,'→',len(P),'삼각형',len(m['idx'])//3,'→',len(idx)//3)
for f in FILES:
    D=json.load(open(f));s=next(x for x in D['meshes'] if x['name']=='suit');s.pop('mph',None);s.pop('n',None);s.update(out);json.dump(D,open(f,'w'),separators=(',',':'))
