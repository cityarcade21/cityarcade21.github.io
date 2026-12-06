#!/bin/bash
# 피지(시가토카) OSM 자료 받기. tools/lofoten/fetch_osm.sh에 강(waterway)·모래·해변·습지(natural=sand|beach|wetland), 강 넓이(water=river)를 더 받는다
#   BOX=남,서,북,동 bash tools/fiji/fetch_osm.sh 저장할파일.json   (기본 BOX: 게임 범위 177.49~177.56, -18.185~-18.135 둘레 약 2.5km 더)
OUT=${1:?저장할 파일 이름}; BOX=${BOX:--18.21,177.465,-18.11,177.585}
URL=${OVERPASS:-https://maps.mail.ru/osm/tools/overpass/api/interpreter}
Q="[out:json][timeout:300];(
way[\"building\"]($BOX);way[\"highway\"]($BOX);
way[\"leisure\"~\"^(park|garden|golf_course)$\"]($BOX);way[\"landuse\"~\"^(grass|forest|recreation_ground|village_green|meadow|farmland|orchard)$\"]($BOX);
way[\"natural\"~\"^(water|wood|coastline|bare_rock|scrub|heath|sand|beach|wetland|grassland)$\"]($BOX);relation[\"natural\"~\"^(water|bare_rock|sand|beach|wetland)$\"]($BOX);
way[\"waterway\"~\"^(river|stream|riverbank)$\"]($BOX);
node[\"natural\"=\"peak\"]($BOX);node[\"place\"]($BOX);node[\"amenity\"~\"^(fuel|marketplace)$\"]($BOX);way[\"amenity\"~\"^(fuel|marketplace)$\"]($BOX);
);out body geom;"
for t in 1 2 3 4; do
  curl -s -m 600 --data-urlencode "data=$Q" "$URL" -o "$OUT"
  head -c 1 "$OUT" | grep -q '{' && { ls -la "$OUT"; exit 0; }
  echo "서버가 바쁨, 다시 받기 $t"; sleep $((t*20))
done
exit 1
