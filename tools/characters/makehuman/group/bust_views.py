# 가슴 모양 후보 시안 판(2026-12-13 촬영8): 같은 인물의 후보 모델 여럿을 나란히 세우고 정면·35°·옆·올려 찍기·전신을 찍는다
# python3 bust_views.py <ep 목소리 폴더(v6)> <출력 frames.json> <후보 수> [인물 번호 2]   → mk_ep1.py → group.js(MHDIRS=후보 폴더들)
# 자세는 ep6.py 0초의 그 인물 자세(팔 내림)를 쓰고, 시선은 정면. 모델을 돌려 각도를 바꾸고 카메라는 앞에 둔다
import json,sys,subprocess,os,math
G=os.path.dirname(os.path.abspath(__file__)); KK,OUT,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); WHO=int(sys.argv[4]) if len(sys.argv)>4 else 2
tmp=OUT+'.p.json'; subprocess.run(['python3',G+'/ep6.py',tmp,KK,'0.05'],check=True,capture_output=True)
pz=json.load(open(tmp))[0]['poses'][WHO]; pz['fm']=[['neutral',1],['talk',0]]; pz['lean']=[0,0,0]; pz['extra']=[0,0,0]
X=[(k-(N-1)/2)*1.6 for k in range(N)]
VIEWS=[('front',0,1.38,1.2,1.2,30),('35',35,1.38,1.2,1.2,30),('side',90,1.38,1.2,1.2,30),('low',25,0.95,1.15,1.2,34),('full',20,1.0,0.95,3.2,34)]
fr=[]
for (nm,deg,cy,ty,dist,fov) in VIEWS:
  for k in range(N):
    a=math.radians(deg); f=[math.sin(a),0,math.cos(a)]
    place=[[X[j],0.0,deg] for j in range(N)]
    poses=[]
    for j in range(N):
      q=json.loads(json.dumps(pz)); q['look']=[X[j]+f[0]*2,1.56,f[2]*2]; poses.append(q)
    fr.append({'place':place,'poses':poses,'post':'CAMUP([0,1,0]);SHOWBULB(0)','cam':[X[k],cy,dist],'tgt':[X[k],ty,0],'fov':fov})
json.dump(fr,open(OUT,'w')); print(len(fr),'shots: views',[v[0] for v in VIEWS],'x',N)
