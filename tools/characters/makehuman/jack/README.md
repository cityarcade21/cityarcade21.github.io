# 잭 (남자 캐릭터, 2026-12-07, 게임에는 넣지 않음)

케이(`../README.md`)와 같은 MakeHuman 스크립트로 만든 남자 캐릭터입니다.

## 정한 모습 (사용자 요청 2026-12-07)

- 이탈리아인(2026-12-07 2차, 처음엔 미국·한국 혼혈): `caucasian-male-young` 1.0, 콧대 조금 높고 길게(`nose-hump-incr` 0.25, `nose-scale-vert-incr` 0.15), 피부는 백인 남성 피부에 올리브빛
- 키 180cm(맨발, `make_jack.sh`가 크기를 자동 계산), 체중 90kg: 체중 평균→최대 55%, 근육은 2차에서 줄임(평균→최대 50%→15%)
- 검은 머리(`short02`를 검게 칠함), 갈색 눈(`brown_eye`), 진한 눈썹
- 안경: 2026-12-07 사용자 요청으로 뺌. 뿔테 안경 스크립트(`glasses.py`)는 남겨 두었고 `GLASSES=1`이면 다시 씌운다
- 머리 후보(`HAIR=`): short02(기본, 짧은 머리), short04(옆으로 넘긴 머리), h2445(커뮤니티 "Hair 05", culturalibre, CC0, 웨이브), h2809(커뮤니티 "Short Messy Hair", Cortu, CC0). 커뮤니티 머리는 `sys/comm/h<번호>/`에 받아 둔다(받는 법은 ../README.md 1번). "male short hair"(220)와 "mhair02"(2892)는 파일 머리글이 AGPL3라 쓰지 않음
- 흰 와이셔츠 + 검은 슬랙스: 기본 `male_casualsuit01`(셔츠+청바지)을 다시 칠함(`tex_jack.py`), 검은 구두 `shoes04`

## 만들기

- `bash make_jack.sh <재료폴더> <출력폴더>`(15초쯤). 재료 받는 곳은 `../README.md` 1번. 결과: 고해상도 `jack.json`(뼈대 53개, 표정 34개, 이·혀, 안경)과 가벼운 `game/jack_game.json`(삼각형 10,606개, 표정 없음)
- 저장소에는 가벼운 모델 `game/`만 둔다(그림 포함 약 1.1MB). 고해상도는 스크립트로 다시 만든다
- 사진: `MHDIR=<출력> MODEL=jack.json python3 ../gallery/run.py <shots.json> <접두어>`

## 결과

- `preview/jack_v1.jpg`: 1차 시안(혼혈, 근육 적당)
- `preview/jack_hair.jpg`: 머리 후보 4개(안경 뺀 뒤), `preview/jack_kay.jpg`: 최신 케이(Room1009 고해상도 몸 + tee_01 옷, `kay_latest.py`로 합침)와 키 비교
- `preview/jack_v2.jpg`: 2차 시안(이탈리아인, 근육 줄임). 같은 순서: 정면, 3/4, 옆, 뒤, 얼굴 정면, 얼굴 3/4 미소

## 알려진 한계

- 셔츠 그림이 원래 청바지 세트라 셔츠가 바지 밖으로 나와 있고 조금 헐렁하다(넣어 입은 모습 아님)
- 머리카락 가장자리(이마 위)에 두피가 밝게 비친다
- 정면 사진의 허벅지 검은 무늬는 손 그림자다(팔을 벌리면 사라짐)
- 가벼운 모델은 안경테가 조금 각지고, 셔츠 깃 옆에 살이 살짝 비친다
