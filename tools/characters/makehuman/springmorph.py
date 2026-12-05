# 머리카락·옷 스프링용 모양 넣기(2026-12-05 케이 11 시험). python3 springmorph.py 모델.json  (같은 파일에 덧붙임, 한 번만)
# 머리카락(hair)과 티셔츠 밑단(tee)에 x·y·z 방향으로 1(모델 단위=10cm)씩 미는 모양 3개(spx·spy·spz)를 넣는다. 미는 양은 뿌리 0 → 끝 1.
# 움직임 계산은 gallery/spring.js(머리·허리 뼈의 가속도와 기울기로 영향값을 정함).
import json,sys,os,numpy as np
M=json.load(open(sys.argv[1])); g=lambda n: next(m for m in M['meshes'] if m['name']==n)
def add(me,w):
    w=np.clip(w,0,1); k=np.where(w>0.01)[0]; me.setdefault('morph',{})
    for ax,nm in enumerate(['spx','spy','spz']):
        d=np.zeros((len(k),3)); d[:,ax]=w[k]; me['morph'][nm]={'i':k.tolist(),'d':np.round(d.reshape(-1),4).tolist()}
    print(me['name'],'움직이는 점',len(k))
H=np.array(g('hair')['pos']); add(g('hair'),np.clip((float(os.environ.get('HAIR_Y','7.7'))-H[:,1])/1.0,0,1)**1.5*np.where(np.abs(H[:,0])>0.3,1,0.6))
if any(m['name']=='tee' for m in M['meshes']): T=np.array(g('tee')['pos']); add(g('tee'),np.clip((float(os.environ.get('TEE_Y','3.3'))-T[:,1])/1.2,0,1)**2*0.5)
json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))
