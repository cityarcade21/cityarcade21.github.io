# 9명 소개 쇼츠(34초, 2026-12-12 개인쇼츠2 사용자 선택 A "블랙레이가 사회" + "얼굴 크게 나오게")
# 블랙레이가 한 명씩 불러내 한 줄로 소개·놀림(목소리 = 블랙레이 게임 목소리 am_puck+am_fenrir 반반 1.08), 마지막 자기 차례에서 자랑
# 화면: 처음·끝은 블랙레이가 크게 말함(입 움직임), 가운데 8명은 얼굴 크게(가슴 위) + 오른쪽 위 원 안에 말하는 블랙레이 + 큰 이름 + 자막
# 실행 순서(run.sh): voice → anim → gallery 촬영(블랙레이 큰 화면·작은 원·인물별 사진 2장) → compose → audio
import json,math,os,sys,random
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(HERE+'/../../..');MH=R+'/tools/characters/makehuman'
sys.path.insert(0,HERE+'/../blackred_ep1');import blackred as BR   # 자세(PO)·팔 뼈(CH)·쉬는 팔(REST) 그대로 씀
# 사람: id, 모델 파일, 이름(한·영), 카드 소개, 색, 웃음 자세(B, 팔은 어깨 아래만), 고개, 대사, 자막, 도시
SEG=[
 dict(id='blackred',file='blackred_talk.json',ko='블랙레이',en='',col=(225,30,45),city='manhattan',po='cross',
      say="Nine characters. Thirty-four seconds. Try to keep up.",sub=['캐릭터 아홉 명. 34초.','따라올 수 있으면 따라와.']),
 dict(id='jack',file='jack_game.json',ko='잭',en='JACK',tag='Knows every shortcut',col=(40,150,255),city='seoul',po='cross',head=[0,-6,6],
      say="Jack. Knows every shortcut. Still late.",sub=['잭. 지름길은 다 알아.','근데 맨날 지각.']),
 dict(id='kay',file='hero_game.json',ko='케이',en='KAY',tag='Loves the open road',col=(255,90,150),city='honolulu',po='hips',head=[0,8,-7],
      say="Kay. Amazing driver. Won't give me her number.",sub=['케이. 운전 끝내줘.','근데 번호는 안 줘.']),
 dict(id='pixie',file='pixie_game.json',ko='픽시',en='PIXIE',tag='Small but trouble',col=(185,110,255),city='lille',po='hips',head=[0,-8,10],
      say="Pixie. Tiny. Pure chaos. Hide your snacks.",sub=['픽시. 작아. 완전 사고뭉치.','간식 숨겨.']),
 dict(id='navis',file='navis_game.json',ko='네이비스',en='NAVIS',tag='Half machine',col=(60,120,230),city='geneva',po='cross',head=[3,6,0],
      say="Navis. Half machine. Don't ask which half.",sub=['네이비스. 반은 기계야.','어느 쪽 반인지는 묻지 마.']),
 dict(id='deepdark',file='deepdark_game.json',ko='딥다크',en='DEEPDARK',tag='Nyx is watching',col=(140,70,220),city='lofoten',po=None,head=[-6,-10,4],
      say="Deepdark. A witch. Her cat watches me shower.",sub=['딥다크. 마녀야.','고양이가 나 샤워하는 것까지 봐.']),
 dict(id='ember',file='ember_game.json',ko='세리나',en='SERENA',tag='Fire in her hands',col=(255,120,20),city='bangkok',po='cross',head=[0,8,6],
      say="Serena. Fire in her hands. Hot. Literally.",sub=['세리나. 손에서 불이 나.','뜨거워. 말 그대로.']),
 dict(id='oak',file='oak_game.json',ko='오크',en='OAK',tag='Grows on you',col=(90,180,60),city='kathmandu',po='hips',head=[5,0,8],
      say="Oak. He's a tree. He grows on you. Slowly.",sub=['오크. 나무야.','정들어. 아주 천천히.']),
 dict(id='bess',file='hero_game.json',ko='베스',en='BESS',tag='Royalty at the wheel',col=(240,185,60),city='paris',po='hips',head=[-6,-6,-5],
      say="Bess. A real princess. Bow, peasant.",sub=['베스. 진짜 공주님.','절해, 평민.']),
 dict(id='blackred',file='blackred_talk.json',ko='블랙레이',en='',col=(225,30,45),city='manhattan',po='me',
      say="And me. Saved the best for last. Obviously.",sub=['그리고 나.','제일 좋은 건 마지막에. 당연하지.']),
]
NS=len(SEG);FPS=24;VOICE=0.15;TOTAL=34.0;MOUTH=0.38;MD=0.45
FONT_K9,FONT_KB='nk9.ttf','bh.ttf';FS='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
EYE={}   # 모델별 눈 높이(땅 기준 m): 얼굴을 화면 같은 자리에 두려고
def eye_y(d):
    mn=1e9;E=None
    for m in d['meshes']:
        p=np.array(m['pos'],float).reshape(-1,3);mn=min(mn,p[:,1].min())
        if m['name']=='eyes':E=p
    return (E[:,1].mean()-mn)*0.1+0.01
PH=0.66;EYE_PX=700   # 얼굴 크게: 화면 세로가 0.66m(머리~가슴), 눈은 위에서 700px
def por_cam(ey):d=PH/(2*math.tan(math.radians(12)));return dict(d=round(d,3),ty=round(ey-(960-EYE_PX)/1920*PH,3))
def cam_cam(ey):return dict(d=0.95,ty=round(ey-0.035,3))   # 오른쪽 위 원(정사각)
def mdir(s,W):return W+'/model' if s['file']=='blackred_talk.json' else f"{R}/chars/{s['id']}"
def tl(W):return json.load(open(W+'/tl.json'))
def sc_at(T,n):st=T['st'];return max(k for k in range(NS) if st[k]<=n/FPS+1e-9)
def punch(T,i):return VOICE+T['V'][i]*0.55   # 웃음 포인트(대사 뒤쪽 절반 시작): 자세 바꾸고 확 당김
# ---- 목소리 ----
def voice(W,M):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    os.makedirs(W+'/voice',exist_ok=True);k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');vs=k.get_voice_style('am_puck')*.5+k.get_voice_style('am_fenrir')*.5;V=[]
    for i,s in enumerate(SEG):
        a,sr=k.create(s['say'],voice=vs,speed=1.08,lang='en-us');sf.write(f'{W}/voice/v{i}.wav',a,sr);V.append(round(len(a)/sr,3))
    pad=(TOTAL-sum(VOICE+v for v in V))/NS;D=[round(VOICE+v+pad,3) for v in V];D[-1]=round(TOTAL-sum(D[:-1]),3)
    st=[round(sum(D[:i]),3) for i in range(NS)];json.dump(dict(D=D,V=V,st=st,total=TOTAL,pad=round(pad,3)),open(W+'/tl.json','w'));print('pad',round(pad,2),D)
# ---- 장면 목록(gallery 촬영용) ----
def anim(W):
    import soundfile as sf
    T=tl(W);N=int(round(TOTAL*FPS));st=T['st']
    skill=json.load(open(MH+'/ember/skill_pose.json'))[0]['o']['post'];head=skill.split("aim('upperarm_l'")[0]
    GREEN="__S.sc.background=new __S.T.Color(0x00ff00);__S.sc.fog=null;__S.floor.visible=false;if(__S.blob)__S.blob.visible=false;__S.g2.updateWorldMatrix(true,true);"
    def arms(tg):return ''.join(f"aim('{b}','{BR.CH[b]}',{json.dumps(BR.nz(tg[b]))});" for b in BR.CH)
    env=[]
    for i in range(NS):
        v,sr=sf.read(f'{W}/voice/v{i}.wav');w=int(sr/FPS);r=np.array([np.sqrt((v[k*w:(k+1)*w]**2).mean()) for k in range(len(v)//w)]);env.append(np.clip(r/np.percentile(r,95),0,1.15))
    mo=[]
    for n in range(N):
        i=sc_at(T,n);k=int(round((n/FPS-st[i]-VOICE)*FPS));mo.append(float(env[i][k]) if 0<=k<len(env[i]) else 0)
    mo=np.clip(np.convolve(mo,[0.2,0.6,0.2],'same'),0,1)**0.8*MOUTH
    ey={}
    for s in SEG:
        k=s['file']+s['id']
        if k not in ey:ey[k]=eye_y(json.load(open(mdir(s,W)+'/'+s['file'])))
    json.dump({k:round(v,3) for k,v in ey.items()},open(W+'/eyes.json','w'))
    br=ey['blackred_talk.jsonblackred'];full=[];cam=[];fmap={};cmap={}
    for n in range(N):
        i=sc_at(T,n);s=SEG[i];t=n/FPS-st[i];f={**BR.FX['smile'],'mouth-open':round(float(mo[n]),3)}
        hd=[2*math.sin(n/FPS*2.1),5*math.sin(n/FPS*1.3),3*math.sin(n/FPS*1.7)]   # 말할 때 고개를 조금씩
        if i in (0,NS-1):   # 블랙레이 크게
            e=max(0,min(1,(t-0.25)/MD));e=e*e*(3-2*e);B=BR.full(s['po']);A=BR.full(SEG[i-1]['po']) if i>0 else BR.REST
            if i==NS-1:A=BR.REST
            tg={b:[A[b][k]*(1-e)+B[b][k]*e for k in range(3)] for b in BR.CH};hh=('thumb','thumb') if s['po']=='me' and e>0.5 else (('fist','fist') if s['po']=='cross' and e>0.5 else ('relax','relax'))
            fmap[n]=len(full);full.append({'P':{'head':hd,'face':f},'mood':'day','o':dict(**por_cam(br),yaw=0,post=head+arms(tg)+GREEN,hl=hh[0],hr=hh[1])})
        else:   # 원 안 블랙레이(팔은 쉬는 자세)
            cmap[n]=len(cam);cam.append({'P':{'head':hd,'face':f},'mood':'day','o':dict(**cam_cam(br),yaw=-12,post=head+arms(BR.REST)+GREEN)})
    json.dump(full,open(W+'/full.json','w'));json.dump(cam,open(W+'/cam.json','w'));json.dump(dict(f=fmap,c=cmap),open(W+'/map.json','w'))
    # 인물 사진 2장: A 쉬는 자세(몸 조금 돌림) / B 웃음 포인트 자세(팔짱·허리에 손 + 고개 기울임)
    for i,s in enumerate(SEG[1:-1],1):
        c=por_cam(ey[s['file']+s['id']]);A=arms(BR.REST);Bp=arms(BR.full(s['po'])) if s['po'] else A
        hb=('fist','fist') if s['po']=='cross' else (('fist','fist') if s['po']=='hips' else ('relax','relax'))
        json.dump([{'P':{'head':[0,0,0]},'mood':'day','o':dict(**c,yaw=10,post=head+A+GREEN)},
                   {'P':{'head':s.get('head',[0,0,0])},'mood':'day','o':dict(**c,yaw=-8,post=head+Bp+GREEN,hl=hb[0],hr=hb[1])}],open(f'{W}/por_{i}.json','w'))
    print('frames',N,'full',len(full),'cam',len(cam))
# ---- 합치기 ----
def compose(W,FT):
    from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
    from multiprocessing import Pool
    T=tl(W);N=int(round(TOTAL*FPS));st=T['st'];MP=json.load(open(W+'/map.json'));os.makedirs(W+'/frames',exist_ok=True)
    K9,KB=FT+'/'+FONT_K9,FT+'/'+FONT_KB
    def key(im):
        a=np.asarray(im.convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2];m=np.maximum(r,b)
        al=np.clip(1-(g-m-30)/60,0,1);g2=np.minimum(g,m+10);return Image.fromarray(np.dstack([r,g2,b,al*255]).astype(np.uint8),'RGBA')
    BG={c:Image.open(f'{W}/bg_{c}.png').convert('RGB').resize((1080,1920)).filter(ImageFilter.GaussianBlur(6)) for c in set(s['city'] for s in SEG)}
    POR={i:[key(Image.open(f'{W}/sg/p{i}_{k+1:04d}.png')) for k in range(2)] for i in range(1,NS-1)}
    mask=Image.new('L',(300,300),0);ImageDraw.Draw(mask).ellipse((0,0,299,299),fill=255)
    def gt(im,xy,txt,f,fill,gc,r=16,st_=3):
        L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);d.text(xy,txt,font=f,fill=gc,anchor='mm',stroke_width=st_+10,stroke_fill=gc)
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(r)));ImageDraw.Draw(im).text(xy,txt,font=f,fill=fill,anchor='mm',stroke_width=st_,stroke_fill=(5,10,30))
    def zoomc(im,z,cx,cy):
        w,h=int(1080/z),int(1920/z);x0=int(min(max(cx-w/2,0),1080-w));y0=int(min(max(cy-h/2,0),1920-h));return im.crop((x0,y0,x0+w,y0+h)).resize((1080,1920),Image.BICUBIC)
    def frame(n):
        i=sc_at(T,n);s=SEG[i];t=n/FPS-st[i];col=s['col'];pt=punch(T,i)
        bg=BG[s['city']];A=np.asarray(bg).astype(np.float32)*0.78+np.array(col)*0.08;im=Image.fromarray(np.clip(A,0,255).astype(np.uint8)).convert('RGBA')
        if i in (0,NS-1):sp=key(Image.open(f"{W}/sg/f_{MP['f'][str(n)]+1:04d}.png"))
        else:sp=POR[i][1 if t>=pt else 0]
        im.alpha_composite(sp)
        z=1+0.04*t/T['D'][i]
        if t>=pt and i not in (0,): q=min(1,(t-pt)/0.1);z*=1+0.18*q   # 웃음 포인트에서 얼굴로 확
        im=zoomc(im,z,540,EYE_PX)
        if i==NS-1 and t>=pt:   # 마지막: 반짝이
            L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L)
            for k in range(16):
                r0=random.Random(k);x=r0.uniform(80,1000);y=r0.uniform(300,1150)
                if 300<x<780 and 380<y<1100:continue
                a=max(0,math.sin(((t-pt)*1.8+r0.random())*2*math.pi));q=10+30*a
                d.polygon([(x,y-q),(x+q*.25,y-q*.25),(x+q,y),(x+q*.25,y+q*.25),(x,y+q),(x-q*.25,y+q*.25),(x-q,y),(x-q*.25,y-q*.25)],fill=(255,235,160,int(235*a)))
            im.alpha_composite(L)
        # 위쪽 어둡게 + 순서 + 머리말
        top=Image.new('RGBA',(1080,560),(5,8,20,0));g=Image.linear_gradient('L').rotate(180).resize((1080,560));top.putalpha(Image.eval(g,lambda v:int(v*.55)));im.alpha_composite(top)
        bot=Image.new('RGBA',(1080,820),(5,8,20,0));g=Image.linear_gradient('L').resize((1080,820));bot.putalpha(Image.eval(g,lambda v:int(v*.78)));im.alpha_composite(bot,(0,1100))
        d=ImageDraw.Draw(im);d.text((540,232),'블랙레이가 소개하는 9명',font=ImageFont.truetype(K9,38),fill=(235,240,255),anchor='mm',stroke_width=3,stroke_fill=(5,8,20))
        if 0<i:
            d.rounded_rectangle((60,285,215,355),radius=34,fill=col+(255,));d.text((137,320),f'{i} / 9',font=ImageFont.truetype(FS,40),fill=(255,255,255),anchor='mm')
        if 0<i<NS-1:   # 원 안 블랙레이
            c=key(Image.open(f"{W}/sg/c_{MP['c'][str(n)]+1:04d}.png")).resize((300,300));cb=Image.new('RGBA',(300,300),(30,30,40,255));cb.alpha_composite(c)
            ring=Image.new('RGBA',(320,320),(0,0,0,0));ImageDraw.Draw(ring).ellipse((0,0,319,319),fill=(225,30,45,255));ring.paste(cb,(10,10),mask);im.alpha_composite(ring,(730,270))
            d=ImageDraw.Draw(im);d.rounded_rectangle((770,575,1010,625),radius=24,fill=(225,30,45,255));d.text((890,600),'블랙레이',font=ImageFont.truetype(K9,32),fill=(255,255,255),anchor='mm')
        # 이름(쾅 하고 들어옴)
        a=min(1,t/0.14);sz=int((210 if len(s['ko'])<=2 else 170 if len(s['ko'])<=3 else 140)*(1+0.6*(1-a)))
        gt(im,(540,1290),s['ko'],ImageFont.truetype(KB,sz),(255,255,255),col+(255,),r=20)
        if s.get('tag'):ImageDraw.Draw(im).text((540,1420),s['en']+'  ·  '+s['tag'].upper(),font=ImageFont.truetype(FS,34),fill=col,anchor='mm',stroke_width=3,stroke_fill=(5,8,20))
        if t>=0.12:
            y=1530;d=ImageDraw.Draw(im)
            for ln in s['sub']:d.text((540,y),ln,font=ImageFont.truetype(K9,62),fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0));y+=82
            d.text((540,y+2),s['say'],font=ImageFont.truetype(FS,32),fill=(200,225,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
        if i==NS-1 and t>T['D'][i]-1.7:ImageDraw.Draw(im).text((540,1830),'cityarcade21.github.io',font=ImageFont.truetype(FS,44),fill=(235,242,255),anchor='mm',stroke_width=4,stroke_fill=(5,10,30))
        if t<3/FPS:im.alpha_composite(Image.new('RGBA',im.size,col+(int(255*0.5*(1-t*FPS/3)),)))
        im.convert('RGB').save(f'{W}/frames/f_{n:04d}.jpg',quality=90);return n
    global _F;_F=frame
    with Pool(os.cpu_count()) as P:P.map(_call,range(N),chunksize=4)
    print('frames',N)
def _call(n):return _F(n)
# ---- 소리 ----
def audio(W):
    import soundfile as sf
    from scipy.signal import lfilter
    T=tl(W);Rr=44100;N=int(TOTAL*Rr)+Rr;vo=np.zeros(N);fx=np.zeros(N);rng=np.random.default_rng(5);st=T['st']
    lpf=lambda x,a:lfilter([a],[1,a-1],x)
    def add(buf,t,x,g=1):i=int(t*Rr);x=x[:max(0,N-i)];buf[i:i+len(x)]+=x*g
    def whoosh(d=0.3):n=int(d*Rr);t=np.arange(n)/Rr;x=rng.standard_normal(n);hi=x-lpf(x,0.02);return lpf(hi,0.25)*np.sin(np.pi*t/d)**2*0.9
    def thump():n=int(0.3*Rr);t=np.arange(n)/Rr;return np.sin(2*np.pi*(110-60*t)*t)*np.exp(-t*18)+lpf(rng.standard_normal(n),0.1)*np.exp(-t*30)
    def chime():
        out=np.zeros(int(1.2*Rr))
        for k,fq in enumerate([1568,2093,2637]):n=int(0.8*Rr);t=np.arange(n)/Rr;out[int(k*0.12*Rr):int(k*0.12*Rr)+n]+=np.sin(2*np.pi*fq*t)*np.exp(-t*5)*0.25
        return out
    for i,s in enumerate(SEG):
        v,sr=sf.read(f'{W}/voice/v{i}.wav');v=v.mean(1) if v.ndim>1 else v;v=np.interp(np.arange(int(len(v)*Rr/sr))/Rr*sr,np.arange(len(v)),v)
        add(vo,st[i]+VOICE,v/np.abs(v).max()*0.85)
        add(fx,st[i]-0.12 if i else 0,whoosh(),0.6);add(fx,st[i]+0.05,thump(),0.5)   # 넘어갈 때 휙 + 이름 쾅
        if i>0:add(fx,st[i]+punch(T,i)-0.08,whoosh(0.15),0.4);add(fx,st[i]+punch(T,i),thump(),0.75)   # 웃음 포인트 확 당김
        if i==NS-1:add(fx,st[i]+punch(T,i),chime(),0.6)
    fx=fx/max(1e-6,np.abs(fx).max())*0.42;mix=vo+fx;mix=mix/max(1,np.abs(mix).max()/0.95)
    sf.write(W+'/audio.wav',mix[:int(TOTAL*Rr)],Rr);print('audio',TOTAL)
if __name__=='__main__':
    cmd,W=sys.argv[1],os.path.abspath(sys.argv[2])
    if cmd=='voice':voice(W,sys.argv[3])
    if cmd=='anim':anim(W)
    if cmd=='compose':compose(W,sys.argv[3])
    if cmd=='audio':audio(W)
    if cmd=='mdir':print(' '.join(f"{i}:{mdir(s,W)}:{s['file']}" for i,s in enumerate(SEG) if 0<i<NS-1))
