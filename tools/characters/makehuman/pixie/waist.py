# 허리를 직접 가늘게: python3 -I waist.py <입력 m.json> <출력.json> <줄임 c> [범위 배율 1.0]
# 골반 뼈와 가슴 뼈(spine_03) 사이에서 몸이 가장 좁은 높이를 허리로 잡고, 그 높이에서 둘레를 c만큼(0.1 = 10%) 줄이고 위아래로 부드럽게 풀어 준다.
# 몸과 옷에 같이 적용, 팔은 제외(팔 가중치만큼 덜 움직임). 범위 배율을 키우면 갈비뼈 아래~골반 위까지 길게 줄어든다. headscale·narrow 뒤에 쓴다.
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); dst=sys.argv[2]; c=float(sys.argv[3]); rk=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
names=[b['name'] for b in M['bones']]; B={x['name']:x for x in M['bones']}
y0=B['pelvis']['head'][1]; y1=B['spine_03']['head'][1]
arm=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb')) for n in names])
bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos'],float).reshape(-1,3)
si=np.array(bd['skinIndex']).reshape(-1,4); sw=np.array(bd['skinWeight'],float).reshape(-1,4); T=P[(arm[si]*sw).sum(1)<0.05]
ys=np.linspace(y0,y1,60); wd=[np.abs(T[np.abs(T[:,1]-y)<(y1-y0)/40][:,0]).max() for y in ys]
i=int(np.argmin(wd[8:-8]))+8; yw=ys[i]; ring=T[np.abs(T[:,1]-yw)<(y1-y0)/30]; zc=(ring[:,2].max()+ring[:,2].min())/2
hu=(y1-yw)*1.1*rk; hd=(yw-y0)*0.85*rk
for m in M['meshes']:
    X=np.array(m['pos'],float); sh=X.shape; X=X.reshape(-1,3)
    si=np.array(m['skinIndex']).reshape(-1,4); sw=np.array(m['skinWeight'],float).reshape(-1,4)
    wa=(arm[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
    t=np.where(X[:,1]>yw,(X[:,1]-yw)/hu,(yw-X[:,1])/hd); k=c*np.cos(np.clip(t,0,1)*np.pi/2)**2*(1-wa)
    X[:,0]*=1-k; X[:,2]=zc+(X[:,2]-zc)*(1-k); m['pos']=X.reshape(sh).tolist()
json.dump(M,open(dst,'w')); print('waist y %.2f half-width %.3f c %.2f'%(yw,wd[i],c))
