# 치마 한 통 후보 시안 만들기(2026-12-06 어려운 일 5). 후보 모델을 만들고(yuki/skirtbones.py) 걷기·앉기·서기를 찍어 한 장으로 붙인다.
# 저장소 맨 위에서:  python3 tools/characters/makehuman/yuki/skirtcands.py <작업 폴더> [출력.jpg]
#   CANDS=0,1,2,3,4  찍을 후보(0은 지금 모델 그대로)   SRC=사진용 모델(기본 yuki/draft/p34a.json)   CHECK=1 확인용 각도까지(시안은 안 만듦)
# 모델 파일은 바꾸지 않는다. 고른 뒤 적용:  CAND=<번호> python3 yuki/skirtbones.py yuki/draft/p34a.json yuki/draft/p34a.json  (게임용 yuki/game/yuki_game.json도 같은 명령)
import json,os,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
Y=os.path.dirname(os.path.abspath(__file__));G=os.path.join(Y,'../gallery');W=os.path.abspath(sys.argv[1]);os.makedirs(W,exist_ok=True)
SRC=os.path.abspath(os.environ.get('SRC',os.path.join(Y,'draft/p34a.json')));SD=os.path.dirname(SRC)
CANDS=os.environ.get('CANDS','0,1,2,3,4').split(',');CHECK=os.environ.get('CHECK')=='1'
NAMES={'0':'0 지금','1':'1 앉으면 다리에 감김','2':'2 앉으면 뒤가 조금 늘어짐','3':'3 앉으면 뒤가 많이 늘어짐','4':'4 앉으면 뒤가 곧게 늘어짐'}
for f in os.listdir(SD):   # 그림 파일은 연결만
    if not f.endswith('.json') and not os.path.exists(os.path.join(W,f)):os.symlink(os.path.join(SD,f),os.path.join(W,f))
S=json.load(open(os.path.join(G,'shots.json')));walk,squat=S[11],S[13]
arm={"l":{"raise":-33,"fwd":4},"r":{"raise":-33,"fwd":4}}
def v(s,**o):s=json.loads(json.dumps(s));s['mood']='day';s['o'].update(o);return s
Z=dict(d=3.1,ty=0.8)   # 치마가 잘 보이게 조금 당겨 찍음
shots=[v(walk,**Z),v(squat,d=3.1,ty=0.62),v(squat,yaw=90,d=3.1,ty=0.62),{"P":{"arms":arm,"face":"smile"},"mood":"day","o":dict(Z)}]
if CHECK:shots+=[v(walk,yaw=-90,**Z),v(walk,yaw=20,**Z),v(walk,yaw=160,**Z),v(squat,yaw=150,d=3.1,ty=0.62),v(squat,yaw=0,d=2.6,ty=0.5,cy=0.25),
    {"P":{"arms":arm},"mood":"day","o":dict(Z,yaw=90)},{"P":{"arms":arm},"mood":"day","o":dict(Z,yaw=180)},
    {"P":{"arms":arm,"dx":0.5,"hipRoll":8,"kneeL":25},"mood":"day","o":dict(Z,yaw=20)},
    {"P":{"arms":arm,"knee":10},"mood":"day","o":dict(Z,yaw=60,post="BB.thigh_l.quaternion.multiply(qa(X,-70));BB.calf_l.quaternion.multiply(qa(X,80));")}]
json.dump(shots,open(os.path.join(W,'shots.json'),'w'))
env=dict(os.environ,EXTRA='../yuki/look.js,../yuki/skirtbones.js',MHDIR=W,VW=os.environ.get('VW','720'),VH=os.environ.get('VH','1080'))
for c in CANDS:
    mf=os.path.join(W,'c%s.json'%c)
    if c=='0':
        if os.path.lexists(mf):os.remove(mf)
        os.symlink(SRC,mf)
    else:subprocess.run(['python3',os.path.join(Y,'skirtbones.py'),SRC,mf],env=dict(os.environ,CAND=c),check=True)
    subprocess.run(['python3',os.path.join(G,'run.py'),os.path.join(W,'shots.json'),os.path.join(W,'c'+c)],env=dict(env,MODEL='c%s.json'%c),check=True)
if CHECK or len(sys.argv)<3:sys.exit()
# 한 장으로: 줄 = 후보, 칸 = 걷기 옆·쪼그려 앉기 앞·옆·서기 앞
CW,CH,LAB,PAD=300,352,70,8;F=lambda z:ImageFont.truetype(os.environ.get('FONT','/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'),z)
box=[(150,300,610,840),(130,330,590,870),(220,330,680,870),(130,300,590,840)]   # 720×1080 사진에서 허리~무릎 둘레
sheet=Image.new('RGB',(PAD+4*(CW+PAD),90+len(CANDS)*(CH+LAB+PAD)),(24,24,30));d=ImageDraw.Draw(sheet)
d.text((PAD+6,22),'유키 치마 후보   걷기 / 앉기 앞 / 앉기 옆 / 서기',font=F(40),fill=(255,255,255))
for r,c in enumerate(CANDS):
    y=90+r*(CH+LAB+PAD);d.rectangle((PAD,y,sheet.width-PAD,y+LAB-6),fill=(250,210,60));d.text((PAD+14,y+6),NAMES.get(c,c),font=F(48),fill=(0,0,0))
    for i,b in enumerate(box):
        im=Image.open(os.path.join(W,'c%s_%04d.png'%(c,i+1))).convert('RGB').crop(b).resize((CW,CH),Image.LANCZOS);sheet.paste(im,(PAD+i*(CW+PAD),y+LAB))
sheet.save(sys.argv[2],quality=88);print(sys.argv[2],sheet.size)
