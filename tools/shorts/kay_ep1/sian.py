# 케이 개인 쇼츠 4편(A 운전 기술 · B 나의 하루 · C 도시 추천 · D 픽시 이야기) 시안: 편마다 대표 장면 1장
# 실행: python3 sian.py <작업폴더>   (작업폴더에 model/kay_talk.json, bg_<도시>.png, font/bh.ttf·nk9.ttf 필요)
# 결과: <작업폴더>/sian_A~D.jpg(1080×1920)와 sian_all.jpg(4장 나란히)
import json,os,sys,subprocess,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W=os.path.abspath(sys.argv[1]);HERE=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(HERE+'/../../..');MH=R+'/tools/characters/makehuman'
skill=json.load(open(MH+'/ember/skill_pose.json'))[0]['o']['post'];head=skill.split("aim('upperarm_l'")[0]
GREEN="__S.sc.background=new __S.T.Color(0x00ff00);__S.sc.fog=null;__S.floor.visible=false;if(__S.blob)__S.blob.visible=false;__S.g2.updateWorldMatrix(true,true);"
CH={'upperarm_l':'lowerarm_l','lowerarm_l':'hand_l','hand_l':'middle_01_l','upperarm_r':'lowerarm_r','lowerarm_r':'hand_r','hand_r':'middle_01_r'}
RL={'upperarm_l':[0.14,-1,0.06],'lowerarm_l':[0.06,-1,0.18]}
REST={**RL,**{k.replace('_l','_r'):[-v[0],v[1],v[2]] for k,v in RL.items()}}
def mir(d):return {**d,**{k.replace('_l','_r'):[-v[0],v[1],v[2]] for k,v in d.items() if k.endswith('_l')}}
# 편별 자세(뼈 방향: x 인물 왼쪽+ · y 위 · z 앞)
EP=[dict(id='A',bg='honolulu',P=mir({'upperarm_l':[0.4,-0.3,0.85],'lowerarm_l':[-0.65,0.35,0.7],'hand_l':[-0.6,0.5,0.6]}),hl='fist',hr='fist',spine=[0,0,-8],
         face={'mouth-corner-puller':0.6,'eyebrows-left-up':0.3,'eye-left-slit':0.2,'eye-right-slit':0.2,'mouth-open':0.18},
         tag='KAY  ·  EP.1',ko='케이의 운전 기술',en='MY DRIVING SKILLS',sub=['첫 번째, 드리프트!','옆으로 미끄러져도 웃으면 돼.'],sen='One: the drift. Sideways is a direction.',col=(40,150,255)),
    dict(id='B',bg='bangkok',P=mir({'upperarm_l':[0.28,1,0.05],'lowerarm_l':[-0.15,1,0.05],'hand_l':[-0.2,1,0]}),hl='open',hr='open',spine=[0,0,0],
         face={'eye-left-closure':0.75,'eye-right-closure':0.75,'mouth-open':0.3,'eyebrows-left-up':0.4,'eyebrows-right-up':0.4},
         tag='KAY  ·  EP.2',ko='케이의 하루',en='A DAY WITH KAY',sub=['아침 일곱 시, 기지개 켜고','기름부터 넣어.'],sen='7 a.m. Stretch, then gas.',col=(255,170,40)),
    dict(id='C',bg='paris',P={'upperarm_r':[-0.2,-0.6,0.75],'lowerarm_r':[0.15,0.35,1],'hand_r':[0.1,0.4,1]},hl='relax',hr='thumb',spine=[0,0,0],
         face={'mouth-corner-puller':0.7,'eyebrows-left-up':0.5,'eyebrows-right-up':0.5,'mouth-open':0.12},
         tag='KAY  ·  EP.3',ko='파리 추천',en='GO TO PARIS',sub=['개선문 로터리는','꼭 한 바퀴 돌아 봐.'],sen='Round and round the Arc. Trust me.',col=(255,90,140)),
    dict(id='D',bg='lille',P={'upperarm_r':[-0.45,-0.85,0.25],'lowerarm_r':[-0.35,-0.1,0.95],'hand_r':[-0.3,-0.15,0.95]},hl='soft',hr='open',spine=[0,0,0],
         face={'mouth-corner-puller':0.45,'eyebrows-left-inner-up':0.5,'eyebrows-right-inner-up':0.5,'mouth-open':0.22},
         tag='KAY  ·  EP.4',ko='픽시 이야기',en='ABOUT PIXIE',sub=['픽시 키가 얼마냐면…','딱 이만해.'],sen='Pixie? About this tall.',col=(120,220,90))]
def nz(v):l=math.sqrt(sum(x*x for x in v));return [round(x/l,4) for x in v]
def shot(e):
    post=head
    for b in CH:
        if b in e['P']: post+=f"aim('{b}','{CH[b]}',{json.dumps(nz(e['P'][b]))});"
        elif b in REST and not b.startswith('hand'): post+=f"aim('{b}','{CH[b]}',{json.dumps(nz(REST[b]))});"
    return {'P':{'spine':e['spine'],'face':e['face']},'mood':'day','o':dict(d=3.7,ty=1.2,yaw=0,post=post+GREEN,hl=e['hl'],hr=e['hr'])}
FT=W+'/font/';KB=FT+'bh.ttf';K9=FT+'nk9.ttf';FS='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def key(fn):
    a=np.asarray(Image.open(fn).convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2];m=np.maximum(r,b)
    al=np.clip(1-(g-m-30)/60,0,1);g2=np.minimum(g,m+10);return Image.fromarray(np.dstack([r,g2,b,al*255]).astype(np.uint8),'RGBA')
def gt(im,xy,txt,f,fill,gc,r=16,st=3):
    L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);d.text(xy,txt,font=f,fill=gc,anchor='mm',stroke_width=st+8,stroke_fill=gc)
    im.alpha_composite(L.filter(ImageFilter.GaussianBlur(r)));ImageDraw.Draw(im).text(xy,txt,font=f,fill=fill,anchor='mm',stroke_width=st,stroke_fill=(5,10,30))
def compose(e,fn):
    bg=Image.open(f"{W}/bg_{e['bg']}.png").convert('RGB').resize((1080,1920)).filter(ImageFilter.GaussianBlur(4)).convert('RGBA')
    sp=key(fn);bg.alpha_composite(sp,(0,200))
    top=Image.new('RGBA',(1080,600),(5,10,30,0));g=Image.linear_gradient('L').rotate(180).resize((1080,600));top.putalpha(Image.eval(g,lambda v:int(v*.5)));bg.alpha_composite(top)
    d=ImageDraw.Draw(bg);d.text((540,235),e['tag'],font=ImageFont.truetype(FS,34),fill=(225,235,255),anchor='mm')
    gt(bg,(540,330),e['ko'],ImageFont.truetype(KB,110),(255,255,255),e['col']+(255,))
    ImageDraw.Draw(bg).text((540,420),e['en'],font=ImageFont.truetype(FS,38),fill=(230,240,255),anchor='mm',stroke_width=3,stroke_fill=(5,10,30))
    f=ImageFont.truetype(K9,64);y=1235;d=ImageDraw.Draw(bg)
    for ln in e['sub']:d.text((540,y),ln,font=f,fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0));y+=84
    d.text((540,y+4),e['sen'],font=ImageFont.truetype(FS,34),fill=(190,225,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
    out=bg.convert('RGB');out.save(f"{W}/sian_{e['id']}.jpg",quality=90);return out
if __name__=='__main__':
    json.dump([shot(e) for e in EP],open(W+'/sian.json','w'))
    subprocess.run(['python3','gallery/run.py',W+'/sian.json',W+'/sg/a'],cwd=MH,env=dict(os.environ,MHDIR=W+'/model',MODEL='kay_talk.json',VW='1080',VH='1920'),check=True)
    ims=[compose(e,f"{W}/sg/a_{i+1:04d}.png") for i,e in enumerate(EP)]
    sheet=Image.new('RGB',(4*540+5*30,960+150),(18,20,28));d=ImageDraw.Draw(sheet)
    for i,(e,im) in enumerate(zip(EP,ims)):
        x=30+i*570;sheet.paste(im.resize((540,960)),(x,120));d.text((x+270,60),e['id'],font=ImageFont.truetype(FS,64),fill=(255,255,255),anchor='mm')
    sheet.save(W+'/sian_all.jpg',quality=88);print('ok')
