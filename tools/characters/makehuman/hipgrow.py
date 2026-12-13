# 엉덩이 둘레 키우기(2026-12-12 사진2, 베스 시안): python3 hipgrow.py <입력.json> <출력.json> <a>
# 엉덩이 높이(바닥 위 88cm) 둘레로 몸 점을 x·z로 넓힘(뒤쪽 1.35배·앞 0.8배), 위로 11cm·아래로 13cm 가우스로 줄어듦. 팔은 그대로. 베스 a 0.05 → 93.0→97.8cm(measure_body.py)
import json,sys,numpy as np
d=json.load(open(sys.argv[1]));a=float(sys.argv[3])
b=[m for m in d['meshes'] if m['name']=='body'][0]
P=np.array(b['pos'],float).reshape(-1,3);bn=[x['name'] for x in d['bones']]
si=np.array(b['skinIndex']).reshape(-1,4);sw=np.array(b['skinWeight']).reshape(-1,4)
armw=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','pinky','ring','thumb','clavicle')) for n in bn])
arm=(sw*armw[si]).sum(1)
fl=P[:,1].min();h=(P[:,1]-fl)*10   # cm
hy=88.0
w=np.where(h>hy,np.exp(-((h-hy)/11)**2),np.exp(-((h-hy)/13)**2))*(1-arm)
sec=(np.abs(h-hy)<1.5)&(arm<.5);zc=P[sec,2].mean()
back=np.where(P[:,2]<zc,1.35,0.8)
s=1+a*w
P[:,0]*=s;P[:,2]=zc+(P[:,2]-zc)*(1+a*w*back)
b['pos']=P.round(5).tolist()
json.dump(d,open(sys.argv[2],'w'))
