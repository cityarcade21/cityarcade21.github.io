#!/bin/bash
# 로포텐 OSM 자료 받기. tools/city/fetch_osm.sh와 같고, 바다를 만들 해안선(natural=coastline)과 산봉우리(natural=peak, 높이 ele)를 더 받는다
#   BOX=남,서,북,동 bash tools/lofoten/fetch_osm.sh 저장할파일.json   (기본 BOX: 모스케네스섬 레이네~함뇌위 둘레)
OUT=${1:?저장할 파일 이름}; BOX=${BOX:-67.88,12.95,68.00,13.25}
URL=${OVERPASS:-https://maps.mail.ru/osm/tools/overpass/api/interpreter}
Q="[out:json][timeout:300];(
way[\"building\"]($BOX);way[\"highway\"]($BOX);
way[\"leisure\"~\"^(park|garden)$\"]($BOX);way[\"landuse\"~\"^(grass|forest|recreation_ground|village_green|meadow)$\"]($BOX);
way[\"natural\"~\"^(water|wood|coastline|bare_rock|scrub|heath)$\"]($BOX);relation[\"natural\"~\"^(water|bare_rock)$\"]($BOX);
node[\"natural\"=\"peak\"]($BOX);node[\"place\"]($BOX);
);out body geom;"
for t in 1 2 3 4; do
  curl -s -m 600 --data-urlencode "data=$Q" "$URL" -o "$OUT"
  head -c 1 "$OUT" | grep -q '{' && { ls -la "$OUT"; exit 0; }
  echo "서버가 바쁨, 다시 받기 $t"; sleep $((t*20))
done
exit 1
