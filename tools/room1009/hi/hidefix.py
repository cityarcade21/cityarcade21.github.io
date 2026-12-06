# 새 몸으로 옮긴 옷에서, 허리 아래(치마·바지 속)에 숨기지 못하고 남은 몸 면을 더 숨긴다(2026-12-06 어려운 일 5).
# 까닭: r9hi.py는 옛 몸의 숨김을 가까운 면으로 옮기기만 해서, 옛 몸에서 안 숨겼던 허벅지 면이 새 몸(허벅지·엉덩이가 조금 큼)에서는
#       허리에 손 얹는 자세 등에서 치마를 뚫고 살 조각으로 보였다(slip_01).
# 목·가슴 트임을 건드리지 않게 허리 높이 YMAX 아래만 더한다. 여러 번 돌려도 같다. 다리가 드러나는 트임(슬릿)이 있는 옷에는 쓰지 말 것.
# GARMENT=<garment.py가 있는 폴더> python3 hidefix.py <room1009/outfits 폴더> [옷 이름...]
import json,sys,os,glob,numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0,os.environ['GARMENT']);from garment import Body,runs
D=sys.argv[1];YMAX=float(os.environ.get('YMAX',1.5));MARG=float(os.environ.get('MARG',0.08));RAD=float(os.environ.get('RAD',1.0))
M=json.load(open(D+'/base.json'));B=Body(M)
for f in sorted(glob.glob(D+'/*.json')):
    nm=os.path.basename(f)[:-5]
    if nm in('base','list') or (len(sys.argv)>2 and nm not in sys.argv[2:]):continue
    O=json.load(open(f));h=O.get('hide',[]);hd=np.zeros(len(B.F),bool)
    for i in range(0,len(h),2):hd[h[i]:h[i]+h[i+1]]=True
    n0=int(hd.sum())
    # 옷 맨 아래 밑단(치마·바지 끝)보다 MARG 위부터 허리(YMAX)까지의 다리·엉덩이 면은 모두 숨긴다(밖에서 안 보이는 곳). 안쪽 허벅지처럼 선이 옷에 안 닿는 면도 빠짐없이
    C=np.vstack([np.array(m['pos'],float) for m in O['meshes'] if not m.get('skin')]);t=cKDTree(C[:,[0,2]])
    # 밑단 높이는 둘레마다 다르다(앞이 높고 뒤가 낮은 치마): 몸 점마다 옆으로 RAD 안의 옷 점 중 가장 낮은 높이를 그 자리 밑단으로 본다
    hemv=np.array([C[k,1].min() if k else C[:,1].min() for k in t.query_ball_point(B.P[:,[0,2]],RAD)])
    Y=B.P[B.F][:,:,1];hd|=((B.P[:,1]>hemv+MARG)[B.F].all(1))&(Y.max(1)<YMAX)&~B.isarm[B.F].any(1)
    O['hide']=runs(np.nonzero(hd)[0].tolist());json.dump(O,open(f,'w'),separators=(',',':'));print(nm,'숨김 면',n0,'→',int(hd.sum()))
