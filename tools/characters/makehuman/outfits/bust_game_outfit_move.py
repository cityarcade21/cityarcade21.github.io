# 게임 K 옷 파일(chars/kay/outfits/*.json: 옷 + 살 조각 'skin')을 Room1009 몸 가슴 바꿈에 맞춰 옮긴다(2026-12-17 K 가슴 F).
# python3 bust_game_outfit_move.py 옛몸(base.json) 새몸(base.json) 옷.json... (제자리에 씀)
#  살 조각(skin·crossSkin): 몸 이동량(가까운 점 8개 거리 가중) + 면 위 고르게 3번 — bust_game_move.py 몸과 같음
#  옷: 가슴 사이 골을 메운 이동량 + 고르게 12번 + 새 몸보다 안쪽이면 밀어냄(CL) — bust_game_move.py 티와 같음
#  heels: 그대로. 법선 'n'이 있으면 움직인 점만 다시
import json,os,sys,numpy as np
sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2],sys.argv[1],'/dev/null']+sys.argv[3:]
src_files=sys.argv[5:]
os.environ.setdefault('RIG','0')
# bust_game_move.py의 함수(field·smooth·normals·renorm·fill)를 그대로 쓰려고 그 파일의 앞부분만 실행
code=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bust_game_move.py')).read().split("M=json.load(open(src))")[0]
sys_argv_keep=sys.argv; sys.argv=sys.argv[:5]; exec(code); sys.argv=sys_argv_keep
bsF=np.array(bs['idx']).reshape(-1,3)
def vnorm(P):
    fn=np.cross(P[bsF[:,1]]-P[bsF[:,0]],P[bsF[:,2]]-P[bsF[:,0]]); N=np.zeros_like(P)
    for i in range(3): np.add.at(N,bsF[:,i],fn)
    g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g.max()+1,3)); np.add.at(a,g,N); N=a[g]
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
N0=vnorm(P0); N1=vnorm(P1); from_hi=cKDTree(P1)
SKIN=('skin','crossSkin'); KEEP=('heels',)
for f in src_files:
    O=json.load(open(f)); out=[]
    for m in O['meshes']:
        if m['name'] in KEEP: continue
        flat=not isinstance(m['pos'][0],list); G=np.array(m['pos'],float).reshape(-1,3)
        if m['name'] in SKIN:
            dG=smooth(m,G,field(G,D),int(E('SMB',3))); G2=G+dG
        else:
            dG=smooth(m,G,field(G,DF),int(E('SMN',12))); G2=G+dG; mv0=np.linalg.norm(dG,axis=1)>1e-4
            _,j=tr.query(G); off0=((G-P0[j])*N0[j]).sum(1)
            for _ in range(3 if E('PUSH',1)>0 else 0):
                _,j=from_hi.query(G2); off=((G2-P1[j])*N1[j]).sum(1); want=np.maximum(np.minimum(off0,0.1),E('CL',0.015))
                push=mv0&(off<want)&(np.linalg.norm(G2-P1[j],axis=1)<0.5); G2[push]+=((want-off)[push])[:,None]*N1[j][push]
        mv=np.linalg.norm(G2-G,axis=1)>1e-4
        if mv.any():
            renorm(m,G,G2,mv); m['pos']=(np.round(G2,5).ravel().tolist() if flat else np.round(G2,5).tolist())
        out.append(f"{m['name']}:{int(mv.sum())}/{len(G)} max {np.linalg.norm(G2-G,axis=1).max():.3f}")
    json.dump(O,open(f,'w'),separators=(',',':')); print(os.path.basename(f),' '.join(out))
