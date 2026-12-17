# 베스 비키니 후처리 한 번에(2026-12-13): bikini_merge(0) → 법선 같은 자리 평균 → bikini_cleft 0.35 → bikini_seam. 경로는 스크래치 기준이라 S·파일 위치를 맞춰 쓸 것
S=/tmp/claude-0/s/446161905812/scratchpad/by; n=$1
python3 $S/merge.py $S/out/princess.json $S/out/$n.json bk_C.jpg $S/out/$n.m.json 0 >/dev/null; cd $S/out && python3 -c "
import json,numpy as np
T=json.load(open('$n.m.json'));m=[x for x in T['meshes'] if x['name']=='bikini'][0]
p=np.array(m['pos'],float);n=np.array(m['n'],float).reshape(-1,3)
g=np.unique(p.round(3),axis=0,return_inverse=True)[1].ravel();a=np.zeros((g.max()+1,3));np.add.at(a,g,n);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9
m['n']=a[g].round(4).ravel().tolist();json.dump(T,open('$n.n.json','w'))" && python3 $S/cleft.py $n.n.json $n.c.json 0.35 >/dev/null && python3 $S/seam.py $n.c.json $n.f.json >/dev/null
