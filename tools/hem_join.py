# 치마 밑단 가운데 갈라짐 고치기(2026-12-17 어려운 일 27): 무릎을 굽히면 치마 가운데가 V로 갈라짐(왼·오른 허벅지 무게가 가운데에서 딱 갈려서).
# 방법: 허벅지 무게가 있는 옷 점은 왼·오른 허벅지(+종아리) 무게 합을 x 자리에 따라 부드럽게 다시 나눔(가운데는 반반). X0 = 섞는 폭(기본 1.1)
# python3 tools/hem_join.py <몸 모델.json(뼈 이름)> <옷.json> [메시 이름…]   그 자리에서 고침
import json,sys,os,numpy as np
X0=float(os.environ.get('X0',1.1));nb=[b['name'] for b in json.load(open(sys.argv[1]))['bones']];O=json.load(open(sys.argv[2]));ON=sys.argv[3:]
L=[nb.index(n) for n in('thigh_l','calf_l')];R=[nb.index(n) for n in('thigh_r','calf_r')]
for m in O['meshes']:
  if 'skinIndex' not in m or (ON and m['name'] not in ON):continue
  n=len(m['pos']) if isinstance(m['pos'][0],list) else len(m['pos'])//3;P=np.array(m['pos'],float).reshape(n,3)
  SI=np.array(m['skinIndex']).reshape(n,-1);SW=np.array(m['skinWeight'],float).reshape(n,-1);W=np.zeros((n,len(nb)))
  for k in range(SI.shape[1]):np.add.at(W,(np.arange(n),SI[:,k]),SW[:,k])
  T=W[:,L+R].sum(1);t=np.clip(.5+P[:,0]/(2*X0),0,1);fl=t*t*(3-2*t);sel=T>0.01
  th=W[:,[L[0],R[0]]].sum(1);ca=W[:,[L[1],R[1]]].sum(1)
  W[sel,L[0]]=th[sel]*fl[sel];W[sel,R[0]]=th[sel]*(1-fl[sel]);W[sel,L[1]]=ca[sel]*fl[sel];W[sel,R[1]]=ca[sel]*(1-fl[sel])
  o=np.argsort(-W,axis=1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True)
  m['skinIndex']=o.ravel().tolist();m['skinWeight']=np.round(w,4).ravel().tolist();print(m['name'],'고친 점',int(sel.sum()))
json.dump(O,open(sys.argv[2],'w'),separators=(',',':'))
