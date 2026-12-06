# 머리색을 조금 밝은 갈색으로 (2026-12-06, 얼굴 8번). python3 hairlight.py 모델.json  → 모델의 머리 그림 파일(모델 옆 폴더)을 그 자리에서 밝힌다
# final.sh가 머리 그림을 매번 새로 만든 뒤에 한 번만 부른다(같은 파일에 두 번 돌리면 두 번 밝아짐)
import json, os, sys
import numpy as np
from PIL import Image
M = json.load(open(sys.argv[1])); t = [m for m in M['meshes'] if m['name'] == 'hair'][0]['tex']; p = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), t)
x = np.asarray(Image.open(p).convert('RGBA')).astype(float); x[..., :3] = np.clip(x[..., :3] * np.array([1.2, 1.12, 1.04]) + np.array([8, 5, 2]), 0, 255)
Image.fromarray(x.astype('uint8'), 'RGBA').save(p); print('hairlight:', t)
