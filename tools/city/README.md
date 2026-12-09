# 새 도시 만들기 (OpenStreetMap 공통 도구)

어느 도시든 OSM 자료로 게임 지도를 만든다. 파리처럼 500m 칸 파일(tiles/)로 나눠서 넓은 도시도 빨리 열린다.

1. 자료 받기 (범위는 게임 범위보다 200m쯤 넓게, 남,서,북,동 순서)

   ```bash
   BOX=35.650,139.690,35.670,139.712 bash tools/city/fetch_osm.sh /tmp/raw.json
   ```

2. 지도 만들기 (`--box`는 게임 범위, 서,남,동,북 순서. `--origin`은 원점 경위도, 없으면 범위 한가운데)

   ```bash
   python3 tools/city/build_osm_city.py /tmp/raw.json cities/<id> --box 139.692,35.652,139.710,35.668 --origin 139.7016,35.6595 --names name:en --city-js Tokyo
   ```

   - 만드는 것: `cities/<id>/map.js`, `cities/<id>/tiles/t_i_j.json`(건물·녹지). `--no-tiles`면 서울처럼 한 파일
   - `--city-js 이름`: `city.js`가 없을 때만 시작용 `city.js`를 만든다. 시간대 `tz`, 시작 자리 `start`(거리 이름 `street`도), 명소 `landmarks`, 모양 `style`은 손으로 채운다
   - `--max-levels N`: 높이를 모르는 건물을 1~N층으로 (작은 마을. 엘 찰텐은 2)
   - `--names`: 거리 이름으로 볼 OSM 태그 순서(기본 `name:en,name`). 게임 글자는 영어라 영어를 안 쓰는 나라는 `name:en`만
   - 끝에 길·건물 수, 높이를 짐작한 건물 수, 칸 수를 알려 준다

3. 목록에 한 줄: `index.html`의 `<!--CITY-LOAD-->` 안 `ALL`에 `{id:'<id>',name:'Tokyo',country:'Japan',goal:20000,test:1}` (도시 전용 코드 `extras.js`가 있으면 `extras:1`)

4. 시험: 저장소 맨 위에서 `python3 -m http.server 8802 --bind 127.0.0.1`을 띄우고

   ```bash
   node tools/tests/cities_smoke.js
   ```

   모든 도시를 열어 오류·404·출발(차가 움직이는지)·거리 이름을 본다. 실제 사이트는 주소를 붙인다: `node tools/tests/cities_smoke.js https://cityarcade21.github.io/`

지도 출처 표시는 `credit:'Map data: © OpenStreetMap contributors (ODbL)'` (시작용 city.js에 들어 있음).
2026-12-03에 시부야 둘레(1.6×1.8km, 건물 7,700채, 칸 25개, 644KB)로 만들어 엔진에서 열고 달려 봄.

- `--cut 서,남,동,북`(여러 번 가능): 네모 범위에서 모서리를 뺀다. 그 안 차도는 바리케이드(릴 골프장, 2026-12-09)

## 건물이 차도 안으로 들어온 도시 (오래된 골목 동네)

`python3 tools/city/clip_buildings.py cities/<id>` (`--dry`로 먼저 수만 보기). 길 둘레 띠(반폭 + 0.4m)를 건물 윤곽에서 빼낸다. 지도를 다시 만들 때마다 다시 돌린다. shapely 필요. 카트만두에 적용(2026-12-05), 방콕은 14%쯤 겹침(적용 안 함)

## 맨해튼 (NYC Open Data)

맨해튼만 OSM이 아니라 NYC Open Data(도로 중심선 CSCL, 건물 윤곽, 물가선)로 만든다: `python3 tools/city/build_nyc_manhattan.py <자료 폴더>`. 자료 받는 주소와 순서는 그 파일 맨 위에 있다. 옛 지도(`git show 055d986:cities/manhattan/map.js`)에서 겹치는 구역의 건물·광장·공원을 옮기므로 옛 지도 파일도 자료 폴더에 둔다. 영역은 파일 안 `BOX`, 강변 도로와 잇는 거리는 `FDR_LINKS`.
