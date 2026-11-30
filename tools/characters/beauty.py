# 두 주인공의 피부·얼굴·옷 그림을 다듬는다
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
W0='rb/web/';OUT='game/crew/'
def load(f):return np.asarray(Image.open(W0+f).convert('RGB')).astype(np.float32)/255
def save(A,name,q=90):
    im=Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8));im.save(OUT+name,quality=q);im.save(W0+name,quality=q);return im
def blur(A,r):return np.asarray(Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
def soft(mask,r):return np.asarray(Image.fromarray((np.clip(mask,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
def skinmask(A):
    R,G,B=A[...,0],A[...,1],A[...,2];lum=A.mean(2);gr=G/(R+1e-4);br=B/(R+1e-4)
    m=(R>G)&(G>B*.98)&(gr>.42)&(gr<.88)&(br>.3)&(br<.84)&(lum>.18)&((R-B)>.06)
    m=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(2))
    return np.asarray(m).astype(np.float32)/255
def tone(A,w,pale,st,gamma=.8,gain=.9):
    lum=A.mean(2);ref=np.median(lum[w>.3]);sh=np.clip(lum/ref,0,1.6)**gamma
    tgt=np.clip(np.array(pale)[None,None,:]*(gain*sh[...,None]),0,1);ww=(w*st)[...,None];return A*(1-ww)+tgt*ww
def ell(d,k,cx,cy,rx,ry,fill=255):d.ellipse([(cx-rx)*k,(cy-ry)*k,(cx+rx)*k,(cy+ry)*k],fill=fill)
def face(src,dst,P,female):
    A=load(src);H,W,_=A.shape;k=W/500;lum=A.mean(2);R,G=A[...,0],A[...,1];gr=G/(R+1e-4)
    yy,xx=np.mgrid[0:H,0:W];yy=yy/H;xx=xx/W
    mk=Image.new('L',(W,H),0);d=ImageDraw.Draw(mk)
    ell(d,k,P['cx'],P['cy'],P['rx'],P['ry'])
    for ex in P['ears']:ell(d,k,ex,P['eary'],22,36)
    d.polygon([(x*k,y*k) for x,y in P['neck']],fill=255)
    m=soft(np.asarray(mk)/255.,4*k/2)*(lum>.1)
    feat=np.clip((.36-lum)/.14,0,1)                          # 눈·눈썹·콧구멍 같은 어두운 부분
    lipzone=((yy>P['lipy'][0])&(yy<P['lipy'][1])&(np.abs(xx-P['cx']/500)<.07))
    lips=soft(np.clip((.68-gr)/.08,0,1)*np.clip((R-.3)/.2,0,1)*lipzone,1.5)
    # 1) 피부 결 정리: 큰 명암은 두고 잔주름과 얼룩만 줄인다
    low=blur(A,5*k/2);hi=A-low;sm=low+hi*(.8 if female else .85)
    wsm=(m*(1-feat)*(1-lips*.8))[...,None];A=A*(1-wsm)+sm*wsm
    # 2) 피부 톤
    A=tone(A,m*(1-feat)*(1-.8*lips),P['pale'],P['st'])
    if female:
        # 3) 볼 터치
        bm=Image.new('L',(W,H),0);bd=ImageDraw.Draw(bm)
        for bx in P['cheeks']:ell(bd,k,bx,P['cheeky'],30,20,150)
        b=soft(np.asarray(bm)/255.,12*k/2)[...,None];A=A*(1-b*.5)+np.array([1.0,.62,.64])[None,None,:]*A.mean(2,keepdims=True)*1.25*(b*.5)
        # 4) 입술
        A=A*(1-lips[...,None]*.6)+np.array([.86,.33,.4])[None,None,:]*np.clip(lum/.5,.6,1.3)[...,None]*lips[...,None]*.6
        # 5) 눈화장: 눈구멍의 실제 윗선을 찾아 그 위에 아이라인을 긋고, 옅은 음영과 눈썹을 더한다
        A0=load(src);l0=A0.mean(2);hole=(A0[...,0]>A0[...,1]*1.35)&(l0<.5)&(l0>.12)&(yy>.262)&(yy<.3)
        import os;LSH=float(os.environ.get('LSH','4.8'))
        line=np.zeros((H,W),np.float32);low_=np.zeros((H,W),np.float32);shadow=np.zeros((H,W),np.float32)
        for (x0,x1,outer) in ((198,238,-1),(261,302,1)):
            cols=[c for c in range(int(x0*k),int(x1*k)) if hole[:,c].any()]
            if not cols:continue
            ca,cb=cols[0],cols[-1];n=cb-ca
            for c in cols:
                ys=np.where(hole[:,c])[0];top,bot=ys.min(),ys.max();u=(c-ca)/n if outer>0 else (cb-c)/n     # u: 0 안쪽 → 1 바깥쪽
                th=(.8+1.5*u**1.2)*k
                if u>.12:line[max(0,int(top+LSH*k-th)):int(top+(LSH+.6)*k),c]=min(1,(u-.12)*5)
                if u>.45:low_[int(bot):int(bot+.9*k),c]=(u-.45)*1.6
                shadow[max(0,int(top-4*k)):int(top+LSH*k),c]=.5+.5*u
            ce=cb if outer>0 else ca;ys=np.where(hole[:,ce])[0];ty=ys.min()                                     # 바깥쪽 꼬리
            wm=Image.new('L',(W,H),0);ty+=LSH*k;ImageDraw.Draw(wm).polygon([(ce-outer*1*k,ty-2.0*k),(ce+outer*4.6*k,ty-2.6*k),(ce-outer*1*k,ty+.6*k)],fill=255)
            pass   # 꼬리는 눈꼬리 쪽 그림이 접혀 있어 갈고리처럼 보여서 뺐다
        # 아이라인과 눈두덩 음영은 요청으로 뺐다 (눈썹만 짙게)
        gb=blur(A0,4*k/2).mean(2);brow=np.clip((gb-l0-.012)/.05,0,1)*((yy>.228)&(yy<.262)&(xx>.38)&(xx<.63)&(np.abs(xx-.504)>.03))
        bw=soft(brow,1.0*k/2)[...,None];A=A*(1-bw*.7)+np.array([.4,.29,.2])*bw*.7
    # 6) 눈: 흰자는 희게, 홍채는 진하고 또렷하게, 큰 동공과 반짝임 (어디를 보는지 읽히도록)
    ex,ey,ir=P['iris'];gy,gx=np.mgrid[0:H,0:W];dx=(gx-ex*k)/k;dy=(gy-ey*k)/k;r=np.hypot(dx,dy);ang=np.arctan2(dy,dx)
    ws=np.clip((21-r)/3,0,1)[...,None];scl=np.array([.96,.95,.94])[None,None,:]*(1-.3*np.clip(r/21,0,1)**2)[...,None];A=A*(1-ws)+scl*ws
    u=np.clip(r/ir,0,1);inner=np.array(P['iriscol'][0]);outer=np.array(P['iriscol'][1])
    col=inner[None,None,:]*(1-u**1.4)[...,None]+outer[None,None,:]*(u**1.4)[...,None];col=col*(1+.1*np.sin(ang*26)+.06*np.sin(ang*11+1))[...,None]
    wi=np.clip((ir+.5-r)/1.0,0,1)[...,None];A=A*(1-wi)+col*wi
    wl=(np.clip((r-(ir-1.5))/1.2,0,1)*np.clip((ir+.9-r)/1.0,0,1))[...,None];A=A*(1-wl*.85)+np.array([.03,.06,.14])*wl*.85      # 홍채 테두리
    wp=np.clip((ir*.42-r)/.8,0,1)[...,None];A=A*(1-wp)+np.array([.01,.01,.02])*wp                                              # 동공
    for cx_,cy_,rr_,al in ((-ir*.33,-ir*.36,ir*.19,1.0),(ir*.3,ir*.3,ir*.09,.55)):
        wc=(np.clip((rr_-np.hypot(dx-cx_,dy-cy_))/.6,0,1)*al)[...,None];A=A*(1-wc)+wc                                            # 반짝임
    return A,m
def hair(A,m_face,col,excl,gain=.82,gamma=.75):
    H,W,_=A.shape;lum=A.mean(2);yy,xx=np.mgrid[0:H,0:W];yy=yy/H;xx=xx/W
    hm=(1-soft(np.asarray(Image.fromarray((m_face*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)))/255.,3))*(lum>.1)*(A[...,0]>A[...,2]+.04)
    hm*=~((xx<excl[0])&(yy>excl[1]))
    l=np.clip(lum/np.median(lum[hm>.5]),0,1.7)**gamma
    return A*(1-hm[...,None])+np.clip(np.array(col)[None,None,:]*(gain*l[...,None]),0,1)*hm[...,None]
def opacity(src,dst,col,gain=.82,gamma=.75):
    O=np.asarray(Image.open(W0+src).convert('RGBA')).astype(np.float32)/255;ol=O[...,:3].mean(2);vis=O[...,3]>.2
    ref=np.median(ol[vis]);new=np.clip(np.array(col)[None,None,:]*(gain*(np.clip(ol/ref,0,1.7)**gamma)[...,None]),0,1)
    hh,ww=ol.shape;gy,gx=np.mgrid[0:hh,0:ww];lash=((gy>.72*hh)&(gx<.25*ww))[...,None];O[...,:3]=np.where(lash,.04,new)
    im=Image.fromarray((O*255).astype(np.uint8));im.save(OUT+dst,optimize=True);im.save(W0+dst,optimize=True)
PALE=[1.0,.93,.89]
# ---- 여주인공 얼굴 (13번 모델) ----
PF=dict(cx=252,cy=165,rx=112,ry=118,ears=[128,378],eary=178,neck=[(0,250),(500,250),(500,375),(362,398),(312,420),(175,420),(138,398),(0,398)],
        lipy=(.38,.45),cheeks=[196,308],cheeky=186,eyes=[214,290],eyey=139,browy=120,iris=(131.7,465.3,6.3),iriscol=[[.42,.74,.98],[.08,.26,.6]],pale=PALE,st=.62)
A,m=face('f019_head_color.jpg','hero_head.jpg',PF,True)
BLOND=[1.0,.93,.74]
A=hair(A,m,BLOND,(.36,.78));save(A,'hero_head.jpg');opacity('f019_opacity_color.png','hero_hair.png',BLOND)
# ---- 여주인공 옷과 피부 ----
B=load('f001_body_mix.jpg');B=tone(B,skinmask(B),PALE,.62);save(B,'hero_top.jpg')
shirt=B[(B[...,0]>.55)&(B[...,1]<.5)&(B[...,2]>B[...,1])].mean(0);print('shirt',shirt)
B=load('f010_body_mix.jpg');H,W,_=B.shape;yy,xx=np.mgrid[0:H,0:W];lum=B.mean(2);sat=(B.max(2)-B.min(2))/(B.max(2)+1e-5)
tank=(xx>336*W/1024)&(xx<690*W/1024)&(yy<845*H/1024)&(lum>.07)&(((sat<.16)&(lum>.45))|((B[...,2]>B[...,0]+.08)&(B[...,1]>B[...,0])))
tm=soft(tank*1.,1.5)[...,None];B=B*(1-tm)+shirt[None,None,:]*np.clip(lum/lum[tank].mean(),.6,1.25)[...,None]*tm   # 셔츠 아래로 비치는 속옷을 셔츠 색으로
B=tone(B,skinmask(B),PALE,.62);save(B,'hero_bottom.jpg')
# 종아리와 운동화 (12번 모델): 피부 톤 맞추고 초록 포인트를 분홍으로
B=load('f012_body_color.jpg');B=tone(B,skinmask(B),PALE,.62)
g=(B[...,1]>B[...,0]*1.25)&(B[...,1]>B[...,2]*1.15)&(B[...,1]>.25);gm=soft(g*1.,1.2)[...,None]
B=B*(1-gm)+np.array([1.0,.42,.66])[None,None,:]*B[...,1:2]*1.15*gm;save(B,'hero_legs.jpg')
# ---- 남자 주인공 얼굴 ----
PM=dict(cx=250,cy=160,rx=112,ry=118,ears=[124,378],eary=180,neck=[(0,245),(500,245),(500,330),(380,350),(250,378),(120,350),(0,330)],
        lipy=(.37,.44),iris=(131.7,465.3,6.0),iriscol=[[.5,.68,.82],[.12,.26,.42]],pale=[1.0,.9,.83],st=.38)
A,m=face('m019_head_color.jpg','man_head.jpg',PM,False);save(A,'man_head.jpg')
B=load('m019_body_color.jpg');B=tone(B,skinmask(B),[1.0,.9,.83],.38);save(B,'man_body.jpg')
a=Image.open(OUT+'hero_head.jpg').resize((600,600));b=Image.open(OUT+'man_head.jpg').resize((600,600));c=Image.open(OUT+'hero_legs.jpg').resize((600,600))
o=Image.new('RGB',(1800,600));o.paste(a,(0,0));o.paste(b,(600,0));o.paste(c,(1200,0));o.save('beauty_tex.png')
