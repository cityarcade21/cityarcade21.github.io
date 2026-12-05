# 게임 모델에 표정 넣기(2026-12-05 케이 11 시안). 고해상도 케이의 표정(얼굴 모양 바꾸기)을 가벼운 게임 모델 점으로 옮긴다.
# python3 morphmap.py 고해상도.json 게임.json 출력.json   몸은 가까운 점 3개의 거리 가중 평균, 눈썹·속눈썹은 점 수가 같으면 그대로.
# 이·혀가 없는 게임 모델이라 입 벌리기(mouth-open)는 기본으로 뺀다(NAMES로 바꿀 수 있음).
import json,sys,os,numpy as np
from scipy.spatial import cKDTree
S=json.load(open(sys.argv[1])); G=json.load(open(sys.argv[2]))
NAMES=os.environ.get('NAMES','eye-left-closure,eye-right-closure,eye-left-slit,eye-right-slit,eye-left-opened-up,eye-right-opened-up,eyebrows-left-up,eyebrows-right-up,eyebrows-left-down,eyebrows-right-down,eyebrows-left-inner-up,eyebrows-right-inner-up,mouth-corner-puller,mouth-elevation,mouth-depression,mouth-pursing,mouth-compression').split(',')
g=lambda M,n: next(m for m in M['meshes'] if m['name']==n)
for nm in ['body','brows','lashes']:
    s=g(S,nm); d=g(G,nm); sp=np.array(s['pos']); dp=np.array(d['pos']); out={}
    if not s.get('morph'): continue
    same=len(sp)==len(dp) and np.abs(sp-dp).max()<1e-3
    if not same: tr=cKDTree(sp); dist,ix=tr.query(dp,k=3); w=1/np.maximum(dist,1e-6); w/=w.sum(1,keepdims=True)
    for k in NAMES:
        if k not in s['morph']: continue
        D=np.zeros_like(sp); mi=np.array(s['morph'][k]['i']); D[mi]=np.array(s['morph'][k]['d']).reshape(-1,3)
        DD=D if same else (D[ix]*w[...,None]).sum(1)
        if not same: DD[dist[:,0]>0.08]=0   # 먼 점(다른 부위)은 움직이지 않게
        keep=np.where(np.abs(DD).max(1)>1e-4)[0]
        if len(keep): out[k]={'i':keep.tolist(),'d':np.round(DD[keep],5).reshape(-1).tolist()}
    d['morph']=out; print(nm,'같은 점' if same else '가까운 점 옮김',len(out),'개 표정')
json.dump(G,open(sys.argv[3],'w'),separators=(',',':'))
print('크기',os.path.getsize(sys.argv[2]),'→',os.path.getsize(sys.argv[3]))
