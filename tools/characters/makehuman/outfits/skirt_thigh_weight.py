# 치마 아래쪽을 허벅지 뼈에 붙이기(2026-12-08 K 의상 15 타이트 승무원 치마: 무릎 굽힌 자세에서 밑단이 골반 뼈에 남아 허벅지가 뚫고 나옴). python3 skirt_thigh_weight.py base.json 옷.json 출력.json 조각이름
import json,sys,numpy as np
base,inp,out,mn=sys.argv[1:5]
nm=[b['name'] for b in json.load(open(base))['bones']];bi={n:i for i,n in enumerate(nm)}
O=json.load(open(inp));m=[m for m in O['meshes'] if m['name']==mn][0]
P=np.array(m['pos']).reshape(-1,3);n=len(P)
si=np.array(m['skinIndex']).reshape(n,-1);sw=np.array(m['skinWeight']).reshape(n,-1)
t=np.clip((0.3-P[:,1])/2.2,0,0.92)
sl=1/(1+np.exp(-P[:,0]/0.25))
nsi=np.zeros((n,4),int);nsw=np.zeros((n,4))
nsi[:,0]=bi['thigh_l'];nsi[:,1]=bi['thigh_r'];nsi[:,2]=bi['pelvis'];nsi[:,3]=bi['pelvis']
nsw[:,0]=t*sl;nsw[:,1]=t*(1-sl);nsw[:,2]=1-t
k=t>0
# 위쪽(t=0)은 원래 무게 그대로
si2=np.where(k[:,None],nsi,si[:,:4]);sw2=np.where(k[:,None],nsw,sw[:,:4])
m['skinIndex']=si2.ravel().tolist();m['skinWeight']=np.round(sw2,4).ravel().tolist()
json.dump(O,open(out,'w'),separators=(',',':'));print('reweighted',k.sum(),'of',n)
