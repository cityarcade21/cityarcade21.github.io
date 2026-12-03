# Poly Haven(CC0)에서 시험용 재료를 받는다. 사용: python3 tools/fetch_assets.py assets
import json, os, sys, urllib.request
op=urllib.request.build_opener(); op.addheaders=[('User-Agent','catcam-proto/0.1')]; urllib.request.install_opener(op)
OUT = sys.argv[1]
MODELS = ["Sofa_01","CoffeeTable_01","ClassicConsole_01","ArmChair_01","potted_plant_01",
          "ceramic_vase_01","brass_vase_01","jug_01","ceramic_vase_03"]
TEX = ["wood_floor","beige_wall_001"]
HDRI = "lythwood_room"
def get(url, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path): return
    urllib.request.urlretrieve(url, path)
def files(a): return json.load(urllib.request.urlopen("https://api.polyhaven.com/files/"+a))
meta={}
for res in ["2k"]:
    for m in MODELS:
        g = files(m)["gltf"][res]["gltf"]
        d = f"{OUT}/{res}/models/{m}"
        get(g["url"], f"{d}/{m}.gltf")
        for rel,inc in g["include"].items(): get(inc["url"], f"{d}/{rel}")
    for t in TEX:
        f = files(t)
        for key,name in [("Diffuse","diff"),("nor_gl","nor"),("arm","arm")]:
            u = f[key][res]["jpg"]["url"]; get(u, f"{OUT}/{res}/tex/{t}_{name}.jpg")
for r in ["1k"]:
    get(files(HDRI)["hdri"][r]["hdr"]["url"], f"{OUT}/hdri/{HDRI}_{r}.hdr")
for a in MODELS+TEX+[HDRI]:
    info=json.load(urllib.request.urlopen("https://api.polyhaven.com/info/"+a))
    meta[a]={"name":info.get("name"),"authors":list(info.get("authors",{}).keys())}
json.dump(meta, open(f"{OUT}/credits.json","w"), indent=1, ensure_ascii=False)
print("ok")
