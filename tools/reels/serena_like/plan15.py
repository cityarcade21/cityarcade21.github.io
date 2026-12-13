# 15초 시간표 → 3D 프레임 목록(shots.json). python3 plan15.py <preview|video> <out.json>
import sys,json
FPS=30;mode,out=sys.argv[1:3]
ease=lambda u:max(0,min(1,u))**2*(3-2*max(0,min(1,u)))
def at(t):
  import math
  if t<1.6: return dict(cam='pov',likes=int(9812+(17000-9812)*ease(t/1.6)),zoom=.92+.08*t/1.6)
  if t<2.8: u=(t-1.6)/1.2;return dict(cam='front',likes=18000,zoom=1+.2*u)
  if t<4.0: u=(t-2.8)/1.2;return dict(cam='back',likes=19500,orbit=12*u,zoom=1+.1*u)
  if t<5.2: u=(t-4.0)/1.2;return dict(cam='upper',likes=21000,zoom=1+.12*u)
  if t<6.4: u=(t-5.2)/1.2;return dict(cam='ots',likes=int(22000+2315*ease(u)),zoom=1+.12*u)
  if t<9.4: return None
  if t<10.4: u=(t-9.4);return dict(cam='palm',likes=24315,zoom=1+.1*u)
  if t<12.4:   # 왼손 집게로 하트 톡(tap.js): 10.4~10.95 들어옴(10.4에 이미 화면 왼쪽 아래에 보임) → 11.05~11.2 내려 누름 → 11.3~11.55 뗌 → 11.55~12.2 나감
    TAP=11.2;l=t>=TAP;u=(t-TAP)/.35
    e=.7*(1-ease((t-10.4)/.55)) if t<TAP else ease((t-11.55)/.65)
    lift=.28*(1-ease((t-11.05)/.15)) if t<TAP else .28*ease((t-11.3)/.25)
    return dict(tap=dict(l=round(lift,4),e=round(e,4),en=[-.25,-.55,.4]),cam='pov',likes=24315+(1 if l else 0),liked=l,pop=1+.45*math.sin(min(1,max(0,u))*math.pi) if l else 1,zoom=.92)
  if t<13.4: u=(t-12.4);return dict(cam='upper',likes=24316,liked=True,zoom=1.1+.15*u)
  return None
ts=[.3,1.4,2.0,2.6,3.2,3.8,4.4,5.0,5.6,6.2,9.8,10.8,11.3,11.9,12.8,13.3] if mode=='preview' else [.3,1.4,9.8,10.45,10.6,10.8,10.95,11.1,11.2,11.4,11.7,11.9,12.1,12.8] if mode=='hand' else [i/FPS for i in range(15*FPS)]
L=[]
for t in ts:
  a=at(t)
  if a:a['name']=f'f{int(round(t*FPS)):04d}';L.append(a)
json.dump(L,open(out,'w'))
print(len(L))
