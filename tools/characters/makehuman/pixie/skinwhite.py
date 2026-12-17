# 피부를 새하얗게: 채도를 낮추고 흰색 쪽으로 섞는다. 사용: python3 -I skinwhite.py <skin.jpg> <결과.jpg> [섞는 정도 0~1]
import sys,numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float); k=float(sys.argv[3]) if len(sys.argv)>3 else 0.6
g=a.mean(2,keepdims=True); a=a*0.45+g*0.55          # 채도 낮춤
a=a*(1-k)+np.array([252,248,250])*k                   # 흰색 쪽으로
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(sys.argv[2],quality=92)
