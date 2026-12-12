# 블랙레이 개인 쇼츠 1편 "작가한테 한마디"(2026-12-12 사용자 선택 B). 장면 4개: 말(영어 목소리 am_puck+am_fenrir 반반, 속도 1.08 — 게임 대사와 같음) + 동작 + 한글 자막
# kay_ep1/kay.py(b팀)를 복사해 고친 것. 실행은 run.sh: blackred.py voice <편> <작업폴더> <목소리모델폴더> → anim → (gallery/run.py로 초록 배경 프레임) → compose → audio
# 복면이라 입은 두건째 벌어진다(face_transfer.py로 만든 blackred_talk.json). 눈은 렌즈라 깜박임은 안 보임
import json,math,os,sys,random
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(HERE+'/../../..');MH=R+'/tools/characters/makehuman'
def mir(d):return {**d,**{k.replace('_l','_r'):[-v[0],v[1],v[2]] for k,v in d.items() if k.endswith('_l')}}
# 자세(뼈가 향할 방향: x 인물 왼쪽+ · y 위 · z 앞). 인물 오른손 = 화면 왼쪽
PO=dict(
 point={'upperarm_r':[-0.2,0.1,1],'lowerarm_r':[-0.08,0.12,1],'hand_r':[-0.05,0.1,1]},   # 화면 쪽(작가)을 손가락으로 가리킴
 me=mir({'upperarm_l':[0.3,-0.9,0.3],'lowerarm_l':[-0.85,0.3,0.45],'hand_l':[-0.9,0.35,0.1]}),   # 두 엄지로 자기 가슴
 shrug=mir({'upperarm_l':[0.35,-0.9,0.2],'lowerarm_l':[0.6,0.25,0.75],'hand_l':[0.55,0.5,0.6]}),   # 어깨 으쓱, 두 손바닥 위

 wave={'upperarm_r':[-0.75,0.35,0.3],'lowerarm_r':[-0.15,1,0.15],'hand_r':[-0.1,1,0.05]},
 wheel=mir({'upperarm_l':[0.4,-0.3,0.85],'lowerarm_l':[-0.65,0.35,0.7],'hand_l':[-0.6,0.5,0.6]}),
 punch={'upperarm_r':[-0.15,0.05,1],'lowerarm_r':[-0.05,0.05,1],'hand_r':[-0.05,0.05,1],'upperarm_l':[0.3,-0.6,0.7],'lowerarm_l':[-0.5,0.4,0.75],'hand_l':[-0.5,0.45,0.7]},
 box=mir({'upperarm_l':[0.2,-0.85,0.45],'lowerarm_l':[-0.12,0.0,1],'hand_l':[-0.1,0.05,1]}),
 stretch=mir({'upperarm_l':[0.28,1,0.05],'lowerarm_l':[-0.15,1,0.05],'hand_l':[-0.2,1,0]}),
 handsup=mir({'upperarm_l':[0.8,0.25,0.3],'lowerarm_l':[0.1,1,0.15],'hand_l':[0.05,1,0.1]}),
 chest={'upperarm_r':[-0.3,-0.9,0.35],'lowerarm_r':[0.85,0.35,0.45],'hand_r':[0.9,0.35,0.1]},
 thumb={'upperarm_r':[-0.2,-0.45,0.85],'lowerarm_r':[0.1,0.35,1],'hand_r':[0.05,0.45,0.95]},
 eat={'upperarm_r':[-0.2,-0.65,0.75],'lowerarm_r':[0.4,0.85,0.45],'hand_r':[0.35,0.9,0.3]},
 open=mir({'upperarm_l':[0.8,-1,0.25],'lowerarm_l':[0.8,-0.9,0.4],'hand_l':[0.9,-0.5,0.4]}),
 short={'upperarm_r':[-0.45,-0.85,0.25],'lowerarm_r':[-0.35,-0.1,0.95],'hand_r':[-0.3,-0.15,0.95]},
 tall={'upperarm_r':[-0.4,1,0.25],'lowerarm_r':[-0.3,0.9,0.55],'hand_r':[-0.35,0.3,0.9]},
)
HAND=dict(point=('relax','point'),me=('thumb','thumb'),shrug=('open','open'),wave=('relax','open'),wheel=('fist','fist'),punch=('fist','fist'),box=('open','open'),stretch=('open','open'),handsup=('open','open'),
          chest=('relax','open'),thumb=('relax','thumb'),eat=('relax','soft'),open=('open','open'),short=('relax','open'),tall=('relax','open'))
SMILE={'mouth-corner-puller':0.55,'eyebrows-left-up':0.35,'eyebrows-right-up':0.35}
FX=dict(smile=SMILE,big={'mouth-corner-puller':0.7,'eyebrows-left-up':0.55,'eyebrows-right-up':0.55,'eye-left-opened-up':0.25,'eye-right-opened-up':0.25},
        focus={'mouth-corner-puller':0.35,'eyebrows-left-down':0.45,'eyebrows-right-down':0.45,'eye-left-slit':0.25,'eye-right-slit':0.25},
        sleepy={'eye-left-closure':0.7,'eye-right-closure':0.7,'eyebrows-left-up':0.4,'eyebrows-right-up':0.4,'mouth-corner-puller':0.3},
        oops={'eyebrows-left-inner-up':0.6,'eyebrows-right-inner-up':0.6,'eye-left-opened-up':0.35,'eye-right-opened-up':0.35,'mouth-corner-puller':0.25},
        calm={'mouth-corner-puller':0.4,'eye-left-slit':0.3,'eye-right-slit':0.3},
        wink={'mouth-corner-puller':0.65,'eye-right-closure':1,'eyebrows-left-up':0.4})
# 편: 도시·색·장면(자세, 표정, 효과, 제목 ko/en, 자막 2줄, 목소리 대사)
EPS={
 'B':dict(city='manhattan',col=(225,30,45),tag='블랙레이  ·  EP.1',sc=[
   dict(po='point',ex='smile',fx='',ko='작가한테 한마디',en='DEAR WRITER',sub=['어이, 작가! 그래, 너.','우리 얘기 좀 해.'],say="Hey, writer! Yes, you. We need to talk."),
   dict(po='me',ex='big',fx='spot',ko='주인공은 나',en="I'M THE STAR",sub=['이 게임 주인공은 나야.','포스터 다시 찍어.'],say="I'm the main character. Redo the poster."),
   dict(po='shrug',ex='oops',fx='words',ko='대사 늘려 줘',en='MORE LINES',sub=['대사가 여덟 단어?','난 입을 못 다무는 사람이야!'],say="Eight words a line? I never shut up!"),
   dict(po='wave',ex='wink',fx='sparkle',ko='그래도 고마워',en='THANKS ANYWAY',sub=['그래도… 고마워, 작가.','다음 편도 나야. 알지?'],say="Still, thanks, writer. Next episode? Me again.")]),

}
CAM=(5.4,1.3)   # 블랙레이는 케이보다 커서(1.17배) 카메라를 뒤로·위로
FPS=24;VOICE=0.15;MD=0.5;MOUTH=0.38
def m0(i):return 0.5 if i==0 else 0.2
CH={'upperarm_l':'lowerarm_l','lowerarm_l':'hand_l','hand_l':'middle_01_l','upperarm_r':'lowerarm_r','lowerarm_r':'hand_r','hand_r':'middle_01_r'}
RL={'upperarm_l':[0.14,-1,0.06],'lowerarm_l':[0.06,-1,0.18],'hand_l':[0.06,-1,0.18]}
REST={**RL,**{k.replace('_l','_r'):[-v[0],v[1],v[2]] for k,v in RL.items()}}
def nz(v):l=math.sqrt(sum(x*x for x in v));return [round(x/l,4) for x in v]
def full(po):return {b:PO[po].get(b,REST[b]) for b in CH}
def tl(W):return json.load(open(W+'/tl.json'))
def voice(ep,W,M):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    os.makedirs(W+'/voice',exist_ok=True);k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');D=[]
    for i,c in enumerate(EPS[ep]['sc']):
        a,sr=k.create(c['say'],voice=k.get_voice_style('am_puck')*.5+k.get_voice_style('am_fenrir')*.5,speed=1.08,lang='en-us');sf.write(f'{W}/voice/v{i+1}.wav',a,sr);D.append(round(max(2.4,VOICE+len(a)/sr+0.5),2))
    st=[round(sum(D[:i]),3) for i in range(4)];json.dump(dict(D=D,st=st,total=round(sum(D),3)),open(W+'/tl.json','w'));print(ep,D)
def anim(ep,W):
    import soundfile as sf
    E=EPS[ep];T=tl(W);skill=json.load(open(MH+'/ember/skill_pose.json'))[0]['o']['post'];head=skill.split("aim('upperarm_l'")[0]
    GREEN="__S.sc.background=new __S.T.Color(0x00ff00);__S.sc.fog=null;__S.floor.visible=false;if(__S.blob)__S.blob.visible=false;__S.g2.updateWorldMatrix(true,true);"
    NOBOX="{const o=__S.sc.getObjectByName('kbox');if(o)__S.sc.remove(o);}"
    BOX=("{const T=__S.T;__S.g2.updateWorldMatrix(true,true);const a=BB['hand_l'].getWorldPosition(new T.Vector3()),b=BB['hand_r'].getWorldPosition(new T.Vector3());"
         "const w=Math.max(.2,a.distanceTo(b)+.02);const g=new T.Group();g.name='kbox';"
         "const m=new T.Mesh(new T.BoxGeometry(w,.2,.24),new T.MeshStandardMaterial({color:0x5e3a1a,roughness:.95}));g.add(m);"
         "const t=new T.Mesh(new T.BoxGeometry(w+.004,.205,.05),new T.MeshStandardMaterial({color:0x8a7040,roughness:.8}));g.add(t);"
         "g.position.copy(a.add(b).multiplyScalar(.5));g.position.y+=.04;g.position.z+=.02;__S.sc.add(g)}")
    env=[]
    for i in range(4):
        v,sr=sf.read(f'{W}/voice/v{i+1}.wav');w=int(sr/FPS);r=np.array([np.sqrt((v[k*w:(k+1)*w]**2).mean()) for k in range(len(v)//w)])
        env.append(np.clip(r/np.percentile(r,95),0,1.15))
    N=int(round(T['total']*FPS));st=T['st'];sc=lambda n:max(k for k in range(4) if st[k]<=n/FPS+1e-9);mo=[]
    for n in range(N):
        i=sc(n);k=int(round((n/FPS-st[i]-VOICE)*FPS));mo.append(float(env[i][k]) if 0<=k<len(env[i]) else 0)
    mo=np.clip(np.convolve(mo,[0.2,0.6,0.2],'same'),0,1)**0.8*MOUTH
    rb=random.Random('br'+ep);blink=set()
    for i in range(4):
        t=st[i]+rb.uniform(0.9,1.6)
        while t<st[i]+T['D'][i]-0.3: blink|={int(t*FPS),int(t*FPS)+1};t+=rb.uniform(2.2,3.2)
    shots=[]
    for n in range(N):
        i=sc(n);c=E['sc'][i];t=n/FPS-st[i];e=max(0,min(1,(t-m0(i))/MD));e=e*e*(3-2*e)
        A=full(E['sc'][i-1]['po']) if i>0 else REST;B=full(c['po'])
        tgt={b:[A[b][k]*(1-e)+B[b][k]*e for k in range(3)] for b in CH}
        if c['po']=='wave' and e>=1: tgt['lowerarm_r'][0]+=0.35*math.sin((t-m0(i)-MD)*2*math.pi*1.6)
        post=head+NOBOX+''.join(f"aim('{b}','{CH[b]}',{json.dumps(nz(tgt[b]))});" for b in CH)
        if c['fx']=='box' and e>=0.98: post+=BOX
        if c['po']=='thumb' and e>0.5: post+="HANDS.kt={f:[150,160,160,160],t:-25,s:0,ext:1};hand('r','kt');BB['hand_r'].quaternion.multiply(__S.qa(new __S.T.Vector3(0,1,0),-35));"   # 엄지척: 손가락 더 접고 손목 -35도
        sp=c.get('spine',[0,0,0]);sp0=E['sc'][i-1].get('spine',[0,0,0]) if i>0 else [0,0,0]
        f=dict(FX[c['ex']]);f['mouth-open']=round(float(mo[n]),3)
        if n in blink: f['eye-left-closure']=1;f['eye-right-closure']=1
        hl,hr=HAND[c['po']] if e>0.5 else (HAND[E['sc'][i-1]['po']] if i>0 else ('relax','relax'))
        shots.append({'P':{'spine':[sp0[k]*(1-e)+sp[k]*e for k in range(3)],'face':f},'mood':'day','o':dict(d=CAM[0],ty=CAM[1],yaw=0,post=post+GREEN,hl=hl,hr=hr)})
    json.dump(shots,open(W+'/anim.json','w'));print('frames',N)
# ---- 화면 합치기 ----
def compose(ep,W,FT):
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    from multiprocessing import Pool
    E=EPS[ep];T=tl(W);col=E['col'];KB=FT+'/bh.ttf';K9=FT+'/nk9.ttf';FS='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
    bg0=Image.open(f"{os.path.dirname(W)}/bg_{E['city']}.png").convert('RGB').resize((1080,1920)).filter(ImageFilter.GaussianBlur(4))
    os.makedirs(W+'/frames',exist_ok=True)
    def key(fn):
        a=np.asarray(Image.open(fn).convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2];m=np.maximum(r,b)
        al=np.clip(1-(g-m-30)/60,0,1);g2=np.minimum(g,m+10);return Image.fromarray(np.dstack([r,g2,b,al*255]).astype(np.uint8),'RGBA')
    def add(im,L,k=1.0):
        A=np.asarray(im.convert('RGB')).astype(np.float32);B=np.asarray(L.convert('RGB')).astype(np.float32);return Image.fromarray(np.clip(A+B*k,0,255).astype(np.uint8)).convert('RGBA')
    def gt(im,xy,txt,f,fill,gc,r=16,st=3):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);d.text(xy,txt,font=f,fill=gc,anchor='mm',stroke_width=st+8,stroke_fill=gc)
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(r)));ImageDraw.Draw(im).text(xy,txt,font=f,fill=fill,anchor='mm',stroke_width=st,stroke_fill=(5,10,30))
    def smoke(im,t):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L)
        for k in range(26):
            r0=random.Random(k);ph=(t*0.9+r0.random())%1;x=r0.choice([r0.uniform(-60,330),r0.uniform(750,1140)]);y=1900-ph*520;r=60+ph*170
            d.ellipse((x-r,y-r*.7,x+r,y+r*.7),fill=(215,215,222,int(120*(1-ph)*min(1,t*3))))
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(22)));return im
    def speed(im,t):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);cx,cy=540,900
        for k in range(48):
            r0=random.Random(k+int(t*12)*100);a=r0.uniform(0,2*math.pi);r1=r0.uniform(430,620);r2=r1+r0.uniform(300,700)
            d.line([(cx+r1*math.cos(a),cy+r1*math.sin(a)),(cx+r2*math.cos(a),cy+r2*math.sin(a))],fill=(255,255,255,r0.randint(90,190)),width=r0.randint(3,9))
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.5)));return im
    def siren(im,t):
        L=Image.new('RGB',im.size,(0,0,0));d=ImageDraw.Draw(L);ph=int(t*5)%2
        for (x,c) in [(0,(255,30,30) if ph==0 else (20,60,255)),(1080,(20,60,255) if ph==0 else (255,30,30))]:d.ellipse((x-420,500,x+420,1500),fill=c)
        return add(im,L.filter(ImageFilter.GaussianBlur(120)),0.55)
    def night_bg(bg,f):
        A=np.asarray(bg).astype(np.float32);N=A*np.array([0.32,0.36,0.62])+np.array([4,6,18]);A=A*(1-f)+N*f
        im=Image.fromarray(np.clip(A,0,255).astype(np.uint8)).convert('RGBA')
        L=Image.new('RGB',im.size,(0,0,0));d=ImageDraw.Draw(L)
        for (x,y,r) in [(150,700,70),(930,660,60),(300,820,40),(800,800,40),(470,760,25),(620,760,25)]:d.ellipse((x-r,y-r,x+r,y+r),fill=(255,200,110))
        return add(im,L.filter(ImageFilter.GaussianBlur(30)),1.4*f)
    def sparkle(im,t):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L)
        for k in range(14):
            r0=random.Random(k);x=r0.uniform(180,900);y=r0.uniform(560,1100)
            if 360<x<720 and y<900: continue
            a=max(0,math.sin((t*1.6+r0.random())*2*math.pi));s=10+26*a
            d.polygon([(x,y-s),(x+s*.25,y-s*.25),(x+s,y),(x+s*.25,y+s*.25),(x,y+s),(x-s*.25,y+s*.25),(x-s,y),(x-s*.25,y-s*.25)],fill=(255,240,170,int(230*a)))
        im.alpha_composite(L);G=L.filter(ImageFilter.GaussianBlur(8));im.alpha_composite(G);return im
    def spin(im,t):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);cx,cy=540,640;a0=t*2.4
        for k in range(3):
            a=a0+k*2*math.pi/3;d.arc((cx-420,cy-130,cx+420,cy+130),math.degrees(a),math.degrees(a)+70,fill=col+(200,),width=12)
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(2)));return im
    def spot(im,t):
        A=np.asarray(im.convert('RGB')).astype(np.float32);yy,xx=np.mgrid[0:1920,0:1080];k=min(1,t/0.25)
        w=120+yy*0.13;m=np.clip(1-(np.abs(xx-540)-w)/90,0,1)   # 위에서 넓어지는 원뿔
        A=A*(1-0.55*k*(1-m[...,None]))+np.array([255,240,200])*0.18*k*m[...,None];return Image.fromarray(np.clip(A,0,255).astype(np.uint8)).convert('RGBA')
    def words(im,t):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);fb=ImageFont.truetype(FS,40)
        for k in range(9):
            r0=random.Random(k*7+1);t0=k*0.22;a=t-t0
            if a<0: continue
            x,y=[(200,620),(880,680),(200,820),(880,880),(200,1020),(880,1080)][k%6];x+=r0.uniform(-15,15);y-=a*40;s=min(1,a/0.12)*(1+0.15*math.sin(a*9))   # 칸 6개를 번갈아(1초 안에 같은 칸을 다시 안 씀) 겹치지 않게
            al=int(235*max(0,min(1,(1.0-a)/0.25)))
            if al<=0: continue
            w,h=130*s,70*s;d.rounded_rectangle((x-w,y-h,x+w,y+h),radius=int(30*s),fill=(255,255,255,al),outline=(20,20,20,al),width=5)
            d.polygon([(x-20*s,y+h-2),(x+10*s,y+h-2),(x-35*s,y+h+40*s)],fill=(255,255,255,al))
            d.text((x,y),['BLAH','YADDA','HEH','AND…','ALSO!','WAIT—','BLAH','PLUS','SO…'][k],font=ImageFont.truetype(FS,max(8,int(40*s))),fill=(200,20,35,al),anchor='mm')
        im.alpha_composite(L);return im
    def frame(n):
        Tn=n/FPS;st=T['st'];i=max(k for k in range(4) if st[k]<=Tn+1e-9);c=E['sc'][i];t=Tn-st[i];me=m0(i)+MD;f=max(0,min(1,(t-me+0.2)/0.4))
        bg=bg0
        if c['fx']=='night':im=night_bg(bg0,min(1,t/0.5))
        else:im=bg.convert('RGBA')
        if c['fx']=='smoke' and f>0:im=smoke(im,t-me)
        if c['fx']=='speed' and f>0:im=speed(im,t)
        if c['fx']=='spot' and f>0:im=spot(im,t-me+0.2)
        sp=key(f'{W}/sg/a_{n+1:04d}.png')
        if c['fx']=='night':
            a=np.asarray(sp).astype(np.float32);a[...,:3]*=np.array([0.72,0.76,0.95])*min(1,1-0.0*t)+0;sp=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
        im.alpha_composite(sp,(0,200))
        if c['fx']=='siren' and f>0:im=siren(im,t)
        if c['fx']=='sparkle' and f>0:im=sparkle(im,t)
        if c['fx']=='words' and f>0:im=words(im,t-me+0.2)
        if c['fx']=='spin' and f>0:im=spin(im,t)
        top=Image.new('RGBA',(1080,600),(5,10,30,0));g=Image.linear_gradient('L').rotate(180).resize((1080,600));top.putalpha(Image.eval(g,lambda v:int(v*.5)));im.alpha_composite(top)
        d=ImageDraw.Draw(im);d.text((540,235),E['tag'],font=ImageFont.truetype(K9,34),fill=(225,235,255),anchor='mm')
        gt(im,(540,330),c['ko'],ImageFont.truetype(KB,110 if len(c['ko'])<=7 else 96),(255,255,255),col+(255,))
        ImageDraw.Draw(im).text((540,420),c['en'],font=ImageFont.truetype(FS,38),fill=(230,240,255),anchor='mm',stroke_width=3,stroke_fill=(5,10,30))
        if t>=0.15:
            fk=ImageFont.truetype(K9,64);y=1235;d=ImageDraw.Draw(im)
            for ln in c['sub']:d.text((540,y),ln,font=fk,fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0));y+=84
            d.text((540,y+4),c['say'],font=ImageFont.truetype(FS,34),fill=(200,228,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
        if i==3 and t>T['D'][3]-1.3:ImageDraw.Draw(im).text((540,1500),'cityarcade21.github.io',font=ImageFont.truetype(FS,44),fill=(235,242,255),anchor='mm',stroke_width=4,stroke_fill=(5,10,30))
        z=1+0.035*t/T['D'][i];w,h=int(1080/z),int(1920/z);im=im.crop(((1080-w)//2,(1920-h)//2,(1080-w)//2+w,(1920-h)//2+h)).resize((1080,1920),Image.BICUBIC)
        if i>0 and t<3/FPS:im.alpha_composite(Image.new('RGBA',im.size,col+(int(255*0.45*(1-t*FPS/3)),)))
        im.convert('RGB').save(f'{W}/frames/f_{n:04d}.jpg',quality=90);return n
    N=int(round(T['total']*FPS))
    global _F;_F=frame
    with Pool(os.cpu_count()) as P:P.map(_call,range(N),chunksize=4)
    print('frames',N)
def _call(n):return _F(n)
# ---- 소리 ----
def audio(ep,W):
    import soundfile as sf
    from scipy.signal import lfilter
    E=EPS[ep];T=tl(W);Rr=44100;N=int(T['total']*Rr)+Rr;vo=np.zeros(N);fx=np.zeros(N);rng=np.random.default_rng(3)
    lpf=lambda x,a:lfilter([a],[1,a-1],x)
    def add(buf,t,x,g=1):
        i=int(t*Rr);x=x[:max(0,N-i)];buf[i:i+len(x)]+=x*g
    def env(n,d,a=.05,r=.2):t=np.arange(n)/Rr;return np.minimum(1,t/a)*np.clip((d-t)/r,0,1)
    def whoosh(d=0.45):
        n=int(d*Rr);t=np.arange(n)/Rr;x=rng.standard_normal(n);hi=x-lpf(x,0.02);return lpf(hi,0.25)*np.sin(np.pi*t/d)**2*0.9
    def squeal(d=1.1):
        n=int(d*Rr);t=np.arange(n)/Rr;f=1900+250*np.sin(2*np.pi*9*t)+rng.standard_normal(n).cumsum()*0.4;ph=2*np.pi*np.cumsum(f)/Rr
        return (np.sin(ph)*0.25+lpf(rng.standard_normal(n),0.3)*0.5)*env(n,d,.08,.4)
    def engine(d=1.3):
        n=int(d*Rr);t=np.arange(n)/Rr;f=70+170*(t/d)**1.5;ph=np.cumsum(f)/Rr;saw=2*(ph%1)-1;return lpf(saw,0.08)*3*env(n,d,.1,.3)+whoosh(d)*0.6
    def thump():
        n=int(0.3*Rr);t=np.arange(n)/Rr;return np.sin(2*np.pi*(110-60*t)*t)*np.exp(-t*18)+lpf(rng.standard_normal(n),0.1)*np.exp(-t*30)
    def sirens(d):
        n=int(d*Rr);t=np.arange(n)/Rr;f=np.where((t*2.5)%1<0.5,720,960);ph=2*np.pi*np.cumsum(f)/Rr;return (np.sin(ph)+0.3*np.sin(2*ph))*0.18*env(n,d,.3,.4)
    def chime():
        out=np.zeros(int(1.2*Rr))
        for k,fq in enumerate([1568,2093,2637]):
            n=int(0.8*Rr);t=np.arange(n)/Rr;x=np.sin(2*np.pi*fq*t)*np.exp(-t*5)*0.25;i=int(k*0.12*Rr);out[i:i+n]+=x
        return out
    def pop():
        n=int(0.09*Rr);t=np.arange(n)/Rr;return np.sin(2*np.pi*(900-3000*t)*t)*np.exp(-t*45)
    def hum(d):
        n=int(d*Rr);t=np.arange(n)/Rr;return lpf(rng.standard_normal(n),0.01)*6*env(n,d,.6,.6)
    st=T['st']
    for i in range(4):
        v,sr=sf.read(f'{W}/voice/v{i+1}.wav');v=v.mean(1) if v.ndim>1 else v
        v=np.interp(np.arange(int(len(v)*Rr/sr))/Rr*sr,np.arange(len(v)),v);add(vo,st[i]+VOICE,v/np.abs(v).max()*0.85)
        c=E['sc'][i];me=st[i]+m0(i)+MD;add(fx,st[i]+m0(i),whoosh(0.4),0.25 if i==0 else 0.5)
        if c['fx']=='smoke':add(fx,me-0.2,squeal(),0.5)
        if c['fx']=='speed':add(fx,me-0.4,engine(),0.7)
        if c['fx']=='box':add(fx,me,thump(),0.6)
        if c['fx']=='siren':add(fx,st[i]+0.2,sirens(T['D'][i]-0.2),0.6)
        if c['fx'] in('sparkle','spin'):add(fx,me-0.1,chime(),0.5)
        if c['fx']=='spot':add(fx,me-0.2,thump(),0.8)   # 조명 켜는 '쿵'
        if c['fx']=='words':
            for k in range(9):add(fx,me-0.2+k*0.22,pop(),0.35)
        if c['fx']=='night':add(fx,st[i],hum(T['D'][i]),0.25)
    fx=fx/max(1e-6,np.abs(fx).max())*0.45;mix=vo+fx;mix=mix/max(1,np.abs(mix).max()/0.95)
    sf.write(W+'/audio.wav',mix[:int(T['total']*Rr)],Rr);print('audio',T['total'])
if __name__=='__main__':
    cmd,ep,W=sys.argv[1:4];W=os.path.abspath(W)
    if cmd=='voice':voice(ep,W,sys.argv[4])
    if cmd=='anim':anim(ep,W)
    if cmd=='compose':compose(ep,W,sys.argv[4])
    if cmd=='audio':audio(ep,W)
