# 로라 한 벌 만들기(2026-12-19): python3 make_laura.py <재료폴더(mpfb·sys)> <출력폴더> <옷 키> <머리 키>   env FACE=A~D(laura/faces.json)
# 유진 make_eugene.py를 바탕으로 함. 다른 점: 얼굴은 MakeHuman 조절값(faces.json)으로, 피부는 라틴계 섞음(백인·흑인·동양), 키 170cm, 화장(makeup.py)
import sys,os,json,glob,subprocess,numpy as np
from PIL import Image
R,O,OK,HK=sys.argv[1:5];D=os.path.dirname(os.path.abspath(__file__));MH=os.path.dirname(D)
M=R+'/mpfb/mpfb/data';S=R+'/sys';os.makedirs(O,exist_ok=True)
B=json.load(open(D+'/body.json'));L=json.load(open(D+'/looks.json'))
of,hr=L['outfit'][OK],L['hair'][HK]
def tint(src,col,dst):
    b=np.asarray(Image.open(src).convert('RGBA')).astype(float);l=b[...,:3].mean(2)/255.;m=b[...,3]>40
    if m.sum()<10:m=np.ones_like(m)
    lo,hi=np.percentile(l[m],5),np.percentile(l[m],95);l=np.clip((l-lo)/(hi-lo+1e-6),0,1)
    dark=sum(col)<200
    b[...,:3]=((0.55+0.6*l) if not dark else (0.7+0.9*l))[...,None]*np.array(col)
    im=Image.fromarray(np.clip(b,0,255).astype(np.uint8),'RGBA');im.thumbnail((1024,1024))
    if dst.endswith('.jpg'):im=im.convert('RGB')
    im.save(O+'/'+dst)
ALPHA=False
def solidtint(src,col,dst):   # 옷: 원래 무늬(위장·그물 등)는 버리고 단색 천 + 아주 옅은 결만
    from PIL import ImageFilter
    im=Image.open(src).convert('RGBA');im.thumbnail((1024,1024));b=np.asarray(im).astype(float)
    l=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(18))).astype(float)/255.;m=b[...,3]>40
    if m.sum()<10:m=np.ones_like(m)
    l=(l-np.median(l[m]))/(l[m].std()+1e-6);noise=np.random.RandomState(1).rand(*l.shape)
    b[...,:3]=np.array(col)*(1+0.015*np.clip(l,-2,2)+0.03*(noise-.5))[...,None]
    if not ALPHA:b[...,3]=255   # 불투명 천(그림 알파 구멍으로 몸·안쪽이 비치던 것)
    o=Image.fromarray(np.clip(b,0,255).astype(np.uint8),'RGBA')
    if dst.endswith('.jpg'):o=o.convert('RGB')
    o.save(O+'/'+dst)
def difftex(d):
    for f in glob.glob(S+'/'+d+'/*.mhmat'):
        for line in open(f,errors='ignore'):
            if line.startswith('diffuseTexture'):
                p=os.path.join(S,d,os.path.basename(line.split(None,1)[1].strip()))
                if os.path.exists(p):return p
    c=[x for x in glob.glob(S+'/'+d+'/*.png')+glob.glob(S+'/'+d+'/*.jpg') if not any(k in x.lower() for k in('norm','spec','pic','thumb','screenshot','preview','preivew','mhgui','uv.png'))]
    return c[0] if c else None
def mhmat_alpha(d):
    for f in glob.glob(S+'/'+d+'/*.mhmat'):
        t=open(f,errors='ignore').read()
        if 'transparent True' in t or 'alphaToCoverage True' in t:return True
    return False
parts=[dict(name='eyes',dir='eyes/high-poly',tex='eye.png',alpha=True,order=1),
 dict(name='brows',dir='eyebrows/eyebrow010',tex='brow.png',alpha=True,order=2),
 dict(name='lashes',dir='eyelashes/eyelashes02',tex='lash.png',alpha=True,order=2),
 dict(name='teeth',dir='teeth/teeth_base',tex='teeth.jpg',order=0),dict(name='tongue',dir='tongue/tongue01',tex='tongue.jpg',order=0)]
for i,p in enumerate(of['parts']):
    src=difftex(p['dir']);al=bool(p.get('alpha')) or 'col' not in p;ALPHA=al
    fn='c%d.%s'%(i,'png' if al else 'jpg')
    if src is None:Image.new('RGB',(64,64),tuple(p.get('col',[200,200,200]))).save(O+'/'+fn.replace('.png','.jpg'));fn=fn.replace('.png','.jpg')
    elif 'col' in p:(tint if p.get('keep') else solidtint)(src,p['col'],fn)
    else:im=Image.open(src).convert('RGBA');im.thumbnail((1024,1024));im.save(O+'/'+fn.replace('.jpg','.png'));fn=fn.replace('.jpg','.png');al=True
    parts.append(dict(name='cloth%d'%i,dir=p['dir'],tex=fn,alpha=al,order=0,inflate=0.04+0.07*i))
if of['shoes']:parts.append(dict(name='shoes',dir='clothes/shoes04',tex='shoes.jpg'))
parts.append(dict(name='hair',dir=hr['dir'],tex='hair.png',alpha=True,order=3))
T=dict(B['targets'])
BK=os.environ.get('BODY',L.get('default_body',''))
if BK and BK!='0':T.update({k:v for k,v in L['body'][BK].items() if k!='name'})
FC=os.environ.get('FACE','1')
if len(FC)==1 and FC.isalpha():   # 18가지 얼굴 후보(스킬 face-new): 얼굴 값 통째로
    subprocess.run(['python3','-I',MH+'/face_presets.py',O+'/presets.json'],check=True,stdout=subprocess.DEVNULL);PR=json.load(open(O+'/presets.json'))
    FF=dict(set=PR['C'][FC],eye=os.environ.get('EYE','blue'))
elif FC[0]=='f' and FC[1:].isdigit():   # 확정 방식(2026-12-20): 얼굴 후보 번호(face18.json, 스킬 face-new). FACE=f100 FACESRC=<후보 모델.json(midori_newface.py FACE18)> FACETEX=<face18_tex.py 그림 폴더>
    _f=json.load(open(MH+'/face18.json'))['list'][int(FC[1:])-1];_s={}
    for k,v in _f['t'].items():
        g,n=k.split('/')
        if g in('eyes','cheek') and not n.startswith(('l-','r-')):_s[g+'/l-'+n]=v;_s[g+'/r-'+n]=v
        else:_s[k]=v
    FF=dict(set=_s)
else:FF=json.load(open(D+'/faces.json'))[FC]
# 얼굴 바탕 = 케이 얼굴 값(사용자 "미도리 얼굴 추천할 때처럼 이쁜 얼굴로") + 후보 값을 더함
FACEK=('head/','chin/','mouth/','eyes/','nose/','cheek/','eyebrows/','forehead/')
KT=json.load(open(MH+'/hero_v2.json'))['targets']
for k in [k for k in T if k.startswith(FACEK)]:del T[k]
if 'set' in FF:T.update({k:v for k,v in FF['set'].items() if v})   # 얼굴 값 통째로(미도리 후보)
else:T.update({k:v for k,v in KT.items() if k.startswith(FACEK) and v})
OPP=[('-incr','-decr'),('-up','-down'),('-in','-out'),('-forward','-backward')]
def opp(k):
    for a,b in OPP:
        if k.endswith(a):return k[:-len(a)]+b
        if k.endswith(b):return k[:-len(b)]+a
def add(k,v):
    o=opp(k);net=T.get(k,0)-(T.get(o,0) if o else 0)+v
    T.pop(k,None)
    if o:T.pop(o,None)
    if net>0:T[k]=min(1,net)
    elif net<0 and o:T[o]=min(1,-net)
for k,v in FF.get('d',{}).items():
    if k=='s':
        for kk,vv in v.items():
            for sd in 'lr':add(kk.format(s=sd),vv)
    else:add(k,v)
T.update(json.loads(os.environ.get('XT','{}')))   # 시험용 덧값(예: XT='{"neck/measure-neck-height-incr":.5}')
T={k:v for k,v in T.items() if v};T['neck/neck-scale-horiz-incr']=T.get('neck/neck-scale-horiz-incr',0)
json.dump(dict(targets=T,parts=parts),open(O+'/cfg.json','w'),indent=1)
# 피부: 케이 맨얼굴 피부(같은 MakeHuman uv, 사용자 "미도리 얼굴 추천할 때처럼")
REPO=os.path.abspath(MH+'/../../..')
Image.open(REPO+'/chars/kay/body.jpg').convert('RGB').save(O+'/skin.jpg',quality=93)
hc=L['hairc'];tint(difftex(hr['dir']),hc,'hair.png')
tint(S+'/eyebrows/eyebrow010/eyebrow010.png',[150,118,80],'brow.png')
Image.open(S+'/eyes/materials/%s_eye.png'%FF.get('eye','blue')).save(O+'/eye.png')
la=np.asarray(Image.open(S+'/eyelashes/eyelashes02/eyelashes02.png').convert('RGBA')).astype(float);la[...,:3]=[30,22,18];la[...,3]*=1.0
Image.fromarray(la.astype(np.uint8)).save(O+'/lash.png')
for src,dst in [('teeth/teeth_base','teeth.jpg'),('tongue/tongue01','tongue.jpg')]:
    f=[x for x in glob.glob(S+'/'+src+'/*') if x.endswith(('png','jpg')) and 'normal' not in x and 'spec' not in x][0]
    im=Image.open(f).convert('RGB');im.thumbnail((256,256));im.save(O+'/'+dst)
if of['shoes']:
  s=np.asarray(Image.open(S+'/clothes/shoes04/shoes04_diffuse.png').convert('RGB')).astype(float);l=s.mean(2);l=l/max(np.median(l[l>12]),1)
  Image.fromarray(np.clip(np.clip(l,.5,2)[...,None]*np.array(of['shoes']),0,255).astype(np.uint8)).resize((512,512)).save(O+'/shoes.jpg')
run=lambda *a:subprocess.run(['python3','-I',*a],cwd=MH,check=True,stdout=subprocess.DEVNULL)
FT=os.environ.get('FACETEX')
if FT:   # 후보 그림(피부·화장·눈·눈썹·속눈썹)을 그대로
    Image.open(FT+'/body.jpg').convert('RGB').save(O+'/skin.jpg',quality=93)
    for a_,b_ in [('eyes.png','eye.png'),('brows.png','brow.png'),('lashes.png','lash.png')]:Image.open(FT+'/'+a_).save(O+'/'+b_)
    os.environ['MAKEUP']='0'
run('build.py',M,S,O,O+'/cfg.json')
if os.environ.get('TIGHT','0')=='1':run(D+'/tight.py',M,O)   # 옷을 몸에 붙임(뜬 재킷 때문에 가슴이 커 보이던 것)
run('makeup.py',M,O,O+'/model.json','skin_mk.jpg',os.environ.get('MAKEUP','0.7'))   # 입술·눈두덩·볼 화장
run('rig.py',M,O,O+'/model.json',O+'/laura.json')
run('expr.py',M,O,O+'/model.json',O+'/laura.json',O+'/laura.json')
b=np.load(O+'/base.npy')[:13380];sc=B['cm']/10/(b[:,1].max()-b[:,1].min())
run('scale.py',O+'/laura.json',O+'/laura.json',str(sc))
E=os.path.dirname(D)+'/eugene'
if os.environ.get('FACESRC'):subprocess.run(['python3','-I',E+'/face_from.py',os.environ['FACESRC'],O+'/laura.json',O+'/laura.json'],check=True,stdout=subprocess.DEVNULL)   # 후보 얼굴 모양을 그대로 옮김
subprocess.run(['python3','-I',E+'/scalp.py',O+'/laura.json',O,','.join(map(str,L['hairc']))],check=True,stdout=subprocess.DEVNULL)
print('로라',FC,OK,HK,O)
