# 도시 편 2판(뉴욕 내려서 공원 / 파리 개선문 한 바퀴 / 서울 강남대로). 글자는 적게: 첫 훅, 도시 이름 작게, 케이 대사, 끝 화면
from fx import *
OUT='docs/reels/city3/city3_20s.mp4'
def label(L,t,name,sub=None):
  # 도시 이름: 왼쪽 위 작게(글자 하나씩) + 분홍 밑줄 + 작은 줄
  letters(L,SAFE[0]+12,300,name,F(BUN,92),WHITE,t,per=0.04,dur=0.35,shadow=(5,5))
  underline(L,SAFE[0]+14,410,min(620,len(name)*58),t-0.4,col=HOT,h=7)
  if sub:typew(L,SAFE[0]+14,430,sub,F(CHK,42),CYAN,t-0.5,cps=32,cursor=False)
def ny(L,t,i):
  if t<1.3:
    punch(L,475,600,'DRIVE 3',F(BUN,130),WHITE,t,start=2.4)
    if t>0.3:punch(L,475,750,'REAL CITIES',F(BUN,100),(255,204,0),t-0.3,start=2.0)
  else:label(L,t-1.3,'NEW YORK','CENTRAL PARK')
  kay(L,'New York. Act like you belong.',t-3.1)
def pa_in(L,t,i):label(L,t,'PARIS','ARC DE TRIOMPHE')
def pa_orbit(L,t,i):
  label(L,t+1.0,'PARIS','ARC DE TRIOMPHE')   # 앞 장면에서 이어서(다시 떨어지지 않게 이미 다 나온 상태)
  kay(L,'Round and round the Arc.',t-1.0)
def se(L,t,i):
  if t<4.6:
    label(L,t-0.05,'SEOUL','GANGNAM-DAERO')
    kay(L,'So many lights.',t-1.4)
  else:end_card(L,t-4.6,more='+3 MORE CITIES')
SCENES=[
 dict(dir='ny',frames=range(0,210),draw=ny,vox=('city_manhattan_0',3.1),pv=[0.7,1.9,3.8,6.5]),
 dict(dir='pa_in',frames=range(0,48),draw=pa_in,pv=[1.0]),
 dict(dir='pa_orbit',frames=range(0,180),draw=pa_orbit,cut=True,vox=('city_paris_2',1.0),pv=[1.5,3.5,5.5]),
 dict(dir='se',frames=range(0,204),draw=se,vox=('city_seoul_2',1.4),pv=[2.0,6.4]),
]
AMBIENT=dict(color='pink',lowpass=1800,highpass=120,vol=0.18)
