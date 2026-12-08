#!/usr/bin/env python3
"""잭 셔츠 좌우 맞추기(2026-12-08 사용자 요청 "왼팔과 오른팔이 다르게 생김"): python3 tools/characters/jack_mirror.py [keep=l|r]
게임용 옷은 삼각형을 줄이면서 좌우가 서로 다른 모양이 되었다(소매 굵기·주름·팔꿈치 윤곽이 다름).
벨트 위(셔츠)만 몸 가운데(x=0)에서 자르고 한쪽(기본 l: 잭의 왼쪽 = 화면에서 오른쪽, 사용자 선택)만 남겨 거울로 뒤집어 반대쪽을 만든다.
그림 자리(uv)와 뼈 묶임도 같이 뒤집는다. 벨트·바지는 그대로 둔다(바지는 가랑이 솔기가 가운데가 아니라서 뒤집으면 걸을 때 천이 늘어졌음).
벨트 위 자른 자리(y=Y0)에서 뒤집힌 쪽 셔츠 끝은 원래 아래쪽 테두리에 붙여 틈이 없게 한다.
한 번 돌리면 suit.sym 에 남긴 쪽을 적고, 다시 돌리면 건너뛴다. 돌린 뒤에는 jack_shoulder.py 를 다시 돌려야 한다(점 번호가 바뀜)."""
import json,sys,numpy as np
KEEP=sys.argv[1] if len(sys.argv)>1 else 'l';SG=-1 if KEEP=='r' else 1;EPS=1e-4;Y0=3.42;XA=2.6   # Y0: 벨트 바로 위, XA: 이보다 바깥은 팔(높이와 상관없이 셔츠)
FILES=['chars/jack/jack_game.json','tools/characters/makehuman/jack/game/jack_game.json']
D=json.load(open(FILES[0]));names=[b['name'] for b in D['bones']];m=next(x for x in D['meshes'] if x['name']=='suit')
if m.get('sym'):print('이미 맞춤:',m['sym']);sys.exit()
def sw(n):return n[:-2]+('_r' if n.endswith('_l') else '_l') if n[-2:] in('_l','_r') else n
SWAP=[names.index(sw(n)) for n in names]
n=len(m['pos']);V=[{'p':list(m['pos'][i]),'uv':list(m['uv'][i]),'w':{m['skinIndex'][i*4+k]:m['skinWeight'][i*4+k] for k in range(4) if m['skinWeight'][i*4+k]>0}} for i in range(n)]
cut={}
def mid(a,b,ax,val):                              # 자르는 면과 만나는 점(그림 자리·뼈 묶임은 비례로 섞음)
    k=(min(a,b),max(a,b),ax)
    if k not in cut:
        A,B=V[a],V[b];t=(val-A['p'][ax])/(B['p'][ax]-A['p'][ax]);w={}
        for src,f in((A,1-t),(B,t)):
            for i,x in src['w'].items():w[i]=w.get(i,0)+x*f
        w=dict(sorted(w.items(),key=lambda q:-q[1])[:4]);s=sum(w.values());p=[A['p'][c]+(B['p'][c]-A['p'][c])*t for c in range(3)];p[ax]=val
        V.append({'p':p,'uv':[A['uv'][c]+(B['uv'][c]-A['uv'][c])*t for c in(0,1)],'w':{i:x/s for i,x in w.items()}});cut[k]=len(V)-1
    return cut[k]
def clip(tris,ax,val,sg):                         # 면의 sg 쪽만 남긴다
    out=[];ins=lambda i:(V[i]['p'][ax]-val)*sg>=-EPS;on=lambda i:abs(V[i]['p'][ax]-val)<=EPS
    for tri in tris:
        poly=[]
        for i in range(3):
            a,b=tri[i],tri[(i+1)%3]
            if ins(a):poly.append(a)
            if ins(a)!=ins(b) and not on(a) and not on(b):poly.append(mid(a,b,ax,val))
        for i in range(1,len(poly)-1):out.append([poly[0],poly[i],poly[i+1]])
    return out
tris=[m['idx'][t:t+3] for t in range(0,len(m['idx']),3)]
arm=[t for t in tris if any(abs(V[i]['p'][0])>=XA and V[i]['p'][1]>0 for i in t)];torso=[t for t in tris if t not in arm]
low=clip(torso,1,Y0,-1);up=clip(clip(torso,1,Y0,1)+arm,0,0.0,SG)
for i in {i for t in up for i in t}:
    v=V[i]
    if abs(v['p'][0])<=EPS:                       # 가운데 점은 양쪽이 함께 쓰므로 뼈 묶임도 좌우 반반으로
        v['p'][0]=0.0;w={}
        for b,x in v['w'].items():w[b]=w.get(b,0)+x/2;w[SWAP[b]]=w.get(SWAP[b],0)+x/2
        w=dict(sorted(w.items(),key=lambda q:-q[1])[:4]);t=sum(w.values());v['w']={b:x/t for b,x in w.items()}
# 뒤집힌 쪽 셔츠 끝(y=Y0)을 붙일 원래 아래쪽 테두리 선분
seg=[]
for t in low:
    e=[i for i in t if abs(V[i]['p'][1]-Y0)<=EPS]
    if len(e)==2 and all(V[i]['p'][0]*SG<=EPS for i in e):seg.append((np.array(V[e[0]]['p']),np.array(V[e[1]]['p'])))
def snap(p):
    p=np.array(p);best=None
    for a,b in seg:
        d=b-a;t=np.clip((p-a)@d/max(d@d,1e-12),0,1);q=a+t*d;dd=np.linalg.norm(q-p)
        if best is None or dd<best[0]:best=(dd,q)
    return best
P=[];new={};mir={};mx=0
def add(v):P.append(v);return len(P)-1
for t in low:
    for i in t:
        if i not in new:new[i]=add(V[i])
nu={}
for t in up:
    for i in t:
        if i in nu:continue
        v=V[i];nu[i]=add(v)
        if v['p'][0]==0.0:mir[i]=nu[i];continue
        p=[-v['p'][0],v['p'][1],v['p'][2]]
        if abs(p[1]-Y0)<=EPS and seg:
            d,q=snap(p);mx=max(mx,d);p=[float(c) for c in q]
        mir[i]=add({'p':p,'uv':v['uv'],'w':{SWAP[b]:x for b,x in v['w'].items()}})
idx=[]
for a,b,c in low:idx+=[new[a],new[b],new[c]]
for a,b,c in up:idx+=[nu[a],nu[b],nu[c],mir[a],mir[c],mir[b]]
si=[];wt=[]
for v in P:
    it=list(v['w'].items())+[(0,0)]*4
    for b,x in it[:4]:si.append(b);wt.append(round(x,4))
out={'pos':[[round(c,5) for c in v['p']] for v in P],'uv':[[round(c,5) for c in v['uv']] for v in P],'idx':idx,'skinIndex':si,'skinWeight':wt,'sym':KEEP}
print('점',n,'→',len(P),'삼각형',len(tris),'→',len(idx)//3,'허리 붙임 최대 거리',round(mx,3))
for f in FILES:
    D=json.load(open(f));s=next(x for x in D['meshes'] if x['name']=='suit');s.pop('mph',None);s.pop('n',None);s.update(out);json.dump(D,open(f,'w'),separators=(',',':'))
