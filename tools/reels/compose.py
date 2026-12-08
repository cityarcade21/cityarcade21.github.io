# 릴스 합성(공용): 찍은 장면(rv/<도시>/<장면>/*.jpg) + 글자 효과 + 장면 넘김 + 소리(바탕 소리, 넘길 때 휙, 케이 목소리)
# 사용(저장소 맨 위에서): python3 tools/reels/compose.py <도시> [출력.mp4]
#   도시 설정: tools/reels/cities/<도시>.py (SCENES, AMBIENT, OUT). 글꼴: sh tools/reels/fonts.sh (rv/fonts)
#   환경 변수로 바꾸기: REEL_FRAMES(장면 폴더, 기본 rv/<도시>), REEL_FONTS(기본 rv/fonts), REEL_VOX(기본 sfx/kay), REEL_SEED(흔들림 난수, 기본 1)
import sys,os,random,subprocess,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageChops
ARG=sys.argv[1] if len(sys.argv)>1 else sys.exit('사용: python3 tools/reels/compose.py <도시>[:판] [출력.mp4] [--preview]')
CITY,_,VAR=ARG.partition(':')   # 한 설정 파일에 여러 판(VARIANTS)이 있으면 <도시>:<판>
import fx
from fx import W,H,FPS,progress,clamp
C=importlib.import_module('cities.'+CITY)
RV=os.environ.get('REEL_FRAMES',os.path.join('rv',CITY));VOX=os.environ.get('REEL_VOX','sfx/kay')
PREVIEW='--preview' in sys.argv;POS=[a for a in sys.argv[2:] if not a.startswith('--')]
V=C.VARIANTS[VAR] if VAR else {'SCENES':C.SCENES,'OUT':C.OUT}
OUT=POS[0] if POS else V['OUT']
random.seed(int(os.environ.get('REEL_SEED','1')))
os.makedirs(os.path.dirname(OUT) or '.',exist_ok=True)
for f in (fx.BUN,fx.CHK,fx.ITA):
  if not os.path.exists(f):sys.exit('글꼴 없음: '+f+' (sh tools/reels/fonts.sh)')
SC=V['SCENES']
XF=getattr(C,'XF',6)   # 장면 넘김 프레임 수(빠른 옆 밀기 + 흐림)
ZOOM=getattr(C,'ZOOM',0.035)   # 장면마다 아주 천천히 다가감

def load(name,i):return Image.open(os.path.join(RV,name,f'{i:04d}.jpg')).convert('RGB')
def shake(img,t,win):
  if not win or not(win[0]<t<win[1]):return img
  k=1-(t-win[0])/(win[1]-win[0]);dx=int(random.uniform(-16,16)*k);dy=int(random.uniform(-10,10)*k)
  return img.crop((max(0,-dx),max(0,-dy),W-max(0,dx),H-max(0,dy))).resize((W,H))
def flash(img,t,win):
  if not win or not(win[0]<t<win[0]+0.15):return img
  return Image.blend(img,Image.new('RGB',(W,H),(255,250,240)),0.55*(1-(t-win[0])/0.15))
def hblur(img,amt):
  if amt<1:return img
  s=img.resize((max(8,int(W/amt)),H),Image.BILINEAR);return s.resize((W,H),Image.BILINEAR)

def scene_frames(s):
  out=[];rng=s['frames'];win=s.get('shake')
  still=s.get('still');kb=s.get('kb',(1.0,1.12,0,0))   # still: 프레임 번호 한 장만 씀(스샷 방식). kb: (처음 확대, 끝 확대, 옆 이동 px, 위아래 이동 px)
  img0=load(s['dir'],still) if still is not None else None
  for j,i in enumerate(rng):
    t=j/FPS;base=img0.copy() if img0 else load(s['dir'],i);base=shake(base,t,win);base=flash(base,t,win)
    u=j/max(1,len(rng)-1)
    if img0:zoom=kb[0]+(kb[1]-kb[0])*(u*u*(3-2*u));ox=kb[2]*u;oy=kb[3]*u   # 부드럽게 다가감
    else:zoom=1+ZOOM*j/len(rng);ox=oy=0
    if zoom>1.001:
      cw,ch=int(W/zoom),int(H/zoom);x0=int(clamp((W-cw)/2+ox,0,W-cw));y0=int(clamp((H-ch)/2+oy,0,H-ch))
      base=base.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.BICUBIC)
    L=Image.new('RGBA',(W,H),(0,0,0,0));s['draw'](L,t,j)
    im=base.convert('RGBA');im.alpha_composite(L);out.append(im.convert('RGB'))
  return out

if PREVIEW:
  # 미리보기: 장면마다 pv(초) 시점 한 장(찍은 프레임이 모자라면 마지막 장) + 글자. 한 줄로 이어 붙여 저장
  shots=[]
  for s in SC:
    for t in s.get('pv',[1.5]):
      j=int(t*FPS);fs=sorted(os.listdir(os.path.join(RV,s['dir'])));i=s['still'] if s.get('still') is not None else min(s['frames'][min(j,len(s['frames'])-1)],len(fs)-1)
      base=load(s['dir'],i).convert('RGBA');L=Image.new('RGBA',(W,H),(0,0,0,0));s['draw'](L,t,j);base.alpha_composite(L);shots.append(base.convert('RGB'))
  pw=360;sheet=Image.new('RGB',(pw*len(shots),int(H*pw/W)),(0,0,0))
  for k,im in enumerate(shots):sheet.paste(im.resize((pw,int(H*pw/W)),Image.LANCZOS),(k*pw,0))
  po=os.path.splitext(OUT)[0]+'_preview.jpg';sheet.save(po,quality=88)
  for k,im in enumerate(shots):im.save(os.path.splitext(OUT)[0]+f'_preview_{k+1}.jpg',quality=88)
  print('preview',po,len(shots));sys.exit(0)
TMP=os.path.splitext(OUT)[0]+'_v.mp4'
proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',TMP],stdin=subprocess.PIPE)
BL=[k>0 and not SC[k].get('cut') for k in range(len(SC))]   # cut:True 장면은 밀기 없이 바로 넘김(같은 도시 안에서)
total=sum(len(s['frames']) for s in SC)-XF*sum(BL);n=0;prev=None
def put(im):
  global n
  L=Image.new('RGBA',(W,H),(0,0,0,0));progress(L,n/total);im=im.convert('RGBA');im.alpha_composite(L)
  proc.stdin.write(im.convert('RGB').tobytes());n+=1
for k,s in enumerate(SC):
  fr=scene_frames(s)
  if prev and not BL[k]:
    for im in prev[-XF:]:put(im)
  if prev and BL[k]:
    tail=prev[-XF:];head=fr[:XF]
    for m in range(XF):
      a=(m+1)/(XF+1);A=hblur(tail[m],2+10*a);B=hblur(head[m],2+10*(1-a))
      A=ImageChops.offset(A,-int(W*0.25*a),0);B=ImageChops.offset(B,int(W*0.25*(1-a)),0)
      put(Image.blend(A,B,a))
    fr=fr[XF:]
  for im in (fr[:-XF] if k<len(SC)-1 else fr):put(im)
  prev=fr
proc.stdin.close();proc.wait()
T=n/FPS
# ---------- 소리 ----------
st=[0];acc=0
for k in range(1,len(SC)):acc+=len(SC[k-1]['frames'])-(XF if BL[k] else 0);st.append(acc/FPS)
vox=[]   # vox: (키, 초) 하나 또는 여러 개의 목록
for k,s in enumerate(SC):
  v=s.get('vox')
  for key,tt in ([v] if v and isinstance(v[0],str) else (v or [])):vox.append((key,st[k]+tt))
args=['ffmpeg','-loglevel','error','-y','-i',TMP]
fc=[];mix=[]
AMB=V.get('AMBIENT',getattr(C,'AMBIENT',None))   # 판마다 따로 줄 수 있음
if AMB:
  args+=['-f','lavfi','-t',f'{T:.2f}','-i',f"anoisesrc=color={AMB.get('color','brown')}:amplitude=0.6:sample_rate=44100:seed=7"]
  vol=str(AMB.get('vol',0.55));b=AMB.get('boost')
  if b:vol=f"'{vol}+{b[3]}*between(t,{st[b[0]]+b[1]},{st[b[0]]+b[2]})'"
  fc.append(f"[1:a]lowpass=f={AMB.get('lowpass',650)},highpass=f={AMB.get('highpass',70)},volume={vol}:eval=frame,afade=t=in:d=0.4,afade=t=out:st={T-1:.2f}:d=1[amb]");mix.append('[amb]')
base=1+(1 if AMB else 0)
for v,_ in vox:args+=['-i',(v if '/' in v else os.path.join(VOX,v))+'.mp3']   # 키에 /가 있으면 저장소 기준 경로(예: tools/reels/vox/ko_gangnam)
# 장면 넘김 휙: 짧은 흰 잡음을 높은 음으로
for k,s in enumerate(st[1:]):
  if not BL[k+1] or not V.get('WHOOSH',getattr(C,'WHOOSH',True)):continue   # WHOOSH=False면 넘김 소리 없음
  d=int((s-0.1)*1000)
  fc.append(f"anoisesrc=color=white:amplitude=0.5:sample_rate=44100:d=0.35:seed={11+k},highpass=f=1500,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.15:d=0.2,volume=0.5,adelay={d}|{d}[w{k}]");mix.append(f'[w{k}]')
for k,(v,tt) in enumerate(vox):
  d=int(tt*1000);fc.append(f"[{base+k}:a]aresample=44100,volume=2.2,adelay={d}|{d}[k{k}]");mix.append(f'[k{k}]')
fc.append(''.join(mix)+f'amix=inputs={len(mix)}:normalize=0,alimiter=limit=0.9,atrim=0:{T:.2f}[a]')
args+=['-filter_complex',';'.join(fc),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',OUT]
subprocess.run(args,check=True)
os.remove(TMP)
print('ok',OUT,n,'frames',round(T,2),'s','scene starts',[round(s,2) for s in st])
