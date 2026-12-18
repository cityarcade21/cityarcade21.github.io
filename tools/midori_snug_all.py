# 미도리 옷 줄이기(2026-12-17 미도리11, 사용자 "케이옷들이 미도리한테 너무 커서"): 케이 옷을 옮긴 미도리 옷(chars/midori/outfits/<모양>.json)이
# 살에서 케이보다 약 .05 더 떠 있음 → 살 면에서 높이 h인 옷 점을 h−D로 살 쪽으로 당김(h<.3은 다 당기고 .3~.5에서 줄여 치마 자락은 그대로, 새 높이 ≥ max(.015, h×.45))
# 2026-12-17 사용자 선택 B(.05)로 댄스 옷 전부와 r_*(Room1009·카지노 한 벌 모델 재료, 그 뒤 midori_onepiece.py로 다시 만듦)에 적용. kbx는 미도리 맞춤이라 제외. 다시 돌리면 또 줄어듦
# python3 tools/midori_snug_all.py <D> [출력 폴더(기본: 그 자리)] [모양…]   구두(heels·shoes)는 그대로
import json,sys,os,glob,numpy as np
from scipy.spatial import cKDTree
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
D=float(sys.argv[1]);OUT=sys.argv[2] if len(sys.argv)>2 else R+'/chars/midori/outfits';ONLY=sys.argv[3:]
b=next(m for m in json.load(open(R+'/chars/midori/midori_game.json'))['meshes'] if m['name']=='body')
BP=np.array(b['pos'],float).reshape(-1,3);BF=np.array(b['idx']).reshape(-1,3)
n=6;bw=np.array([((a+.33)/n,(c+.33)/n,1-(a+.33)/n-(c+.33)/n) for a in range(n) for c in range(n-a)])
Q=np.einsum('kj,fjd->fkd',bw,BP[BF]).reshape(-1,3);fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;N=np.repeat(fn,len(bw),0);t=cKDTree(Q)
os.makedirs(OUT,exist_ok=True)
for f in sorted(glob.glob(R+'/chars/midori/outfits/*.json')):
    s=os.path.basename(f)[:-5]
    if s.endswith('list') or (ONLY and s not in ONLY):continue
    d=json.load(open(f))
    if 'meshes' not in d:continue
    for m in d['meshes']:
        if m['name'] in('heels','shoes') or 'heel' in m['name']:continue
        P=np.array(m['pos'],float).reshape(-1,3);dd,jj=t.query(P);h=((P-Q[jj])*N[jj]).sum(1)
        nh=np.maximum(h-D*(1-sm((h-.3)/.2)),np.maximum(.015,h*.45));nh=np.where(h>0,np.minimum(nh,h),h)
        P-=(h-nh)[:,None]*N[jj]
        m['pos']=P.round(4).tolist() if isinstance(m['pos'][0],list) else P.round(4).reshape(-1).tolist()
    json.dump(d,open(os.path.join(OUT,s+'.json'),'w'),separators=(',',':'))
print('ok',D)
