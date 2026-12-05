# 앞머리 시안(2026-12-05 케이 11): 이마가 넓어 보이는 것을 줄이려고, 정수리 앞쪽 머리카락을 머리 가운데를 축으로 앞·아래로 돌려 이마 위쪽을 덮는다.
# python3 fringe.py 폴더/hero_game.json  (같은 파일의 머리카락 점만 고친다, 한 번만). 환경값: ANG(최대 돌림 각도, 도), XW(가운데에서 옆으로 영향 폭), ZF(앞쪽 시작 z)
import json,os,sys,numpy as np
DST=sys.argv[1]; E=lambda k,d: float(os.environ.get(k,d))
ANG=E('ANG',22); XW=E('XW',0.75); ZF=E('ZF',0.2); GAP=E('GAP',0.035)
M=json.load(open(DST)); g=lambda n: next(p for p in M['meshes'] if p['name']==n)
H=g('hair'); hp=np.array(H['pos'],float).reshape(-1,3); B=np.array(g('body')['pos'],float).reshape(-1,3)
HB=B[(B[:,1]>6.4)&(np.abs(B[:,0])<1.2)]; c=np.array([0,7.55,0.30])
ss=lambda e0,e1,x: np.clip((x-e0)/(e1-e0),0,1)**2*(3-2*np.clip((x-e0)/(e1-e0),0,1))
w=ss(ZF,ZF+0.6,hp[:,2])*(1-ss(XW*0.5,XW,np.abs(hp[:,0])))*ss(7.75,8.1,hp[:,1])
a=np.radians(ANG)*w; r=hp-c
y=r[:,1]*np.cos(a)-r[:,2]*np.sin(a); z=r[:,1]*np.sin(a)+r[:,2]*np.cos(a)   # x축 둘레로 앞·아래로
new=np.stack([r[:,0],y,z],1)
# 살보다 GAP 바깥에: 같은 방향의 머리 살 반지름
hd=(HB-c); hr=np.linalg.norm(hd,axis=1); hu=hd/hr[:,None]
u=new/np.linalg.norm(new,axis=1)[:,None]
k=w>0.001
for i in np.where(k)[0]:
    j=np.argmax(hu@u[i]); rmin=hr[j]+GAP
    L=np.linalg.norm(new[i]); 
    if L<rmin: new[i]*=rmin/L
hp[k]=(new+c)[k]; H['pos']=np.round(hp,5).tolist()
print('옮긴 점',int(k.sum()),'최대 각',ANG)
json.dump(M,open(DST,'w'),separators=(',',':'))
