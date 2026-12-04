#!/bin/bash
# 비크(아이슬란드) OSM 자료 받기. 사용: bash tools/vik/fetch_osm.sh 저장할파일.json
# 범위는 BOX(남,서,북,동)로 바꿀 수 있다. 서버가 바쁘면(OSM3S 오류 html) 잠시 뒤 다시 돌린다.
# overpass-api.de는 작업 환경에서 연결이 끊겨서 mail.ru 거울 서버를 쓴다
OUT=${1:-raw.json}; BOX=${BOX:-63.394,-19.068,63.460,-18.952}
Q="[out:json][timeout:180];(way[\"building\"]($BOX);way[\"highway\"]($BOX);way[\"natural\"]($BOX);relation[\"natural\"]($BOX);way[\"landuse\"]($BOX);way[\"amenity\"=\"place_of_worship\"]($BOX);way[\"waterway\"]($BOX););out body geom;"
for t in 1 2 3 4; do
  curl -s -m 280 --data-urlencode "data=$Q" https://maps.mail.ru/osm/tools/overpass/api/interpreter -o "$OUT"
  head -c 1 "$OUT" | grep -q '{' && { ls -la "$OUT"; exit 0; }
  echo "server busy, retry $t"; sleep $((t*20))
done
exit 1
