# 맨해튼 단독 릴스(스샷 방식): 장면마다 한 장(still) + 천천히 다가감(kb) + 글자 효과. 장면 폴더는 cities/manhattan.js
from fx import *
OUT='docs/reels/manhattan/manhattan_reel.mp4'
def label(L,t,name,sub=None,y=300):
  letters(L,SAFE[0]+12,y,name,F(BUN,92),WHITE,t,per=0.04,dur=0.35,shadow=(5,5))
  underline(L,SAFE[0]+14,y+110,min(620,len(name)*58),t-0.4,col=HOT,h=7)
  if sub:typew(L,SAFE[0]+14,y+130,sub,F(CHK,42),CYAN,t-0.5,cps=32,cursor=False)
def tsq(L,t,i):
  if t<1.4:
    punch(L,475,560,'REAL',F(BUN,170),WHITE,t,start=2.4)
    if t>0.2:punch(L,475,720,'NEW YORK.',F(BUN,120),(255,204,0),t-0.2,start=2.0)
    if t>0.6:typew(L,SAFE[0]+90,820,'REAL MAP. REAL STREETS.',F(CHK,46),CYAN,t-0.6,cps=40,cursor=False)
  else:
    letters(L,SAFE[0]+12,560,'MANHATTAN',F(BUN,118),WHITE,t-1.4,per=0.05,dur=0.4,shadow=(7,7))
    underline(L,SAFE[0]+14,700,640,t-1.9,col=HOT,h=8)
    typew(L,SAFE[0]+14,725,'TIMES SQUARE',F(CHK,52),CYAN,t-2.0,cps=24)
  kay(L,'Times Square, here I come.',t-2.4)
def avenues(L,t,i):
  letters(L,SAFE[0]+12,420,'SO MANY',F(BUN,120),WHITE,t-0.05,per=0.05,shadow=(7,7))
  names=['7 AV','6 AV','5 AV','MADISON']
  k=int(clamp((t-0.5)/0.55,0,len(names)-1))
  if t>0.5:punch(L,470,700,names[k],F(BUN,150),(255,204,0),(t-0.5)-k*0.55,start=1.8)
  if t>0.5+0.55*len(names):pass
  kay(L,'So many avenues, so little time.',t-1.6)
def park(L,t,i):
  punch(L,475,520,'PARK THE CAR.',F(BUN,96),WHITE,t-0.1,start=2.2)
  punch(L,475,700,'RUN.',F(BUN,200),HOT,t-0.9,start=2.6)
  typew(L,SAFE[0]+300,830,'CENTRAL PARK',F(CHK,52),MINT,t-1.3,cps=26,cursor=False)
  kay(L,'New York. Act like you belong.',t-1.8)
def night(L,t,i):
  if t<3.9:
    punch(L,475,600,'NEVER',F(BUN,160),WHITE,t-0.05)
    punch(L,475,770,'SLEEPS',F(BUN,160),HOT,t-0.3)
    kay(L,"The city that never sleeps. Let's not either.",t-0.8,wrap=True)
  else:end_card(L,t-3.9,more='+6 MORE CITIES')
SCENES=[
 dict(dir='tsq',frames=range(0,138),still=40,kb=(1.0,1.14,0,-40),draw=tsq,vox=('city_manhattan_3',2.4),pv=[0.8,3.0]),
 dict(dir='cabs2',frames=range(0,120),still=30,kb=(1.04,1.18,0,-30),draw=avenues,vox=('city_manhattan_2',1.6),pv=[1.0,2.4]),
 dict(dir='park',frames=range(0,135),still=70,kb=(1.0,1.12,30,-30),draw=park,vox=('city_manhattan_0',1.8),pv=[1.2,2.6]),
 dict(dir='night',frames=range(0,186),still=40,kb=(1.0,1.16,0,-40),draw=night,vox=('city_manhattan_4',0.8),pv=[1.5,5.8]),
]
AMBIENT=dict(color='pink',lowpass=1800,highpass=120,vol=0.18)
