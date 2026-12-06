# 허벅지 근육 키우기 시안(2026-12-06 케이 11). python3 thigh.py 모델.json [양=0.05]  (모델 단위 1=10cm, 같은 파일 고침, 한 번만)
# 허벅지 뼈(엉덩관절→무릎) 둘레로 밖으로 민다. 길이 방향으로는 가운데가 가장 크고 엉덩이·무릎 쪽은 0. 앞(넙다리 앞 근육)·바깥은 1, 안쪽·뒤는 BACK배.
import json,sys,os,numpy as np
A=float(sys.argv[2]) if len(sys.argv)>2 else 0.05; BACK=float(os.environ.get('BACK',0.6))
M=json.load(open(sys.argv[1])); g=lambda n: next(m for m in M['meshes'] if m['name']==n); B={b['name']:b for b in M['bones']}
for nm in ['body','shorts']:
    me=g(nm); P=np.array(me['pos']); D=np.zeros_like(P)
    for s,sx in (('l',1),('r',-1)):
        h=np.array(B['thigh_'+s]['head']); k=np.array(B['thigh_'+s]['tail']); ax=k-h; L=np.linalg.norm(ax); ax/=L
        t=(P-h)@ax/L; q=P-(h+np.outer(t*L,ax)); r=np.linalg.norm(q,axis=1); u=q/np.maximum(r,1e-6)[:,None]
        near=(t>0.05)&(t<0.97)&(r<1.2)&(P[:,0]*sx>0.05)
        along=np.clip(np.sin(np.pi*np.clip((t-0.05)/0.92,0,1)),0,1)**0.8
        face=np.where(u[:,2]>0,1,BACK)+0.25*np.clip(u[:,0]*sx,0,1)   # 앞·바깥 쪽을 더
        D+=u*(A*along*face*near)[:,None]
    me['pos']=np.round(P+D,5).tolist(); print(nm,'최대 이동',np.linalg.norm(D,axis=1).max().round(3))
json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))
