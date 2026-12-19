# 블랙레이 개인 쇼츠 1편 "작가한테 한마디"(2026-12-12 사용자 선택 B, 수정: "더 유머러스하게 20초, 손 들면 어색하니 들지 말고"). 장면 6개: 말(영어 목소리 am_puck+am_fenrir 반반, 속도 1.08 — 게임 대사와 같음) + 동작 + 한글 자막
# kay_ep1/kay.py(b팀)를 복사해 고친 것. 실행은 run.sh: blackred.py voice <편> <작업폴더> <목소리모델폴더> → anim → (gallery/run.py로 초록 배경 프레임) → compose → audio
# 복면이라 입은 두건째 벌어진다(face_transfer.py로 만든 blackred_talk.json). 눈은 렌즈라 깜박임은 안 보임
# 동작은 팔을 어깨 위로 올리지 않는다(사용자 지시). 장면 길이는 목소리 길이에 여백을 고르게 나눠 전체 TOTAL초로 맞춘다
import json,math,os,sys,random
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(HERE+'/../../..');MH=R+'/tools/characters/makehuman'
def mir(d):return {**d,**{k.replace('_l','_r'):[-v[0],v[1],v[2]] for k,v in d.items() if k.endswith('_l')}}
# 자세(뼈가 향할 방향: x 인물 왼쪽+ · y 위 · z 앞). 인물 오른손 = 화면 왼쪽
PO=dict(
 cross={'upperarm_l':[0.1,-0.75,0.65],'lowerarm_l':[-0.97,0.22,0.08],'hand_l':[-0.9,0.2,-0.2],'upperarm_r':[-0.1,-0.78,0.62],'lowerarm_r':[0.97,0.05,0.2],'hand_r':[0.9,0.05,-0.1]},   # 팔짱(두 팔뚝 높이를 조금 다르게 해 겹침)
 me=mir({'upperarm_l':[0.3,-0.9,0.3],'lowerarm_l':[-0.6,0.35,0.7],'hand_l':[-0.75,0.4,0.35]}),   # 두 엄지로 자기 가슴
 shrug=mir({'upperarm_l':[0.35,-0.9,0.2],'lowerarm_l':[0.6,0.25,0.75],'hand_l':[0.55,0.5,0.6]}),   # 어깨 으쓱, 두 손바닥 위(허리 높이)
 hips=mir({'upperarm_l':[0.75,-0.55,-0.25],'lowerarm_l':[-0.72,-0.62,0.2],'hand_l':[-0.55,-0.8,0.1]}),   # 허리에 두 손
 lowthumb={'upperarm_r':[-0.05,-0.9,0.45],'lowerarm_r':[0.3,0.15,0.95],'hand_r':[0.25,0.3,0.92]},   # 허리 높이 엄지척
)
HAND=dict(cross=('fist','fist'),hips=('fist','fist'),lowthumb=('relax','thumb'),me=('thumb','thumb'),shrug=('open','open'),wave=('relax','open'),wheel=('fist','fist'),punch=('fist','fist'),box=('open','open'),stretch=('open','open'),handsup=('open','open'),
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
 # 2026-12-12 사용자 "데드풀만큼 가볍고 유머러스하고 문란하면 좋겠는데" → 야한 농담·제4의 벽 위주(데드풀 이름·대사는 쓰지 않음). sway=몸 흔들기, censor=사타구니 검열 막대(단어 번호), zoom=얼굴 당김
 'B':dict(city='manhattan',col=(225,30,45),tag='블랙레이  ·  EP.1',sc=[
   dict(po='cross',ex='smile',fx='',ko='블랙레이 등장',en='HELLO, YOU',sub=['어이, 거기 너.','나 보러 온 거 다 알아.'],say="Hey, you. Yeah, you. Like what you see?"),
   dict(po='hips',ex='big',fx='spot',ko='슈트의 비밀',en='THE SUIT',sub=['이 슈트? 몸에 칠한 거야.','속옷? 없어. 천만에.'],say="This suit? Painted on. No underwear. You're welcome.",sway=1,censor=5),
   dict(po='me',ex='calm',fx='crickets',ko='가면 규칙',en='MASK RULES',sub=['가면 쓰고 재채기하지 마.','믿어. 경험담이야.'],say="Never sneeze in a mask. Trust me.",zoom=1),   # 2026-12-19 사용자 14번(N 재채기) 선택
   dict(po='shrug',ex='oops',fx='count',ko='여덟 단어 제한',en='8 WORDS MAX',sub=['대사는 여덟 단어까지래.','자기야, 난 짧은 거 안 해.'],say="Eight words per line? Baby, I don't do short.",zoom=1),
   dict(po='hips',ex='big',fx='hearts',ko='작가에게 요구',en='MY DEMANDS',sub=['작가, 나 러브신 줘.','안 되면 거품 욕조라도.'],say="Writer, give me a love scene. Or a hot tub.",sway=1),
   dict(po='lowthumb',ex='wink',fx='sparkle',ko='구독해',en='FOLLOW ME',sub=['구독해. 안 하면','네 DM으로 쳐들어간다.'],say="Follow me. Or I slide into your DMs."),]),
}
WX=(1.75,-0.65);WZ=0.9;STRIDE=0.32   # STRIDE: 다리 흔들기(walk.js 기본 0.5) — 작을수록 종종걸음·느림
# 치마 속 몸 면 경계가 앞으로 내딛는 허벅지에서 치마를 뚫어 살이 보임(2026-12-19) → 치마 안(y -2.4~2.6, |x|<1.9)에 걸친 몸 면을 숨김(팔·손은 그 밖)
CUT="{const me=__S.g2.children.find(o=>o.name==='body');if(me&&!me.userData.cut){const g=me.geometry,P=g.attributes.position,I=g.index.array,o=[];for(let k=0;k<I.length;k+=3){let h=0;for(let j=0;j<3;j++){const v=I[k+j],y=P.getY(v);if(y>-2.4&&y<2.6&&Math.abs(P.getX(v))<1.9)h=1}if(!h)o.push(I[k],I[k+1],I[k+2])}g.setIndex(o);me.userData.cut=1}}"
   # 미도리 걷는 x(시작→끝)·z(블랙레이 앞). 승무원 머리핀(pin)은 긴 머리를 뚫어 숨김
CAM=(5.4,1.3)   # 블랙레이는 케이보다 커서(1.17배) 카메라를 뒤로·위로
FPS=24;VOICE=0.15;MD=0.5;MOUTH=0.38;TOTAL=20.0
def m0(i):return 0.5 if i==0 else 0.2
CH={'upperarm_l':'lowerarm_l','lowerarm_l':'hand_l','hand_l':'middle_01_l','upperarm_r':'lowerarm_r','lowerarm_r':'hand_r','hand_r':'middle_01_r'}
RL={'upperarm_l':[0.14,-1,0.06],'lowerarm_l':[0.06,-1,0.18],'hand_l':[0.06,-1,0.18]}
REST={**RL,**{k.replace('_l','_r'):[-v[0],v[1],v[2]] for k,v in RL.items()}}
def nz(v):l=math.sqrt(sum(x*x for x in v));return [round(x/l,4) for x in v]
def full(po):return {b:PO[po].get(b,REST[b]) for b in CH}
def tl(W):return json.load(open(W+'/tl.json'))
def wordt(W,i,nw):   # 장면 i 목소리에서 단어 nw개의 시작 시각(장면 시작 기준): 말소리가 있는 시간을 nw등분
    import soundfile as sf
    v,sr=sf.read(f'{W}/voice/v{i+1}.wav');v=v.mean(1) if v.ndim>1 else v;w=int(sr/100);r=np.array([np.sqrt((v[k*w:(k+1)*w]**2).mean()) for k in range(len(v)//w)])
    act=(r>0.12*r.max()).astype(float);cum=np.cumsum(act)/act.sum()
    return [VOICE+int(np.searchsorted(cum,k/nw+1e-6))/100 for k in range(nw)]
def zoomt(T,i):return VOICE+T['V'][i]*0.55   # 웃음 포인트에서 얼굴로 확 당김(대사 뒤쪽 절반)
ZF=1.3;FACE=(540,770)   # 확대 배율, 합친 화면에서 얼굴 자리
def voice(ep,W,M):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    os.makedirs(W+'/voice',exist_ok=True);k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');D=[];V=[]
    for i,c in enumerate(EPS[ep]['sc']):
        if not c['say']:D.append(None);V.append(0);continue   # 대사 없는 장면(미도리 지나가기)은 길이 dur 고정
        a,sr=k.create(c['say'],voice=k.get_voice_style('am_puck')*.5+k.get_voice_style('am_fenrir')*.5,speed=1.08,lang='en-us');sf.write(f'{W}/voice/v{i+1}.wav',a,sr);D.append(VOICE+len(a)/sr);V.append(round(len(a)/sr,3))
    dv=[d for d in D if d];pad=min(1.6,max(0.5,(TOTAL-sum(dv))/len(dv)));D=[round(d+pad,2) if d else c['dur'] for d,c in zip(D,EPS[ep]['sc'])]   # 남는 시간을 장면마다 고르게(말 끝난 뒤 잠깐 멈춤 = 웃음 박자)
    st=[round(sum(D[:i]),3) for i in range(len(D))];json.dump(dict(D=D,V=V,st=st,total=round(sum(D),3)),open(W+'/tl.json','w'));print(ep,D)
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
    for i in range(len(E['sc'])):
        if not E['sc'][i]['say']:env.append(np.zeros(1));continue
        v,sr=sf.read(f'{W}/voice/v{i+1}.wav');w=int(sr/FPS);r=np.array([np.sqrt((v[k*w:(k+1)*w]**2).mean()) for k in range(len(v)//w)])
        env.append(np.clip(r/np.percentile(r,95),0,1.15))
    N=int(round(T['total']*FPS));st=T['st'];sc=lambda n:max(k for k in range(len(st)) if st[k]<=n/FPS+1e-9);mo=[]
    for n in range(N):
        i=sc(n);k=int(round((n/FPS-st[i]-VOICE)*FPS));mo.append(float(env[i][k]) if 0<=k<len(env[i]) else 0)
    mo=np.clip(np.convolve(mo,[0.2,0.6,0.2],'same'),0,1)**0.8*MOUTH
    rb=random.Random('br'+ep);blink=set()
    for i in range(len(st)):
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
        if c['po'] in('thumb','lowthumb') and e>0.5: post+="HANDS.kt={f:[150,160,160,160],t:-25,s:0,ext:1};hand('r','kt');BB['hand_r'].quaternion.multiply(__S.qa(new __S.T.Vector3(0,1,0),-35));"   # 엄지척: 손가락 더 접고 손목 -35도
        sp=list(c.get('spine',[0,0,0]));sp0=E['sc'][i-1].get('spine',[0,0,0]) if i>0 else [0,0,0]
        if c.get('sway'):sp[2]+=7*math.sin((t-m0(i))*2*math.pi*1.4)*min(1,max(0,(t-m0(i))/0.4))   # 몸을 좌우로 살랑(팔은 그대로)
        f=dict(FX[c['ex']]);f['mouth-open']=round(float(mo[n]),3)
        if n in blink: f['eye-left-closure']=1;f['eye-right-closure']=1
        hl,hr=HAND[c['po']] if e>0.5 else (HAND[E['sc'][i-1]['po']] if i>0 else ('relax','relax'))
        hd=c.get('head',[0,0,0]);hd0=E['sc'][i-1].get('head',[0,0,0]) if i>0 else [0,0,0]
        shots.append({'P':{'spine':[sp0[k]*(1-e)+sp[k]*e for k in range(3)],'head':[hd0[k]*(1-e)+hd[k]*e for k in range(3)],'face':f},'mood':'day','o':dict(d=CAM[0],ty=CAM[1],yaw=0,post=post+GREEN,hl=hl,hr=hr)})
    json.dump(shots,open(W+'/anim.json','w'));print('frames',N)
    # 미도리 지나가기(walk 장면): 승무원복(kal) 하이힐, 블랙레이 앞(z=WZ)을 화면 오른쪽→왼쪽으로, 옆모습(yaw -90)이라 블랙레이·카메라를 안 봄. 따로 초록 배경으로 찍어 compose가 블랙레이 위에 얹음
    ms=[];mi=[]
    for n in range(N):
        i=sc(n);c=E['sc'][i]
        if not c.get('walk'):continue
        t=n/FPS-st[i];u=max(0,min(1,(t-0.15)/(T['D'][i]-0.3)));x=WX[0]+(WX[1]-WX[0])*u;p=abs(WX[0]-x)/(1.1*STRIDE/0.5)*2*math.pi   # 걸음 폭이 줄면 같은 거리에 걸음 수가 늘어남
        ms.append({'P':{'face':{'mouth-corner-puller':0.3}},'mood':'day','o':dict(d=CAM[0],ty=CAM[1],yaw=-90,post="HEEL={foot:40,toe:40,lift:0.0545};__S.g2.children.forEach(o=>{if(o.name==='pin')o.visible=false});"+CUT+f"WSTR={STRIDE};walkP({p:.3f},{x:.3f},{WZ});"+GREEN)});mi.append(n)
    json.dump(ms,open(W+'/mid_anim.json','w'));json.dump(mi,open(W+'/mid_idx.json','w'));print('midori frames',len(ms))
# ---- 화면 합치기 ----
def compose(ep,W,FT):
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    from multiprocessing import Pool
    E=EPS[ep];T=tl(W);col=E['col'];KB=FT+'/bh.ttf';K9=FT+'/nk9.ttf';FS='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
    bg0=Image.open(f"{os.path.dirname(W)}/bg_{E['city']}.png").convert('RGB').resize((1080,1920)).filter(ImageFilter.GaussianBlur(4))
    os.makedirs(W+'/frames',exist_ok=True)
    MI={n:k for k,n in enumerate(json.load(open(W+'/mid_idx.json')))} if os.path.exists(W+'/mid_idx.json') else {}
    WT={i:wordt(W,i,9) for i,c in enumerate(E['sc']) if c['fx']=='count'}
    CT={i:wordt(W,i,len(c['say'].split()))[c['censor']] for i,c in enumerate(E['sc']) if c.get('censor') is not None}   # 검열 막대가 붙는 시각(그 단어 시작)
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
    def count(im,t,wt):
        k=sum(1 for x in wt if t>=x)
        if k==0:return im
        over=k>len(wt)-1;L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);x,y=850,640
        if over:x+=random.Random(int(t*30)).uniform(-8,8)
        d.rounded_rectangle((x-150,y-95,x+150,y+95),radius=34,fill=(225,30,45,240) if over else (255,255,255,235),outline=(10,10,20,255),width=6)
        d.text((x,y-40),'WORDS',font=ImageFont.truetype(FS,36),fill=(255,255,255) if over else (60,60,70),anchor='mm')
        d.text((x,y+25),f'{k} / 8',font=ImageFont.truetype(FS,80),fill=(255,255,255) if over else (20,20,30),anchor='mm')
        im.alpha_composite(L)
        if over:
            S=Image.new('RGBA',(560,200),(0,0,0,0));ds=ImageDraw.Draw(S);ds.rounded_rectangle((10,10,550,190),radius=20,outline=(225,30,45,255),width=12)
            ds.text((280,100),'초과!',font=ImageFont.truetype(KB,120),fill=(225,30,45,255),anchor='mm');a=t-wt[-1];sc_=max(1,2.2-a*12)
            S=S.resize((int(560*sc_),int(200*sc_))).rotate(-12,expand=True,resample=Image.BICUBIC);im.alpha_composite(S,(300-S.size[0]//2,650-S.size[1]//2))
        return im
    def crickets(im,t,t0):
        A=np.asarray(im.convert('RGB')).astype(np.float32);g=A.mean(2,keepdims=True);k=min(1,max(0,t/0.4))*0.6
        im=Image.fromarray(np.clip(A*(1-k)+g*k*np.array([0.95,1,1.08]),0,255).astype(np.uint8)).convert('RGBA')
        return im
    def cricket_txt(im,a):   # '귀뚤…' 글자는 화면 당김 뒤에(자막과 안 겹치게 위쪽 양옆 고정)
        d=ImageDraw.Draw(im)
        for j,(x,y) in enumerate([(850,640),(230,720)]):
            if a>j*0.45 and int((a-j*0.45)*3)%2==0:d.text((x,y),'귀뚤…',font=ImageFont.truetype(K9,56),fill=(235,240,235),anchor='mm',stroke_width=5,stroke_fill=(30,40,30))
        return im
    def quest(im,t):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L)
        for j,(x,y,sz) in enumerate([(330,640,120),(760,600,150),(250,860,90),(840,820,100),(540,520,80)]):
            a=t-j*0.18
            if a<0:continue
            s_=min(1,a/0.15);yy=y+8*math.sin(a*5+j)
            d.text((x,yy),'?',font=ImageFont.truetype(FS,max(8,int(sz*s_))),fill=(225,30,45,240),anchor='mm',stroke_width=6,stroke_fill=(255,255,255,240))
        im.alpha_composite(L);return im
    def hearts(im,t):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L)
        for k in range(14):
            r0=random.Random(k*13+5);ph=(t*0.55+r0.random())%1;x=r0.choice([r0.uniform(80,330),r0.uniform(750,1000)])+30*math.sin(ph*6+k);y=1250-ph*800;sz=(26+r0.uniform(0,30))*min(1,t*3)
            a=int(230*math.sin(math.pi*ph));cl=(255,60+r0.randint(0,80),120+r0.randint(0,60),a)
            d.ellipse((x-sz,y-sz*.8,x,y+sz*.2),fill=cl);d.ellipse((x,y-sz*.8,x+sz,y+sz*.2),fill=cl);d.polygon([(x-sz*.97,y-sz*.15),(x+sz*.97,y-sz*.15),(x,y+sz*1.05)],fill=cl)
        im.alpha_composite(L);return im
    def censor(im,t):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);s_=min(1,t/0.08);w=190*s_
        d.rectangle((540-w,1430,540+w,1530),fill=(0,0,0,250));d.text((540,1480),'CENSORED',font=ImageFont.truetype(FS,max(8,int(56*s_))),fill=(255,255,255),anchor='mm')
        im.alpha_composite(L);return im
    def frame(n):
        Tn=n/FPS;st=T['st'];i=max(k for k in range(len(st)) if st[k]<=Tn+1e-9);c=E['sc'][i];t=Tn-st[i];me=m0(i)+MD;f=max(0,min(1,(t-me+0.2)/0.4))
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
        if n in MI:im.alpha_composite(key(f'{W}/sm/m_{MI[n]+1:04d}.png'),(0,200))   # 미도리는 블랙레이 앞
        if c['fx']=='siren' and f>0:im=siren(im,t)
        if c['fx']=='sparkle' and f>0:im=sparkle(im,t)
        if c['fx']=='words' and f>0:im=words(im,t-me+0.2)
        if c['fx']=='spin' and f>0:im=spin(im,t)
        if c['fx']=='crickets' and f>0:im=crickets(im,t-me+0.2,VOICE+T['V'][i]-0.2)
        if c['fx']=='quest' and f>0:im=quest(im,t-me+0.2)
        if c['fx']=='hearts' and f>0:im=hearts(im,t-me+0.2)
        # 화면 당김(글자 넣기 전에): 천천히 다가가기 + 웃음 포인트에서 얼굴로 확
        z=1+0.035*t/T['D'][i];cx,cy=540,960
        if c.get('zoom') and t>=zoomt(T,i):
            q=min(1,(t-zoomt(T,i))/0.12);z*=1+(ZF-1)*q;cx,cy=540+(FACE[0]-540)*q,960+(FACE[1]-960)*q
        w,h=int(1080/z),int(1920/z);x0=int(min(max(cx-w/2,0),1080-w));y0=int(min(max(cy-h/2,0),1920-h));im=im.crop((x0,y0,x0+w,y0+h)).resize((1080,1920),Image.BICUBIC)
        if c['fx']=='count':im=count(im,t,WT[i])   # 단어 세기 표·도장은 확대 뒤에(화면에 고정)
        if c['fx']=='crickets' and t-me+0.2>=VOICE+T['V'][i]-0.2:im=cricket_txt(im,t-me+0.2-(VOICE+T['V'][i]-0.2))
        if c.get('censor') is not None and t>=CT[i]:im=censor(im,t-CT[i])
        top=Image.new('RGBA',(1080,600),(5,10,30,0));g=Image.linear_gradient('L').rotate(180).resize((1080,600));top.putalpha(Image.eval(g,lambda v:int(v*.5)));im.alpha_composite(top)
        d=ImageDraw.Draw(im);d.text((540,235),E['tag'],font=ImageFont.truetype(K9,34),fill=(225,235,255),anchor='mm')
        gt(im,(540,330),c['en'],ImageFont.truetype(FS,96 if len(c['en'])<=10 else 84),(255,255,255),col+(255,))   # 2026-12-19 사용자: 위 제목도 영어 위·한글 아래
        ImageDraw.Draw(im).text((540,425),c['ko'],font=ImageFont.truetype(KB,64),fill=(255,255,255),anchor='mm',stroke_width=5,stroke_fill=(5,10,30))
        if t>=0.15:
            d=ImageDraw.Draw(im);fe=ImageFont.truetype(FS,54);fk=ImageFont.truetype(K9,58);y=1170   # 2026-12-19 사용자: 영어 자막 위, 한글 자막 아래, 둘 다 너무 작지 않게
            if c['say']:
                ws=c['say'].split();L=[c['say']]
                if d.textlength(c['say'],font=fe)>960:   # 두 줄로: 두 줄 폭이 가장 고르게, 문장 끝(. ? ,)에서 끊으면 더 좋게
                    L=min(([' '.join(ws[:k]),' '.join(ws[k:])] for k in range(1,len(ws))),key=lambda a:max(d.textlength(x,font=fe) for x in a)-(260 if a[0][-1] in '.?!' else 0)+(9999 if d.textlength(a[0],font=fe)>960 else 0))
                for ln in L:d.text((540,y),ln,font=fe,fill=(255,236,120),anchor='mm',stroke_width=6,stroke_fill=(0,0,0));y+=68
                y+=10
            for ln in c['sub']:d.text((540,y),ln,font=fk,fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0));y+=76
        if i==len(st)-1 and t>T['D'][-1]-1.6:ImageDraw.Draw(im).text((540,1500),'cityarcade21.com',font=ImageFont.truetype(FS,44),fill=(235,242,255),anchor='mm',stroke_width=4,stroke_fill=(5,10,30))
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
    def bleep():
        n=int(0.35*Rr);t=np.arange(n)/Rr;return np.sin(2*np.pi*1000*t)*env(n,0.35,.005,.02)*0.6
    def tick():
        n=int(0.04*Rr);t=np.arange(n)/Rr;return np.sin(2*np.pi*2400*t)*np.exp(-t*120)
    def buzz():
        n=int(0.5*Rr);t=np.arange(n)/Rr;sq=np.sign(np.sin(2*np.pi*190*t))+0.5*np.sign(np.sin(2*np.pi*286*t));return lpf(sq,0.3)*0.5*env(n,0.5,.01,.08)
    def chirp():
        n=int(0.18*Rr);t=np.arange(n)/Rr;am=(np.sin(2*np.pi*30*t)>0).astype(float);return np.sin(2*np.pi*4300*t)*am*np.sin(np.pi*t/0.18)*0.6
    def boing():
        n=int(0.45*Rr);t=np.arange(n)/Rr;f=300+250*np.sin(2*np.pi*7*t)*np.exp(-t*4)+400*t;ph=2*np.pi*np.cumsum(f)/Rr;return np.sin(ph)*np.exp(-t*5)*0.8
    def hum(d):
        n=int(d*Rr);t=np.arange(n)/Rr;return lpf(rng.standard_normal(n),0.01)*6*env(n,d,.6,.6)
    st=T['st']
    def tok():   # 구두 굽 '또각'
        n=int(0.07*Rr);t=np.arange(n)/Rr;return (np.sin(2*np.pi*1700*t)*0.6+lpf(rng.standard_normal(n),0.5))*np.exp(-t*90)
    for i in range(len(E['sc'])):
        c=E['sc'][i]
        if c['say']:
            v,sr=sf.read(f'{W}/voice/v{i+1}.wav');v=v.mean(1) if v.ndim>1 else v
            v=np.interp(np.arange(int(len(v)*Rr/sr))/Rr*sr,np.arange(len(v)),v);add(vo,st[i]+VOICE,v/np.abs(v).max()*0.85)
        if c.get('walk'):
            sp_=(T['D'][i]-0.3)/(abs(WX[1]-WX[0])/(0.55*STRIDE/0.5))   # 한 걸음마다 또각
            k=0
            while 0.15+k*sp_<T['D'][i]-0.1:add(fx,st[i]+0.15+k*sp_,tok(),0.5);k+=1
        me=st[i]+m0(i)+MD;add(fx,st[i]+m0(i),whoosh(0.4),0.25 if i==0 else 0.5)
        if c['fx']=='smoke':add(fx,me-0.2,squeal(),0.5)
        if c['fx']=='speed':add(fx,me-0.4,engine(),0.7)
        if c['fx']=='box':add(fx,me,thump(),0.6)
        if c['fx']=='siren':add(fx,st[i]+0.2,sirens(T['D'][i]-0.2),0.6)
        if c['fx'] in('sparkle','spin'):add(fx,me-0.1,chime(),0.5)
        if c['fx']=='spot':add(fx,me-0.2,thump(),0.8)   # 조명 켜는 '쿵'
        if c['fx']=='words':
            for k in range(9):add(fx,me-0.2+k*0.22,pop(),0.35)
        if c['fx']=='night':add(fx,st[i],hum(T['D'][i]),0.25)
        if c['fx']=='count':
            wt=wordt(W,i,9)
            for k,x in enumerate(wt[:-1]):add(fx,st[i]+x,tick(),0.3)
            add(fx,st[i]+wt[-1],buzz(),0.9)   # 아홉 번째 단어에서 '삐-'
        if c['fx']=='crickets':
            t0=st[i]+VOICE+T['V'][i]-0.2
            for k in range(6):add(fx,t0+k*0.3,chirp(),0.55)
        if c['fx']=='quest':add(fx,me-0.1,boing(),0.5)
        if c.get('censor') is not None:add(fx,st[i]+wordt(W,i,len(c['say'].split()))[c['censor']],bleep(),0.55)
        if c['fx']=='hearts':add(fx,me-0.1,chime(),0.45);add(fx,me+0.6,boing(),0.35)
        if c.get('zoom'):add(fx,st[i]+zoomt(T,i)-0.12,whoosh(0.18),0.6);add(fx,st[i]+zoomt(T,i),thump(),0.9)   # 확 당길 때 '휙-쿵'
    fx=fx/max(1e-6,np.abs(fx).max())*0.45;mix=vo+fx;mix=mix/max(1,np.abs(mix).max()/0.95)
    sf.write(W+'/audio.wav',mix[:int(T['total']*Rr)],Rr);print('audio',T['total'])
if __name__=='__main__':
    cmd,ep,W=sys.argv[1:4];W=os.path.abspath(W)
    if cmd=='voice':voice(ep,W,sys.argv[4])
    if cmd=='anim':anim(ep,W)
    if cmd=='compose':compose(ep,W,sys.argv[4])
    if cmd=='audio':audio(ep,W)
