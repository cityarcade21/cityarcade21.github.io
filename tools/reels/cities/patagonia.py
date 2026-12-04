# 엘 찰텐 릴스 글자·소리 설정(compose.py가 읽음). 장면 폴더는 cities/patagonia.js의 name과 같다.
from fx import *
OUT='docs/reels/patagonia/elchalten_reel.mp4'
def sc_wind(L,t,i):
  counter(L,SAFE[0]+10,640,t-0.15)
  letters(L,SAFE[0]+12,560,'THE WIND IS LIVE',F(BUN,66),WHITE,t-0.05,per=0.035)
  underline(L,SAFE[0]+12,945,560,t-0.9)
  if 1.25<t<2.2:punch(L,470,1060,'GUST 85!',F(BUN,96),(255,154,106),t-1.25,start=2.6)
  kay(L,'Whoa! This wind wants my car.',t-1.6)
def sc_ripio(L,t,i):
  punch(L,470,520,'RIPIO',F(BUN,190),WHITE,t-0.05)
  typew(L,SAFE[0]+12,650,'gravel roads. dust behind you.',F(CHK,50),AMB,t-0.4)
  kay(L,'Easy, Kay. Easy on the ripio.',t-1.2)
def sc_guan(L,t,i):
  warn_sign(L,745,700,t-0.35,size=150)
  letters(L,SAFE[0]+12,360,'GUANACO',F(BUN,104),WHITE,t-0.1,per=0.05,shadow=(7,7))
  letters(L,SAFE[0]+12,480,'CROSSING',F(BUN,104),(255,204,0),t-0.35,per=0.05,shadow=(7,7))
  kay(L,"Hey, it's a guanaco! Hi, buddy.",t-1.3)
def sc_vill(L,t,i):
  letters(L,SAFE[0]+12,640,'EL CHALTÉN',F(BUN,108),WHITE,t-0.1,per=0.07,dur=0.5,mode='up',shadow=(7,7))
  underline(L,SAFE[0]+14,780,330,t-0.8,col=AMB,h=6)
  typew(L,SAFE[0]+14,810,'PATAGONIA · ARGENTINA',F(CHK,46),CYAN,t-0.9,cps=30,cursor=False)
  kay(L,"That's Fitz Roy. Wow.",t-1.4)
def sc_stars(L,t,i):
  if t<1.9:
    letters(L,SAFE[0]+12,660,'SOUTHERN',F(BUN,100),WHITE,t-0.1,per=0.05,mode='up')
    letters(L,SAFE[0]+12,775,'CROSS',F(BUN,100),WHITE,t-0.3,per=0.06,mode='up')
    kay(L,'Wrong side of the world, right stars.',t-0.5)
  else:end_card(L,t-1.9)
# 장면: dir(찍은 폴더), frames(쓸 프레임 범위), draw(글자), shake(흔들림·번쩍임 구간 초), vox(케이 목소리 sfx/kay/<키>.mp3, 장면 시작 뒤 초)
SCENES=[
 dict(dir='wind',frames=range(0,96),draw=sc_wind,shake=(1.25,1.9),vox=('pg_wind_1',1.6)),
 dict(dir='ripio',frames=range(0,84),draw=sc_ripio,vox=('pg_gravel_1',1.2)),
 dict(dir='guanaco',frames=range(0,96),draw=sc_guan,vox=('pg_guanaco_0',1.3)),
 dict(dir='village',frames=range(10,90),draw=sc_vill,vox=('city_patagonia_1',1.4)),
 dict(dir='stars',frames=range(0,108),draw=sc_stars,vox=('pg_stars_1',0.5)),
]
# 바탕 소리: 갈색 잡음 바람. boost=(장면 번호, 시작 초, 끝 초, 더할 크기) 돌풍 때 커짐. None이면 바탕 소리 없음
AMBIENT=dict(color='brown',lowpass=650,highpass=70,vol=0.55,boost=(0,1.25,2.1,0.9))
