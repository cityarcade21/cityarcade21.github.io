# 가슴 모으기(크기는 그대로): python3 -I gather.py <f.json> <출력.json> <모으기 tx> [안쪽 반지름 R0=0.75] [바깥 반지름 R1=1.6]
# 가슴 밑면 중심에서 R0 안쪽은 통째로 가운데 쪽으로 tx만큼 옮기고, R1까지 부드럽게 0으로 풀어 준다. 가운데 선(x=0) 가까이는 덜 움직여 겹치지 않는다.
# 팔·머리는 제외, 등 쪽(z<0)은 그대로. 단위는 모델 단위(약 10cm). 몸에만 적용하니 옷은 그 뒤에 다시 만들거나 같은 변형을 줄 것(옷 메시에도 같은 식을 적용함).
# K용 outfits/bust_shape.py는 키우기(S>1)에 맞춘 도구라 S=1로 돌리면 가슴이 작고 뾰족하게 찌그러진다(2026-12-11 요정에서 확인). 모으기만 할 때는 이 도구를 쓴다.
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); dst=sys.argv[2]; tx=float(sys.argv[3]); R0=float(sys.argv[4]) if len(sys.argv)>4 else 0.75; R1=float(sys.argv[5]) if len(sys.argv)>5 else 1.6
names=[b['name'] for b in M['bones']]; out=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names])
B={b['name']:b['head'] for b in M['bones']}; sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def wo(m):
    si=np.array(m['skinIndex']).reshape(-1,4); sw=np.array(m['skinWeight'],float).reshape(-1,4); return (out[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos'],float).reshape(-1,3); T=P[wo(bd)<0.05]
ch=T[(T[:,1]>B['spine_03'][1])&(T[:,1]<B['upperarm_l'][1])&(np.abs(T[:,0])>0.3)&(np.abs(T[:,0])<1.3)]; ap=ch[ch[:,2].argmax()]; c=np.array([abs(ap[0]),ap[1],ap[2]-0.45]); import os
if 'C' in os.environ: c=np.array([float(v) for v in os.environ['C'].split(',')])  # 게임용 모델처럼 옷 속 몸이 없을 때 중심을 직접 줌(C=x,y,z)
for m in M['meshes']:
    if m['name'] in('eyes','brows','lashes','hair'): continue
    X=np.array(m['pos'],float); sh=X.shape; X=X.reshape(-1,3); u=np.abs(X[:,0]); sg=np.where(X[:,0]>=0,1.,-1.)
    d=np.linalg.norm(np.stack([u,X[:,1],X[:,2]],1)-c,axis=1); w=sm((R1-d)/(R1-R0))*sm(X[:,2]/0.5)*(1-wo(m))*sm(u/0.45)
    X[:,0]=sg*np.maximum(u-tx*w,u*0.3); m['pos']=X.reshape(sh).tolist()
json.dump(M,open(dst,'w')); print('gather center',np.round(c,2),'tx',tx)
