# 귓불에 작은 크리스탈 귀걸이 달기(요정10, 2026-12-11 사용자 요청 "귓불에 작고 반짝이는 크리스탈 귀걸이, 지름 2~3mm"):
#   python3 -I earcrystal.py <뾰족 귀 m.json> <귀 조절 없는 m.json> <모델.json> <출력.json> [지름 0.027(단위 약 10cm, 0.95배 몸에서 약 2.5mm)]
# 귀 점은 earlow.py처럼 두 모델의 차이로 찾고(점 번호는 같음), 그 가운데 가장 낮은 점(귓불 끝) 바로 위 바깥 면에 여덟 면 보석을 붙인다. 머리뼈에 100% 붙음.
# 그림 crystal.png(밝은 하늘빛 흰색)를 모델 폴더에 쓴다. 반짝이는 빛 효과는 화면 쪽(게임·찍기)에서 따로 넣어야 한다.
import sys,json,os,numpy as np
from PIL import Image
A=json.load(open(sys.argv[1])); E=json.load(open(sys.argv[2])); M=json.load(open(sys.argv[3])); dst=sys.argv[4]; dia=float(sys.argv[5]) if len(sys.argv)>5 else 0.027
bd=lambda X:[m for m in X['meshes'] if m['name']=='body'][0]
pa=np.array(bd(A)['pos']).reshape(-1,3); pe=np.array(bd(E)['pos']).reshape(-1,3); P=np.array(bd(M)['pos']).reshape(-1,3)
ear=np.nonzero(np.linalg.norm(pa-pe,axis=1)>1e-4)[0]; head=[b['name'] for b in M['bones']].index('head')
LOBE=float(os.environ.get('LOBE',0.06)); pos=[];idx=[];uv=[];lob=[]
for s in (1,-1):
    e=ear[s*P[ear,0]>0]; e=e[np.abs(P[e,0])>=np.median(np.abs(P[e,0]))]; yy=P[e,1]; lw=e[yy<yy.min()+LOBE*(yy.max()-yy.min())]   # 귀 바깥쪽 절반 가운데 맨 아래 = 귓불
    c=P[lw].mean(0); c[0]=s*(np.abs(P[lw,0]).max()+dia*0.35); lob.append(c.round(4).tolist())
    r=dia/2; b=len(pos); v=[c+np.array(d)*r for d in ((1,0,0),(-1,0,0),(0,1.25,0),(0,-1.25,0),(0,0,1),(0,0,-1))]
    for q in v: pos.append(q.round(4).tolist())
    uv+=[[.5,.5],[.2,.5],[.5,.9],[.5,.1],[.8,.5],[.3,.3]]
    for x in (0,1):
        for yy in (2,3):
            for z in (4,5):
                t=[b+x,b+yy,b+z]; n=np.cross(v[yy]-v[x],v[z]-v[x]); 
                if np.dot(n,(v[x]+v[yy]+v[z])/3-c)<0: t=t[::-1]
                idx+=t
n=len(pos); M['meshes']=[m for m in M['meshes'] if m['name']!='earrings']
M['meshes'].append({'name':'earrings','pos':pos,'uv':uv,'idx':idx,'tex':'crystal.png','order':2,'skinIndex':[head,0,0,0]*n,'skinWeight':[1.0,0,0,0]*n})
Image.new('RGB',(8,8),(235,248,255)).save(os.path.join(os.path.dirname(os.path.abspath(dst)),'crystal.png'))
M['earcrystal']=lob; json.dump(M,open(dst,'w')); print('earcrystal lobes',lob,'dia',dia)
