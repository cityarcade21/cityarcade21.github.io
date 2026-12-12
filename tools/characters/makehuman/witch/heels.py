# 딥다크에 케이 펌프스 하이힐 신기기(2026-12-11 딥다크9, 칵테일 드레스용): python3 heels.py <모델.json> <출력.json> [구두 그림]
# 부츠(shoes) 메시를 빼고, outfits/game_heels_pump.py(MODE=room)로 딥다크 발에 맞춘 펌프스를 짠다.
# 발을 구두 속으로 밀어 넣는 footMorph는 몸 점에 바로 더한다. 사진 찍을 때는 장면 post에 heel_post(출력의 'heel') 를 넣어
# 발 foot 뼈 +40도·발끝 ball 뼈 −40도, 몸을 lift만큼 올린다(Room1009 K.heel과 같은 방식).
import sys,os,json,subprocess,tempfile,numpy as np
SRC,DST=sys.argv[1:3]; TEX=sys.argv[3] if len(sys.argv)>3 else 'heels.jpg'
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.path.join(H,'../../../..'))
M=json.load(open(SRC)); M['meshes']=[m for m in M['meshes'] if m['name']!='shoes']
bd=M['meshes'][0]; assert bd['name']=='body'
d=tempfile.mkdtemp(); json.dump(M,open(d+'/h.json','w'))
hp=[m for m in json.load(open(R+'/room1009/outfits/bunny.json'))['meshes'] if m['name']=='heels'][0]
json.dump({'meshes':[hp]},open(d+'/o.json','w'))
env=dict(os.environ,MODE='room')
print(subprocess.run([sys.executable,H+'/../outfits/game_heels_pump.py',d+'/h.json',d+'/o.json',d+'/r.json'],env=env,check=True,capture_output=True,text=True).stdout.strip())
O=json.load(open(d+'/r.json')); hm=O['meshes'][0]; hm['tex']=TEX
P=np.array(bd['pos'],float).reshape(-1,3); N=np.array(bd['n'],float).reshape(-1,3) if 'n' in bd else None; FM=O['footMorph']
for k in range(0,len(FM),7): P[FM[k]]+=FM[k+1:k+4]
flat=not isinstance(bd['pos'][0],list); bd['pos']=P.ravel().tolist() if flat else P.tolist()
mn=P[:,1].min(); lift=O['heel']['lift']*10   # 도구는 Room1009 크기(1/10)로 적음 → 모델 크기로
M['meshes'].append(hm); M['heel']={'foot':O['heel']['foot'],'toe':O['heel']['toe'],'lift':round(lift,4)}
json.dump(M,open(DST,'w'),separators=(',',':')); print('footMorph',len(FM)//7,'lift(모델)',round(lift,3),'->',DST)
