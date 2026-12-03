# 2k 재료에서 512 버전을 만든다: 질감을 512로 줄이고 gltf 안의 그림 주소를 고친다.
import os, sys, json, shutil, glob
from PIL import Image
SRC, DST = sys.argv[1], sys.argv[2]   # assets/2k  assets/512
for g in glob.glob(f"{SRC}/models/*/*.gltf"):
    d = os.path.dirname(g); name = os.path.basename(d); od = f"{DST}/models/{name}"
    if name == "potted_plant_01": continue  # 가벼운 조건에서는 화분을 뺀다
    os.makedirs(f"{od}/textures", exist_ok=True)
    j = json.load(open(g))
    for b in j.get("buffers", []): shutil.copy(f"{d}/{b['uri']}", f"{od}/{b['uri']}")
    for im in j.get("images", []):
        src = f"{d}/{im['uri']}"; new = im['uri'].replace("_2k", "_512")
        Image.open(src).convert("RGB").resize((512, 512), Image.LANCZOS).save(f"{od}/{new}", quality=82)
        im['uri'] = new
    json.dump(j, open(f"{od}/{name}.gltf", "w"))
os.makedirs(f"{DST}/tex", exist_ok=True)
for t in glob.glob(f"{SRC}/tex/*.jpg"):
    Image.open(t).convert("RGB").resize((512, 512), Image.LANCZOS).save(f"{DST}/tex/{os.path.basename(t)}", quality=82)
print("done")
