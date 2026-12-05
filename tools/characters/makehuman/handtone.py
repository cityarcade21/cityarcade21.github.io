# 손목 피부색 경계 없애기(2026-12-05 케이 11). 원본 피부 그림에서 손이 아래팔보다 밝아(평균 RGB 약 +13,+21,+26) 손목에 선이 보인다.
# 손 쪽 점마다 "손다움"(손·손가락·엄지 뼈 묶음값 합)과 손목에서 멀어질수록 줄어드는 비율을 곱해, 그 삼각형 자리의 그림 색을 아래팔 평균 쪽으로 옮긴다.
# 사용: python3 handtone.py 모델폴더 [모델이름=hero_game.json]   (body.jpg를 고쳐 쓴다. 손끝은 FT(기본 0.55)만큼만 옮겨 손바닥·손끝이 조금 밝게 남음)
import json,sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
D=sys.argv[1]; M=json.load(open(os.path.join(D,sys.argv[2] if len(sys.argv)>2 else 'hero_game.json')))
FT=float(os.environ.get('FT','0.55')); K=float(os.environ.get('K','1.0'))
B=[b['name'] for b in M['bones']]; me=[x for x in M['meshes'] if x['name']=='body'][0]
P=np.array(me['pos']).reshape(-1,3); uv=np.array(me['uv']).reshape(-1,2); n=len(P)
si=np.array(me['skinIndex']).reshape(n,-1); sw=np.array(me['skinWeight']).reshape(n,-1); idx=np.array(me['idx']).reshape(-1,3)
isH=np.array([nm.startswith(('hand_','thumb_','index_','middle_','ring_','pinky_')) for nm in B])
hw=(sw*isH[si]).sum(1)
bone={b['name']:b for b in M['bones']}
im=np.asarray(Image.open(os.path.join(D,'body.jpg')).convert('RGB')).astype(float); H,W,_=im.shape
def px(k): p=uv[k]; return (p[:,0]*(W-1)).astype(int).clip(0,W-1),((1-p[:,1])*(H-1)).astype(int).clip(0,H-1)
fac=np.zeros(n)
for s in 'lr':
    wr=np.array(bone['hand_'+s]['head']); tip=np.array(bone['middle_03_'+s]['tail']); L=np.linalg.norm(tip-wr)
    side=np.array([B[i].endswith('_'+s) for i in si[np.arange(n),sw.argmax(1)]])
    t=np.clip(np.linalg.norm(P-wr,axis=1)/L,0,1); f=hw*(1-(1-FT)*t)
    fac=np.where(side,np.maximum(fac,f),fac)
    arm=[i for i in range(n) if side[i] and hw[i]<0.02 and np.linalg.norm(P[i]-wr)<0.6*L]
    hand=[i for i in range(n) if side[i] and hw[i]>0.98 and np.linalg.norm(P[i]-wr)<0.6*L]
    xa,ya=px(arm); xh,yh=px(hand); delta=(im[ya,xa].mean(0)-im[yh,xh].mean(0))*K
    print(s,'아래팔',im[ya,xa].mean(0).round(),'손',im[yh,xh].mean(0).round(),'옮김',delta.round())
    fm=Image.new('F',(W,H),0); dr=ImageDraw.Draw(fm)
    for tri in idx:
        if not side[tri].any() or fac[tri].max()<=0.001: continue
        xs,ys=px(tri); dr.polygon(list(zip(xs.tolist(),ys.tolist())),fill=float(fac[tri].mean()))
    from scipy.ndimage import gaussian_filter; fm=gaussian_filter(np.asarray(fm),3)
    im=im+fm[...,None]*delta[None,None,:]
Image.fromarray(im.clip(0,255).astype(np.uint8)).save(os.path.join(D,'body.jpg'),quality=92)
print('완료',os.path.join(D,'body.jpg'))
