# 목 길이 줄이기: python3 -I neckshort.py <모델.json> <출력.json> <비율 k, 예 0.7>
# 목뼈(neck_01) 길이를 k배로. 머리뼈에 붙은 점(머리·머리카락·귀걸이)은 통째로 목 방향으로 내리고, 목뼈에 붙은 점은 목 아래 끝에서 위 끝으로 갈수록 많이 내린다.
# 어깨·가슴 쪽 뼈에 붙은 무게만큼은 그대로 둔다. 머리뼈와 그 아래 뼈, 목뼈 끝도 같이 옮긴다. 게임용 모델(chars/pixie/pixie_game.json)에 바로 쓸 수 있다(pos는 [[x,y,z],…]).
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); dst=sys.argv[2]; k=float(sys.argv[3])
names=[b['name'] for b in M['bones']]; B={b['name']:b for b in M['bones']}
h=np.array(B['neck_01']['head']); t=np.array(B['neck_01']['tail']); L=np.linalg.norm(t-h); u=(t-h)/L; d=-(1-k)*(t-h)
fam=set(['head']); 
for _ in range(8):
    for b in M['bones']:
        if b.get('parent') in fam: fam.add(b['name'])
hi=np.array([n in fam for n in names]); ni=names.index('neck_01')
for m in M['meshes']:
    P=np.array(m['pos'],float).reshape(-1,3); si=np.array(m['skinIndex']).reshape(-1,4); sw=np.array(m['skinWeight'],float).reshape(-1,4)
    wh=(sw*hi[si]).sum(1); wn=(sw*(si==ni)).sum(1); s=np.clip(((P-h)@u)/L,0,1)
    P+=np.outer(wh+wn*s,d); m['pos']=[[round(float(x),4) for x in p] for p in P]
for b in M['bones']:
    if b['name'] in fam:
        b['head']=list(np.array(b['head'])+d); b['tail']=list(np.array(b['tail'])+d)
B['neck_01']['tail']=list(t+d)
if 'earcrystal' in M: M['earcrystal']=[list(np.array(p)+d) for p in M['earcrystal']]
json.dump(M,open(dst,'w'),separators=(',',':')); print('neck',round(L,3),'->',round(L*k,3),'down',round(float(np.linalg.norm(d)),3))
