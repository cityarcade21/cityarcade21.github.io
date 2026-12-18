# 세리나 EP.1 "내 불 마법" 쇼츠 화면 합치기: 초록 배경으로 찍은 인물 프레임 + 낮 거리 배경 + 불꽃 효과 + 제목·자막
# 실행: WORK=<작업폴더> FONTS=<글꼴폴더> python3 compose.py   (작업폴더에 bg1.png, anim2/a_0001.png…, 결과는 frames/f_0000.jpg…와 timeline.json)
import os,sys,random,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from multiprocessing import Pool
S=os.environ['WORK'];FT=os.environ.get('FONTS',S+'/font')+'/'
FB='/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf';FS='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
KB=FT+'bh.ttf';K9=FT+'nk9.ttf'
def key(fn):
    a=np.asarray(Image.open(fn).convert('RGB')).astype(np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2];m=np.maximum(r,b)
    al=np.clip(1-(g-m-30)/60,0,1)
    g2=np.minimum(g,m+10);out=np.dstack([r,g2,b,al*255]).astype(np.uint8)
    return Image.fromarray(out,'RGBA')
bg0=Image.open(f'{S}/bg1.png').convert('RGB').resize((1080,1920)).filter(ImageFilter.GaussianBlur(4))
def glow(base,pts):   # pts: (x,y,rx,ry,color,alpha)
    L=Image.new('RGB',base.size,(0,0,0));d=ImageDraw.Draw(L)
    for x,y,rx,ry,c,a in pts:d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=tuple(int(v*a) for v in c))
    L=L.filter(ImageFilter.GaussianBlur(10))
    A=np.asarray(base.convert('RGB')).astype(np.float32);B=np.asarray(L).astype(np.float32)
    return Image.fromarray(np.clip(A+B,0,255).astype(np.uint8)).convert('RGBA')
def firewall(im):
    pts=[]
    for i in range(46):
        x=random.uniform(-40,1120);h=random.uniform(110,260);y=1010
        for c,s,a in [((255,60,0),1.0,.9),((255,150,20),.7,.9),((255,235,160),.35,.9)]:
            pts.append((x,y-h*s*.5,38*s+10,h*s*.55,c,a))
    return glow(im,pts)
def meteors(im):
    L=Image.new('RGB',im.size,(0,0,0));d=ImageDraw.Draw(L)
    for (x,y,l) in [(180,180,260),(420,420,330),(760,140,280),(940,520,240),(600,760,200),(300,860,150)]:
        dx,dy=-.45,1;n=40
        for k in range(n):
            t=k/n;px=x+dx*l*(t-1);py=y+dy*l*(t-1);r=4+18*t
            c=(int(255*t),int(60+90*t*t),0)
            d.ellipse((px-r,py-r,px+r,py+r),fill=c)
        d.ellipse((x-40,y-40,x+40,y+40),fill=(255,120,0));d.ellipse((x-22,y-22,x+22,y+22),fill=(255,235,180))
    L=L.filter(ImageFilter.GaussianBlur(9))
    A=np.asarray(im.convert('RGB')).astype(np.float32);B=np.asarray(L).astype(np.float32)
    return Image.fromarray(np.clip(A+B*1.1,0,255).astype(np.uint8)).convert('RGBA')
def gt(im,xy,txt,f,fill,gc,anchor='mm',r=14,st=3):
    L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);d.text(xy,txt,font=f,fill=gc,anchor=anchor,stroke_width=st+8,stroke_fill=gc)
    L=L.filter(ImageFilter.GaussianBlur(r));im.alpha_composite(L);ImageDraw.Draw(im).text(xy,txt,font=f,fill=fill,anchor=anchor,stroke_width=st,stroke_fill=(30,6,0))

def hands(fn,s,ox,oy,sides):
    a=np.asarray(Image.open(f'{S}/{fn}').convert('RGB').resize(s.size)).astype(int)
    m=(a[...,0]>=250)&(a[...,1]>190)&(a[...,1]<216)&(a[...,2]>105)&(a[...,2]<135);ys,xs=np.nonzero(m);out=[]
    for sd in sides:
        h=(xs<s.size[0]//2) if sd=='L' else (xs>=s.size[0]//2)
        if h.sum()>30: out.append((xs[h].mean()+ox,ys[h].mean()+oy))
    return out
def handglow(im,hs):
    pts=[]
    for cx,cy in hs: pts+=[(cx,cy,95,95,(255,70,0),.8),(cx,cy-20,55,75,(255,150,30),.9),(cx,cy,26,26,(255,240,190),1)]
    return glow(im,pts) if pts else im
def swoosh(im,p0,p1,p2,n=3,col=(255,200,120)):
    L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L)
    for k in range(n):
        off=(k-(n-1)/2)*26
        prev=None
        for i in range(41):
            t=i/40;x=(1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0];y=(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]+off
            if prev: d.line([prev,(x,y)],fill=col+(int(40+200*t),),width=int(2+12*t))
            prev=(x,y)
    L=L.filter(ImageFilter.GaussianBlur(2.5));im.alpha_composite(L)
def ringfire(im,cx,cy,rx,ry,front):
    pts=[]
    for i in range(70):
        a=i/70*2*math.pi;y=cy+ry*math.sin(a)
        if (math.sin(a)>0)!=front: continue
        x=cx+rx*math.cos(a);h=random.uniform(90,170)*(.55 if front else .9)
        for c,sc,al in [((255,60,0),1,.85),((255,150,20),.65,.9),((255,235,160),.3,.9)]: pts.append((x,y-h*sc*.5,26*sc+8,h*sc*.55,c,al))
    return glow(im,pts)
def subtitle(im,ko,en):
    f=ImageFont.truetype(K9,64);y=1235;d=ImageDraw.Draw(im)
    for ln in ko:
        d.text((540,y),ln,font=f,fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0));y+=84
    d.text((540,y+4),en,font=ImageFont.truetype(FS,34),fill=(255,214,170),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
def header(im,ko,en):
    top=Image.new('RGBA',(1080,600),(20,6,10,0));g=Image.linear_gradient('L').rotate(180).resize((1080,600));top.putalpha(Image.eval(g,lambda v:int(v*.5)));im.alpha_composite(top)
    d=ImageDraw.Draw(im);d.text((540,235),'SERENA  ·  EP.1',font=ImageFont.truetype(FS,34),fill=(255,226,200),anchor='mm')
    gt(im,(540,330),ko,ImageFont.truetype(KB,110),(255,246,230),(255,80,10,255),r=16,st=3)
    ImageDraw.Draw(im).text((540,420),en,font=ImageFont.truetype(FS,38),fill=(255,236,215),anchor='mm',stroke_width=3,stroke_fill=(40,10,0))
FPS=24
SC=[dict(d=3.4,m0=0.6,sc=1.18,oy=170,ko='세리나의 불 마법',en='MY FIRE MAGIC',sub=["안녕, 난 세리나.","내 불 마법 세 가지를 보여 줄게."],sen="Hi, I'm Serena. Three fire spells, coming up.",sides=''),
    dict(d=2.9,m0=0.25,sc=1.18,oy=170,ko='화염 벽',en='FIRE WALL',sub=["첫 번째, 화염 벽!","두 손을 뻗으면 아무도 못 지나가."],sen="One: Fire Wall. Nobody gets past.",sides='LR'),
    dict(d=2.6,m0=0.25,sc=1.18,oy=170,ko='유성우',en='METEOR SHOWER',sub=["두 번째, 유성우!","손을 들면 하늘에서 불덩이가 쏟아져."],sen="Two: Meteor Shower. Look up.",sides='L'),
    dict(d=3.3,m0=0.25,sc=1.0,oy=230,ko='화염 고리',en='RING OF FIRE',sub=["세 번째, 화염 고리!","가까이 오면 전부 밀려나."],sen="Three: Ring of Fire. Step back.",sides='LR')]
MD=0.5
t0=0;TL=[]
for i,c in enumerate(SC):c['start']=t0;t0+=c['d']
TOTAL=t0
def firewall_t(im,f,seed):
    rnd=random.Random(seed);pts=[]
    for k in range(46):
        r0=random.Random(k);x=r0.uniform(-40,1120);h=r0.uniform(110,260)*f*(0.8+0.4*rnd.random());y=1010
        for c,s,a in [((255,60,0),1.0,.9),((255,150,20),.7,.9),((255,235,160),.35,.9)]: pts.append((x,y-h*s*.5,(38*s+10)*max(f,.3),h*s*.55+1,c,a*min(1,f*1.5)))
    return glow(im,pts)
MET=[(250,560,0.0),(820,460,0.2),(480,780,0.38),(960,820,0.55),(150,900,0.7),(700,640,0.85),(380,520,1.0),(900,600,1.15)]
def meteors_t(im,tt):
    L=Image.new('RGB',im.size,(0,0,0));d=ImageDraw.Draw(L);booms=[]
    for (x,y,dl) in MET:
        u=(tt-dl)/0.45
        if u<0: continue
        if u>1:
            b=min(1,(u-1)*3);
            if b<1: booms.append((x,y,1-b))
            continue
        hx=x+0.45*700*(1-u);hy=y-700*(1-u)   # 위에서 비스듬히 떨어짐
        l=430
        for k in range(50):
            t=k/50;px=hx+0.45*l*(1-t);py=hy-l*(1-t);r=6+30*t
            d.ellipse((px-r,py-r,px+r,py+r),fill=(int(255*t),int(60+90*t*t),0))
        d.ellipse((hx-62,hy-62,hx+62,hy+62),fill=(255,90,0));d.ellipse((hx-34,hy-34,hx+34,hy+34),fill=(255,230,160))
    for (bx,by,a) in booms:
        r=70+150*(1-a);d.ellipse((bx-r,by-r*.5,bx+r,by+r*.5),fill=(int(255*a),int(110*a),0))
    L=L.filter(ImageFilter.GaussianBlur(9))
    A=np.asarray(im.convert('RGB')).astype(np.float32);B=np.asarray(L).astype(np.float32)
    return Image.fromarray(np.clip(A*(1-0.25*(B.max(axis=2,keepdims=True)/255))+B*1.4,0,255).astype(np.uint8)).convert('RGBA')
def ring_t(im,cx,cy,rx,ry,front,f,seed):
    rnd=random.Random(seed);pts=[]
    for i in range(70):
        a=i/70*2*math.pi;y=cy+ry*math.sin(a)
        if (math.sin(a)>0)!=front: continue
        if i/70>f*1.02: continue   # 한 바퀴 돌며 번짐
        x=cx+rx*math.cos(a);h=random.Random(i).uniform(90,170)*(.55 if front else .9)*(0.8+0.4*rnd.random())
        for c,sc,al in [((255,60,0),1,.85),((255,150,20),.65,.9),((255,235,160),.3,.9)]: pts.append((x,y-h*sc*.5,26*sc+8,h*sc*.55,c,al))
    return glow(im,pts) if pts else im
KEYC={}
def frame(n):
    T=n/FPS;i=max(k for k,c in enumerate(SC) if c['start']<=T+1e-9);c=SC[i];t=T-c['start'];s=i+1
    p=max(0,min(12,int(round((t-c['m0'])/MD*12))))
    fn=f'anim2/a_{n+1:04d}.png'
    sp=key(f'{S}/{fn}');W0=int(1080*c['sc']);sp=sp.resize((W0,int(1920*c['sc'])));ox=(1080-W0)//2;oy=c['oy']
    me=c['m0']+MD;f=max(0,min(1,(t-me+0.15)/0.45))
    im=bg0.convert('RGBA')
    if s==2 and f>0: im=firewall_t(im,f,n)
    if s==3: im=meteors_t(im,t-me+0.1)
    if s==4 and f>0: im=ring_t(im,540,1150,470,150,False,f,n)
    im.alpha_composite(sp,(ox,oy))
    if s==4 and f>0: im=ring_t(im,540,1150,470,150,True,f,n+999)
    hs=hands(fn,sp,ox,oy,c['sides']) if c['sides'] and p>=8 else []
    if hs:
        fl=0.85+0.3*random.Random(n).random();pts=[]
        for cx,cy in hs: pts+=[(cx,cy,95*fl,95*fl,(255,70,0),.8),(cx,cy-20,55*fl,75*fl,(255,150,30),.9),(cx,cy,26,26,(255,240,190),1)]
        im=glow(im,pts)
    # 동작 선: 움직이는 동안만
    sw=max(0,min(1,(t-c['m0'])/0.15))*max(0,min(1,(me+0.35-t)/0.3))
    if sw>0 and s>1:
        hs2=hands(f"anim2/a_{int(round((c['start']+c['d'])*FPS)):04d}.png",sp,ox,oy,c['sides'])
        L=Image.new('RGBA',im.size,(0,0,0,0))
        if s==2:
            for (hx,hy) in hs2: sx=540+(-230 if hx<540 else 230);swoosh(L,(sx,hy+120),((sx+hx)/2,hy+150),(hx+(-40 if hx<540 else 40),hy+10))
        if s==3:
            for (hx,hy) in hs2: swoosh(L,(hx-60,hy+520),(hx-170,hy+260),(hx-60,hy+40))
        if s==4:
            for (hx,hy) in hs2: sx=540+(-170 if hx<540 else 170);swoosh(L,(sx,hy-330),(sx+(-260 if hx<540 else 260),hy-260),(hx,hy-60))
        a=np.asarray(L).copy();a[...,3]=(a[...,3]*sw).astype(np.uint8);im.alpha_composite(Image.fromarray(a))
    header(im,c['ko'],c['en'])
    if t>=0.15: subtitle(im,c['sub'],c['sen'])
    if s==4 and t>c['d']-1.2: ImageDraw.Draw(im).text((540,1470),'cityarcade21.github.io',font=ImageFont.truetype(FS,44),fill=(255,236,215),anchor='mm',stroke_width=4,stroke_fill=(40,10,0))
    # 천천히 확대
    z=1+0.035*t/c['d'];w,h=int(1080/z),int(1920/z);im=im.crop(((1080-w)//2,(1920-h)//2,(1080-w)//2+w,(1920-h)//2+h)).resize((1080,1920),Image.BICUBIC)
    # 장면 바뀔 때 주황 번쩍
    if i>0 and t<3/FPS:
        a=0.55*(1-t*FPS/3);ov=Image.new('RGBA',im.size,(255,150,60,int(255*a)));im.alpha_composite(ov)
    im.convert('RGB').save(f'{S}/frames/f_{n:04d}.jpg',quality=90)
    return n
if __name__=='__main__':
    N=int(round(TOTAL*FPS));print('frames',N,'sec',TOTAL)
    with Pool(os.cpu_count()) as P: P.map(frame,range(N),chunksize=4)
    import json;json.dump({'starts':[c['start'] for c in SC],'m0':[c['m0'] for c in SC],'total':TOTAL},open(S+'/timeline.json','w'))
