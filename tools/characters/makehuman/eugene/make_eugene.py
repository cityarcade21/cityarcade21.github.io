# 유진 한 벌 만들기(2026-12-18): python3 make_eugene.py <재료폴더(mpfb·sys)> <출력폴더> <옷 A~L> <머리 A~L>
# 재료: ../README.md 1번(mpfb2-latest.zip → <재료>/mpfb, makehuman_system_assets_cc0.zip → <재료>/sys),
#   자료실 머리·옷은 <재료>/sys/comm/h<번호>, c<번호> (hair_lib·cloth_lib README의 받는 법)
# 순서: 그림(피부·눈·눈썹·속눈썹·머리·옷 다시 칠하기) → build.py → makeup.py → rig.py(유진 몸 값으로 뼈 계산) → scale.py(155cm)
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
parts=[dict(name='eyes',dir='eyes/high-poly',tex='eyes_nfA.png',alpha=True,order=1),
 dict(name='brows',dir='eyebrows/eyebrow010',tex='brows_nfA.png',alpha=True,order=2),
 dict(name='lashes',dir='eyelashes/eyelashes02',tex='lashes_nfA.png',alpha=True,order=2),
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
T.update(json.loads(os.environ.get('XT','{}')))   # 시험용 덧값(예: XT='{"neck/measure-neck-height-incr":.5}')
T={k:v for k,v in T.items() if v};T['neck/neck-scale-horiz-incr']=T.get('neck/neck-scale-horiz-incr',0)
json.dump(dict(targets=T,parts=parts),open(O+'/cfg.json','w'),indent=1)
# 피부(젊은 동양 여성 9 + 백인 1)
sk=.9*np.asarray(Image.open([x for x in glob.glob(S+'/skins/young_asian_female/*.png') if 'normal' not in x][0]).convert('RGB').resize((1024,1024))).astype(float)\
  +.1*np.asarray(Image.open([x for x in glob.glob(S+'/skins/young_caucasian_female/*.png') if 'normal' not in x][0]).convert('RGB').resize((1024,1024))).astype(float)
Image.fromarray(np.clip(sk*np.array([1.03,1.0,0.98]),0,255).astype(np.uint8)).save(O+'/skin.jpg',quality=93)
import shutil
FC=os.environ.get('FACE','A')   # 얼굴 후보(tex/face_nf<FC>.json·그림). 유진2: B·C·D 추가(미도리15 시안 B·C·D)
for f in('body','eyes','brows','lashes'):shutil.copy(D+'/tex/%s_nf%s.%s'%(f,FC,'jpg' if f=='body' else 'png'),O+'/%s_nfA.%s'%(f,'jpg' if f=='body' else 'png'))
shutil.copy(D+'/tex/body_nf%s.jpg'%FC,O+'/skin.jpg')
hc=L['hairc'];tint(difftex(hr['dir']),hc,'hair.png')
tint(S+'/eyebrows/eyebrow001/eyebrow001.png',[88,64,50],'brow.png')
Image.open(S+'/eyes/materials/brown_eye.png').save(O+'/eye.png')
la=np.asarray(Image.open(S+'/eyelashes/eyelashes01/eyelashes01.png').convert('RGBA')).astype(float);la[...,:3]=[70,48,38];la[...,3]*=.8
Image.fromarray(la.astype(np.uint8)).save(O+'/lash.png')
for src,dst in [('teeth/teeth_base','teeth.jpg'),('tongue/tongue01','tongue.jpg')]:
    f=[x for x in glob.glob(S+'/'+src+'/*') if x.endswith(('png','jpg')) and 'normal' not in x and 'spec' not in x][0]
    im=Image.open(f).convert('RGB');im.thumbnail((256,256));im.save(O+'/'+dst)
if of['shoes']:
  s=np.asarray(Image.open(S+'/clothes/shoes04/shoes04_diffuse.png').convert('RGB')).astype(float);l=s.mean(2);l=l/max(np.median(l[l>12]),1)
  Image.fromarray(np.clip(np.clip(l,.5,2)[...,None]*np.array(of['shoes']),0,255).astype(np.uint8)).resize((512,512)).save(O+'/shoes.jpg')
run=lambda *a:subprocess.run(['python3','-I',*a],cwd=MH,check=True,stdout=subprocess.DEVNULL)
run('build.py',M,S,O,O+'/cfg.json')
if os.environ.get('TIGHT','0')=='1':run(D+'/tight.py',M,O)   # 옷을 몸에 붙임(뜬 재킷 때문에 가슴이 커 보이던 것)
run('rig.py',M,O,O+'/model.json',O+'/eugene.json')
run('expr.py',M,O,O+'/model.json',O+'/eugene.json',O+'/eugene.json')   # 표정(미소)
b=np.load(O+'/base.npy')[:13380];sc=B['cm']/10/(b[:,1].max()-b[:,1].min())
run('scale.py',O+'/eugene.json',O+'/eugene.json',str(sc))
SRC=os.environ.get('FACESRC',D+'/tex/face_nf%s.json'%FC)
subprocess.run(['python3','-I',D+'/face_from.py',SRC,O+'/eugene.json',O+'/eugene.json'],check=True)
HKK=os.environ.get('HEADK',str(L.get('headk','')))
if HKK:subprocess.run(['python3','-I',D+'/headscale.py',O+'/eugene.json',O+'/eugene.json',HKK],check=True,stdout=subprocess.DEVNULL)
subprocess.run(['python3','-I',D+'/scalp.py',O+'/eugene.json',O,','.join(map(str,L['hairc']))],check=True,stdout=subprocess.DEVNULL)
if hr.get('halfup'):subprocess.run(['python3','-I',D+'/halfup.py',O+'/eugene.json',O,','.join(map(str,L['hairc']))],check=True,stdout=subprocess.DEVNULL)
print('유진',OK,HK,O)
