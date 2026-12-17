# 마녀 그림 만들기: python3 tex_witch.py <기본재료 sys> <출력>
# 창백한 피부, 은발(long01), 붉은 눈, 진한 눈썹·속눈썹, 검은 부츠
import os, sys, glob, numpy as np
from PIL import Image
S, OUT = sys.argv[1], sys.argv[2]
def L(p, mode="RGB", size=None):
    im = Image.open(S + "/" + p).convert(mode)
    if size: im = im.resize(size)
    return np.asarray(im).astype(float)
def save(a, fn, mode="RGB"):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), mode); im.thumbnail((1024, 1024)); im.save(OUT + "/" + fn, quality=92)
sk = L("skins/young_caucasian_female/young_lightskinned_female_diffuse.png", size=(2048, 2048))
g = sk.mean(2, keepdims=True); sk = (g + (sk - g) * 0.6) * np.array([1.05, 1.05, 1.09]) + 10   # 채도 낮추고 조금 밝게(창백)
save(sk, "skin_base.jpg")
Image.fromarray(np.clip(sk, 0, 255).astype(np.uint8)).save(OUT + "/skin_base.png")
import os
HS = os.environ.get("HAIRSRC", "hair/long01/long01_diffuse.png")   # 다른 머리 그림(sys 아래 경로). "none"이면 그림 없는 머리(은색 한 장)
b = L(HS, "RGBA") if HS != "none" else np.dstack([np.full((64, 64, 3), 128.), np.full((64, 64), 255.)])
l = b[..., :3].mean(2) / 255.; m = b[..., 3] > 40
lo, hi = np.percentile(l[m], 5), np.percentile(l[m], 95); l = np.clip((l - lo) / max(hi - lo, 1e-3), 0, 1)
b[..., :3] = (0.62 + 0.45 * l)[..., None] * np.array([226, 228, 240]); save(b, "hair.png", "RGBA")   # 은발
if os.environ.get("HAIRSRC2"):   # 섞어 쓰는 둘째 머리(hair2) 그림
    b = L(os.environ["HAIRSRC2"], "RGBA"); l = b[..., :3].mean(2) / 255.; m = b[..., 3] > 40
    lo, hi = np.percentile(l[m], 5), np.percentile(l[m], 95); l = np.clip((l - lo) / max(hi - lo, 1e-3), 0, 1)
    b[..., :3] = (0.5 + 0.55 * l)[..., None] * np.array([222, 224, 236]); save(b, "hair2.png", "RGBA")
e = L("eyes/materials/brown_eye.png", "RGBA"); r, gg, bb = e[..., 0], e[..., 1], e[..., 2]
sat = e[..., :3].max(2) - e[..., :3].min(2); lum = e[..., :3].mean(2); iris = (sat > 28) & (r > bb)
e[..., :3][iris] = (np.clip(lum[iris] / 85., 0.35, 1.7)[:, None] * np.array([240, 36, 60]))   # 붉은 눈동자
save(e, "eye.png", "RGBA")
BW = os.environ.get("BROW", "eyebrow010")  # 눈썹 그림(eyebrow001~012)
br = L(f"eyebrows/{BW}/{BW}.png", "RGBA"); br[..., :3] = np.array([40, 36, 46]); br[..., 3] = np.clip(br[..., 3] * 1.7, 0, 255); save(br, "brow.png", "RGBA")
la = L("eyelashes/eyelashes02/eyelashes02.png", "RGBA"); la[..., :3] = 10; la[..., 3] = np.clip(la[..., 3] * 1.4, 0, 255); save(la, "lash.png", "RGBA")
s = L("clothes/shoes03/shoes03_diffuse.png"); l = s.mean(2); l = l / np.median(l[l > 8])
save(np.clip(l, .5, 2)[..., None] * np.array([26, 24, 28]), "shoes.jpg")
for src, dst in [("teeth/teeth_base", "teeth.jpg"), ("tongue/tongue01", "tongue.jpg")]:
    f = [x for x in glob.glob(S + "/" + src + "/*") if x.endswith(("png", "jpg")) and "normal" not in x and "spec" not in x][0]
    im = Image.open(f).convert("RGB"); im.thumbnail((256, 256)); im.save(OUT + "/" + dst)
print("ok")
