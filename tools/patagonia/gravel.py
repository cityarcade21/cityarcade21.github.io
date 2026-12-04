"""엘 찰텐 자갈길(비포장 차도) 목록 만들기.
사용: python3 tools/patagonia/gravel.py 받은OSM.json cities/patagonia/extras.js
OSM 차도 중 surface가 자갈·흙·다짐 등인 길을 게임 좌표(0.1m, 원점 -72.8878,-49.3305, 북쪽 -z)로 바꿔
extras.js의 /*GRAVEL*/ ... /*GRAVEL_END*/ 사이에 [반폭(0.1m), x0,z0,x1,z1,...] 목록으로 적는다.
차도 종류와 폭은 tools/city/build_osm_city.py와 같게 본다. 게임 범위(--box) 밖 점은 버린다"""
import json,math,sys,re
raw,out=sys.argv[1],sys.argv[2]
LON0,LAT0=-72.8878,-49.3305;W,S,E,N=-72.905,-49.355,-72.840,-49.310
kx=111320*math.cos(LAT0*math.pi/180);ky=110574
WIDTH={'secondary':13,'tertiary':11,'residential':7,'unclassified':7,'living_street':6.5,'service':6.5}
SOFT={'gravel','unpaved','compacted','fine_gravel','dirt','ground','earth','pebblestone','sand'}
els=json.load(open(raw))['elements'];rows=[]
for e in els:
    t=e.get('tags',{})
    if e['type']!='way' or t.get('highway') not in WIDTH or t.get('surface') not in SOFT or 'geometry' not in e: continue
    if t['highway']=='service' and not t.get('name'): continue   # 게임 지도에도 없는 이름 없는 골목
    pts=[]
    for p in e['geometry']:
        if W<=p['lon']<=E and S<=p['lat']<=N: pts+= [round((p['lon']-LON0)*kx*10),round(-(p['lat']-LAT0)*ky*10)]
        elif len(pts)>=4: rows.append([WIDTH[t['highway']]*5]+pts);pts=[]
        else: pts=[]
    if len(pts)>=4: rows.append([WIDTH[t['highway']]*5]+pts)
s=open(out).read()
js='/*GRAVEL*/'+json.dumps(rows,separators=(',',':'))+'/*GRAVEL_END*/'
s=re.sub(r'/\*GRAVEL\*/.*?/\*GRAVEL_END\*/',lambda m:js,s,flags=re.S)
open(out,'w').write(s)
print('자갈길',len(rows),'줄, 길이 m',round(sum(sum(math.hypot(r[i+2]-r[i],r[i+3]-r[i+1]) for i in range(1,len(r)-2,2)) for r in rows)/10))
