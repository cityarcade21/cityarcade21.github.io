# 머리 길이 늘리기: 눈높이보다 아래에 있는 머리 꼭짓점을 아래로 늘인다 (앞머리는 그대로라 눈을 가리지 않음)
# 사용: python3 -I hairlen.py <model.json> <결과.json> <배율>   (FRONT=0이면 앞으로 올수록 덜 늘림: 볼 옆에 가는 가닥이 따로 늘어지는 것을 막음)
import sys,json,os,numpy as np
src,dst,f=sys.argv[1],sys.argv[2],float(sys.argv[3])
ms=json.load(open(src)); M={m["name"]:m for m in ms}
ey=float(np.array(M["eyes"]["pos"])[:,1].mean())
P=np.array(M["hair"]["pos"]); y=P[:,1]
pv=ey+0.6; zf=np.quantile(P[:,2],0.8)
if os.environ.get('FRONT','1')!='0': lo=(y<pv)&((P[:,2]<zf)|(y<ey)); P[lo,1]=pv-(pv-y[lo])*f
else:  # 뒤쪽은 다 늘리고 앞으로 올수록 덜 늘림(얼굴 옆은 층이 진 머리가 됨)
    z0=np.quantile(P[:,2],0.35); w=np.clip((zf-P[:,2])/(zf-z0),0,1); lo=y<pv; P[lo,1]=pv-(pv-y[lo])*(1+(f-1)*w[lo])
# 늘어난 끝이 어깨 쪽으로 살짝 벌어지게
d=np.clip((ey-P[:,1])/6,0,1); P[:,0]*=1+0.10*d*(f-1); P[:,2]=P[:,2]+(P[:,2]-np.median(P[:,2]))*0.06*d*(f-1)
M["hair"]["pos"]=P.tolist(); json.dump(ms,open(dst,"w")); print("eye y",round(ey,2),"hair min",round(float(P[:,1].min()),2))
