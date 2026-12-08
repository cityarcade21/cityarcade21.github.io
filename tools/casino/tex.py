import sys,glob,numpy as np
from PIL import Image
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/Adults/'
PR='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/Professions/Business_Female_0'
def load(i,k,mode='RGB'):return Image.open(glob.glob((PR+i[1:] if i[0]=='B' else R+'Female_Adult_'+i)+'/Textures/*_%s.tga'%k)[0]).convert(mode).resize((512,512),Image.LANCZOS)
def hsv(a):
    im=Image.fromarray(a.astype('uint8')).convert('HSV');return np.asarray(im).astype(float)/255
def dark(a,m,tint=(38,38,44),gain=1.0):
    # keep shading: luminance relative to region mean
    L=a[...,:3].mean(-1);mu=L[m].mean() if m.any() else 1
    f=np.clip(L/mu,0.4,1.6)*gain
    for c in range(3):a[...,c]=np.where(m,np.clip(tint[c]*f,0,255),a[...,c])
def white(a,m,base=232):
    L=a[...,:3].mean(-1);mu=L[m].mean() if m.any() else 1
    f=np.clip(L/mu,0.6,1.15)
    for c in range(3):a[...,c]=np.where(m,np.clip(base*f-(4 if c==0 else 0),0,255),a[...,c])
yy,xx=np.mgrid[0:512,0:512]
topskin=(yy<140)&((xx<170)|(xx>345))
for i in sys.argv[1:]:
    a=np.asarray(load(i,'body_color')).astype(float);h=hsv(a);H,S,V=h[...,0]*360,h[...,1],h[...,2]
    if i=='05':
        jacket=~topskin&(V>.12)&~((yy>270)&((xx<160)|(xx>350)))&(yy<420)
        jeans=(H>190)&(H<235)&(S>.25)&(yy>270)
        shirt=(H>180)&(H<240)&(S<=.25)&(V>.55)&~jeans&(yy>200)
        jacket|=((H<25)|(H>330))&(S>.12)&~topskin&~((yy>270)&((xx<160)|(xx>350)));jacket|=((H<30)|(H>330))&(S>.04)&(xx>=158)&(xx<=354)&(yy<140);jacket&=~shirt;dark(a,jacket);dark(a,jeans,(30,30,34));white(a,shirt)
    if i=='09':
        coat=(S<.45)&(V>.2)&(V<.62)&(H>15)&(H<60)&~topskin
        dark(a,coat)
    if i=='15':
        shirt=(H>200)&(H<260)&(S>.15)
        white(a,shirt)
    if i not in ('05','09','15') and i[0]!='B':
        skin=(H>=4)&(H<=42)&(S>(.3 if i=='14' else .16))&(S<.72)&(V>.42)
        bg=V<.06
        light=(S<.22)&(V>.62)
        cloth=~skin&~bg
        white(a,cloth&light);dark(a,cloth&~light)
    Image.fromarray(a.astype('uint8')).save('f%s_body.jpg'%i,quality=88)
    load(i,'head_color').save('f%s_head.jpg'%i,quality=88)
    load(i,'opacity_color','RGBA').save('f%s_opacity.png'%i)
ims=[Image.open('f%s_body.jpg'%i) for i in sys.argv[1:]]
im=Image.new('RGB',(512*len(ims),512));[im.paste(x,(k*512,0)) for k,x in enumerate(ims)];im.save('../bodytex2.png')
