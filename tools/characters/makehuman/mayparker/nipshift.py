# 꼭지를 가슴 봉우리 꼭대기 쪽(가운데)으로 옮기기(2026-12-17 메이파커, 사용자 "꼭지가 양쪽으로 벌어졌다, 꼭지부터 가운데로"):
#   NK=<옮길 비율 0~1.2> NR=<둘레 반지름, 0.1m 단위> python3 -I mayparker/nipshift.py <모델.json> <출력.json>
#   또는 NX=<가운데선에서 cm> NDY=<위아래 cm>로 목표 자리를 직접 준다(자연스러운 자리: 목 아래 오목한 곳과 두 꼭지가 정삼각형, 꼭지가 가슴 덩어리 가장 앞 근처).
# dome.py는 봉우리만 가운데로 옮기고 꼭지(피부 그림의 꼭지 자리)는 원래 자리에 남아 바깥으로 벌어져 보인다.
# 꼭지는 피부 그림 자리(UV)로 찾는다(MakeHuman 기본 몸 꼭지 UV). 꼭지 점에서 봉우리 꼭대기(가장 앞으로 나온 점)까지의 차이를
# 꼭지 둘레(NR 안)에 부드럽게 줄여 가며 더한다 → 꼭지와 둘레 살이 함께 미끄러져 봉우리 가운데에 앉는다. 끝으로 둘레를 고른다.
import json,sys,os,numpy as np
E=lambda k,d: float(os.environ.get(k,d)); NK,NR=E('NK',1.0),E('NR',0.75)
M=json.load(open(sys.argv[1])); sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
m=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(m['pos'],float).reshape(-1,3); UV=np.array(m['uv']).reshape(-1,2)
B={b['name']:b['head'] for b in M['bones']}
for s,uv in ((1,(0.4341,0.6979)),(-1,(0.3269,0.6979))):
    n=int(np.argmin(np.linalg.norm(UV-uv,axis=1)))
    c=np.nonzero((P[:,0]*s>0.2)&(P[:,0]*s<1.4)&(P[:,1]>B['spine_03'][1])&(P[:,1]<B['upperarm_l'][1]))[0]
    a=c[P[c,2].argmax()]; D=(P[a]-P[n])*NK
    if 'NX' in os.environ:   # 목표 자리를 직접: NX 가운데선에서 cm, NDY 위(+)/아래(-) cm. 앞뒤는 그 자리 살갗 높이로
        tx,ty=s*E('NX',9)/10,P[n,1]+E('NDY',0)/10
        q=np.nonzero((np.abs(P[:,0]-tx)<0.12)&(np.abs(P[:,1]-ty)<0.12))[0]; tz=P[q,2].max() if len(q) else P[n,2]
        D=np.array([tx,ty,tz])-P[n]
    d=np.linalg.norm(P-P[n],axis=1); w=sm(1-d/NR)*(P[:,0]*s>0.02)
    P=P+w[:,None]*D[None,:]
    print('side',s,'nipple',P[n].round(3),'apex',P[a].round(3),'moved',int((w>0.01).sum()))
m['pos']=P.reshape(np.array(m['pos']).shape).tolist(); json.dump(M,open(sys.argv[2],'w'))
