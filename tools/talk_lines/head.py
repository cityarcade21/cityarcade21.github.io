# 상황 분류기 배우기: emb.f32·own.json → emb.bin(가운데로 옮긴 뒤 int8), head.bin(평균, 가중치, 치우침). build.cjs가 부른다
# 둘 다 숫자를 성기게 맞춘다(문장 6칸, 가중치 127단계): 파일 크기는 같고 서버의 gzip이 작게 누른다. 뜻 모델(model.bin)까지 성기게 하면 정확도가 89.9%로 떨어져 하지 않음(2026-12-30)
import sys,json,numpy as np
from sklearn.linear_model import LogisticRegression
W=sys.argv[1]+'/';X=np.fromfile(W+'emb.f32','f4').reshape(-1,384);y=np.array(json.load(open(W+'own.json')))
mu=X.mean(0);A=X-mu;A/=np.linalg.norm(A,axis=1,keepdims=True)
np.clip(np.round(A*127/6)*6,-127,127).astype('i1').tofile(W+'emb.bin')
m=LogisticRegression(C=10,max_iter=150).fit(A,y);k=.1/m.decision_function(A).std()
w=m.coef_*k;t=np.abs(w).max()/127;w=np.round(w/t)*t
np.concatenate([mu,w.ravel(),m.intercept_*k]).astype('f4').tofile(W+'head.bin')
