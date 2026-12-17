# 미도리 목 짧게·가늘게(2026-12-18 어려운 일 32, 사용자 "목이 너무 긴 부분 오류 수정": 머리 너비를 0.92배로 줄인 뒤 목이 길고 턱 폭과 비슷한 기둥처럼 보임)
# 적용함(2026-12-18 사용자 선택 C 뒤 "목굵기 0.9로": dy -.189(−2cm), 굵기 .90) — chars/midori/*_game.json + outfits/*.json 전부, NECKFIX 표시가 있으면 건너뜀. 몸·옷을 새로 만들면 그 파일에 다시 돌릴 것
# python3 tools/midori_neck_fix.py <dy(단위, -.14≈-1.5cm)> <굵기 배수> <입력.json> <출력.json>     (1단위≈10.6cm)
#  ① 목(y 5.3~6.2, 턱 앞쪽 z>1은 빼고)의 좌우·앞뒤를 목 가운데 둘레로 배수만큼(어깨·턱 쪽은 부드럽게 섞음). 머리카락·눈·눈썹·속눈썹은 안 건드림
#  ② 목 밑(5.45)~턱 밑(5.9) 사이를 줄이고 그 위(얼굴·머리·머리카락)는 dy만큼 통째로 내림(tools/midori_neck.py와 같은 방식). 뼈도 같이
import json,sys,numpy as np
dy,K,src,out=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3],sys.argv[4];Y0,Y1,ZC=5.45,5.9,.2
RIGID={'eyes','brows','lashes','hair'};sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def warp(P,rigid):
  P=np.array(P,float).reshape(-1,3).copy();y=P[:,1]
  if rigid:P[:,1]+=dy;return P,None,None
  w=sm((y-5.3)/.25)*sm((6.2-y)/.3)*sm((1.0-P[:,2])/.3);s=1+(K-1)*w
  P[:,0]*=s;P[:,2]=ZC+(P[:,2]-ZC)*(1+(K-1)*w*.6)
  P[:,1]+=dy*sm((y-Y0)/(Y1-Y0));return P,s,1+(K-1)*w*.6
M=json.load(open(src))
if not isinstance(M,dict) or 'meshes' not in M or M.get('NECKFIX'):print('건너뜀',src);sys.exit(0)
for m in M['meshes']:
  if not m.get('pos'):continue
  fl=isinstance(m['pos'][0],list);Q,sx,sz=warp(m['pos'],m['name'] in RIGID);Q=np.round(Q,5);m['pos']=Q.tolist() if fl else Q.ravel().tolist()
  if sx is not None and m.get('n') and len(m['n'])==Q.size:   # 법선: 줄인 축은 1/배수로 늘려 다시 길이 맞춤
    N=np.array(m['n'],float).reshape(-1,3);N[:,0]/=sx;N[:,2]/=sz;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;m['n']=np.round(N,4).ravel().tolist()
for b in M.get('bones',[]):
  if b['head'][1]>=Y1-.3:b['head'][1]+=dy;b['tail'][1]+=dy
  elif b['name']=='neck_01':b['tail'][1]+=dy
M['NECKFIX']=[dy,K];json.dump(M,open(out,'w'),separators=(',',':'))
