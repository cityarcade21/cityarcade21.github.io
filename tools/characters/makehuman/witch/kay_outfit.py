# 케이 옷 만들기 도구를 딥다크 몸에 쓰기(2026-12-11 마녀7): python3 kay_outfit.py <몸모델.json> <옷도구.py> <출력모델.json> [그림]
# 케이 도구는 케이 몸 높이(허리·가슴·어깨)에 맞춘 숫자를 쓰므로, 딥다크 몸의 높이(y)를 케이 높이로 구간별로 옮겨 옷을 짜고 다시 되돌린다.
# 몸 아래 덮인 면은 지우고, 결과 모델에 옷 메시를 더한다.
import sys,os,json,subprocess,tempfile,numpy as np
SRC,TOOL,DST=sys.argv[1:4]; TEX=sys.argv[4] if len(sys.argv)>4 else None
M=json.load(open(SRC)); bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos'],float).reshape(-1,3)
Bn={b['name']:b['head'] for b in M['bones']}
def marks(M):
    """기준 높이: 발바닥, 골반, 가슴 꼭대기, 어깨(위팔), 머리 끝(2026-12-18 몸채우기1: 숫자를 적어 두지 않고 모델에서 잼)"""
    bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos'],float).reshape(-1,3); Bn={b['name']:b['head'] for b in M['bones']}
    s=(P[:,0]>0.3)&(P[:,0]<1.3)&(P[:,1]>Bn['spine_03'][1])&(P[:,1]<Bn['upperarm_l'][1]); apex=P[s][P[s,2].argmax()][1]
    return [P[:,1].min(),Bn['pelvis'][1],apex,Bn['upperarm_l'][1],P[:,1].max()]
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../..')
src=marks(M); dst=marks(json.load(open(os.path.join(ROOT,'room1009/outfits/base.json'))))   # 케이 몸(발까지 있는 촘촘한 몸)
fw=lambda y: np.interp(y,src,dst,left=None,right=None); bw=lambda y: np.interp(y,dst,src)
K=json.loads(json.dumps(M))
for m in K['meshes']:
    q=np.array(m['pos'],float).reshape(-1,3); q[:,1]=fw(q[:,1]); m['pos']=q.tolist() if isinstance(m['pos'][0],list) else q.ravel().tolist()
for b in K['bones']:
    for k in ('head','tail'): b[k][1]=float(fw(b[k][1]))
d=tempfile.mkdtemp(); json.dump(K,open(d+'/k.json','w')); subprocess.run([sys.executable,TOOL,d+'/k.json',d+'/o.json'],check=True,env=os.environ)
for c in filter(None,os.environ.get('POST','').split(';')):   # 케이 높이에서 더 손보기: {k} 케이 높이 몸, {o} 옷 파일(예: 칵테일 앞단 내리기)
    subprocess.run(c.format(k=d+'/k.json',o=d+'/o.json'),shell=True,check=True)
O=json.load(open(d+'/o.json'))
for m in O['meshes']:
    q=np.array(m['pos'],float).reshape(-1,3); q[:,1]=bw(q[:,1]); m['pos']=q.tolist() if isinstance(m['pos'][0],list) else q.ravel().tolist()
    if TEX: m['tex']=TEX
    M['meshes'].append(m)
h=O.get('hide',[]); hid=set()
for a,n in zip(h[::2],h[1::2]): hid.update(range(a,a+n))
I=np.array(bd['idx']).reshape(-1,3); bd['idx']=I[[i for i in range(len(I)) if i not in hid]].ravel().tolist()
json.dump(M,open(DST,'w'),separators=(',',':')); print('apex',round(float(apex),2),'hidden',len(hid),'->',DST)
