# 가슴 자리 올리기(모양·크기는 그대로): python3 -I lift.py <모델.json> <출력.json> <올리기 dy> [통째로 움직이는 반높이 R0=0.7]
# 가슴 높이 둘레(가슴 꼭대기 높이 ±R0, 몸 앞쪽)를 통째로 위로 dy만큼 옮기고, 위아래로 부드럽게 0으로 풀어 준다(푸는 길이 = max(1.2, 2.2*dy), 접히지 않게).
# 가운데~가슴 바깥까지 같은 양으로 움직여 가슴 사이 간격은 안 변한다. 팔·목·머리는 제외. 단위는 모델 단위(약 10cm). 몸과 옷 메시에 같은 변형을 준다.
# 게임용 모델(chars/pixie/pixie_game.json)은 옷 속 몸이 지워져 가슴 꼭대기를 못 찾으니 온전한 몸에서 나온 값을 CX·CY 환경변수로 준다(요정: CX=0.79 CY=4.31).
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); dst=sys.argv[2]; dy=float(sys.argv[3]); R0=float(sys.argv[4]) if len(sys.argv)>4 else 0.7; S=max(1.2,2.2*dy)
import os; ZB=float(os.environ.get('ZB',0.45)); ZS=float(os.environ.get('ZS',1.2))
names=[b['name'] for b in M['bones']]; out=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names])
B={b['name']:b['head'] for b in M['bones']}; sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def wo(m):
    si=np.array(m['skinIndex']).reshape(-1,4); sw=np.array(m['skinWeight'],float).reshape(-1,4); return (out[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos'],float).reshape(-1,3); T=P[wo(bd)<0.05]
ch=T[(T[:,1]>B['spine_03'][1])&(T[:,1]<B['upperarm_l'][1])&(np.abs(T[:,0])>0.3)&(np.abs(T[:,0])<1.3)]; ap=ch[ch[:,2].argmax()]; import os; cx=float(os.environ.get('CX',abs(ap[0]))); cy=float(os.environ.get('CY',ap[1]))
for m in M['meshes']:
    if m['name'] in('eyes','brows','lashes','hair','earrings'): continue
    X=np.array(m['pos'],float); sh=X.shape; X=X.reshape(-1,3); u=np.abs(X[:,0])
    d=np.hypot(np.maximum(u-cx-0.5,0),np.maximum(np.abs(X[:,1]-cy)-R0,0)); w=sm(1-d/S)*sm((X[:,2]+ZB)/ZS)*(1 if m['name']=='dress' else 1-wo(m))  # 앞에서 등 쪽으로 길게 풀어 준다(짧게 풀면 겨드랑이 쪽 옷 윗단이 계단지고, 등까지 올리면 등 살이 옷 밖으로 나옴)
    X[:,1]+=dy*w; m['pos']=X.reshape(sh).tolist()
json.dump(M,open(dst,'w')); print('lift apex x',round(cx,2),'y',round(cy,2),'->',round(cy+dy,2),'dy',dy)
