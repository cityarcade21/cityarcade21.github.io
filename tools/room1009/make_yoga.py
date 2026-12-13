# 흰 티 + 핑크 요가바지(2026-12-13 춤대결3, 사용자 "세리나랑 대결할때는 기본흰티에 핑크요가바지")
#  요가바지: 케이 기본 몸(base.json)의 허리~발목 면을 그대로 떠서 몸 바깥으로 WOFF만큼 띄운 몸에 붙는 옷. 무게·UV는 몸 것 그대로
#  티: tee.json의 tee 조각 그대로(반바지는 뺌). 숨김 = 티 숨김 ∪ 요가바지가 덮는 몸 면
# 사용: python3 tools/room1009/make_yoga.py  → room1009/outfits/yoga.json, yoga_pink.jpg
import json,os,random
from PIL import Image,ImageFilter
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../room1009/outfits')
WAIST,ANKLE,WOFF=2.75,-7.0,.035   # 모델 단위(1=10cm): 허리 높이, 발목 높이, 띄움 3.5mm
b=json.load(open(os.path.join(D,'base.json')));t=json.load(open(os.path.join(D,'tee.json')))
bn=[x['name'] for x in b['bones']];LEG={bn.index(n) for n in ['pelvis','thigh_l','calf_l','foot_l','thigh_r','calf_r','foot_r','spine_01','spine_02']}
m=b['meshes'][0];P,N,SI,SW,I=m['pos'],m['n'],m['skinIndex'],m['skinWeight'],m['idx']
def leg(v):
  w=sum(SW[4*v+k] for k in range(4) if SI[4*v+k] in LEG);return w>.6 and ANKLE<P[v][1]<WAIST
faces=[f for f in range(len(I)//3) if all(leg(I[3*f+k]) for k in range(3))]
vs=sorted({I[3*f+k] for f in faces for k in range(3)});mp={v:j for j,v in enumerate(vs)}
pos=[[round(P[v][c]+N[3*v+c]*WOFF,5) for c in range(3)] for v in vs]
lg={'name':'leggings','pos':pos,'uv':[m['uv'][v] for v in vs],'idx':[mp[I[3*f+k]] for f in faces for k in range(3)],'tex':'yoga_pink.jpg','alpha':False,'order':1,
    'skinIndex':[SI[4*v+k] for v in vs for k in range(4)],'skinWeight':[SW[4*v+k] for v in vs for k in range(4)],'n':[N[3*v+c] for v in vs for c in range(3)],'rough':.6}
tee=[x for x in t['meshes'] if x['name']=='tee'][0];tee=dict(tee,order=2)
hd=set();h=t['hide']
for i in range(0,len(h),2):hd.update(range(h[i],h[i]+h[i+1]))
hd.update(faces);hd=sorted(hd);hide=[];s=None
for f in hd:
  if s is not None and f==s+c:c+=1
  else:
    if s is not None:hide+=[s,c]
    s,c=f,1
hide+=[s,c]
json.dump({'shape':'yoga','meshes':[lg,tee],'hide':hide},open(os.path.join(D,'yoga.json'),'w'),separators=(',',':'))
# 그림: 핑크 단색 + 아주 옅은 결
random.seed(1);im=Image.new('RGB',(512,512),(236,122,160));px=im.load()
for y in range(512):
  for x in range(512):r=random.randint(-6,6);c=px[x,y];px[x,y]=(c[0]+r,c[1]+r,c[2]+r)
im.filter(ImageFilter.GaussianBlur(1.2)).save(os.path.join(D,'yoga_pink.jpg'),quality=88)
print('faces',len(faces),'verts',len(vs),'hide',len(hide)//2)
