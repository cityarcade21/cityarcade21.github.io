# 하늘에서 본 도시 30초판(2026-12-04 사용자: 조금씩 길게, 파타고니아 빼고). 도시마다 5초씩 첫 화면 카메라가 도는 장면 + 마지막 타임스스퀘어 달리기 + 끝 화면
# 현지어 대사(케이 대사 자리 + 영어 해석, 목소리 tools/reels/vox): 서울 '진짜 아름다워요'(Emma, 사용자 선택), 로포텐 Pernille, 비크 Gudrun
# 장면: rv/aerial/<도시>(cities/aerial.js), rv/aerial_drive/tsq(cities/aerial_drive.js)
from fx import *
OUT='docs/reels/aerial/aerial_reel_30s.mp4'
def name(L,t,n,sub):
  letters(L,SAFE[0]+12,1060,n,F(BUN,104),WHITE,t,per=0.04,dur=0.3,mode='up',shadow=(6,6))
  underline(L,SAFE[0]+14,1185,min(700,len(n)*66),t-0.25,col=HOT,h=7)
  typew(L,SAFE[0]+14,1205,sub,F(CHK,46),CYAN,t-0.35,cps=34,cursor=False)
def mk(n,sub,line,kt=1.8,hook=False,loc=None):
  # loc: (현지어, 영어 해석, 글꼴) 가운데 크게 + 아래 해석 자막(2026-12-04 사용자: 서울6·노르웨이7·아이슬란드6)
  def f(L,t,i):
    if hook and t<1.3:punch(L,475,560,'PICK A CITY.',F(BUN,104),WHITE,t,start=2.2)
    name(L,t-(1.0 if hook else 0.2),n,sub)
    if loc:kay_local(L,loc[0],loc[1],t-kt,font=loc[2],y=1360)   # 케이 대사 자리에 현지어 + 영어 해석(목소리도 현지어)
    else:kay(L,line,t-kt,y=1380)
  return f
def drive(L,t,i):
  if t<2.0:
    punch(L,475,620,'DRIVE IT.',F(BUN,150),(255,204,0),t-0.05)
    kay(L,'Where to next?',t-0.4,y=1380)
  else:end_card(L,t-2.0,more='7 CITIES · REAL MAPS')
SCENES=[
 dict(dir='../aerial/manhattan',frames=range(0,150),draw=mk('MANHATTAN','TIMES SQUARE · USA','New York. Act like you belong.',kt=2.3,hook=True),vox=('city_manhattan_0',2.3),pv=[0.6,3.0]),
 dict(dir='../aerial/paris',frames=range(0,150),draw=mk('PARIS','ARC DE TRIOMPHE · FRANCE','Bonjour, Paris.'),vox=('city_paris_0',1.8),pv=[2.5]),
 dict(dir='../aerial/seoul',frames=range(100,250),draw=mk('SEOUL','GANGNAM · KOREA','So many lights.',loc=('진짜 아름다워요','It\'s really beautiful.',KOR)),vox=('tools/reels/vox/ko_beautiful_emma',1.8),pv=[2.5]),
 dict(dir='../aerial/lofoten',frames=range(0,150),draw=mk('LOFOTEN','NORWAY · ARCTIC CIRCLE','The whole city went quiet.',loc=('Kaldt, men vakkert','Cold, but beautiful.',None)),vox=('tools/reels/vox/no_kaldt',1.8),pv=[2.5]),
 dict(dir='../aerial/vik',frames=range(15,165),draw=mk('VÍK','ICELAND · RING ROAD 1','I could drive forever.',loc=('Þetta reddast','It\'ll all work out.',None)),vox=('tools/reels/vox/is_reddast',1.8),pv=[2.5]),
 dict(dir='../aerial_drive/tsq',frames=range(0,150),draw=drive,vox=('cruise_2',0.4),pv=[1.0,4.0]),
]
AMBIENT=dict(color='brown',lowpass=900,highpass=80,vol=0.35)
