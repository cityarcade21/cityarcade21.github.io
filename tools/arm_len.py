#!/usr/bin/env python3
"""팔 길이 줄이기(2026-12-17 어려운 일 29, 사용자 "팔도 너무 길다").
python3 tools/arm_len.py <뼈 있는 원래 모델.json> <배율 k> <넣을 파일.json> <저장.json>
어깨(upperarm 머리)에서 손목 쪽 방향으로 잰 거리만 k배로 줄인다(굵기는 그대로). 점은 팔 뼈(upperarm 아래 전부) 무게만큼만 움직이고,
팔 뼈의 head·tail도 같이 옮긴다. 옷 파일(뼈 없음)도 같은 식으로 소매를 옮긴다. 파일에 armK를 적어 두 번 적용을 막는다(원래 파일에서 다시 만들 것).
미도리: (위팔+아래팔)/키가 케이 .278, 미도리 .301이었음."""
import json,sys
ref,k,src,dst=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]
R=json.load(open(ref));D=json.load(open(src))
assert 'armK' not in D,'이미 적용된 파일'
bn=[b['name'] for b in R['bones']];par=[b['parent'] for b in R['bones']]
def chain(root):
    r=bn.index(root);s={r};ch=True
    while ch:
        ch=False
        for i,p in enumerate(par):
            pi=p if isinstance(p,int) else (bn.index(p) if p in bn else -1)
            if pi in s and i not in s:s.add(i);ch=True
    return s
SIDE=[]
for sd in 'lr':
    S=R['bones'][bn.index('upperarm_'+sd)]['head'];H=R['bones'][bn.index('hand_'+sd)]['head']
    u=[H[i]-S[i] for i in range(3)];n=sum(x*x for x in u)**.5;u=[x/n for x in u];SIDE.append((chain('upperarm_'+sd),S,u))
def mv(p,w,S,u):
    t=sum((p[i]-S[i])*u[i] for i in range(3))
    if t<=0 or w<=0:return p
    return [p[i]-w*(1-k)*t*u[i] for i in range(3)]
for m in D['meshes']:
    SI,SW=m['skinIndex'],m['skinWeight']
    for v,p in enumerate(m['pos']):
        for ch,S,u in SIDE:
            w=sum(SW[4*v+j] for j in range(4) if SI[4*v+j] in ch)
            if w>0:m['pos'][v]=[round(x,4) for x in mv(p,min(w,1),S,u)]
if 'bones' in D:
    assert [b['name'] for b in D['bones']]==bn
    for ch,S,u in SIDE:
        root=min(ch)
        for i in ch:
            b=D['bones'][i]
            if bn[i].startswith('upperarm_'):
                if 'tail' in b:b['tail']=mv(b['tail'],1,S,u)
            else:
                b['head']=mv(b['head'],1,S,u)
                if 'tail' in b:b['tail']=mv(b['tail'],1,S,u)
D['armK']=k
json.dump(D,open(dst,'w'),separators=(',',':'))
