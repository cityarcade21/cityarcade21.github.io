# 분식집 10분 4편 시간표: python timeline_b10_4.py tools/longform/ep_bunsik10_4.json <wav폴더> <저장폴더>
# timeline_c.py와 같고 다른 점: 줄마다 gap(앞 줄과의 틈, 음수면 말 끊기), 말 없는 박자 줄(who '' + dur), 효과음(sfx: ring·bell·magic·slice·thud)을 소리에 섞음, 12분까지
# 결과: timeline.json(줄마다 시작·길이), voice.wav(24kHz)
import sys,json,subprocess,numpy as np,soundfile as sf
def feats(f):
  x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32);N=512;hop=16000/60;F=[];w=.5-.5*np.cos(2*np.pi*np.arange(N)/N);fr=np.arange(N//2)*16000/N
  ed=[150,500,900,1800,3200,7500];p=0.0
  while p<len(x):
    s=int(round(p))-N//2;seg=np.zeros(N,np.float32);a,b=max(0,s),min(len(x),s+N)
    if b>a:seg[a-s:b-s]=x[a:b]
    e=np.abs(np.fft.rfft(seg*w))[:N//2]**2;e[0]=0
    F.append([float('%.4g'%e[(fr>=ed[k])&(fr<ed[k+1])].sum()) for k in range(5)]);p+=hop
  return F
J,W,O=sys.argv[1:4];L=json.load(open(J));SR=24000
rng=np.random.RandomState(4)
def tone(f,d,a=1.0,dec=0.0):
  t=np.arange(int(d*SR))/SR;return a*np.sin(2*np.pi*f*t)*np.exp(-dec*t)
def sfx(name):
  if name=='ring':   # 옛날 전화벨 두 번
    t=np.arange(int(.75*SR))/SR;b=(np.sin(2*np.pi*1380*t)+.7*np.sin(2*np.pi*1720*t)+.3*np.sin(2*np.pi*2760*t))*(.5+.5*np.sign(np.sin(2*np.pi*24*t)))*np.minimum(1,(.75-t)*30)*np.minimum(1,t*200)
    return np.concatenate([b,np.zeros(int(.3*SR)),b,np.zeros(int(.1*SR))])*.10
  if name=='bell':   # 문 종 딩동
    a=tone(1568,.9,1,5)+.4*tone(3136,.9,1,8);b=tone(1245,1.1,1,4)+.4*tone(2490,1.1,1,7);o=np.zeros(int(1.5*SR));o[:len(a)]+=a;s=int(.28*SR);o[s:s+len(b)]+=b;return o*.09
  if name=='magic':  # 반짝이
    o=np.zeros(int(1.5*SR))
    for i in range(14):
      f=1400+rng.rand()*3200;a=tone(f,.35,1,9)+.3*tone(f*2,.35,1,12);s=int((i*.09+rng.rand()*.03)*SR);o[s:s+len(a)]+=a[:len(o)-s]
    return o*.05
  if name=='slice':  # 칼 슥
    t=np.arange(int(.32*SR))/SR;nz=rng.randn(len(t));nz=np.convolve(nz,np.ones(3)/3,'same')-np.convolve(nz,np.ones(24)/24,'same');a=nz*np.exp(-((t-.1)/.07)**2)
    c=tone(2900,.5,1,9)+.5*tone(4350,.5,1,12);o=np.zeros(int(.9*SR));o[:len(a)]+=a*.5;s=int(.2*SR);o[s:s+len(c)]+=c*.25;return o*.3
  if name=='thud':   # 우수수 떨어짐
    o=np.zeros(int(1.0*SR))
    for i in range(7):
      a=tone(90+rng.rand()*60,.22,1,22)+.4*rng.randn(int(.22*SR))*np.exp(-np.arange(int(.22*SR))/SR*40);s=int((i*.07+rng.rand()*.04)*SR);o[s:s+len(a)]+=a
    return o*.16
  return np.zeros(1)
t=1.2;out=[];mix=np.zeros(SR*740,dtype=np.float32);prev=None;sec=0
def put(a,st,g=1.0):
  s0=int(st*SR);mix[s0:s0+len(a)]+=(a*g).astype(np.float32)
for i,x in enumerate(L):
  if 'sec' in x: sec=x['sec'];t+=0.7 if sec>1 else 0;out.append({'sec':sec,'title':x['title'],'t':round(t,3)});continue
  gap=x.get('gap',.28)
  if not x['who']:   # 박자(말 없음)
    st=max(0,t+min(gap,.28) if gap>=0 else t+gap);d=x['dur']
    if x.get('sfx'):put(sfx(x['sfx']),st+.1)
    out.append({'n':x['n'],'who':'','t':round(st,3),'d':d});t=st+d;continue
  a,sr=sf.read(f'{W}/{i:03d}.wav',dtype='float32');d=len(a)/SR
  st=t+gap
  if x.get('sfx'):put(sfx(x['sfx']),max(0,st-.9));
  put(a,st,.8 if len(x['who'])>1 else .9)
  e={'n':x['n'],'who':x['who'],'en':x['en'],'ko':x['ko'],'t':round(st,3),'d':round(d,3),'F':feats(f'{W}/{i:03d}.wav')}
  out.append(e);prev=e;t=max(t,st+d)
# ── 구도 정리(사용자 규칙: 5~7초마다, 웃음 줄에서만 짧게) ──
# 대본의 cam은 '바라는 구도'. 여기서 실제 구도를 정해 줄마다 cam·shot(그 구도가 시작한 시각)에 적는다(render5_4.js는 이 값을 씀)
#  · 줄을 5.5초쯤씩 묶고, 묶음에서 말하는 사람이 다 나오는 구도 하나(1명 ms, 2명 two, 3명 g, 4명 이상·묶음 첫 줄이 w면 w)
#  · 짧은 끼워 넣기: 소품 구도·말 없는 박자, 그리고 분홍 자막이 붙은 얼굴 구도(cu:) 줄(묶음이 3초를 넘긴 뒤에만)
#  · 자리(lay)·장이 바뀌면 새 묶음. 같은 구도가 잇따르면 각도를 틀어 줌(@도)
SM={x['n']:x for x in L if 'n' in x}
LN=[o for o in out if 'sec' not in o]
blocks=[];cur=None;lay=None;rc='w';newsec=False
def close():
  global cur
  if cur and cur['ls']:blocks.append(cur)
  cur=None
for o in out:
  if 'sec' in o:close();newsec=True;continue
  x=SM[o['n']];pl=lay;lay=x.get('lay',lay);rc=x.get('cam',rc);o['lay']=lay;tt=o['t']
  if newsec or lay!=pl:close()
  prop=(':' not in rc and rc!='w') or not o['who']
  if prop:close();blocks.append({'ls':[o],'cam':rc if not(o['who']=='' and ':' in rc) else rc,'ins':1,'seg':(lay,newsec)});newsec=False;continue
  punch=rc.startswith('cu:') and x.get('cap') and len(o['who'])==1 and o['d']>=.8 and rc[3:4]==o['who']
  if punch and cur and tt-cur['ls'][0]['t']>=3.0:close();blocks.append({'ls':[o],'cam':rc,'ins':1});newsec=False;continue
  if cur is None:cur={'ls':[],'w':x.get('cam')=='w' or newsec}
  cur['ls'].append(o);newsec=False
  if o['t']+o['d']-cur['ls'][0]['t']>=5.5:close()
close()
# 너무 짧은 묶음(2.2초 안 됨)은 같은 자리의 앞 묶음에 붙임
B2=[]
for b in blocks:
  dur=b['ls'][-1]['t']+b['ls'][-1]['d']-b['ls'][0]['t']
  if not b.get('ins') and dur<2.2 and B2 and not B2[-1].get('ins') and B2[-1]['ls'][0]['lay']==b['ls'][0]['lay'] and not b.get('w'):B2[-1]['ls']+=b['ls']
  else:B2.append(b)
prevcam='';alt=1
for b in B2:
  if not b.get('ins'):
    sp=[]
    for o in b['ls']:
      for w in o['who']:
        if w not in sp:sp.append(w)
    c='w' if b.get('w') or len(sp)>=4 else ('ms:'+sp[0] if len(sp)==1 else ('two:' if len(sp)==2 else 'g:')+''.join(sp))
    if c==prevcam.split('@')[0] and c!='w':alt=-alt;c+='@%+d'%(18*alt)
    b['cam']=c
  b['st']=B2[B2.index(b)-1]['st'] if prevcam==b['cam'] and B2.index(b)>0 and B2[B2.index(b)-1]['ls'][0]['lay']==b['ls'][0]['lay'] and not b.get('w') else b['ls'][0]['t']
  prevcam=b['cam']
  for o in b['ls']:o['cam']=b['cam'];o['shot']=b['st']
sh=[[b['ls'][0]['t'],b['cam']] for b in B2]
ln=[sh[i+1][0]-sh[i][0] for i in range(len(sh)-1)];mast=[sh[i+1][0]-sh[i][0] for i in range(len(sh)-1) if not B2[i].get('ins')]
print('구도 수',len(sh),'평균 %.1f초'%(sum(ln)/len(ln)),'| 주 구도',len(mast),'개 평균 %.1f초'%(sum(mast)/len(mast)),'가운데값 %.1f초'%sorted(mast)[len(mast)//2],'| 끼워 넣기',len(ln)-len(mast)+1,'| 10초 넘는 것',sum(1 for v in ln if v>10))
end=t+2.2;mix=mix[:int(end*SR)]
sf.write(O+'/voice.wav',np.clip(mix,-1,1),SR)
json.dump({'end':round(end,2),'L':out},open(O+'/timeline.json','w'),ensure_ascii=False,indent=0)
print('길이',round(end,1),'초')
print(' '.join('#%d %.0f초'%(o['sec'],o['t']) for o in out if 'sec' in o))
