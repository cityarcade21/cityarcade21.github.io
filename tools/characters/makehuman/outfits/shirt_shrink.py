# 셔츠를 몸 쪽으로 IN만큼 당기고 |x|>XM 삼각형 버림: python3 shirtshrink.py in.json out.json IN XM
import json,sys,numpy as np
O=json.load(open(sys.argv[1]));IN=float(sys.argv[3]);XM=float(sys.argv[4])
m=[m for m in O['meshes'] if m['name']=='sshirt'][0]
P=np.array(m['pos']).reshape(-1,3);N=np.array(m['n']).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3)
P=P-N*IN
keep=np.abs(P[F][:,:,0]).max(1)<XM
m['pos']=np.round(P,4).ravel().tolist();m['idx']=F[keep].ravel().tolist()
json.dump(O,open(sys.argv[2],'w'),separators=(',',':'));print('tris',len(F),'->',keep.sum())
