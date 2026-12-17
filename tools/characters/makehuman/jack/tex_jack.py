# 잭 그림 만들기: python3 tex_jack.py <기본재료 sys> <출력>
# 피부 = 백인 남성 피부에 올리브빛, 흰 셔츠 + 검은 슬랙스(male_casualsuit01 다시 칠함), 검은 구두, 검은 머리, 갈색 눈
import sys, numpy as np
from PIL import Image, ImageFilter
S,OUT=sys.argv[1],sys.argv[2]
def L(p,mode="RGB",size=None):
    im=Image.open(S+"/"+p).convert(mode)
    if size: im=im.resize(size)
    return np.asarray(im).astype(float)
def save(a,fn,mode="RGB"):
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),mode); im.thumbnail((1024,1024)); im.save(OUT+"/"+fn,quality=92)
# 피부: 두 피부를 반씩 섞고 살짝 따뜻하게
c=L("skins/young_caucasian_male/young_lightskinned_male_diffuse.png",size=(1024,1024))
a=L("skins/young_asian_male/young_lightskinned_male_diffuse3.png",size=(1024,1024))
sk=c*np.array([1.0,0.96,0.86]); save(sk,"skin.jpg")   # 이탈리아인: 백인 피부에 올리브빛(노랑 쪽으로)
# 옷
o=L("clothes/male_casualsuit01/male_casualsuit01_diffuse.png"); H,W,_=o.shape
lum=o.mean(2)/255.
yy,xx=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None]; v=1-yy
pants=(xx>0.36)&(xx<0.71)
out=np.zeros_like(o)
lp=lum/np.median(lum[pants])
out[pants]=(np.clip(1+0.22*(lp-1),0.85,1.2)[...,None]*np.array([34,34,38]))[pants]   # 검은 슬랙스(청바지 결은 약하게)
ls=lum/np.median(lum[~pants]); detail=np.clip(1+1.6*(ls-1),0.75,1.08)
out[~pants]=(detail[...,None]*np.array([244,244,240]))[~pants]   # 흰 셔츠(주름만 남김)
save(out,"suit.jpg")
s=L("clothes/shoes04/shoes04_diffuse.png"); sl=s.mean(2)/255.
save(np.clip(sl/np.median(sl),0.4,2.2)[...,None]*np.array([26,25,25]),"shoes.jpg")
# 머리: 검은색
for h,f in [("short02","hair/short02/short02_diffuse.png"),("short04","hair/short04/short04_diffuse.png"),("h2445","comm/h2445/hair_05.png"),("h2809","comm/h2809/short_messy_diff.png")]:
    import os
    if not os.path.exists(S+"/"+f): continue   # 커뮤니티 머리는 sys/comm/h<번호>에 받아 둔 때만
    b=L(f,"RGBA"); l=b[...,:3].mean(2)/255.; m=b[...,3]>40
    lo,hi=np.percentile(l[m],5),np.percentile(l[m],95); l=np.clip((l-lo)/(hi-lo),0,1)
    b[...,:3]=(0.55+0.6*l)[...,None]*np.array([30,27,26]); save(b,f"hair_{h}.png","RGBA")
for src,dst in [("eyes/materials/brown_eye.png","eye.png"),("eyebrows/eyebrow001/eyebrow001.png","brow.png"),("eyelashes/eyelashes01/eyelashes01.png","lash.png")]:
    Image.open(S+"/"+src).save(OUT+"/"+dst)
for src,dst in [("teeth/teeth_base","teeth.jpg"),("tongue/tongue01","tongue.jpg")]:
    import glob; f=[x for x in glob.glob(S+"/"+src+"/*") if x.endswith(("png","jpg")) and "normal" not in x and "spec" not in x][0]
    im=Image.open(f).convert("RGB"); im.thumbnail((512,512)); im.save(OUT+"/"+dst)
print("ok")
# 눈썹: 검은 머리에 맞게 진하고 조금 두껍게(투명도 1.3배)
b=np.asarray(Image.open(OUT+"/brow.png").convert("RGBA")).astype(float); b[...,:3]=np.array([22,18,17]); b[...,3]=np.clip(b[...,3]*1.3,0,255)
Image.fromarray(b.astype(np.uint8),"RGBA").save(OUT+"/brow.png")
# 이: 원본 이 그림이 회색이라 웃을 때 이가 칙칙해 보임(2026-12-08 밝은 표정 시안) → 잇몸(붉은 곳)은 두고 이만 밝은 상아색으로
t=np.asarray(Image.open(OUT+"/teeth.jpg").convert("RGB")).astype(float); l=t.mean(2)/255.; sat=t.max(2)-t.min(2)
tooth=(sat<40)&(l>0.12); lo,hi=np.percentile(l[tooth],5),np.percentile(l[tooth],95); k=np.clip((l-lo)/(hi-lo),0,1)
t[tooth]=((0.72+0.28*k)[...,None]*np.array([246,242,232]))[tooth]
Image.fromarray(t.astype(np.uint8)).save(OUT+"/teeth.jpg",quality=92)
