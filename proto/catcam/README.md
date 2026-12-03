# 펫캠 고양이 — 실사 재료 성능 시험 (proto/catcam)

1인칭 고양이가 집 안에서 물건을 떨어뜨리는 게임 컨셉의 **성능 시험**입니다. 게임 규칙은 아직 없고, 탁자 위 물건을 앞발로 쳐서 떨어뜨리는 것만 됩니다.
드라이브 게임(시티 아케이드)과는 별개이며, 작업 브랜치에만 있고 main에 올리거나 배포하지 않습니다.

## 여는 법

- `proto/catcam/`에서 `python3 -m http.server 8765` 후 `http://localhost:8765/?q=A`
- 조건: `?q=A` `?q=B` `?q=C` `?q=D`, 측정용 자동 모드 `&auto=1`(화면이 좌우로 돌고 앞발이 물건을 차례로 침), 렌더 비율 바꾸기 `&scale=0.5`
- 끌기 = 둘러보기, 탭 = 앞발(왼쪽 반은 왼발, 오른쪽 반은 오른발)
- 화면 왼쪽 아래에 FPS, 최저 FPS, 첫 화면 시간, 질감 메모리 어림값, 그리기 횟수, 삼각형 수

- 휴대폰으로 보기: claude.ai 비공개 페이지 https://claude.ai/artifact/GMu5DpFFSJy7MoYZCA66jG (기본 D, 아래 A~D 단추로 바꿈). Artifact는 .bin·.hdr 파일을 내주지 않아, 그쪽 사본은 모델 데이터를 .gltf 안에 넣고(.gltf.json) HDRI는 base64 글자(.hdr.txt)로 바꿔 올렸다. 조건은 주소 뒤 `#A`처럼 고른다

## 조건

- A: 실사 재료 그대로. 2K 질감, HDRI 조명(1K), 그림자(2048), 화분 포함, 기기 해상도(최대 2배), 안티에일리어싱
- B: A와 같은 장면 + 펫캠 후처리. 렌더 해상도 화면의 50%, 노이즈, 색 빠짐, 비네트, 광각 휘어짐, 주사선, REC·날짜·시각 표시
- C: 가벼운 설정. 512 질감, HDRI 대신 코드로 만든 반사(RoomEnvironment, 내려받기 없음), 그림자 끔, 화분 뺌, 해상도 1배, 안티에일리어싱 끔
- D: C + 펫캠 후처리(렌더 해상도 35%)

## 파일

- `index.html` 시험 페이지 전체
- `vendor/` three.js r128(저장소 `lib/`의 복사본), GLTFLoader, RGBELoader, RoomEnvironment (MIT, `vendor/THREE-LICENSE`)
- `assets/512/` 512 질감 버전(저장소에 포함)
- `assets/hdri/lythwood_room_1k.hdr` 실내 HDRI
- `assets/2k/` 원본 2K 재료(약 35MB). **용량 때문에 저장소에 넣지 않았다**(`.gitignore`). 아래 명령으로 다시 받는다
- `tools/fetch_assets.py` Poly Haven에서 재료 받기: `python3 tools/fetch_assets.py assets`
- `tools/make_512.py` 2K에서 512 버전 만들기: `python3 tools/make_512.py assets/2k assets/512`
- `tools/bench.js` 측정 스크립트: `node tools/bench.js 4 A,B,C,D 12` (CPU 배수, 조건, 측정 초)
- `results/` 측정 결과(json)와 스크린샷

## 재료 출처와 라이선스

모두 [Poly Haven](https://polyhaven.com)에서 받았고 라이선스는 **CC0**(공공 저작물, 상업 사용 가능, 출처 표기 의무 없음)입니다. 고마움의 뜻으로 만든 사람을 적어 둡니다.

- Sofa 01 (Sofa_01) — Kirill Sannikov
- Coffee Table 01 (CoffeeTable_01) — Fernando Quinn
- Classic Console 01 (ClassicConsole_01) — Kirill Sannikov
- Arm Chair 01 (ArmChair_01) — Kirill Sannikov
- Potted Plant 01 (potted_plant_01) — Rico Cilliers
- Ceramic Vase 01 (ceramic_vase_01) — James Ray Cock
- Ceramic Vase 03 (ceramic_vase_03) — James Ray Cock
- Brass Vase 01 (brass_vase_01) — Rico Cilliers
- Jug 01 (jug_01) — Kuutti Siitonen
- 바닥 질감 Wood Floor (wood_floor) — Dimitrios Savva
- 벽 질감 Beige Wall 001 (beige_wall_001) — Dimitrios Savva, Rico Cilliers
- HDRI Lythwood Room (lythwood_room) — Greg Zaal

고양이 앞발은 코드로 만든 단순한 모양(구·원기둥 + 코드로 그린 털 무늬)입니다.

## 측정 결과 (2026-12-03)

환경: Playwright Chromium, 휴대폰 세로 390×844(2배 화면), 빠른 4G 회선 흉내(9Mbps, 지연 150ms), 캐시 끔, 자동 모드 12초.
**주의: 이 서버에는 그래픽 카드가 없어 SwiftShader(CPU로 그리는 소프트웨어 그래픽)로 그렸다.** 그래서 FPS는 실제 휴대폰보다 훨씬 낮고, 화면을 채우는 픽셀 수에 크게 좌우된다. CPU 느리게(4배→6배)는 페이지 쪽 계산에만 걸려서 FPS가 거의 안 바뀌었다. 절대값보다 **조건끼리의 차이**로 읽어야 한다. 실제 휴대폰 숫자는 Artifact 페이지로 직접 확인이 필요하다.

CPU 4배 느리게
- A 원본: 첫 화면 38.4초, 내려받기 36.6MB(요청 60개), 평균 1.4 FPS(최저 1.2), 질감 그래픽 메모리 어림 787MB, 삼각형 30.7만, 캔버스 780×1688
- B 원본+펫캠 50%: 첫 화면 38.2초, 36.6MB, 평균 7.4 FPS(최저 1.8), 787MB
- C 가벼움: 첫 화면 6.1초, 3.6MB(요청 51개), 평균 9.1 FPS(최저 6.7), 43MB, 삼각형 5.4만, 캔버스 390×844
- D 가벼움+펫캠 35%: 첫 화면 6.6초, 3.6MB, 평균 26.7 FPS(최저 12), 43MB

CPU 6배 느리게
- A: 39.6초, 1.3 FPS(최저 0.9) / B: 40.8초, 7.1 FPS(최저 1.4) / C: 6.8초, 9.0 FPS(최저 7.5) / D: 6.6초, 24.6 FPS(최저 12)

JS 메모리(힙)는 모든 조건에서 4~6MB로 차이가 없다. 무거운 건 그래픽 메모리(질감)다.

화질 비교: `results/compare_all.jpg`(전체 화면), `results/compare_zoom.jpg`(가운데 확대). 같은 자리에서 A, B, C, D, 가벼움+펫캠 50%·25%를 찍었다.

읽은 것
- 2K 원본(A)은 휴대폰에 맞지 않는다. 질감만 그래픽 메모리 약 0.8GB를 차지해 실제 휴대폰에서는 탭이 죽을 가능성이 크고, 4G에서 첫 화면까지 40초 가까이 걸린다
- 가장 무거운 건 화분 하나(삼각형 17.6만, 5.3MB)였다. 실사 재료는 모델마다 무게 편차가 커서 하나씩 골라야 한다
- 512 질감 + 펫캠(D)은 내려받기 1/10, 질감 메모리 1/18, FPS는 같은 장면 C보다 약 3배
- 펫캠 효과가 화질 차이를 꽤 숨긴다: 확대 비교에서 B(2K)와 D(512)의 차이가 원본끼리(A·C)보다 훨씬 작다. 다만 렌더 비율 25%는 무늬가 뭉개지고, 35~50%가 적당해 보인다
- 걸리는 점: HDRI를 빼면(C·D) 나무 탁자가 회색으로 보이는 등 실내 색감이 빠진다. 펫캠의 색 빠짐이 일부 가리지만, 작은 HDRI(예: 256 크기 미리 계산) 또는 구운 조명이 필요해 보인다
