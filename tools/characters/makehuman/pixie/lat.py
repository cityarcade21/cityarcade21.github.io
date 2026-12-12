# 광배(겨드랑이 아래 등 옆선) 줄이기: python3 -I lat.py <입력 m.json> <출력.json> <옆 줄임 c> [등 두께 줄임 e=0]
# 허리(가장 좁은 높이)와 어깨 관절 사이, 겨드랑이 조금 아래에서 가장 세게 몸통 옆을 안쪽으로 당긴다. 옆·뒤쪽일수록 많이, 가슴 앞쪽은 거의 그대로.
# e를 주면 등 뒤 면도 앞으로 당겨 등 두께를 줄인다. 몸·옷 같이, 팔은 제외. waist.py 뒤에 쓴다.
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); dst=sys.argv[2]; c=float(sys.argv[3]); e=float(sys.argv[4]) if len(sys.argv)>4 else 0.0
names=[b['name'] for b in M['bones']]; B={x['name']:x for x in M['bones']}
y0=B['pelvis']['head'][1]; y1=B['spine_03']['head'][1]; ys=B['upperarm_l']['head'][1]
arm=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb')) for n in names])
ss=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def wa_(m):
    si=np.array(m['skinIndex']).reshape(-1,4); sw=np.array(m['skinWeight'],float).reshape(-1,4); return (arm[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos'],float).reshape(-1,3); T=P[wa_(bd)<0.05]
yy=np.linspace(y0,y1,60); wd=[np.abs(T[np.abs(T[:,1]-y)<(y1-y0)/40][:,0]).max() for y in yy]; yw=yy[int(np.argmin(wd[8:-8]))+8]
yp=yw+0.7*(ys-yw); ring=T[np.abs(T[:,1]-yp)<(ys-yw)/12]; xh=np.abs(ring[:,0]).max(); zmin,zmax=ring[:,2].min(),ring[:,2].max()
for m in M['meshes']:
    X=np.array(m['pos'],float); sh=X.shape; X=X.reshape(-1,3); wa=wa_(m)
    t=(X[:,1]-yw)/(ys-yw); p=ss(t/0.6)*(1-ss((t-0.85)/0.3))*(1-wa)
    bn=np.clip((zmax-X[:,2])/(zmax-zmin),0,1); l=np.clip(np.abs(X[:,0])/xh,0,1)**1.5
    X[:,0]*=1-c*p*l*(0.3+0.7*ss(bn*1.4)); X[:,2]+=e*p*ss((bn-0.5)*2)*(zmax-zmin); m['pos']=X.reshape(sh).tolist()
json.dump(M,open(dst,'w')); print('lat peak y %.2f half-width %.3f c %.2f e %.2f'%(yp,xh,c,e))
