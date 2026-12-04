# 하늘에서 본 도시 릴스(첫 화면 카메라가 도는 실제 장면, 도시마다 2초) + 마지막에 달리는 장면 + 끝 화면. 장면 폴더는 cities/aerial.js
from fx import *
OUT='docs/reels/aerial/aerial_reel.mp4'
def name(L,t,n,sub):
  # 가운데 아래쪽에 도시 이름(올라오며) + 나라 이름 타자
  letters(L,SAFE[0]+12,1080,n,F(BUN,104),WHITE,t,per=0.04,dur=0.3,mode='up',shadow=(6,6))
  underline(L,SAFE[0]+14,1205,min(700,len(n)*66),t-0.25,col=HOT,h=7)
  typew(L,SAFE[0]+14,1225,sub,F(CHK,46),CYAN,t-0.35,cps=34,cursor=False)
def mk(n,sub,hook=False):
  def f(L,t,i):
    if hook and t<1.2:
      punch(L,475,560,'PICK A CITY.',F(BUN,104),WHITE,t,start=2.2)
    name(L,t-(0.9 if hook else 0.1),n,sub)
  return f
def drive(L,t,i):
  if t<1.4:
    punch(L,475,620,'DRIVE IT.',F(BUN,150),(255,204,0),t-0.05)
    kay(L,'Where to next?',t-0.3)
  else:end_card(L,t-1.4,more='7 CITIES · REAL MAPS')
SCENES=[
 dict(dir='manhattan',frames=range(0,60),draw=mk('MANHATTAN','NEW YORK, USA',hook=True),pv=[0.6,1.6]),
 dict(dir='paris',frames=range(0,60),draw=mk('PARIS','FRANCE'),pv=[1.2]),
 dict(dir='seoul',frames=range(110,170),draw=mk('SEOUL','KOREA'),pv=[1.2]),
 dict(dir='lofoten',frames=range(60,120),draw=mk('LOFOTEN','NORWAY'),pv=[1.2]),
 dict(dir='vik',frames=range(30,90),draw=mk('VÍK','ICELAND'),pv=[1.2]),
 dict(dir='../pg_sunset/h21',frames=range(4,64),draw=mk('PATAGONIA','ARGENTINA'),pv=[1.2]),   # 하늘에서는 마을만 보여서 길에서 본 노을과 피츠로이. 마을 집이 안 보이는 국도(cities/pg_sunset.js, 2026-12-04 사용자 선택)
 dict(dir='../patagonia/wind',frames=range(0,96),draw=drive,vox=('cruise_2',0.3),pv=[0.8,2.9]),
]
AMBIENT=dict(color='brown',lowpass=900,highpass=80,vol=0.35)
