# 치마가 걷기·앉기에서 다리를 따라 둘로 갈라져 반바지처럼 보이는 것 고치기(2026-12-06 어려운 일 4, 유키6 요청).
# 까닭: 치마 점이 왼쪽은 왼 허벅지, 오른쪽은 오른 허벅지에만 묶여 있어 다리가 엇갈리면 가운데가 찢어지듯 갈라진다.
# 고침: 점마다 허벅지 묶음값 합을 x 위치로 부드럽게 좌우에 나누고(가운데 반반, 폭 BL), 그 일부(PV)는 골반으로 돌려 천이 한 통으로 늘어지게 한다.
# python3 yuki/skirtweight.py 입력.json 출력.json   (환경 변수 BL=1.3 PV=0.35, 메시 이름 shorts)
import json,sys,os,numpy as np
BL=float(os.environ.get('BL',1.3));PV=float(os.environ.get('PV',0.35))
M=json.load(open(sys.argv[1]));names=[b['name'] for b in M['bones']];m=next(x for x in M['meshes'] if x['name']=='shorts')
P=np.array(m['pos']);n=len(P);si=np.array(m['skinIndex']).reshape(-1,4);sw=np.array(m['skinWeight'],float).reshape(-1,4)
W=np.zeros((n,len(names)))
for j in range(4):np.add.at(W,(np.arange(n),si[:,j]),sw[:,j])
L,R,PE=names.index('thigh_l'),names.index('thigh_r'),names.index('pelvis')
t=W[:,L]+W[:,R];u=np.clip(P[:,0]/BL,-1,1);s=0.5+0.5*np.sin(u*np.pi/2)   # 0(오른쪽 끝)~1(왼쪽 끝)
W[:,L]=t*(1-PV)*s;W[:,R]=t*(1-PV)*(1-s);W[:,PE]+=t*PV
o=np.argsort(-W,axis=1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True)
m['skinIndex']=o.ravel().tolist();m['skinWeight']=np.round(w,4).ravel().tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'));print('치마 점',n,'허벅지 묶음 평균',t.mean().round(3),'BL',BL,'PV',PV)
