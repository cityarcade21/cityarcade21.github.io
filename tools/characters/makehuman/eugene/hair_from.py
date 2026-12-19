# 다른 인물 게임 모델의 머리카락을 유진에게 그대로 옮겨 붙이기(2026-12-18 유진2, 사용자가 미도리 터틀넥 사진을 보내며 "왼쪽거")
# python3 -I hair_from.py <가져올 _game.json> <그 그림 폴더> <유진.json> <저장.json> <유진 출력 폴더>
#   두 몸 uv(둘 다 MakeHuman uv)로 머리 점을 짝짓고, 머리통 크기를 x·z는 축마다·y는 높이 비율로 맞춘 뒤 옮김. 뼈 묶음값은 뼈 이름으로 다시 번호를 매김
import sys,json,shutil,numpy as np
from scipy.spatial import cKDTree
SRC,SDIR,INP,OUT,ODIR=sys.argv[1:6]
S=json.load(open(SRC));d=json.load(open(INP))
def body(j):b=[m for m in j['meshes'] if m['name']=='body'][0];return np.array(b['pos'],float).reshape(-1,3),np.array(b['uv'],float).reshape(-1,2)
SP,SU=body(S);GP,GU=body(d)
dist,k=cKDTree(SU).query(GU);ok=dist<2e-3;Q=SP[k]
def rel(P):return (P[:,1]-P[:,1].min())/np.ptp(P[:,1])
head=ok&(rel(SP)[k]>.89)
a,b=Q[head],GP[head];ma,mb=a.mean(0),b.mean(0);s=np.sqrt(((b-mb)**2).sum(0)/((a-ma)**2).sum(0))
print('머리 크기 비율 x %.3f y %.3f z %.3f'%tuple(s))
H=[m for m in S['meshes'] if m['name']=='hair'][0]
HP=(np.array(H['pos'],float).reshape(-1,3)-ma)*s+mb
sn=[x['name'] for x in S['bones']];gn={x['name']:i for i,x in enumerate(d['bones'])}
si=[gn[sn[i]] for i in H['skinIndex']]
h=dict(H);h['pos']=[[round(v,5) for v in q] for q in HP.tolist()]
if not isinstance(h['uv'][0],list):h['uv']=np.array(h['uv']).reshape(-1,2).tolist()   # 유진 모델은 점마다 [x,y,z]·[u,v] 꼴
h['skinIndex']=si;h['tex']='hair.png'
d['meshes']=[m for m in d['meshes'] if m['name']!='hair']+[h]
json.dump(d,open(OUT,'w'));shutil.copy(SDIR+'/'+H['tex'],ODIR+'/hair.png');print('저장',OUT)   # 사진 도구는 이름 hair.png로 읽음
