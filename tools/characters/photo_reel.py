# 사진 릴스(2026-12-12 "단체5", 사용자 요청 "찍은사진기반으로 15초릴스1개"): pose100.js로 찍은 사진(1080×1350)을 박자에 맞춰 넘기는 15초 세로 영상(1080×1920, 소리 포함).
# python3 tools/characters/photo_reel.py <사진폴더> <저장.mp4> <차례.txt>      (차례.txt: 사진 이름을 빈칸·줄바꿈으로 54개. 앞에서부터 빠른 8 · 보통 18 · 아주 빠른 16 · 끝 모음 12)
# STILL=0.1,3.2,13.9 를 주면 그 초의 장면만 <저장>_초.png로 뽑는다(확인용).
# 사진은 피드 4:5 자리(y 285~1635)에 그대로 놓고 위아래는 같은 사진을 흐리게 깔아 채운다. 소리는 numpy로 직접 만든 음(120BPM, 사진이 바뀔 때 셔터 소리).
import sys,os,subprocess,wave,numpy as np
from PIL import Image,ImageFilter,ImageEnhance
W,H,FPS,D=1080,1920,30,15.0;PH=1350;PY=(H-PH)//2
src,out=sys.argv[1],sys.argv[2];names=open(sys.argv[3]).read().split()
PLAN=[(8,.25),(18,.5),(16,.125)];segs=[];t=0;i=0
for n,d in PLAN:
    for k in range(n):segs.append((t,d,names[i]));i+=1;t+=d
GT=t;grid=names[i:i+12];assert len(grid)==12,'사진 54개가 필요'
cache={}
def photo(nm):
    if nm not in cache:
        if len(cache)>6:cache.pop(next(iter(cache)))
        im=Image.open(os.path.join(src,nm+'.png')).convert('RGB').resize((W,PH),Image.LANCZOS)
        bg=im.resize((int(W*H/PH),H),Image.BILINEAR);x=(bg.width-W)//2;bg=bg.crop((x,0,x+W,H)).filter(ImageFilter.GaussianBlur(38));bg=ImageEnhance.Brightness(bg).enhance(.5)
        cache[nm]=(im,bg)
    return cache[nm]
tiles=None
def frame(tt):
    global tiles
    if tt<GT:
        s=[g for g in segs if g[0]<=tt+1e-6][-1];im,bg=photo(s[2]);u=tt-s[0];f=bg.copy()
        z=1+(.05*u/s[1] if s[1]>=.5 else 0)+.045*np.exp(-u*16)          # 천천히 다가감 + 바뀌는 순간 살짝 튐
        cw,ch=W/z,PH/z;c=im.crop((int((W-cw)/2),int((PH-ch)/2),int((W+cw)/2),int((PH+ch)/2))).resize((W,PH),Image.BICUBIC);f.paste(c,(0,PY))
        fl=max(0,1-u/.12)*(.45 if abs(s[0]-2)<1e-6 else .18 if s[1]>=.5 else 0)   # 바뀔 때 번쩍
        if fl>0:f=Image.blend(f,Image.new('RGB',(W,H),(255,255,255)),fl)
        return f
    if tiles is None:tiles=[Image.open(os.path.join(src,n+'.png')).convert('RGB').resize((352,440),Image.LANCZOS) for n in grid]
    _,bg=photo(segs[-1][2]);f=bg.copy();u=tt-GT
    for k,tl in enumerate(tiles):
        a=(u-k*.07)/.16
        if a<=0:continue
        a=min(1,a);sc=.55+.45*(1-(1-a)**3)+(.06*np.sin(a*np.pi) if a<1 else 0);w,h=int(352*sc),int(440*sc);cx=180+360*(k%3);cy=60+225+450*(k//3)
        f.paste(tl if sc==1 else tl.resize((w,h),Image.BILINEAR),(cx-w//2,cy-h//2))
    fl=max(0,1-u/.15)*.5
    if fl>0:f=Image.blend(f,Image.new('RGB',(W,H),(255,255,255)),fl)
    return f
if os.environ.get('STILL'):
    for s in os.environ['STILL'].split(','):frame(float(s)).save(f'{os.path.splitext(out)[0]}_{s}.png')
    sys.exit()
# ---- 소리
SR=44100;n=int(SR*D);x=np.zeros((n,2));rng=np.random.default_rng(5);hz=lambda m:440*2**((m-69)/12)
def add(sig,at,pan=0.,g=1.):
    i=int(at*SR);sig=sig[:max(0,n-i)];x[i:i+len(sig),0]+=sig*g*(1-pan);x[i:i+len(sig),1]+=sig*g*(1+pan)
def tone(f,d,a=.005,r=.2,kind='sin'):
    tt=np.arange(int(d*SR))/SR;ph=(f*tt)%1;w={'sin':np.sin(2*np.pi*f*tt),'tri':2*abs(2*ph-1)-1,'saw':2*ph-1}[kind];return w*np.minimum(1,tt/a)*np.exp(-tt/r)
def kick():
    tt=np.arange(int(.32*SR))/SR;f=48+100*np.exp(-tt*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*10)
def shutter(g=1.):
    def c(d,r):s=rng.standard_normal(int(d*SR))*np.exp(-np.arange(int(d*SR))/SR/r);return np.diff(s,prepend=0)
    a=np.zeros(int(.09*SR));p=c(.02,.004);a[:len(p)]+=p;q=c(.04,.008)*.8;j=int(.035*SR);a[j:j+len(q)]+=q;return a*g
prog=[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,67]];bass=[36,33,29,31]
for k in range(int(D/.5)):
    at=k*.5;c=prog[(k//4)%4];b=bass[(k//4)%4]
    if at<GT:add(kick(),at,0,.75);add(tone(hz(b+12),.4,.005,.16,'tri')*.3,at);add(tone(hz(b+24),.18,.004,.06,'tri')*.1,at+.25)
    if k%4==0:
        for m in c:
            d=2.4;tt=np.arange(int(d*SR))/SR;e=np.minimum(1,tt/.25)*np.exp(-tt/1.6);add((np.sin(2*np.pi*hz(m)*tt)+.35*np.sin(2*np.pi*hz(m)*2*tt))*e*.07,at)
    if 2<=at<11:add(tone(hz(c[(k*3)%4]+24),.5,.003,.16)*.09,at+.25,(k%3-1)*.35)      # 가벼운 종 가락
for s0,d,_ in segs:
    if d>=.25:add(shutter(.5 if d>=.5 else .4),s0,0)
for j in range(16):add(shutter(.22+.02*j),11+j*.125);add(tone(hz(72+j),.12,.002,.04)*.08*(.5+j/16),11+j*.125,(j%2-.5)*.5)   # 아주 빠른 구간: 올라가는 소리
for j,m in enumerate([72,76,79,84,88,91,96]):add(tone(hz(m),.9,.002,.3)*.14,GT+j*.07,(j-3)*.15)       # 끝 모음: 반짝
add(kick(),GT,0,.9)
for m in [48,60,64,67,72]:add(tone(hz(m),2.,.01,.8,'tri')*.08,GT)
x=np.tanh(x*1.15);x/=max(1e-9,np.abs(x).max())/.89;fo=int(.25*SR);x[-fo:]*=np.linspace(1,0,fo)[:,None]
wv=os.path.splitext(out)[0]+'.wav';w=wave.open(wv,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
# ---- 영상
tmp=os.path.splitext(out)[0]+'_tmp.mp4'
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wv,'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
for k in range(int(D*FPS)):p.stdin.write(frame(k/FPS).tobytes())
p.stdin.close();assert p.wait()==0;os.replace(tmp,out);os.remove(wv);print('저장',out)
