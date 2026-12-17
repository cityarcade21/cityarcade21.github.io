# 미도리 머리 너비 줄이기(2026-12-17 어려운 일 31, 사용자 선택 0.92배 "전체적용"): 얼굴·눈·눈썹·속눈썹·머리카락과 옷(모자·귀·목깃)의
# 좌우(x)만 K배, 목(y 5.75~6.1)에서 섞음. chars/midori/*_game.json 과 outfits/*.json 전부. 한 번만(HSLIM 표시가 있으면 건너뜀)
# python3 tools/midori_head_slim.py [K=.92]
import sys,os,json,glob,numpy as np
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));K=float(sys.argv[1]) if len(sys.argv)>1 else .92
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
for f in sorted(glob.glob(R+'/chars/midori/*_game.json')+glob.glob(R+'/chars/midori/outfits/*.json')):
    d=json.load(open(f))
    if not isinstance(d,dict) or 'meshes' not in d:continue
    if d.get('HSLIM'):print(os.path.basename(f),'이미 함');continue
    n=0
    for m in d['meshes']:
        if not m.get('pos'):continue
        fl=isinstance(m['pos'][0],list);P=np.array(m['pos'],float).reshape(-1,3);w=sm((P[:,1]-5.75)/.35)
        if not (w>0).any():continue
        P[:,0]*=1+(K-1)*w;n+=int((w>0).sum());m['pos']=np.round(P,5).tolist() if fl else np.round(P,5).ravel().tolist()
        if 'n' in m:   # 법선은 1/K로 늘려 다시 길이 맞춤
            N=np.array(m['n'],float).reshape(-1,3);N[:,0]*=1/(1+(K-1)*w);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;m['n']=np.round(N,4).ravel().tolist()
    d['HSLIM']=K;json.dump(d,open(f,'w'),separators=(',',':'));print(os.path.relpath(f,R),n)
