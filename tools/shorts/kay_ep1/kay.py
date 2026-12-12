# 케이 개인 쇼츠 4편(A 운전 기술 · B 나의 하루 · C 파리 추천 · D 픽시 이야기). 편마다 장면 4개: 말(영어 목소리 af_bella 1.05) + 동작 + 한글 자막
# 실행 순서(run.sh가 한 번에 함): kay.py voice <편> <작업폴더> <목소리모델폴더> → anim → (gallery/run.py로 초록 배경 프레임) → compose → audio
# 장면 길이는 목소리 길이에서 정한다(목소리 시작 0.15초 + 목소리 + 0.5초)
import json,math,os,sys,random
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(HERE+'/../../..');MH=R+'/tools/characters/makehuman'
def mir(d):return {**d,**{k.replace('_l','_r'):[-v[0],v[1],v[2]] for k,v in d.items() if k.endswith('_l')}}
# 자세(뼈가 향할 방향: x 인물 왼쪽+ · y 위 · z 앞). 인물 오른손 = 화면 왼쪽
PO=dict(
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
 palms=mir({'upperarm_l':[0.32,-0.88,0.35],'lowerarm_l':[0.3,0.05,1],'hand_l':[0.3,0.05,1]}),   # 두 손바닥 위로 '있잖아'
 low={'upperarm_r':[-0.3,-0.9,0.3],'lowerarm_r':[-0.15,-0.1,1],'hand_r':[-0.15,-0.15,1]},   # 손바닥 아래로 허리 앞(키 표시)
 small=mir({'upperarm_l':[0.2,-0.85,0.5],'lowerarm_l':[-0.3,0.25,0.95],'hand_l':[-0.15,0.3,0.95]}),   # 두 손 가깝게(작다)
 giant={'upperarm_r':[-0.3,0.95,0.3],'lowerarm_r':[-0.05,0.75,0.7],'hand_r':[-0.05,0.15,1]},   # 손을 머리 위 높이로(거인)
 giantus={'upperarm_r':[-0.3,0.95,0.3],'lowerarm_r':[-0.05,0.75,0.7],'hand_r':[-0.05,0.15,1],'upperarm_l':[0.3,-0.9,0.35],'lowerarm_l':[-0.85,0.35,0.45],'hand_l':[-0.9,0.35,0.1]},
 heart=mir({'upperarm_l':[0.25,-0.9,0.35],'lowerarm_l':[-0.8,0.4,0.45],'hand_l':[-0.85,0.4,0.15]}),   # 두 손 가슴에
 shh={'upperarm_r':[-0.15,-0.55,0.8],'lowerarm_r':[0.62,0.78,0.3],'hand_r':[0.1,1,0.15]},   # 검지를 입에
)
HAND=dict(wave=('relax','open'),wheel=('fist','fist'),punch=('fist','fist'),box=('open','open'),stretch=('open','open'),handsup=('open','open'),
          chest=('relax','open'),thumb=('relax','thumb'),eat=('relax','soft'),open=('open','open'),short=('relax','open'),tall=('relax','open'),
          palms=('open','open'),low=('relax','open'),small=('soft','soft'),giant=('relax','open'),giantus=('open','open'),heart=('open','open'),shh=('relax','point'))
TW={'palms':{'hand_l':90,'hand_r':-90}}   # 손목 돌림(손바닥 위로), 도
SMILE={'mouth-corner-puller':0.55,'eyebrows-left-up':0.35,'eyebrows-right-up':0.35}
FX=dict(smile=SMILE,big={'mouth-corner-puller':0.7,'eyebrows-left-up':0.55,'eyebrows-right-up':0.55,'eye-left-opened-up':0.25,'eye-right-opened-up':0.25},
        focus={'mouth-corner-puller':0.35,'eyebrows-left-down':0.45,'eyebrows-right-down':0.45,'eye-left-slit':0.25,'eye-right-slit':0.25},
        sleepy={'eye-left-closure':0.7,'eye-right-closure':0.7,'eyebrows-left-up':0.4,'eyebrows-right-up':0.4,'mouth-corner-puller':0.3},
        oops={'eyebrows-left-inner-up':0.6,'eyebrows-right-inner-up':0.6,'eye-left-opened-up':0.35,'eye-right-opened-up':0.35,'mouth-corner-puller':0.25},
        calm={'mouth-corner-puller':0.4,'eye-left-slit':0.3,'eye-right-slit':0.3},
        wink={'mouth-corner-puller':0.65,'eye-right-closure':1,'eyebrows-left-up':0.4})
# 편: 도시·색·장면(자세, 표정, 효과, 제목 ko/en, 자막 2줄, 목소리 대사)
EPS={
 'A':dict(city='honolulu',col=(40,150,255),tag='KAY  ·  EP.1',sc=[
   dict(po='wave',ex='smile',fx='',ko='케이의 운전 기술',en='MY DRIVING SKILLS',sub=['안녕, 난 케이.','내 운전 기술 세 가지 보여 줄게.'],say="Hi, I'm Kay. Three driving skills, coming up."),
   dict(po='wheel',ex='focus',fx='smoke',ko='드리프트',en='DRIFT',sub=['첫 번째, 드리프트!','옆으로 가는 것도 방향이야.'],say="One. The drift! Sideways is a direction.",spine=[0,0,-8]),
   dict(po='punch',ex='big',fx='speed',ko='부스트',en='BOOST',sub=['두 번째, 부스트!','막히는 길아, 안녕!'],say="Two. Boost! Bye, traffic."),
   dict(po='box',ex='smile',fx='box',ko='배달',en='DELIVERY',sub=['세 번째, 배달!','네 상자는 일등석이야.'],say="Three. Delivery! Your box rides first class.")]),
 'B':dict(city='bangkok',col=(255,160,30),tag='KAY  ·  EP.2',sc=[
   dict(po='stretch',ex='sleepy',fx='',ko='케이의 하루',en='A DAY WITH KAY',sub=['내 하루? 아침 일곱 시,','기지개 켜고 기름부터 넣어.'],say="My day? Seven a.m. Stretch, then gas."),
   dict(po='box',ex='smile',fx='box',ko='낮: 배달',en='NOON: DELIVERIES',sub=['낮에는 배달.','상자가 아주 많아.'],say="Noon. Deliveries. So many boxes."),
   dict(po='handsup',ex='oops',fx='siren',ko='오후: 사이렌',en='AFTERNOON: SIRENS',sub=['오후엔 사이렌…','나 때문은 아닐 거야. 아마도.'],say="Afternoon. Sirens. Not for me. Probably."),
   dict(po='chest',ex='calm',fx='night',ko='밤: 드라이브',en='NIGHT: DRIVE',sub=['밤엔 드라이브.','나랑 가로등만 있어.'],say="Night. Just me and the streetlights.")]),
 'C':dict(city='paris',col=(255,90,140),tag='KAY  ·  EP.3',sc=[
   dict(po='wave',ex='big',fx='',ko='파리 추천',en='GO TO PARIS',sub=['봉주르! 도시 하나 추천할게.','바로 파리야.'],say="Bonjour! Want a city tip? Paris."),
   dict(po='thumb',ex='smile',fx='spin',ko='개선문 로터리',en='THE ARC',sub=['개선문 로터리를','빙글빙글 돌아 봐.'],say="Drive around the Arc. Round and round."),
   dict(po='eat',ex='wink',fx='sparkle',ko='크루아상',en='CROISSANTS',sub=['그다음엔 크루아상.','아주 많이.'],say="Then croissants. Lots of croissants."),
   dict(po='open',ex='big',fx='',ko='꼭 와 봐',en='COME VISIT',sub=['파리, 꼭 와 봐.'],say="Paris. Come and see it.")]),
 'D':dict(city='lille',col=(110,210,80),tag='KAY  ·  EP.4',sc=[
   dict(po='palms',po2='chest',ex='smile',fx='',ko='픽시 이야기',en='ABOUT PIXIE',sub=['픽시 알아?','내가 얘기해 줄게.'],say="Do you know Pixie? Let me tell you.",parts=["Do you know Pixie?","Let me tell you."]),
   dict(po='low',po2='small',ex='oops',fx='',ko='키: 이만큼',en='THIS TALL',sub=['키는 딱 이만해.','진짜 작아.'],say="She's this tall. Tiny.",parts=["She's this tall.","Tiny."]),
   dict(po='giant',po2='giantus',ex='big',fx='',ko='우리는 거인',en='WE ARE GIANTS',sub=['우리를 다','거인이라고 불러.'],say="She calls all of us giants.",parts=["She calls all of us","giants."]),
   dict(po='heart',po2='shh',ex='smile',fx='sparkle',ko='그래도 착해',en="SHE'S SWEET",sub=['근데 착해.','내가 말했다고 하지 마.'],say="But she's sweet. Don't tell her I said that.",parts=["But she's sweet.","Don't tell her I said that."])],total=15,sway=1),
}
FPS=24;VOICE=0.15;MD=0.5;MOUTH=0.38;GAP=0.4   # GAP: 두 마디 사이 쉼(초)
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
    os.makedirs(W+'/voice',exist_ok=True);k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');D=[];T2=[]
    for i,c in enumerate(EPS[ep]['sc']):
        if 'parts' in c:
            ps=[k.create(p,voice='af_bella',speed=1.05,lang='en-us') for p in c['parts']];sr=ps[0][1]
            a=np.concatenate([ps[0][0],np.zeros(int(sr*GAP),dtype=ps[0][0].dtype),ps[1][0]]);T2.append(round(len(ps[0][0])/sr+GAP,3))
        else:a,sr=k.create(c['say'],voice='af_bella',speed=1.05,lang='en-us');T2.append(None)
        sf.write(f'{W}/voice/v{i+1}.wav',a,sr);D.append(round(max(2.4,VOICE+len(a)/sr+0.5),2))
    if EPS[ep].get('total'):ex=(EPS[ep]['total']-sum(D))/4;D=[round(d+max(0,ex),2) for d in D]
    st=[round(sum(D[:i]),3) for i in range(4)];json.dump(dict(D=D,st=st,total=round(sum(D),3),t2=T2),open(W+'/tl.json','w'));print(ep,D)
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
    rb=random.Random(ep);blink=set()
    for i in range(4):
        t=st[i]+rb.uniform(0.9,1.6)
        while t<st[i]+T['D'][i]-0.3: blink|={int(t*FPS),int(t*FPS)+1};t+=rb.uniform(2.2,3.2)
    shots=[]
    for n in range(N):
        i=sc(n);c=E['sc'][i];t=n/FPS-st[i];e=max(0,min(1,(t-m0(i))/MD));e=e*e*(3-2*e)
        pp=E['sc'][i-1].get('po2',E['sc'][i-1]['po']) if i>0 else None
        A=full(pp) if i>0 else REST;B=full(c['po'])
        tgt={b:[A[b][k]*(1-e)+B[b][k]*e for k in range(3)] for b in CH};cur=c['po'];e2=0
        if c.get('po2') and T.get('t2') and T['t2'][i]:
            e2=max(0,min(1,(t-(VOICE+T['t2'][i]-0.35))/MD));e2=e2*e2*(3-2*e2);C2=full(c['po2'])
            tgt={b:[tgt[b][k]*(1-e2)+C2[b][k]*e2 for k in range(3)] for b in CH}
            if e2>0.5:cur=c['po2']
        if E.get('sway'):
            for b in ('lowerarm_l','lowerarm_r'):
                if PO[cur].get(b):tgt[b][1]+=0.22*float(mo[n])   # 말할 때 손 까딱
        if c['po']=='wave' and e>=1: tgt['lowerarm_r'][0]+=0.35*math.sin((t-m0(i)-MD)*2*math.pi*1.6)
        post=head+NOBOX+''.join(f"aim('{b}','{CH[b]}',{json.dumps(nz(tgt[b]))});" for b in CH)
        if c['fx']=='box' and e>=0.98: post+=BOX
        tw0=TW.get(pp,{}) if i>0 else {};tw1=TW.get(c['po'],{});tw2=TW.get(c.get('po2',''),{})
        for b in ('hand_l','hand_r'):
            a=tw0.get(b,0)*(1-e)+tw1.get(b,0)*e;a=a*(1-e2)+tw2.get(b,0)*e2
            if a:post+=f"BB['{b}'].quaternion.multiply(__S.qa(new __S.T.Vector3(0,1,0),{a:.1f}));"
        if c['po']=='thumb' and e>0.5: post+="HANDS.kt={f:[150,160,160,160],t:-25,s:0,ext:1};hand('r','kt');BB['hand_r'].quaternion.multiply(__S.qa(new __S.T.Vector3(0,1,0),-35));"   # 엄지척: 손가락 더 접고 손목 -35도
        sp=c.get('spine',[0,0,0]);sp0=E['sc'][i-1].get('spine',[0,0,0]) if i>0 else [0,0,0]
        f=dict(FX[c['ex']]);f['mouth-open']=round(float(mo[n]),3)
        if n in blink: f['eye-left-closure']=1;f['eye-right-closure']=1
        hl,hr=HAND[cur] if e>0.5 else (HAND[pp] if i>0 else ('relax','relax'))
        spn=[sp0[k]*(1-e)+sp[k]*e for k in range(3)]
        if E.get('sway'):spn=[spn[0]+1.2*math.sin(n/FPS*1.3),spn[1]+2.0*math.sin(n/FPS*0.8+1),spn[2]+1.5*math.sin(n/FPS*1.1)]   # 몸이 살짝 흔들림
        shots.append({'P':{'spine':spn,'face':f},'mood':'day','o':dict(d=4.6,ty=1.12,yaw=0,post=post+GREEN,hl=hl,hr=hr)})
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
            a=a0+k*2*math.pi/3;pts=[(cx+460*math.cos(a+j*0.03),cy+120*math.sin(a+j*0.03)) for j in range(40)]
            pts=[p for p in pts if abs(p[0]-cx)>190]   # 얼굴 앞은 비움
            for p,q in zip(pts,pts[1:]):
                if abs(p[0]-q[0])<40:d.line([p,q],fill=col+(210,),width=12)
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(2)));return im
    def frame(n):
        Tn=n/FPS;st=T['st'];i=max(k for k in range(4) if st[k]<=Tn+1e-9);c=E['sc'][i];t=Tn-st[i];me=m0(i)+MD;f=max(0,min(1,(t-me+0.2)/0.4))
        bg=bg0
        if c['fx']=='night':im=night_bg(bg0,min(1,t/0.5))
        else:im=bg.convert('RGBA')
        if c['fx']=='smoke' and f>0:im=smoke(im,t-me)
        if c['fx']=='speed' and f>0:im=speed(im,t)
        sp=key(f'{W}/sg/a_{n+1:04d}.png')
        if c['fx']=='night':
            a=np.asarray(sp).astype(np.float32);a[...,:3]*=np.array([0.72,0.76,0.95])*min(1,1-0.0*t)+0;sp=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
        im.alpha_composite(sp,(0,200))
        if c['fx']=='siren' and f>0:im=siren(im,t)
        if c['fx']=='sparkle' and f>0:im=sparkle(im,t)
        if c['fx']=='spin' and f>0:im=spin(im,t)
        top=Image.new('RGBA',(1080,600),(5,10,30,0));g=Image.linear_gradient('L').rotate(180).resize((1080,600));top.putalpha(Image.eval(g,lambda v:int(v*.5)));im.alpha_composite(top)
        d=ImageDraw.Draw(im);d.text((540,235),E['tag'],font=ImageFont.truetype(FS,34),fill=(225,235,255),anchor='mm')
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
        if c['fx']=='night':add(fx,st[i],hum(T['D'][i]),0.25)
    fx=fx/max(1e-6,np.abs(fx).max())*0.45;mix=vo+fx;mix=mix/max(1,np.abs(mix).max()/0.95)
    sf.write(W+'/audio.wav',mix[:int(T['total']*Rr)],Rr);print('audio',T['total'])
if __name__=='__main__':
    cmd,ep,W=sys.argv[1:4];W=os.path.abspath(W)
    if cmd=='voice':voice(ep,W,sys.argv[4])
    if cmd=='anim':anim(ep,W)
    if cmd=='compose':compose(ep,W,sys.argv[4])
    if cmd=='audio':audio(ep,W)
