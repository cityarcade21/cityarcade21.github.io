# 자연 코스 지형 도구 (NATURE_PLAN 4·5)

높이 자료(Copernicus GLO-30, 30m, 무료)로 `cities/<id>/terrain.js`(`window.CITY_TERRAIN`)를 만든다. 엔진(index.html `GND`·`HZ`)이 그린다.

```bash
python3 tools/nature/build_nature.py cities/<id> --dem /tmp/dem --snow-deg 6
```

- 만드는 것
  - 땅 그물(가까운 산, 2층): 길은 평평하게(높이 0). 길에서 36m 안과 건물 둘레는 0, 95m에서 제 높이
  - 하늘 지평선 `hz`(먼 산, 1층): 원점에서 방위 0.5도마다 3~60km 안 산의 가장 높은 높이각(지구 곡률 포함). 엔진이 하늘 그림 지평선에 그린다(도시에 `CX.skyPaint`가 있으면 그쪽이 먼저)
  - 땅 종류 `c`: 0 풀 1 바위 2 모래 3 바다(map.js `nat`의 rock·beach·sea·stack, `water`로 칠함. 나머지는 `--base`)
- 높이 자료 1도 칸을 `--dem` 폴더에 자동으로 받는다(바다라 없는 칸은 높이 0)
- 선택: `--keep=경도,위도`(누르지 않을 건물, 여러 번), `--no-mesh`(하늘 지평선만, 땅 그물은 안 그림), `--pal '{"kinds":["#풀","#바위","#모래","#바다"],"snowLine":[1~12월 m]}'`, `--snow-deg 6`(이 높이각보다 높은 봉우리 끝을 눈으로), `--step 25`, `--pad 250`, `--hz-km 60`, `--out 폴더`, `--hz-only`(하늘 지평선만, 파일 몇 KB), `--ex 1.8`(하늘 산 높이 배율. 30m 자료는 뾰족한 봉우리를 낮게 뭉갬)
- 도시 목록 `ALL`에 `terrain:1`을 붙여야 엔진이 terrain.js를 읽는다
- 출처 표시(city.js credit에 덧붙임): `Elevation: Copernicus GLO-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the European Union and ESA`

2026-12-03 시험
- 비크: 지금 terrain.js와 높이 차이 평균 0.07m. 비크 도구의 해변 넓히기 규칙만 빠짐. 지평선은 북쪽 산·빙하가 4~6도
- 엘 찰텐: 지평선에 피츠로이가 북서(299도) 10도로 섬. 적용은 안 함(화면 변경이라 시안·승인 뒤)
- 엘 찰텐(2026-12-04 적용, 시안 5 B안): `--hz-only --ex 1.8 --snow-deg 8`
