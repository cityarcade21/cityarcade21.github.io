# 흰 크롭티 + 핑크 요가 반바지(2026-12-13 춤대결3, 사용자 "케이가입는옷 흰크롭티에 요가반바지")
#  크롭티: tee.json의 tee 조각에서 CROP 높이 아래 면을 잘라냄. 반바지: make_yoga.py와 같은 방식(몸 면을 떠서 띄움)으로 허리~허벅지 HEM까지
#  숨김 = (티 숨김 중 CROP+0.1 위 면) ∪ 반바지가 덮는 몸 면 → 배·다리는 몸 그대로 보임
# 사용: python3 tools/room1009/make_crop.py  → room1009/outfits/crop.json (그림 tee.jpg·yoga_pink.jpg)
import json,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../room1009/outfits')
CROP,WAIST,HEM,WOFF=3.3,2.05,-0.6,.035   # 모델 단위(1=10cm)
b=json.load(open(os.path.join(D,'base.json')));t=json.load(open(os.path.join(D,'tee.json')))
bn=[x['name'] for x in b['bones']];LEG={bn.index(n) for n in ['pelvis','thigh_l','calf_l','thigh_r','calf_r','spine_01']}
m=b['meshes'][0];P,N,SI,SW,I=m['pos'],m['n'],m['skinIndex'],m['skinWeight'],m['idx']
def leg(v):return sum(SW[4*v+k] for k in range(4) if SI[4*v+k] in LEG)>.6 and HEM<P[v][1]<WAIST
faces=[f for f in range(len(I)//3) if all(leg(I[3*f+k]) for k in range(3))]
vs=sorted({I[3*f+k] for f in faces for k in range(3)});mp={v:j for j,v in enumerate(vs)}
sh={'name':'yshorts','pos':[[round(P[v][c]+N[3*v+c]*WOFF,5) for c in range(3)] for v in vs],'uv':[m['uv'][v] for v in vs],'idx':[mp[I[3*f+k]] for f in faces for k in range(3)],
    'tex':'yoga_pink.jpg','alpha':False,'order':1,'skinIndex':[SI[4*v+k] for v in vs for k in range(4)],'skinWeight':[SW[4*v+k] for v in vs for k in range(4)],'n':[N[3*v+c] for v in vs for c in range(3)],'rough':.6}
tee=[x for x in t['meshes'] if x['name']=='tee'][0];TP,TI=tee['pos'],tee['idx']
tf=[f for f in range(len(TI)//3) if min(TP[TI[3*f+k]][1] for k in range(3))>CROP]
tv=sorted({TI[3*f+k] for f in tf for k in range(3)});tm={v:j for j,v in enumerate(tv)}
crop=dict(tee,pos=[TP[v] for v in tv],uv=[tee['uv'][v] for v in tv],idx=[tm[TI[3*f+k]] for f in tf for k in range(3)],
  skinIndex=[tee['skinIndex'][4*v+k] for v in tv for k in range(4)],skinWeight=[tee['skinWeight'][4*v+k] for v in tv for k in range(4)],n=[tee['n'][3*v+c] for v in tv for c in range(3)],order=2)
hd=set();h=t['hide']
for i in range(0,len(h),2):hd.update(f for f in range(h[i],h[i]+h[i+1]) if min(P[I[3*f+k]][1] for k in range(3))>CROP+.1)
hd.update(faces);hd=sorted(hd);hide=[];s=None
for f in hd:
  if s is not None and f==s+c:c+=1
  else:
    if s is not None:hide+=[s,c]
    s,c=f,1
hide+=[s,c]
json.dump({'shape':'crop','meshes':[sh,crop],'hide':hide},open(os.path.join(D,'crop.json'),'w'),separators=(',',':'))
print('shorts faces',len(faces),'tee faces',len(tf),'/',len(TI)//3)
