"""미도리 옷 모델의 하이힐 윗단 빈틈을 살로 채운다(FEETFILL).
옷 모델 body는 옷 밑 몸 면을 지워 두는데, 구두 입구 둘레까지 지워져 하이힐 자세에서 틈이 보인다.
바탕 몸 midori_game.json에서 발목 아래(삼각형 꼭짓점 y가 모두 <-6.9)이고
발가락 끝 안쪽(꼭짓점 z 평균 < ball 뼈 z +.15)인 삼각형 중 없는 것을 원래 순서·방향대로 body idx 끝에 붙인다.
쓰는 법: python3 tools/midori_feetfill.py kal brasuit  (이미 채운 파일은 건너뜀)
"""
import json,sys
import numpy as np
D='chars/midori/'
base=json.load(open(D+'midori_game.json'))
bm=base['meshes'][0]; P=np.array(bm['pos']).reshape(-1,3)
ball=[b for b in base['bones'] if b['name']=='ball_l'][0]['head'][2]
full=np.array(bm['idx']).reshape(-1,3); V=P[full]
cand=full[(V[:,:,1].max(1)<-6.9)&(V[:,:,2].mean(1)<ball+.15)]
for n in sys.argv[1:]:
    f=D+n+'_game.json'; d=json.load(open(f))
    if 'FEETFILL' in d: print(n,'이미 채움'); continue
    m=d['meshes'][0]; assert m['name']=='body' and len(m['pos'])==len(bm['pos'])
    have={tuple(sorted(t)) for t in np.array(m['idx']).reshape(-1,3).tolist()}
    add=[t for t in cand.tolist() if tuple(sorted(t)) not in have]
    m['idx']+= [i for t in add for i in t]
    d['FEETFILL']={'at':'2026-12-19','how':'midori_game.json 몸에서 발목 아래(y<-6.9)·발가락 끝(z<ball+.15) 삼각형 되살림'}
    json.dump(d,open(f,'w'),separators=(',',':'),ensure_ascii=False)
    print(n,'삼각형',len(add),'개 되살림')
