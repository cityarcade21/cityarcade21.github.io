#!/bin/bash
# 아무 도시나 OSM 자료 받기(공통 도구). 사용:
#   BOX=남,서,북,동 bash tools/city/fetch_osm.sh 저장할파일.json
#   예) BOX=37.486,127.013,37.510,127.042 bash tools/city/fetch_osm.sh /tmp/seoul.json
# 받는 것: 건물, 차도, 공원·숲·풀밭, 물(호수·강 넓이, 여러 조각으로 된 relation 포함)
# overpass-api.de는 작업 환경에서 연결이 끊겨서 mail.ru 거울 서버를 먼저 쓴다(OVERPASS=주소로 바꿀 수 있음)
# 서버가 바쁘면(OSM3S 오류 html) 잠시 뒤 다시 받는다. 넓은 범위(3km 넘게)는 시간이 걸린다
OUT=${1:?저장할 파일 이름}; BOX=${BOX:?BOX=남,서,북,동 을 주세요}
URL=${OVERPASS:-https://maps.mail.ru/osm/tools/overpass/api/interpreter}
Q="[out:json][timeout:300];(
way[\"building\"]($BOX);way[\"highway\"]($BOX);
way[\"leisure\"~\"^(park|garden)$\"]($BOX);way[\"landuse\"~\"^(grass|forest|recreation_ground|village_green|meadow)$\"]($BOX);
way[\"natural\"~\"^(water|wood)$\"]($BOX);way[\"waterway\"=\"riverbank\"]($BOX);
relation[\"natural\"=\"water\"]($BOX);relation[\"leisure\"=\"park\"]($BOX);relation[\"building\"]($BOX);
);out body geom;"
for t in 1 2 3 4; do
  curl -s -m 600 --data-urlencode "data=$Q" "$URL" -o "$OUT"
  head -c 1 "$OUT" | grep -q '{' && { ls -la "$OUT"; exit 0; }
  echo "서버가 바쁨, 다시 받기 $t"; sleep $((t*20))
done
exit 1
