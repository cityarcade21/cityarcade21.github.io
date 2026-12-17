# 어깨 폭을 직접 좁히기: python3 -I narrow.py <입력 m.json> <출력.json> <좁힘 c>
# c는 어깨 반폭(xs)에 대한 비율(0.1 = 한쪽 약 1.5cm). 팔(윗팔·아랫팔·손)은 통째로 안쪽으로 옮기고, 어깨·겨드랑이 둘레 몸통은 목에서 어깨 끝으로 갈수록 많이 당긴다.
# measure-shoulder-dist-decr 조절값은 1.0까지 올려도 거의 티가 안 나서 만듦. 몸·옷·뼈에 같이 적용. shoulder.py처럼 headscale 뒤에 쓴다.
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); dst=sys.argv[2]; c=float(sys.argv[3])
names=[b['name'] for b in M['bones']]; B={x['name']:x for x in M['bones']}
xs=abs(B['upperarm_l']['head'][0]); ys=B['upperarm_l']['head'][1]; ny=B['neck_01']['head'][1]; nl=B['head']['head'][1]-ny
bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos']).reshape(-1,3)
nk=P[(P[:,1]>ny+0.4*nl)&(P[:,1]<ny+0.7*nl)]; xn=np.abs(nk[:,0]).max()
ss=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
arm=np.array([not n.startswith(('clavicle','spine','neck','head','pelvis','Root','thigh','calf','foot','ball')) for n in names])
def g(X):
    ax=np.abs(X[:,0]); y=X[:,1]; u=(ax-xn)/(xs-xn)
    return ss(u)*ss((y-(ys-0.9*xs))/(0.9*xs))*(1-ss((y-(ny+0.5*nl))/(0.5*nl)))
for m in M['meshes']:
    X=np.array(m['pos'],float); sh=X.shape; X=X.reshape(-1,3)
    si=np.array(m['skinIndex']).reshape(-1,4); sw=np.array(m['skinWeight'],float).reshape(-1,4)
    wa=(arm[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9); k=wa+(1-wa)*g(X)
    X[:,0]-=np.sign(X[:,0])*c*xs*k; m['pos']=X.reshape(sh).tolist()
for i,x in enumerate(M['bones']):
    for e in('head','tail'):
        p=np.array([x[e]],float); k=1.0 if (arm[i] or (e=='tail' and x['name'].startswith('clavicle'))) else g(p)[0]
        p[0,0]-=np.sign(p[0,0])*c*xs*k; x[e]=p[0].tolist()
json.dump(M,open(dst,'w')); print('narrow xs %.3f c %.2f'%(xs,c))
