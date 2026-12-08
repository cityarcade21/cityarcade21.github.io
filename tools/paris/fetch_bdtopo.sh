#!/bin/bash
# 파리 중심부 BD TOPO(프랑스 국토지리원, 인증키 필요 없음)를 받는다. 사용: bash fetch_bdtopo.sh 받을폴더
# 범위(BOX=위도0,경도0,위도1,경도1): 기본은 중심부 48.8435~48.8795, 2.286~2.355 (개선문·에펠탑 ~ 루브르·노트르담, 남쪽은 뤽상부르 공원·팡테옹, 북쪽은 생라자르역까지. 2026-12-07 남쪽 48.851→48.8435, 북쪽 48.877→48.8795). build_game_map.py에도 같은 BOX를 준다
# 파리 시내 전체(2026-12-04까지 쓰던 범위): FULL=1 BOX=48.8150,2.2240,48.9030,2.4700 bash fetch_bdtopo.sh raw_full  (FULL=1이면 파리 경계선 commune.json도 받는다)
OUT=${1:-raw}; mkdir -p "$OUT"; cd "$OUT"
BOX=${BOX:-48.8435,2.2860,48.8795,2.3550}
B="BBOX=$BOX,urn:ogc:def:crs:EPSG::4326"
U="https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature"
[ -n "$FULL" ] && curl -sL -m 120 "https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=BDTOPO_V3:commune&CQL_FILTER=code_insee='75056'&OUTPUTFORMAT=application/json" > commune.json
for T in batiment troncon_de_route surface_hydrographique zone_de_vegetation; do
  n=$(curl -sL -m 120 "$U&TYPENAMES=BDTOPO_V3:$T&RESULTTYPE=hits&$B" | grep -o 'numberMatched="[0-9]*"' | grep -o '[0-9]*'); echo "$T $n"
  for ((s=0;s<n;s+=5000)); do curl -sL -m 180 --retry 3 "$U&TYPENAMES=BDTOPO_V3:$T&COUNT=5000&STARTINDEX=$s&SORTBY=cleabs&OUTPUTFORMAT=application/json&$B" > ${T}_$s.json & done; wait
done
