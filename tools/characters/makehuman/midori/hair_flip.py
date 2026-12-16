# 머리 가닥 판 중 머리 안쪽을 보는 면의 감는 방향만 뒤집기(계산된 법선이 바깥을 보게 → 흰 번쩍임 줄이기)
# python3 hairflip.py <폴더> <출력폴더>
import sys,json,os,numpy as np
D,O=sys.argv[1:3];os.makedirs(O,exist_ok=True)
M=json.load(open(D+'/base.json'));h=[m for m in M['meshes'] if m['name']=='hair'][0];E=np.array([m for m in M['meshes'] if m['name']=='eyes'][0]['pos'],float).reshape(-1,3)
H=np.array(h['pos'],float).reshape(-1,3);I=np.array(h['idx']).reshape(-1,3);c=np.array([0,E[:,1].mean()+.3,E[:,2].mean()-1.0])
V=H[I];fn=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);R=V.mean(1)-c;f=(fn*R).sum(1)<0
I[f]=I[f][:,[0,2,1]];print('flipped',int(f.sum()),'of',len(I));h['idx']=I.ravel().tolist()
json.dump(M,open(O+'/base.json','w'),separators=(',',':'))
for x in os.listdir(D):
  if x.endswith(('.jpg','.png')) and not os.path.lexists(O+'/'+x):os.symlink(os.path.realpath(D+'/'+x),O+'/'+x)
