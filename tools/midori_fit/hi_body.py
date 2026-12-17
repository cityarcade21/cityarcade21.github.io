# 미도리 몸을 MakeHuman 원래 촘촘한 몸(약 2만 6천 면) + 원래 뼈 무게(weights.game_engine.json)로 바꾸기 (2026-12-17 어려운 일 28, 사용자 선택)
# 까닭: 게임 몸이 5,600면(위팔 한쪽 146면)이라 팔을 들면 위팔이 꺼지고 어깨가 각짐 → 그 위 옷도 깨짐. 케이·베스·세리나는 옷 밑 살을 촘촘한 몸(약 1만 1천 면)으로 그림.
# python3 -I tools/midori_fit/hi_body.py <mpfb/data> tools/midori_fit/midori_targets.json <낮은 면 게임 몸.json> <저장.json>   환경값 SM(이동 고르게 횟수 12) HEADY(이 높이 위 얼굴은 게임 몸 자리 그대로 6.6)
# 낮은 면 원본 몸은 커밋 d7d4366의 chars/midori/midori_game.json. 몸 면 번호가 바뀌므로 옷 hide는 tools/midori_fit/remap_hide.py로 옮길 것
import sys,os,json,numpy as np
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../characters/makehuman/cloth_lib/mh2outfit.py'),encoding='utf8').read()
out=sys.argv[4];sys.argv=sys.argv[:4]+['x','x']
exec(src.split("os.makedirs(OUT,exist_ok=True)")[0])
# 이동(게임 몸 − 원래 몸)을 이웃끼리 고르게 → 원래 몸의 매끈한 모양은 살리고 목 길이·가슴 같은 손질만 옮김
nb=[set() for _ in range(len(base))]
for f in BF:
    vs=[c[0] for c in f]
    for k in range(len(vs)):nb[vs[k]].add(vs[k-1]);nb[vs[k-1]].add(vs[k])
Dm=D.copy();bv=np.array(sorted({c[0] for f in BF for c in f}))
HEAD=float(os.environ.get('HEADY',6.6))
for it in range(int(os.environ.get('SM',12))):
    D2=Dm.copy()
    for i in bv:
        if nb[i]:D2[i]=.5*Dm[i]+.5*Dm[list(nb[i])].mean(0)
    Dm=D2
# 얼굴(손질이 많은 곳)은 게임 몸 자리 그대로, 목에서 섞음
t=np.clip((gb[:,1]-HEAD)/.5,0,1)[:,None];P=base+Dm*(1-t)+D*t
key={};pos=[];uv=[];idx=[];sv=[]
for f in BF:
    ids=[]
    for vi,ti in f:
        k=(vi,ti)
        if k not in key:key[k]=len(pos);pos.append(P[vi]);uv.append(VT[ti]);sv.append(vi)
        ids.append(key[k])
    for j in range(1,len(ids)-1):idx+=[ids[0],ids[j],ids[j+1]]
pos=np.array(pos);sv=np.array(sv);F=np.array(idx).reshape(-1,3)
N=np.zeros((len(P),3));fn=np.cross(pos[F[:,1]]-pos[F[:,0]],pos[F[:,2]]-pos[F[:,0]])
for k in range(3):np.add.at(N,sv[F[:,k]],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
SI=[];SW=[]
for vi in sv:
    w=MHW[vi];o=np.argsort(-w)[:4];x=w[o]
    if x.sum()<1e-6:o=np.array([0,0,0,0]);x=np.array([1.,0,0,0])
    x=x/x.sum();SI+=o.tolist();SW+=[round(float(a),4) for a in x]
m=dict(G);m.update(pos=np.round(pos,4).ravel().tolist() if not isinstance(G['pos'][0],list) else np.round(pos,4).tolist(),uv=np.round(np.array(uv),5).ravel().tolist() if not isinstance(G['uv'][0],list) else np.round(np.array(uv),5).tolist(),idx=F.ravel().tolist(),skinIndex=SI,skinWeight=SW,n=np.round(N[sv],3).ravel().tolist())
B['meshes']=[m if x['name']=='body' else x for x in B['meshes']]
json.dump(B,open(out,'w'),separators=(',',':'));print('점',len(pos),'면',len(F),'이동 평균',np.linalg.norm(P[bv]-gb[bv],axis=1).mean().round(3),'최대',np.linalg.norm(P[bv]-gb[bv],axis=1).max().round(3))
