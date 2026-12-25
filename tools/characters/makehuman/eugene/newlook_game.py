# 유진 새 모습(얼굴 43번·일자 단발·둥근 어깨)을 게임 파일에 넣기(2026-12-25). 한 번만 돌림(newface 표시가 있으면 멈춤)
# python3 newlook_game.py <새 얼굴+머리 모델.json(hair_on_face.py 결과)> <뼈행렬.json> <작업 폴더>
#   ① 세 모델(맨몸·드레스·카디건)의 얼굴·눈·이·머리를 새것으로 ② shoulder_round.py ③ 드레스 뒤 윗단 밑에 숨겼던 몸 면을 되살려 틈 막기 ④ 케이 옷(outfits/*.json)의 hide 면 번호를 나눈 면에 맞춤
import sys,os,json,glob,subprocess,numpy as np
from scipy.spatial import cKDTree
D=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(D+'/../../../..')+'/chars/eugene/';NEW,MAT,T=sys.argv[1:4]
L=lambda f:json.load(open(f));B=lambda d,k='body':[m for m in d['meshes'] if m['name']==k][0];n=L(NEW);K=('eugene','cocktail','cardi')
old={k:L(R+k+'_game.json') for k in K};assert not old['eugene'].get('newface'),'이미 넣음'
dump=lambda d,f:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
for k in K:
    d=old[k];b=B(d);b['pos']=B(n)['pos'];b['morph']=B(n)['morph']
    for i,m in enumerate(d['meshes']):
        if m['name'] in('eyes','brows','lashes','teeth','tongue','hair'):d['meshes'][i]=B(n,m['name'])
    d.pop('FACEBAKE',None);d['FACEBAKE']='none';d['newface']='43'   # 표정 굳히기 없이 고른 얼굴 그대로
full=np.array(B(old['eugene'])['idx']).reshape(-1,3);ck=B(old['cocktail']);ci=np.array(ck['idx']).reshape(-1,3);P=np.array(ck['pos'],float).reshape(-1,3)
have={tuple(sorted(t)) for t in ci.tolist()};hid=np.array([t for t in full.tolist() if tuple(sorted(t)) not in have])
dr=B(old['cocktail'],'cocktail');Q=np.array(dr['pos'],float).reshape(-1,3);_,g=np.unique(np.round(Q,4),axis=0,return_inverse=True);g=g.ravel();e=g[np.array(dr['idx']).reshape(-1,3)]
u,c=np.unique(np.sort(np.vstack([e[:,[0,1]],e[:,[1,2]],e[:,[2,0]]]),1),axis=0,return_counts=True);top=Q[np.isin(g,u[c==1])];top=top[(top[:,1]>2.2)&(top[:,2]<.35)]
ct=P[hid].mean(1);add=hid[cKDTree(top).query(ct)[0]<.32];ck['idx']=np.vstack([ci,add]).ravel().tolist();print('윗단 점',len(top),'되살린 면',len(add))
for k in K:dump(old[k],f'{T}/{k}0.json')
for k in K:subprocess.check_call(['python3',D+'/shoulder_round.py',f'{T}/{k}0.json',MAT,f'{T}/{k}.json','16',f'{T}/cocktail0.json',f'{T}/cardi0.json'])
par=np.load(f'{T}/eugene.json.par.npy');off=np.searchsorted(par,np.arange(len(full)+1));assert (np.diff(par)>=0).all()
for f in sorted(glob.glob(R+'outfits/*.json')):
    d=L(f)
    if isinstance(d,dict) and d.get('hide'):
        h=d['hide'];o=[]
        for i in range(0,len(h),2):o+=[int(off[h[i]]),int(off[h[i]+h[i+1]]-off[h[i]])]
        d['hide']=o;dump(d,f);print(os.path.basename(f),sum(h[1::2]),'→',sum(o[1::2]))
for k in K:dump(L(f'{T}/{k}.json'),R+k+'_game.json')
