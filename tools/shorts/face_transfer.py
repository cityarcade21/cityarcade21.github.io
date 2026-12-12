# 게임용 인물 모델에 표정(입 벌림·미소·눈 감기 등 34가지)과 이·혀·입속 가림막을 넣은 '말하는 모델'을 만든다(쇼츠 촬영용, 게임 파일은 그대로)
# 케이 원본(preview_v2/hero_v2.json)의 표정을 얼굴 그림 좌표(UV)가 같은 점끼리 옮긴다. MakeHuman 몸으로 만든 인물이면 같은 방법이 통한다
# 실행: python3 face_transfer.py <케이 원본.json> <게임 모델.json> <출력.json>   (출력 폴더에 teeth_w.jpg·tongue.jpg·mouth_dark.jpg도 만든다)
# 값(환경 변수): TX 이 폭 배율 0.72 · TZ 이를 안으로 0.09 · UY 윗니 내림 0.03 · GY/GZ 혀 내림/안으로 0. 인물마다 입 크기가 달라 확대 사진을 보고 맞춘다
# 주의: 찍을 때 장면 o.pre에 teeth __fix 줄을 넣지 말 것(gallery/enh.js의 윗니 보정이 꺼져 이가 분홍 살에 덮임)
import json,sys,os,numpy as np
TX=float(os.environ.get('TX',0.72));TZ=float(os.environ.get('TZ',0.09));UY=float(os.environ.get('UY',0.03));GY=float(os.environ.get('GY',0.0));GZ=float(os.environ.get('GZ',0.0))
from scipy.spatial import cKDTree
K=json.load(open(sys.argv[1]));E=json.load(open(sys.argv[2]))
km={x['name']:x for x in K['meshes']};em={x['name']:x for x in E['meshes']}
kb,eb=km['body'],em['body']
kP=np.array(kb['pos'],float).reshape(-1,3);kU=np.array(kb['uv'],float).reshape(-1,2)
eP=np.array(eb['pos'],float).reshape(-1,3);eU=np.array(eb['uv'],float).reshape(-1,2)
YN=6.6   # 목 위만
kh=np.nonzero(kP[:,1]>YN-0.3)[0];eh=np.nonzero(eP[:,1]>YN)[0]
tree=cKDTree(kU[kh]);du,nn=tree.query(eU[eh]);nn=kh[nn]
print('ember head verts',len(eh),'uv dist med/max',np.median(du),du.max(),'3d dist med',np.median(np.linalg.norm(kP[nn]-eP[eh],axis=1)))
ok=du<0.02
# 닮음 변환(크기+이동): 입 둘레 대응점으로
mo=kb['morph']['mouth-open'];mi=set(mo['i'])
sel=np.array([ok[j] and (nn[j] in mi) for j in range(len(eh))])
A=kP[nn[sel]];Bp=eP[eh[sel]];ca,cb=A.mean(0),Bp.mean(0);s=np.sqrt(((Bp-cb)**2).sum()/((A-ca)**2).sum());print('mouth fit n',sel.sum(),'scale',s,'shift',cb-ca)
morph={}
for name,mk in kb['morph'].items():
    D=np.zeros((len(kP),3));D[np.array(mk['i'])]=np.array(mk['d']).reshape(-1,3)
    d=D[nn]*s;d[~ok]=0;keep=np.abs(d).max(1)>2e-4
    if keep.sum(): morph[name]={'i':[int(v) for v in eh[keep]],'d':[round(float(x),5) for x in d[keep].ravel()]}
eb['morph']=morph;print('body morphs',len(morph),'mouth-open verts',len(morph['mouth-open']['i']))
# 눈썹·속눈썹: 가장 가까운 몸 점의 움직임을 따라간다
bt=cKDTree(eP[eh])
for nm in ('brows','lashes'):
    if nm not in em: continue
    x=em[nm];p=np.array(x['pos'],float).reshape(-1,3);_,j=bt.query(p);mm={}
    for name,mk in morph.items():
        if not (name.startswith('eye') ):continue
        D=np.zeros((len(eP),3));D[np.array(mk['i'])]=np.array(mk['d']).reshape(-1,3);d=D[eh[j]];keep=np.abs(d).max(1)>2e-4
        if keep.sum(): mm[name]={'i':[int(v) for v in np.nonzero(keep)[0]],'d':[round(float(v),5) for v in d[keep].ravel()]}
    x['morph']=mm
# 이·혀: 케이 것을 세리나 입 자리에 맞춰 넣는다
for nm in ('teeth','tongue'):
    x=json.loads(json.dumps(km[nm]));flat=not isinstance(x['pos'][0],list)
    p=(np.array(x['pos'],float).reshape(-1,3)-ca)*s+cb
    if nm=='tongue': p[:,1]-=GY;p[:,2]-=GZ
    if nm=='teeth':
        p[:,0]*=TX;p[:,2]-=TZ;up=np.ones(len(p),bool);up[np.array(x['morph']['mouth-open']['i'])]=False;p[up,1]-=UY
    x['pos']=[round(float(v),5) for v in p.ravel()] if flat else [[round(float(v),5) for v in r] for r in p]
    for name,mk in x.get('morph',{}).items(): mk['d']=[round(float(v)*s,5) for v in mk['d']]
    x['morph']={k:v for k,v in x.get('morph',{}).items() if k=='mouth-open'}
    E['meshes'].append(x)
# 입속 어두운 주머니: 입을 벌렸을 때 뒤가 비치지 않게
tm=[x for x in E['meshes'] if x['name']=='teeth'][0];tm['tex']='teeth_w.jpg'
tp=np.array(tm['pos'],float).reshape(-1,3);lo,hi=tp.min(0),tp.max(0);c=(lo+hi)/2
rx=(hi[0]-lo[0])/2*0.82;ry=(hi[1]-lo[1])/2*0.9;zf=hi[2]-0.16;zd=(hi[2]-lo[2])*0.95
md=np.array(tm['morph']['mouth-open']['d']).reshape(-1,3).mean(0)
NA,NR=20,7;pos=[];idx=[]
for r in range(NR+1):
    u=r/NR*(np.pi/2)
    for a in range(NA):
        th=a/NA*2*np.pi;pos.append([c[0]+rx*np.cos(u)*np.cos(th),c[1]+ry*np.cos(u)*np.sin(th),zf-zd*np.sin(u)])
for r in range(NR):
    for a in range(NA):
        p0=r*NA+a;p1=r*NA+(a+1)%NA;q0=p0+NA;q1=p1+NA;idx+=[p0,p1,q1,p0,q1,q0,p0,q1,p1,p0,q0,q1]
pos=np.array(pos);hb=[b['name'] for b in E['bones']].index('head')
low=np.nonzero(pos[:,1]<c[1])[0];w=np.clip((c[1]-pos[low,1])/ry,0,1)
bag={'name':'mouthbag','pos':[round(float(v),5) for v in pos.ravel()],'uv':[0.5]*(len(pos)*2),'idx':idx,'tex':'mouth_dark.jpg','alpha':False,'order':0,'double':True,'rough':1.0,
     'skinIndex':[hb,0,0,0]*len(pos),'skinWeight':[1,0,0,0]*len(pos),
     'morph':{'mouth-open':{'i':[int(v) for v in low],'d':[round(float(v),5) for v in (md[None,:]*w[:,None]*0.45).ravel()]}}}
if isinstance(tm['pos'][0],list):
    bag['pos']=[[round(float(v),5) for v in r] for r in pos];bag['uv']=[[0.5,0.5]]*len(pos)
E['meshes'].append(bag)
json.dump(E,open(sys.argv[3],'w'),separators=(',',':'))
# 그림: 흰 이, 혀, 입속 어두운 색
from PIL import Image
O=os.path.dirname(os.path.abspath(sys.argv[3]));KD=os.path.dirname(os.path.abspath(sys.argv[1]))
Image.new('RGB',(8,8),(52,10,14)).save(O+'/mouth_dark.jpg')
Image.open(KD+'/tongue.jpg').save(O+'/tongue.jpg')
a=np.asarray(Image.open(KD+'/teeth.jpg').convert('RGB')).astype(float);r,g=a[...,0],a[...,1];gray=(np.abs(r-g)<30)&(r>40);v=np.clip((r/255)**0.45,0,1)
a[gray]=np.stack([v*255,v*250,v*238],-1)[gray];Image.fromarray(a.astype(np.uint8)).save(O+'/teeth_w.jpg',quality=92);print('saved')
