# 펫캠 고양이 — 실사 재료 성능 시험 (proto/catcam)

1인칭 고양이가 집 안에서 물건을 떨어뜨리는 게임 컨셉의 **성능 시험**입니다. 게임 규칙은 아직 없고, 탁자 위 물건을 앞발로 쳐서 떨어뜨리는 것만 됩니다.
드라이브 게임(시티 아케이드)과는 별개이며, 작업 브랜치에만 있고 main에 올리거나 배포하지 않습니다.

## 여는 법

- `proto/catcam/`에서 `python3 -m http.server 8765` 후 `http://localhost:8765/?q=A`
- 조건: `?q=A` `?q=B` `?q=C` `?q=D`, 측정용 자동 모드 `&auto=1`(화면이 좌우로 돌고 앞발이 물건을 차례로 침), 렌더 비율 바꾸기 `&scale=0.5`
- 끌기 = 둘러보기, 탭 = 앞발(왼쪽 반은 왼발, 오른쪽 반은 오른발)
- 화면 왼쪽 아래에 FPS, 최저 FPS, 첫 화면 시간, 질감 메모리 어림값, 그리기 횟수, 삼각형 수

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

## 측정 결과

(아래 "측정 결과" 절에 숫자를 적는다)
