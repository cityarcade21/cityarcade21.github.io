# 미도리 발가락이 구두를 뚫고 나오는 것 고치기(2026-12-17 어려운 일 27): 케이 몸은 구두 속 발 앞쪽 면이 원래 없는데(발 z 최대 0.64), 미도리 몸은 발이 온전해서 구두 위로 발가락이 보임.
# 구두(heels 메시)가 있는 옷의 hide에 발 앞쪽 몸 삼각형(세 점 모두 y<Y, z>Z)을 더함. python3 tools/midori_foot_hide.py <몸.json> <옷.json> …
import json,sys,os,numpy as np
Y=float(os.environ.get('Y',-6.95));Z=float(os.environ.get('Z',0.66))
b=next(m for m in json.load(open(sys.argv[1]))['meshes'] if m['name']=='body');P=np.array(b['pos'],float).reshape(-1,3);F=np.array(b['idx']).reshape(-1,3)
ok=((P[F][:,:,1]<Y)&(P[F][:,:,2]>Z)).all(1);T=np.where(ok)[0]
for f in sys.argv[2:]:
  O=json.load(open(f))
  if not isinstance(O,dict):continue
  if not any(m['name']=='heels' for m in O['meshes']):continue
  H=O.get('hide',[]);hid=set()
  for s,n in zip(H[0::2],H[1::2]):hid.update(range(s,s+n))
  hid|=set(T.tolist());L=sorted(hid);out=[];i=0
  while i<len(L):
    j=i
    while j+1<len(L) and L[j+1]==L[j]+1:j+=1
    out+=[L[i],j-i+1];i=j+1
  O['hide']=out;json.dump(O,open(f,'w'),separators=(',',':'));print(f.split('/')[-1],'발 면',len(T))
