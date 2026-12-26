# 아랫니 사이 어두운 부분의 색을 연한 회색으로 바꾼다(2026-12-14 자산2 사용자 "아랫니 사이의 어두운 부분 색 자체를 연한 회색으로").
# 아랫니 = base.json teeth 조각에서 mouth-open 모양이 움직이는 점들. 그 삼각형들이 덮는 그림 자리만 고친다(잇몸 붉은 곳 제외).
# 사용: python3 -I teeth_gray.py <base.json> <teeth.jpg> <저장.jpg> [회색=200] [어둡다고 볼 밝기=170]
import sys,json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
bj,src,dst=sys.argv[1:4];G=int(sys.argv[4]) if len(sys.argv)>4 else 200;TH=float(sys.argv[5]) if len(sys.argv)>5 else 170
m=[x for x in json.load(open(bj))['meshes'] if x['name']=='teeth'][0]
low=set(m['morph']['mouth-open']['i']);uv=np.array(m['uv']);I=m['idx']
im=Image.open(src).convert('RGB');W,H=im.size
mask=Image.new('L',(W,H),0);d=ImageDraw.Draw(mask)
for t in range(0,len(I),3):
    a,b,c=I[t:t+3]
    if a in low and b in low and c in low:
        d.polygon([(uv[k][0]*W,(1-uv[k][1])*H) for k in (a,b,c)],fill=255)
M=nd.binary_dilation(np.asarray(mask)>0,iterations=8)
A=np.asarray(im).astype(float);L=A.mean(2);red=A[...,0]-A[...,1]>40
sel=M&~red&(L<TH)
w=np.clip((TH-L)/40,0,1)[...,None]*sel[...,None]     # 어두울수록 회색에 가깝게(경계 부드럽게)
out=A*(1-w)+np.array([G,G,G])*w
Image.fromarray(out.astype(np.uint8)).save(dst,quality=92)
Image.fromarray((M*255).astype(np.uint8)).save(dst+'.mask.png')
print('lower px',M.sum(),'changed',sel.sum())
