# 모션캡처 정지 사진 장면 만들기(2026-12-05 케이 11 시험): python3 mocap_shots.py 자료.asf 자료.amc 출력.json [장 수=6] [시작초=0] [끝초=]
# 첫 장의 엉덩이 좌우선을 케이(왼쪽=+x, 앞=+z)에 맞춰 전체를 한 번 돌리고, 장마다 골반 가로 위치는 0에 둔다(제자리에서 보기). 높이는 run 뒤 standGround로.
import sys,json,numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0]); import cmu_fk
names,P=cmu_fk.load(sys.argv[1],sys.argv[2]); N=int(sys.argv[4]) if len(sys.argv)>4 else 6
t0=float(sys.argv[5]) if len(sys.argv)>5 else 0; t1=float(sys.argv[6]) if len(sys.argv)>6 else len(P)/120
ix={n:i for i,n in enumerate(names)}
L=P[0,ix['lhipjoint']]-P[0,ix['rhipjoint']]; a=np.arctan2(L[2],L[0])   # 왼쪽이 +x가 되도록 y축 둘레로 -a 돌림
c,s=np.cos(a),np.sin(a); R=np.array([[c,0,s],[0,1,0],[-s,0,c]])
out=[]
for k in np.linspace(t0*120,min(t1*120,len(P)-1),N).astype(int):
    Q=P[k]@R.T; Q=Q-[Q[ix['root']][0],0,Q[ix['root']][2]]
    F={n:np.round(Q[i]*10,4).tolist() for n,i in ix.items()}   # 케이 모델 단위(1=10cm)
    out.append({"P":{"face":"neutral"},"mood":"day","o":{"d":5.2,"ty":0.85,"cy":0.9,"yaw":float(sys.argv[7]) if len(sys.argv)>7 else 0,"post":"mocapPose("+json.dumps(F)+");standGround(1)"}})
json.dump(out,open(sys.argv[3],'w')); print(len(out),'장',sys.argv[3])
