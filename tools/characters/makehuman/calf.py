# 종아리 근육 키우기 시안(2026-12-06 케이 11). python3 calf.py 모델.json [양=0.04]  (모델 단위 1=10cm, 같은 파일 고침, 한 번만)
# 종아리 뼈(무릎→발목) 둘레로 밖으로 민다. 길이 방향으로는 위쪽 1/3(종아리 근육 불룩한 곳)이 가장 크고 무릎·발목 쪽은 0. 뒤(종아리 근육)는 1, 앞(정강이)은 FRONT배.
import json,sys,os,numpy as np
A=float(sys.argv[2]) if len(sys.argv)>2 else 0.04; FRONT=float(os.environ.get('FRONT',0.25)); PK=float(os.environ.get('PK',0.32))
M=json.load(open(sys.argv[1])); B={b['name']:b for b in M['bones']}; me=next(m for m in M['meshes'] if m['name']=='body')
P=np.array(me['pos']); D=np.zeros_like(P)
for s,sx in (('l',1),('r',-1)):
    h=np.array(B['calf_'+s]['head']); k=np.array(B['calf_'+s]['tail']); ax=k-h; L=np.linalg.norm(ax); ax/=L
    t=(P-h)@ax/L; q=P-(h+np.outer(t*L,ax)); r=np.linalg.norm(q,axis=1); u=q/np.maximum(r,1e-6)[:,None]
    near=(t>0.03)&(t<0.85)&(r<0.9)&(P[:,0]*sx>0.05)
    along=np.where(t<PK,np.sin(np.pi/2*np.clip((t-0.03)/(PK-0.03),0,1)),np.cos(np.pi/2*np.clip((t-PK)/(0.85-PK),0,1)))**1.2
    face=np.where(u[:,2]<0,1,FRONT)+0.2*np.abs(u[:,0])
    D+=u*(A*along*face*near)[:,None]
me['pos']=np.round(P+D,5).tolist(); print('body 최대 이동',np.linalg.norm(D,axis=1).max().round(3))
json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))
