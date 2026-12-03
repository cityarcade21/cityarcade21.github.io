#!/bin/bash
# 파리 중심부 BD TOPO(프랑스 국토지리원, 인증키 필요 없음)를 받는다. 사용: bash fetch_bdtopo.sh 받을폴더
# 범위: 위도 48.851~48.877, 경도 2.286~2.355 (개선문·에펠탑 ~ 루브르·노트르담)
OUT=${1:-raw}; mkdir -p "$OUT"; cd "$OUT"
B="BBOX=48.8510,2.2860,48.8770,2.3550,urn:ogc:def:crs:EPSG::4326"
U="https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature"
for T in batiment troncon_de_route surface_hydrographique zone_de_vegetation; do
  n=$(curl -sL -m 120 "$U&TYPENAMES=BDTOPO_V3:$T&RESULTTYPE=hits&$B" | grep -o 'numberMatched="[0-9]*"' | grep -o '[0-9]*'); echo "$T $n"
  for ((s=0;s<n;s+=5000)); do curl -sL -m 180 --retry 3 "$U&TYPENAMES=BDTOPO_V3:$T&COUNT=5000&STARTINDEX=$s&SORTBY=cleabs&OUTPUTFORMAT=application/json&$B" > ${T}_$s.json & done; wait
done
