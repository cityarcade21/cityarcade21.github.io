# 브라 정장 바지만 바꿔 Room1009·게임 파일 다시 만들기: bash rebuild_bs.sh 바지.json
set -e
R=/home/user/cityarcade21.github.io; S=/tmp/claude-0/s/849271805083/scratchpad/kf; T=$R/tools/characters/makehuman/outfits
python3 - "$1" <<'PY'
import json,sys
R='/home/user/cityarcade21.github.io/';S='/tmp/claude-0/s/849271805083/scratchpad/kf/'
d=json.load(open(R+'room1009/outfits/brasuit.json'));p=json.load(open(sys.argv[1]))['meshes'][0]
p['name']='bspants';p['tex']='knitwide_06.jpg'
d['meshes']=[p if m['name']=='bspants' else m for m in d['meshes']]
json.dump(d,open(R+'room1009/outfits/brasuit.json','w'),separators=(',',':'))
x=json.loads(json.dumps(d));x['meshes']=[m for m in x['meshes'] if m['name']!='heels']
for k in ('heel','footMorph','noBase'):x.pop(k,None)
json.dump(x,open(S+'bs_in.json','w'),separators=(',',':'))
PY
cd $T
INS=0.04 python3 game_outfit.py $R/room1009/outfits/base.json $R/chars/kay/hero_game.json $S/bs_in.json $S/g_bs.json 3500 | tail -1
python3 - <<'PY'
import json
S='/tmp/claude-0/s/849271805083/scratchpad/kf/';G='/home/user/cityarcade21.github.io/chars/kay/outfits/'
H=[m for m in json.load(open(G+'kal.json'))['meshes'] if m['name']=='heels'][0]
d=json.load(open(S+'g_bs.json'));off={'bsjacket':(0,.5),'bsbra':(.5,.5),'bspants':(0,0)}
for m in d['meshes']:
  if m['name'] in off:o=off[m['name']];m['uv']=[[round(u*.47+o[0]+.015,4),round(v*.47+o[1]+.015,4)] for u,v in m['uv']];m['tex']='brasuit_01.jpg'
d['meshes'].append(H);d['noBase']=['shoes'];json.dump(d,open(G+'brasuit.json','w'),separators=(',',':'))
PY
python3 game_heels_pump.py $R/chars/kay/hero_game.json $R/chars/kay/outfits/brasuit.json | tail -1
Y0=2.1 Y1=-1.0 XS=0.6 python3 game_lap_crease.py $R/chars/kay/hero_game.json $R/chars/kay/outfits/brasuit.json bspants | tail -1
