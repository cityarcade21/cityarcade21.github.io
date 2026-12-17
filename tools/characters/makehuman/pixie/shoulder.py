# 직각 어깨 만들기: python3 -I shoulder.py <입력 m.json> <출력.json> <승모 내림 a> <어깨 끝 올림 b>
# a: 목과 어깨 끝 사이(승모근 자리)를 아래로 누른다. b: 어깨 끝과 팔 전체를 위로 올린다. 둘 다 어깨 반폭(xs)에 대한 비율(예 0.1 = 약 1.5cm).
# 몸·옷·머리카락·뼈에 같은 공간 변형을 주므로 옷이 몸을 따라간다. 표정 변형 값은 그대로. scale.py 전에 쓴다(headscale 뒤도 됨).
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); dst=sys.argv[2]; a=float(sys.argv[3]); b=float(sys.argv[4])
B={x['name']:x for x in M['bones']}; xs=abs(B['upperarm_l']['head'][0]); ys=B['upperarm_l']['head'][1]
ny=B['neck_01']['head'][1]; hy=B['head']['head'][1]; nl=hy-ny
bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos']).reshape(-1,3)
nk=P[(P[:,1]>ny+0.4*nl)&(P[:,1]<ny+0.7*nl)]; xn=np.abs(nk[:,0]).max()   # 목 반폭
ss=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def warp(X):
    X=np.array(X,float); sh=X.shape; X=X.reshape(-1,3); ax=np.abs(X[:,0]); y=X[:,1]
    u=np.clip((ax-xn)/(xs-xn),0,None); up=1-ss((y-(ny+0.5*nl))/(0.5*nl)); low=ss((y-(ys-0.9*xs))/(0.9*xs))
    trap=np.where(u<1,np.sin(np.pi*np.clip(u,0,1)**0.7)**2,0)*low*up
    tip=np.where(u<1,ss(u)*low*up,1.0)
    X[:,1]+=xs*(-a*trap+b*tip); return X.reshape(sh).tolist()
for m in M['meshes']: m['pos']=warp(m['pos'])
for x in M['bones']: x['head']=warp([x['head']])[0]; x['tail']=warp([x['tail']])[0]
json.dump(M,open(dst,'w')); print('shoulder xs %.3f xn %.3f a %.2f b %.2f'%(xs,xn,a,b))
