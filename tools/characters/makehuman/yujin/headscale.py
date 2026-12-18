# 머리 작게(2026-12-18 사용자 "머리 작고 비율 좋은"): python3 -I headscale.py <in.json> <out.json> <배율 예 .9>
# 목뼈(neck_01) 위쪽 점을 머리뼈 아래끝(목과 머리 이음) 기준으로 줄임. 목에서 머리까지 부드럽게 섞음. 표정 차이값도 같은 배율
import sys,json,numpy as np
I,O,K=sys.argv[1],sys.argv[2],float(sys.argv[3])
d=json.load(open(I));B={b['name']:b for b in d['bones']}
piv=np.array(B['head']['head']);y0=np.array(B['neck_01']['head'])[1];y1=piv[1]
def w(y):t=np.clip((y-y0)/(y1-y0),0,1);return t*t*(3-2*t)
for m in d['meshes']:
    P=np.array(m['pos']).reshape(-1,3);ww=w(P[:,1])[:,None];f=1+(K-1)*ww
    m['pos']=np.round(piv+(P-piv)*f,5).tolist()
    for k,v in m.get('morph',{}).items():
        ii=np.array(v['i']) if 'i' in v else None
        if ii is None:continue
        D=np.array(v['d']).reshape(-1,3);D*=f[ii];v['d']=np.round(D,5).ravel().tolist()
B['head']['tail']=(piv+(np.array(B['head']['tail'])-piv)*K).round(5).tolist()
json.dump(d,open(O,'w'),separators=(',',':'));print('머리 배율',K)
