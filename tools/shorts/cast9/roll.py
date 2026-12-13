# 9명 소개 — 롱폼처럼 다 같이(2026-12-12 개인쇼츠3, 사용자 요청: "롱폼처럼 다같이 나와서 줌인으로 말하는 사람 찍고,
# 중간에 재미있게 껴들기도 하고, 짧게 이름만 말하는 사람·길게 말하는 사람, 블랙레이는 결국 시간 없어서 소개 못 함")
# 실행: run_roll.sh. 순서 voice(각자 게임 목소리) → roll.js(무대 9명, 말하는 사람 줌인, 입 움직임) → compose(자막) → audio → ffmpeg
import json,os,sys,math
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
# 인물별 게임 목소리(tools/voice/<id>_lines.py와 같은 값), 이름표, 색
VO={'blackred':(('am_puck',.5,'am_fenrir',.5),1.08),'jack':('am_onyx',1.0),'kay':('af_bella',1.05),'pixie':('af_jessica',1.1),
    'navis':('af_kore',.92),'deepdark':('af_nicole',.9),'ember':('af_sarah',1.0),'oak':('bm_george',.86),'bess':(('bf_isabella',.5,'af_nicole',.5),.88)}
EN=os.environ.get('EN')=='1'   # 영어판: EN=1 이면 자막·이름·제목을 영어로(2026-12-13 사용자)
NAME_EN={'blackred':'Black Ray','jack':'Jack','kay':'Kay','pixie':'Pixie','navis':'Navis','deepdark':'Deepdark','ember':'Serena','oak':'Oak','bess':'Bess'}
NAME={'blackred':'블랙레이','jack':'잭','kay':'케이','pixie':'픽시','navis':'네이비스','deepdark':'딥다크','ember':'세리나','oak':'오크','bess':'베스'}
COL={'blackred':(225,30,45),'jack':(40,150,255),'kay':(255,90,150),'pixie':(185,110,255),'navis':(60,120,230),'deepdark':(140,70,220),'ember':(255,120,20),'oak':(90,180,60),'bess':(240,185,60)}
# 대사: 인물, 영어(목소리), 한글 자막, 옵션(gap 앞 쉼, cut 이 비율까지만 틀고 끊김 = 다음 사람이 끼어듦, shot wide/close/whip)
# 2026-12-13 사용자: "가까운 순으로 소개, 너무 빠르고 급하다, 오크 멘트 이상" → 세계관(docs/WORLD.md)대로 고침, 말 사이를 넉넉히(gap)
L=[
 ('blackred',"Alright, people! Let's meet the cast. Name, one line. Go!",'자, 다들! 출연진 소개 간다. 이름 하나, 한 줄. 시작!',dict(gap=1.2,shot='wide')),
 ('jack',"I'm Jack.",'난 잭.',dict(gap=.9)),   # "Jack." 한 단어는 "옉"처럼 들려 바꿈(2026-12-13 사용자)
 ('blackred',"That's it?",'그게 다야?',dict(gap=.6,shot='whip')),
 ('jack',"That's it.",'그게 다야.',dict(gap=.45,shot='whip')),
 ('kay',"Kay. I drive, I drink black coffee, and I never get lost.",'케이. 운전하고, 블랙커피 마시고, 길은 절대 안 잃어.',dict(gap=.9)),
 ('pixie',"You got lost yesterday!",'어제 길 잃었잖아!',dict(gap=.2,shot='whip')),
 ('kay',"Pixie.",'픽시.',dict(gap=.45,shot='whip')),
 ('pixie',"Hi hi! I'm Pixie! Tiny, sparkly, and totally innocent!",'안녕안녕! 난 픽시! 작고, 반짝이고, 완전 착해!',dict(gap=.5,shot='whip')),
 ('deepdark',"Liar.",'거짓말.',dict(gap=.4,shot='whip')),
 ('pixie',"Bye-bye, Jack!",'잭, 안녕~!',dict(gap=.45,shot='whip')),
 ('navis',"Navis.",'네이비스.',dict(gap=1.0)),
 ('oak',"I am Oak. Three hundred years old... and still wondering why.",'나는 오크. 300살인데… 아직도 내가 왜 있는지 모르겠어.',dict(gap=.9)),
 ('blackred',"Same, buddy.",'나도 그래, 친구.',dict(gap=.5,shot='whip')),
 ('deepdark',"Deepdark.",'딥다크.',dict(gap=.9)),
 ('ember',"Serena. Don't touch. I'm hot.",'세리나. 만지지 마. 뜨거우니까.',dict(gap=.9)),
 ('blackred',"Literally.",'말 그대로.',dict(gap=.35,shot='whip')),
 ('bess',"I am Princess Bess, heir to the crown, patron of the arts,",'나는 공주 베스. 왕관의 계승자, 예술의 후원자,',dict(gap=.9)),
 ('oak',"I'll photosynthesize while we wait.",'기다리는 동안 광합성이나 할게.',dict(gap=.2,shot='whip')),
 ('bess',"I'm not done! Champion of the people, and Black Ray's future",'아직 안 끝났거든! 백성의 수호자, 그리고 블랙레이의 미래의—',dict(gap=.3,cut=.96,shot='whip')),
 ('blackred',"Okay! Time's up! Thanks, everyone!",'자! 시간 끝! 다들 수고했어!',dict(gap=.05,shot='wide')),
 ('blackred',"Wait. I didn't get to say who I",'잠깐. 나 아직 내 소개를—',dict(gap=.7,cut=.95)),
 ('blackred',"Hey! Come on!",'야! 잠깐만!',dict(gap=.45,shot='black')),
]
TAIL=1.6;FPS=24
def voice(W,M):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');os.makedirs(W+'/voice',exist_ok=True);out=[];t=0
    def vs(v):return v if isinstance(v,str) else k.get_voice_style(v[0])*v[1]+k.get_voice_style(v[2])*v[3]
    for i,(id,en,ko,o) in enumerate(L):
        v,sp=VO[id];a,sr=k.create(en,voice=vs(v),speed=sp*.95,lang='en-us')
        e=np.abs(a)>0.02;nz=np.nonzero(e)[0];a=a[max(0,nz[0]-int(.02*sr)):nz[-1]+int(.06*sr)]   # 앞뒤 빈 곳 자름
        if o.get('cut'):n=int(len(a)*o['cut']);f=int(.05*sr);a=a[:n].copy();a[-f:]*=np.linspace(1,0,f)   # 끊김
        sf.write(f'{W}/voice/v{i:02d}.wav',a,sr);t+=o.get('gap',.3);d=len(a)/sr
        out.append(dict(i=i,id=id,s=round(t,3),e=round(t+d,3),ko=ko,en=en,shot=o.get('shot','close'),wav=f'{W}/voice/v{i:02d}.wav'));t+=d
    json.dump(dict(lines=out,total=round(t+TAIL,3),fps=FPS),open(W+'/tl.json','w'),ensure_ascii=False,indent=0);print('total',round(t+TAIL,2))
def compose(W,FT):
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    from multiprocessing import Pool
    T=json.load(open(W+'/tl.json'));N=int(round(T['total']*FPS));os.makedirs(W+'/frames',exist_ok=True);K9,KB=FT+'/nk9.ttf',FT+'/bh.ttf'
    LN=T['lines'];black=[l for l in LN if l['shot']=='black'][0]['s']-.25
    def cur(t):
        c=None
        for l in LN:
            if l['s']-.05<=t<=l['e']+.25:c=l
        return c
    def frame(n):
        t=n/FPS
        if t>=black or not os.path.exists(f'{W}/raw/{n:05d}.png'):   # 검은 화면 "시간 초과"
            im=Image.new('RGBA',(1080,1920),(6,6,10,255));d=ImageDraw.Draw(im);a=min(1,(t-black)/.12);sz=int(150*(1+.5*(1-a)))
            d.text((540,880),"TIME'S UP" if EN else '시간 초과',font=ImageFont.truetype(KB,sz),fill=(255,60,70),anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
            d.text((475,1030),"Black Ray's intro… next time!" if EN else '블랙레이 소개는 다음 기회에…',font=ImageFont.truetype(K9,50),fill=(220,225,240),anchor='mm')
            l=cur(t)
            if l and l['shot']=='black' and EN:d.text((475,1300),l['en'],font=ImageFont.truetype(K9,64),fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0));d.text((475,1380),l['ko'],font=ImageFont.truetype(K9,32),fill=(200,215,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
            elif l and l['shot']=='black':d.text((475,1300),l['ko'],font=ImageFont.truetype(K9,64),fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0));d.text((475,1380),l['en'],font=ImageFont.truetype(K9,32),fill=(200,215,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
            if t>T['total']-1.0:d.text((475,1480),'cityarcade21.com',font=ImageFont.truetype(K9,44),fill=(235,242,255),anchor='mm')
        else:
            im=Image.open(f'{W}/raw/{n:05d}.png').convert('RGBA')
            top=Image.new('RGBA',(1080,380),(5,8,20,0));g=Image.linear_gradient('L').rotate(180).resize((1080,380));top.putalpha(Image.eval(g,lambda v:int(v*.5)));im.alpha_composite(top)
            bot=Image.new('RGBA',(1080,700),(5,8,20,0));g=Image.linear_gradient('L').resize((1080,700));bot.putalpha(Image.eval(g,lambda v:int(v*.8)));im.alpha_composite(bot,(0,1220))
            d=ImageDraw.Draw(im)
            ta=max(0.,min(1.,(3.0-t)/.3))   # 맨 위 제목은 시작 3초 뒤 사라짐(0.3초 흐려짐, 2026-12-13 사용자)
            if ta>0:
                tl=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(tl).text((540,385),'CITY ARCADE Cast Intro' if EN else 'CITY ARCADE 출연진 소개',font=ImageFont.truetype(K9,42),fill=(235,240,255),anchor='mm',stroke_width=4,stroke_fill=(5,8,20))
                tl.putalpha(Image.eval(tl.getchannel('A'),lambda v:int(v*ta)));im.alpha_composite(tl);d=ImageDraw.Draw(im)
            l=cur(t)
            if l:
                # 릴스 글자 안전 영역(y 340~1550, 아래쪽 x 60~890)에 맞춤: 가운데 x 475, 폭 800, 맨 아래 1530(2026-12-13 사용자: 릴스에서 자막이 캡션과 겹침)
                X=475;MW=800
                def wrap(txt,f):
                    rows=['']
                    for wd in txt.split(' '):
                        s=(rows[-1]+' '+wd).strip()
                        if d.textlength(s,font=f)>MW and rows[-1]:rows.append(wd)
                        else:rows[-1]=s
                    return rows
                f=ImageFont.truetype(K9,60);fe=ImageFont.truetype(K9,30);en=l['en']+('—' if l['ko'].endswith('—') else '')
                rows=wrap(en if EN else l['ko'],f);er=wrap(l['ko'] if EN else en,fe)   # 영어판은 아래에 한글 자막을 작게(2026-12-13 사용자)
                y=1530-len(er)*40-len(rows)*76+38   # 첫 줄 가운데
                col=COL[l['id']];nm=(NAME_EN if EN else NAME)[l['id']];fn=ImageFont.truetype(K9,44);w=d.textlength(nm,font=fn)+56;cy=y-38-50
                d.rounded_rectangle((X-w/2,cy-35,X+w/2,cy+35),radius=35,fill=col+(255,));d.text((X,cy),nm,font=fn,fill=(255,255,255),anchor='mm')
                for r in rows:d.text((X,y),r,font=f,fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0));y+=76
                y+=-38+20
                for r in er:d.text((X,y),r,font=fe,fill=(200,220,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0));y+=40
        im.convert('RGB').save(f'{W}/frames/f_{n:05d}.jpg',quality=90);return n
    global _F;_F=frame
    with Pool(os.cpu_count()) as P:P.map(_call,range(N),chunksize=4)
    print('frames',N)
def _call(n):return _F(n)
def audio(W):
    import soundfile as sf
    from scipy.signal import lfilter
    T=json.load(open(W+'/tl.json'));Rr=44100;N=int(T['total']*Rr)+Rr;vo=np.zeros(N);fx=np.zeros(N);rng=np.random.default_rng(3)
    def add(b,t,x,g=1):i=int(t*Rr);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
    lpf=lambda x,a:lfilter([a],[1,a-1],x)
    def whoosh(d=.22):n=int(d*Rr);tt=np.arange(n)/Rr;x=rng.standard_normal(n);return lpf(x-lpf(x,.02),.25)*np.sin(np.pi*tt/d)**2
    def buzz():n=int(.7*Rr);tt=np.arange(n)/Rr;return np.sign(np.sin(2*np.pi*110*tt))*.5*np.exp(-tt*2.5)
    LN=T['lines'];black=[l for l in LN if l['shot']=='black'][0]['s']-.25
    for k,l in enumerate(LN):
        v,sr=sf.read(l['wav']);v=v.mean(1) if v.ndim>1 else v;v=np.interp(np.arange(int(len(v)*Rr/sr))/Rr*sr,np.arange(len(v)),v)
        add(vo,l['s'],v/np.abs(v).max()*.85)
        if k and l['id']!=LN[k-1]['id'] and l['shot']!='black':add(fx,l['s']-.4,whoosh(.4 if l['shot']=='whip' else .6),.031 if l['shot']=='whip' else .019)   # 전환 소리: 앞 판의 25%(2026-12-13 사용자)
    add(fx,black,buzz(),.6)
    fx=fx/max(1e-6,np.abs(fx).max())*.35;mix=vo+fx;mix/=max(1,np.abs(mix).max()/.95);sf.write(W+'/audio.wav',mix[:int(T['total']*Rr)],Rr)
if __name__=='__main__':
    c,W=sys.argv[1],os.path.abspath(sys.argv[2])
    if c=='voice':voice(W,sys.argv[3])
    if c=='compose':compose(W,sys.argv[3])
    if c=='audio':audio(W)
