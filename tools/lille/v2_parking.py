# V2 쇼핑몰 둘레 지상 주차장 모양을 OSM에서 받아 extras.js에 넣을 JS 한 줄로 찍는다(2026-12-09)
# python3 tools/lille/v2_parking.py > 결과.txt  → cities/lille/extras.js 의 const V2_LOTS=... 줄을 바꿈
import json,subprocess,sys
Q='[out:json][timeout:60];way["amenity"="parking"]["parking"="surface"](50.612,3.118,50.6215,3.134);out geom;'
r=subprocess.run(['curl','-s','-m','120','https://maps.mail.ru/osm/tools/overpass/api/interpreter','--data-urlencode','data='+Q],capture_output=True,text=True).stdout
d=json.loads(r);out=[]
for e in d['elements']:
  g=e.get('geometry') or []
  P=[(round((p['lon']-3.136)*70700),round(-(p['lat']-50.618)*110574)) for p in g]
  if len(P)<4:continue
  a=abs(sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))))/2
  if a<400:continue
  out.append([c for p in P[:-1] for c in p])
print('const V2_LOTS='+json.dumps(out,separators=(',',':'))+';   // tools/lille/v2_parking.py (OSM 지상 주차장, m)')
print(len(out),'lots',file=sys.stderr)
