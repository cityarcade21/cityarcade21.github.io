# 이 그림(teeth.jpg)의 이 사이 어두운 부분을 옅게: 어두운 정도를 a(기본 0.3 = 30%)만 남긴다. 잇몸(붉은 곳)은 그대로.
# 바탕 검정이 이 가장자리로 번져 이 사이가 짙어 보이는 것도 막으려고, 바탕을 가까운 이 색으로 채운다.
# 사용: python3 -I teeth_soften.py <원본.jpg> <저장.jpg> [a]   (2026-12-14 자산2, 사용자 "이빨 사이 색이 너무 짙다, 투명도 30%")
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
src,dst=sys.argv[1:3];a=float(sys.argv[3]) if len(sys.argv)>3 else .3
im=np.asarray(Image.open(src).convert('RGB')).astype(float)
L=im.mean(2);sat=im.max(2)-im.min(2)
red=(im[...,0]-im[...,1]>40)                     # 잇몸
isl=nd.binary_closing(L>18,iterations=2)          # 이·잇몸 조각
tooth=isl&~nd.binary_dilation(red,iterations=1)
# 이 조각마다 밝은 색(주변 최댓값을 흐린 것)을 기준으로 어두운 만큼을 a배로
ref=np.stack([nd.gaussian_filter(nd.maximum_filter(np.where(tooth,im[...,c],0),9),3) for c in range(3)],2)
out=im.copy()
dark=tooth[...,None]&(im<ref)
out=np.where(dark,ref+(im-ref)*a,out)
# 바탕 채우기: 가장 가까운 조각 점 색
idx=nd.distance_transform_edt(~isl,return_distances=False,return_indices=True)
fill=out[idx[0],idx[1]]
out=np.where(isl[...,None],out,fill)
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(dst,quality=92)
print('ok',tooth.sum(),'px')
