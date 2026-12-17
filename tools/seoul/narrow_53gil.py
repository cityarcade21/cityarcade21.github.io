# 서울 map.js: 우성5차 남쪽 강남대로53길(x -161~78m 구간)을 13.2m → 9m로 좁힌다(2026-12-09 사용자 요청 "아파트 앞 대로변이 너무 넓다", seoul4).
# 지도를 build_osm_map.py로 다시 만들면 되돌아가므로 그 뒤에 다시 돌린다. 여러 번 돌려도 같다. 쓰는 법: python3 tools/seoul/narrow_53gil.py cities/seoul/map.js
import json,sys
p=sys.argv[1];s=open(p,encoding='utf-8').read();i=s.index('window.CITY_MAP=')+len('window.CITY_MAP=');head=s[:i];j=s.rindex('}')+1;M=json.loads(s[i:j]);tail=s[j:]
rid=M['names'].index('Gangnam-daero 53-gil');N=M['nodes'];n=0
for e in M['edges']:
  if e[4]!=rid:continue
  xs=[N[2*e[0]]/10,N[2*e[1]]/10]
  if min(xs)>=-162 and max(xs)<=79 and e[2]!=90:e[2]=90;n+=1
print('좁힌 구간',n)
open(p,'w',encoding='utf-8').write(head+json.dumps(M,ensure_ascii=False,separators=(',',':'))+tail)
