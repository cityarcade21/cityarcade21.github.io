# 도시 편(맨해튼·파리는 낮, 서울은 밤) 글자·소리. 파일 이름은 처음 이름 citynights 그대로. 장면 폴더는 cities/citynights.js. 판 두 개: 15초, 20초
# 사용: python3 tools/reels/compose.py citynights:15  (또는 :20). 미리보기는 끝에 --preview
from fx import *
def hook(L,t):
  # 첫 1.5초: 무엇을 보는지 먼저
  if t<1.45:
    punch(L,475,560,'3 CITIES.',F(BUN,120),WHITE,t,start=2.4)
    if t>0.35:punch(L,475,700,'REAL MAPS.',F(BUN,96),(255,204,0),t-0.35,start=2.0)
def title(L,t,name,sub,size=130,col=WHITE,subcol=CYAN,y=600,mode='drop'):
  letters(L,SAFE[0]+12,y,name,F(BUN,size),col,t,per=0.05,dur=0.4,mode=mode,shadow=(7,7))
  underline(L,SAFE[0]+14,y+size+18,min(760,len(name)*size*0.62),t-0.5,col=HOT,h=8)
  typew(L,SAFE[0]+14,y+size+40,sub,F(CHK,48),subcol,t-0.6,cps=30,cursor=False)
def m_tsq(L,t,i,kt=2.5):
  hook(L,t)
  if t>1.45:title(L,t-1.45,'MANHATTAN','TIMES SQUARE · NEW YORK',size=112)
  kay(L,'Times Square, here I come.',t-kt)
def m_tsq_short(L,t,i):m_tsq(L,t,i,kt=1.9)
def m_tsq2(L,t,i):
  punch(L,475,620,'NEVER',F(BUN,150),WHITE,t-0.1)
  punch(L,475,780,'SLEEPS',F(BUN,150),HOT,t-0.35)
def p_arc(L,t,i):
  title(L,t-0.05,'PARIS','CHAMPS-ÉLYSÉES',size=170)
  kay(L,'Round and round the Arc.',t-1.2)
def p_arc_short(L,t,i):
  title(L,t-0.05,'PARIS','CHAMPS-ÉLYSÉES',size=170)
def p_eiffel(L,t,i):
  letters(L,SAFE[0]+12,420,'LA TOUR',F(BUN,96),WHITE,t-0.1,per=0.05,mode='up',shadow=(6,6))
  letters(L,SAFE[0]+12,530,'EIFFEL',F(BUN,140),(255,204,0),t-0.3,per=0.06,mode='up',shadow=(7,7))
  kay(L,'Bonjour, Paris.',t-0.9)
def s_soju(L,t,i):
  title(L,t-0.05,'SEOUL','GANGNAM STATION',size=170)
  kay(L,'Annyeong, Seoul.',t-1.0)
def s_rain15(L,t,i):
  if t<4.2:
    title(L,t-0.05,'SEOUL','GANGNAM · RAINY NIGHT',size=170)
    kay(L,'So many lights.',t-1.3)
  else:end_card(L,t-4.2,more='+3 MORE CITIES')
def s_rain20(L,t,i):
  # 서울 한 장면을 길게: 제목 → 비/네온 → 끝 화면
  if t<2.3:
    title(L,t-0.05,'SEOUL','GANGNAM · RAINY NIGHT',size=170)
    kay(L,'Annyeong, Seoul.',t-0.9)
  elif t<4.4:
    u=t-2.3;punch(L,475,600,'RAIN OR',F(BUN,120),WHITE,u)
    punch(L,475,740,'NEON?',F(BUN,150),CYAN,u-0.25)
    kay(L,'So many lights.',u-0.6)
  else:end_card(L,t-4.4,more='+3 MORE CITIES')
VARIANTS={
 '15':dict(OUT='docs/reels/citynights/citynights_15s.mp4',SCENES=[
   dict(dir='m_tsq',frames=range(0,144),draw=m_tsq,vox=('city_manhattan_3',2.5),pv=[0.6,2.9]),
   dict(dir='p_arc',frames=range(0,120),draw=p_arc,vox=('city_paris_2',1.2),pv=[1.8]),
   dict(dir='s_rain',frames=range(0,198),draw=s_rain15,vox=('city_seoul_2',1.3),pv=[2.0,5.9]),
 ]),
 '20':dict(OUT='docs/reels/citynights/citynights_20s.mp4',SCENES=[
   dict(dir='m_tsq',frames=range(0,108),draw=m_tsq_short,vox=('city_manhattan_3',1.9),pv=[0.6,2.4]),
   dict(dir='m_tsq2',frames=range(0,84),draw=m_tsq2,pv=[1.0]),
   dict(dir='p_arc',frames=range(0,90),draw=p_arc_short,pv=[1.5]),
   dict(dir='p_eiffel',frames=range(0,102),draw=p_eiffel,vox=('city_paris_0',0.9),pv=[1.6]),
   dict(dir='s_rain',frames=range(0,198),draw=s_rain20,vox=[('city_seoul_0',0.9),('city_seoul_2',2.9)],pv=[1.6,3.3,5.9]),
 ]),
}
# 바탕 소리: 도시 소음(분홍 잡음을 낮게). 비 장면(15초판 3번째, 20초판 6번째)에서 조금 커짐
AMBIENT=dict(color='pink',lowpass=1800,highpass=120,vol=0.18)
