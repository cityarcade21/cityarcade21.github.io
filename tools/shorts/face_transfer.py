# 게임용 인물 모델에 표정(입 벌림·미소·눈 감기 등 34가지)과 이·혀·입속 가림막을 넣은 '말하는 모델'을 만든다(쇼츠 촬영용, 게임 파일은 그대로)
# 케이 원본(preview_v2/hero_v2.json)의 표정을 얼굴 그림 좌표(UV)가 같은 점끼리 옮긴다. MakeHuman 몸으로 만든 인물이면 같은 방법이 통한다
# 실행: python3 face_transfer.py <케이 원본.json> <게임 모델.json> <출력.json>   (출력 폴더에 teeth_w.jpg·tongue_d.jpg·mouth_dark.jpg·body_talk.jpg도 만든다)
# 값(환경 변수): TX 이 폭 배율 0.8 · TZ 이를 안으로 0.07 · UY 윗니 내림 -0.006(음수=윗입술 뒤로 올려 덜 보이게) · LY 아랫니 내림 0.09 · SH 이 옆 그늘 0.8 · TG 이 밝기 0.5 · TONGUE=1 혀 넣기(기본 0: 안 넣음) · TC 혀 밝기 0.45 · GY/GZ 혀 내림/안으로 0.15/0.25 · SOCK 입속 살 밝기 0.22. 인물마다 입 크기가 달라 확대 사진을 보고 맞춘다
# 주의: 찍을 때 장면 o.pre에 teeth __fix 줄을 넣지 말 것(gallery/enh.js의 윗니 보정이 꺼져 이가 분홍 살에 덮임)
import json,sys,os,numpy as np
TX=float(os.environ.get('TX',0.8));TZ=float(os.environ.get('TZ',0.07));UY=float(os.environ.get('UY',-0.006));TC=float(os.environ.get('TC',0.45));GY=float(os.environ.get('GY',0.15));GZ=float(os.environ.get('GZ',0.25))
LY=float(os.environ.get('LY',0.09));SH=float(os.environ.get('SH',0.8));TG=float(os.environ.get('TG',0.5));SOCK=float(os.environ.get('SOCK',0.22))   # 아랫니 내림·이 옆 그늘(0 없음)·이 밝기 감마·입속 살 밝기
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
# 키·크기가 다른 인물(블랙레이: 1.17배, 1.86 높음)도 되게: 높이로 고르는 곳은 케이 자리로 옮긴 좌표(Pk)로 잰다. 세리나는 거의 그대로
Pk=(eP-cb)/s+ca;kp=Pk[eh,1]>YN;eh,nn,du,ok=eh[kp],nn[kp],du[kp],ok[kp]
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
    x=em[nm];p=np.array(x['pos'],float).reshape(-1,3);dk,jk=bt.query(p,k=12);wk=np.exp(-(dk/0.06)**2);wk/=wk.sum(1,keepdims=True)+1e-9;mm={}   # 가까운 12점의 움직임을 거리 무게로 섞는다: 가장 가까운 한 점만 따르면 속눈썹 일부만 끌려 내려가 세로 줄무늬가 된다
    for name,mk in morph.items():
        if not (name.startswith('eye') ):continue
        D=np.zeros((len(eP),3));D[np.array(mk['i'])]=np.array(mk['d']).reshape(-1,3);d=(D[eh[jk]]*wk[...,None]).sum(1)
        if 'closure' in name and np.abs(d).max()>0: d*=min(3.0,np.linalg.norm(D,axis=1).max()/np.linalg.norm(d,axis=1).max())   # 섞으면 덜 내려오니, 가장 많이 내려오는 속눈썹이 눈꺼풀 끝만큼 내려오게
        keep=np.abs(d).max(1)>2e-4
        if keep.sum(): mm[name]={'i':[int(v) for v in np.nonzero(keep)[0]],'d':[round(float(v),5) for v in d[keep].ravel()]}
    x['morph']=mm
# 이·혀: 케이 것을 세리나 입 자리에 맞춰 넣는다
TONGUE=int(os.environ.get('TONGUE',0))   # 혀는 기본으로 넣지 않는다: 낮 조명에서 고개를 숙이거나 올려다보는 각도마다 회보라 판으로 떠서(그림을 검붉게 해도 반사 때문에 남음) 없는 쪽이 자연스럽다
for nm in ('teeth','tongue'):
    if nm=='tongue' and not TONGUE: continue
    x=json.loads(json.dumps(km[nm]));flat=not isinstance(x['pos'][0],list)
    p=(np.array(x['pos'],float).reshape(-1,3)-ca)*s+cb
    if nm=='tongue': p[:,1]-=GY;p[:,2]-=GZ;x['tex']='tongue_d.jpg';x['mat']={'roughness':1.0}
    if nm=='teeth':
        p[:,0]*=TX;p[:,2]-=TZ;up=np.ones(len(p),bool);up[np.array(x['morph']['mouth-open']['i'])]=False;p[up,1]-=UY;p[~up,1]-=LY
        # 옆·안쪽으로 갈수록 그늘(입속은 어둡다)
        hw=np.abs(p[:,0]).max();zr=(p[:,2].max()-p[:,2])/(p[:,2].max()-p[:,2].min())
        cl=np.clip(1-SH*(np.abs(p[:,0])/hw)**1.5-2.2*SH*zr,0.03,1);cl[~up]*=0.18;x['col']=[round(float(v),3) for v in cl];x['mat']={'roughness':0.9}
        ti=np.array(x['idx'],int).reshape(-1,3);x['idx']=[int(v) for v in ti[zr[ti].mean(1)<0.36].ravel()]   # 안쪽 어금니는 뺀다: 올려다보는 각도에서 번들거려 양 끝이 희끗하게 보인다   # emissive는 넣지 않는다: 값이 밝기 보정 전이라 어둡게 한 아랫니·잇몸이 회색·연보라로 떠 보인다
    x['pos']=[round(float(v),5) for v in p.ravel()] if flat else [[round(float(v),5) for v in r] for r in p]
    for name,mk in x.get('morph',{}).items(): mk['d']=[round(float(v)*s,5) for v in mk['d']]
    x['morph']={k:v for k,v in x.get('morph',{}).items() if k=='mouth-open'}
    E['meshes'].append(x)
# 입속 어두운 주머니: 입을 벌렸을 때 뒤가 비치지 않게
tm=[x for x in E['meshes'] if x['name']=='teeth'][0];tm['tex']='teeth_w.jpg'
tp=np.array(tm['pos'],float).reshape(-1,3);lo,hi=tp.min(0),tp.max(0);c=(lo+hi)/2
cy=(6.94-ca[1])*s+cb[1]   # 윗니·아랫니 사이 높이
zf=hi[2]-0.13;zd=0.65*s;R0=(0.33*s,0.17*s);R1=(0.38*s,0.3*s)   # 입구는 좁게(뺨 살을 뚫지 않게), 안에서 넓어졌다가 뒤에서 닫히는 주머니: 입꼬리 틈으로도 뒤가 비치지 않는다
NA,NR=24,10;pos=[];idx=[]
for r in range(NR+1):
    q=r/NR
    if q<=0.35: k=q/0.35;rx=R0[0]+(R1[0]-R0[0])*k;ry=R0[1]+(R1[1]-R0[1])*k
    else: k=np.cos((q-0.35)/0.65*np.pi/2);rx=R1[0]*k;ry=R1[1]*k
    for a in range(NA):
        th=a/NA*2*np.pi;pos.append([c[0]+rx*np.cos(th),cy+ry*np.sin(th),zf-zd*q])
for r in range(NR):
    for a in range(NA):
        p0=r*NA+a;p1=r*NA+(a+1)%NA;q0=p0+NA;q1=p1+NA;idx+=[p0,p1,q1,p0,q1,q0]
pos=np.array(pos);hb=[b['name'] for b in E['bones']].index('head')
bag={'name':'mouthbag','pos':[round(float(v),5) for v in pos.ravel()],'uv':[0.5]*(len(pos)*2),'idx':idx,'tex':'mouth_dark.jpg','alpha':False,'order':0,'mat':{'double':True,'roughness':1.0,'emissive':'#0b0303'},   # 빛을 받지 않는 어두운 색(양면). 색 값은 밝기 보정 전 값이라 화면에서는 훨씬 밝게 나온다(#3a1215를 넣으면 연보라 덩어리로 보임)
    
     'skinIndex':[hb,0,0,0]*len(pos),'skinWeight':[1,0,0,0]*len(pos)}
if isinstance(tm['pos'][0],list):
    bag['pos']=[[round(float(v),5) for v in r] for r in pos];bag['uv']=[[0.5,0.5]]*len(pos)
E['meshes'].append(bag)
# 뺨 안감: 입 둘레 피부(뺨·턱·입술)를 뒤집어 어두운 색으로 한 겹 더. 옆에서 입속을 볼 때 반대편 뺨 안쪽이 비어 뒤의 옷·하늘이 비치던 것을 막는다(표정도 같이 따라 움직임)
fl=lambda a,n:np.array(a,float).reshape(-1,n)
tri=np.array(eb['idx'],int).reshape(-1,3);cen=Pk[tri].mean(1);sock=((eU[tri][:,:,1]<0.16)&(eU[tri][:,:,0]>0.7)).all(1)&(np.abs(cen[:,0])<0.5)&(cen[:,1]>6.4)&(cen[:,1]<7.5)&(cen[:,2]>0.2)
nest=isinstance(eb['pos'][0],list);pk=lambda a:[[round(float(v),5) for v in r] for r in a] if nest else [round(float(v),5) for v in a.ravel()]
def part(name,kt,flip,tex,mat,uv):   # 몸의 삼각형 일부로 새 조각(뼈 무게·표정 포함)
    vs=np.unique(kt);rm=-np.ones(len(eP),int);rm[vs]=np.arange(len(vs));lm={}
    for mn,mk in morph.items():
        ii=np.array(mk['i']);dd=np.array(mk['d']).reshape(-1,3);k=rm[ii]>=0
        if k.sum(): lm[mn]={'i':[int(v) for v in rm[ii[k]]],'d':[round(float(v),5) for v in dd[k].ravel()]}
    si=fl(eb['skinIndex'],4)[vs].astype(int);sw=fl(eb['skinWeight'],4)[vs];uu=eU[vs] if uv else np.full((len(vs),2),0.5)
    E['meshes'].append({'name':name,'pos':pk(eP[vs]),'uv':pk(uu),'idx':[int(v) for v in (rm[kt][:,::-1] if flip else rm[kt]).ravel()],'tex':tex,'alpha':False,'order':0,'mat':mat,
        'skinIndex':(si.tolist() if isinstance(eb['skinIndex'][0],list) else [int(v) for v in si.ravel()]),'skinWeight':(sw.tolist() if isinstance(eb['skinWeight'][0],list) else [round(float(v),4) for v in sw.ravel()]),'morph':lm})
    return len(vs)
kt=tri[(np.abs(cen[:,0])<0.75)&(np.abs(cen[:,1]-6.94)<0.55)&(cen[:,2]>0.45)&~sock]
nl=part('mouthlining',kt,True,'mouth_dark.jpg',{'roughness':1.0,'emissive':'#0b0303'},False)
# 입속 살은 몸에서 떼어 번들거리지 않는 재질로: 피부 재질 그대로면 옆에서 볼 때 하늘빛이 반사돼 입속이 희게 뜬다
ns=part('mouthsock',tri[sock],False,'body_talk.jpg',{'roughness':1.0,'metalness':0.0,'emissive':'#0a0302'},True);E['meshes'][-1]['col']=[0.3]*ns   # 하늘빛을 받아 회보라로 뜨지 않게 어둡게 하고, 따뜻한 어두운 색을 바탕으로
eb['idx']=[int(v) for v in tri[~sock].ravel()]
print('lining tris',len(kt),'verts',nl,'sock tris',int(sock.sum()),'verts',ns)
# 그림: 흰 이, 혀, 입속 어두운 색
from PIL import Image
O=os.path.dirname(os.path.abspath(sys.argv[3]));KD=os.path.dirname(os.path.abspath(sys.argv[1]))
Image.new('RGB',(8,8),(10,3,4)).save(O+'/mouth_dark.jpg')
tg=np.asarray(Image.open(KD+'/tongue.jpg').convert('RGB')).astype(float);tg=tg/tg.mean()*np.array([TC*71,TC*18,TC*18]);Image.fromarray(np.clip(tg,0,255).astype(np.uint8)).save(O+'/tongue_d.jpg')   # 혀는 거의 검붉은색(평균 32,8,8): 낮 조명이 세서 그림이 조금만 밝아도 고개 숙인 장면에서 회보라 판으로 뜬다(금속 값·반사 끄기로는 안 없어짐, 그림을 어둡게 해야 없어짐)
# 입속 살(피부 그림 오른쪽 아래의 붉은 섬)을 어둡게: 입술 쪽은 덜, 깊은 쪽은 더
bt=eb['tex'];sk=Image.open(O+'/'+bt).convert('RGB');SW,SHh=sk.size;sa=np.asarray(sk).astype(float)
ins=eh[(np.abs(Pk[eh,0])<0.35)&(Pk[eh,1]>6.8)&(Pk[eh,1]<7.3)&(eU[eh,1]<0.16)&(eU[eh,0]>0.7)]   # 입속 섬의 점
u0,v0=eU[ins].min(0);u1,v1=eU[ins].max(0);x0,x1=int((u0-0.012)*SW),int(min(1,u1+0.012)*SW);y0,y1=int((1-v1-0.012)*SHh),SHh
yy=np.arange(y0,y1)[:,None];f=np.clip((yy-(y0+(y1-y0)*0.78))/((y1-y0)*0.17),0,1);f=SOCK+(0.55-SOCK)*f   # 아래(입술 쪽) 밝게, 위(깊은 쪽) 어둡게
sa[y0:y1,x0:x1]=sa[y0:y1,x0:x1]*f[:,:,None]*np.array([1,0.8,0.8]);
# 눈꺼풀: 눈 감기 표정에서 크게 움직이는 점들의 그림이 어두운 갈색 띠(뜬 눈에서는 접혀 안 보이는 곳)라 감으면 얼룩으로 보인다 → 그 삼각형들을 둘레 피부색으로 칠한다
from PIL import ImageDraw,ImageFilter
EL=float(os.environ.get('EL',0.9));EN=float(os.environ.get('EN',0.8))   # 눈꺼풀 칠하기 세기·법선 바꾸기 세기(0 안 함)
if EL>0:
    mv=set()
    for nm in ('eye-left-closure','eye-right-closure'):
        if nm in morph: mk=morph[nm];dd=np.linalg.norm(np.array(mk['d']).reshape(-1,3),axis=1);mv|=set(int(v) for v in np.array(mk['i'])[dd>0.008])
    lt=tri[np.isin(tri,list(mv)).any(1)];mask=Image.new('L',(SW,SHh),0);dr=ImageDraw.Draw(mask)
    for tt in lt: dr.polygon([(eU[v,0]*SW,(1-eU[v,1])*SHh) for v in tt],fill=255)
    m0=np.asarray(mask)>0;ring=(np.asarray(mask.filter(ImageFilter.MaxFilter(15)))>0)&~m0
    rc=sa[ring];br=rc.sum(1);skin=np.median(rc[br>np.percentile(br,50)],0)   # 둘레에서 밝은 쪽 절반의 피부색
    mf=np.asarray(mask.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(4))).astype(float)[...,None]/255*EL
    sa=sa*(1-mf)+(skin*0.93)[None,None,:]*mf
    print('eyelid tris',len(lt),'skin',skin.round())
    # 법선: 표정은 위치만 바꾸고 법선은 그대로라, 감긴 눈꺼풀이 뜬 눈 때 방향(아래·안쪽)으로 빛을 받아 V자 그늘이 생긴다 → 눈꺼풀 점의 법선을 감은 모양 기준으로
    if 'n' in eb:
        N=np.array(eb['n'],float).reshape(-1,3);Q=eP.copy()
        for nm in ('eye-left-closure','eye-right-closure'):
            if nm in morph: Q[np.array(morph[nm]['i'])]+=np.array(morph[nm]['d']).reshape(-1,3)
        fn=np.cross(Q[tri[:,1]]-Q[tri[:,0]],Q[tri[:,2]]-Q[tri[:,0]]);vn=np.zeros_like(Q)
        for k in range(3): np.add.at(vn,tri[:,k],fn)
        vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;ml=np.array(sorted(mv))
        if np.dot(vn[ml],N[ml].T).trace()<0: vn=-vn   # 감는 방향 맞추기
        nb=np.unique(lt);w=np.where(np.isin(nb,ml),EN,EN*0.5)[:,None]   # 움직이는 점은 세게, 둘레 점은 절반
        N[nb]=N[nb]*(1-w)+vn[nb]*w;N[nb]/=np.linalg.norm(N[nb],axis=1,keepdims=True)
        eb['n']=[round(float(v),4) for v in N.ravel()]
Image.fromarray(sa.astype(np.uint8)).save(O+'/body_talk.jpg',quality=92)
a=np.asarray(Image.open(KD+'/teeth.jpg').convert('RGB')).astype(float);r,g=a[...,0],a[...,1];gray=(np.abs(r-g)<30)&(r>40);v=np.clip((r/255)**TG,0,1)
a[gray]=np.stack([v*255,v*243,v*222],-1)[gray];Image.fromarray(a.astype(np.uint8)).save(O+'/teeth_w.jpg',quality=92)
eb['tex']='body_talk.jpg';json.dump(E,open(sys.argv[3],'w'),separators=(',',':'));print('saved')
