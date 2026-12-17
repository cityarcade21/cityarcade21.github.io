# OAK (참나무 인물, 2026-12-12 시작, 게임에는 아직 넣지 않음)

- 사용자 요청 "새인물가오갤나무" → 실제 캐릭터 그대로가 아닌 그 분위기의 새 인물(블랙레드·네이비스와 같은 방식). 콘셉트 시안 `docs/mockups/tree_char.png`에서 A안 "갈색 참나무 OAK" 선택
- 이번 범위: 3D 모델 시안까지. 이름·소개 문구("Grows on you.")·대사는 임시, 목소리·게임 연결은 모습 확정 뒤
- 만들기: `bash make_oak.sh <재료폴더> <출력폴더>`(재료는 `../README.md` 1번, 약 1분). 사진: `MHDIR=<출력> MODEL=oak.json python3 ../gallery/run.py stand_shots.json <접두어>`(stand_shots.json은 잭 것에 몸 광택 끄기만 더함)
- 몸(`oak.json`): 남자 몸, 마른 편, 목 굵게, 팔 길게. 옷·신발·머리카락·이·혀 없음
- `shape_oak.py`: 근육 굴곡 펴기, 귀 없앰, 코 낮춤, 입술 폄, 머리 위를 늘림(줄기 끝)
- `bark.py`: 껍질 무늬(칠과 굴곡이 같이 씀). `paint_oak.py`: 갈색 껍질·세로 결·갈라진 틈, 눈 둘레 어둡게, 웃는 입 줄
- `gear_oak.py`: 몸 살갗 굴곡, 머리 위 뾰족한 조각 왕관(crown), 큰 검은 눈 + 흰 반짝임(bigeye), 새잎(leaves: 머리 3장 + 손목 잔가지). 그림 `oak_gear.png`

## 3D 시안 4개 (`docs/mockups/oak_v1_4.jpg`, looks/a~d.json)

- A 기본 / B 굵은 줄기 몸(puff·smooth) / C 큰 머리·큰 눈(head·headw·eyer·nose) / D 진한 껍질·긴 왕관(bark·dark·light·relief·spikeh·spikes)
- 알려진 흠: 입 줄 아래로 아랫입술 굴곡이 비침, 왕관 조각이 널빤지처럼 평평함, 발은 사람 발 모양 그대로, 손목 잎이 옆으로 뻗음

## 귀여운 얼굴 5개 (2026-12-12 사용자: 몸은 B 굵은 줄기, "얼굴 안 무섭고 귀엽게 5종", `docs/mockups/oak_face_5.jpg`, looks/fa~fe.json)

- 몸 B(puff 0.16·smooth 20)는 shape_oak.py 기본값이 됨. 사진은 `face_shots.json`(전신 비스듬히 + 얼굴 정면 2장)
- A 큰 둥근 눈 / B 아기 얼굴(머리 크게·눈 아래로 넓게·볼터치) / C 반짝이는 왕눈(반짝임 2개) / D 웃는 눈(∩)·벌린 입 / E 길쭉한 눈·벌린 입·볼터치
- 값 추가: eye(눈 자리)·eyer(눈 크기)·glint·glint2(반짝임), eyetype('arc' 웃는 눈), socket(눈 둘레 어둡기), mw·mcurve·mtype('open' 벌린 입), blush(볼터치), cheek(볼 통통), hscale·hwide(머리 크기·너비), lip(입술 펴기)

## 작은 눈 얼굴 4개 (2026-12-12 사용자: "눈이 너무 크고 이상, 다른 종류로", `docs/mockups/oak_face2_4.jpg`, looks/ga~gd.json)

- A 작은 구슬 눈 / B 사람 같은 호박색 눈(eyetype 'real', 눈 그림 `oak_eye_real.png` = 기본 갈색 눈의 홍채만 호박색, 아직 make_oak.sh에 없음) / C 옆으로 긴 순한 눈 / D 작은 눈 + 잔가지 눈썹(brow)
- 흠: A·D는 검은 눈판 가장자리로 사람 눈꺼풀 선이 조금 비침

## 지금 확정된 모습 (2026-12-12 사용자 선택: 몸 B + 얼굴 D, `docs/mockups/oak_final.jpg`, looks/final.json)

- make_oak.sh 기본값이 final. 작은 세로 눈 + 잔가지 눈썹 + 볼터치, 머리 크게·넓게(hscale 1.15·hwide 1.2), 코 없음
- 고친 것: 머리 가지를 여섯 모 뿔로 바꾸고 밑동을 머리 겉면 안쪽에 묻음(head_r), 입 틈을 입 줄로 모음(seam), 눈꺼풀 펴기(lid)·눈알 뒤로, 발가락 뭉툭하게(toes)
- 남은 흠: 머리 가지 색이 살갗 결과 달라 이음매가 보임, 발은 아직 사람 발 모양에 가까움
- 다음: 게임용 가벼운 모델(decimate.py·textures_game.py, 블랙레드 make_br.sh 마지막 줄 참고), 이름·소개 문구·대사·목소리, 게임 연결

## 근육 후보 4개 (2026-12-12 사용자: "좀 더 근육 있게", `docs/mockups/oak_muscle_4.jpg`, bodies/m_a~m_d.json + looks/m_a~m_d.json)

- `OAK_BODY=oak/bodies/m_b.json OAK_LOOK=oak/looks/m_b.json bash make_oak.sh ...`. bodies는 근육·몸무게 조절값, looks는 final에 smooth(굴곡 펴기)·puff만 바꿈(근육이 보이게 펴기를 줄임)
- A 조금(펴기 12) / B 중간(8) / C 많이(5, V자 상체) / D 아주 많이(3, 가슴·등·어깨·위팔 근육 더함)
- 잰 값(지금 확정 몸): 키 193cm(머리 끝), 머리 가지·잎까지 약 210cm, 몸 부피 약 84L(A 82 / B 86 / C 90 / D 100L)
- 2026-12-12 사용자 선택: 근육 B(중간) → bodies/final.json·looks/final.json(make_oak.sh 기본값), 사진 docs/mockups/oak_final.jpg 다시 찍음

## 다듬기 + 게임용 모델 (2026-12-12 사용자: "전부 다 하기")

- 머리 가지에 살갗과 같은 껍질 무늬 그림(`oak_bark.jpg`, gear_oak.py가 만듦)을 입혀 이음매를 줄임. 가지는 둘레 7점 × 3마디(그림 좌표 = 둘레·길이)
- 뿌리 발가락(roots): 발 앞에서 땅으로 뻗는 뿌리 세 가닥씩, ball_l·ball_r 뼈에 붙음. 발은 옆으로 넓힘(shape_oak.py footw 1.22)
- 게임용: `chars/oak/oak_game.json` + 그림 6장(약 700KB, 삼각형 6,584: 몸 5,600·눈 120·가지 420·뿌리 180·눈판 204·잎 60). make_oak.sh 끝에서 만듦(`<출력>/game/`). FACEW=100000이어야 얼굴(입·코 자리)이 안 깨짐(2000이면 코 자리에 어두운 세모)
- 비교 사진 `docs/mockups/oak_game_cmp.jpg`(위 원본, 아래 게임용). 흠: 게임용은 코 자리에 작은 홈이 남음
- 아직 안 한 것: 게임 연결(index.html CHARS·kayModel·chars/idle.js WHO — 블랙레드·네이비스 연결 기록은 docs/HANDOFF.md), 이름·소개 문구·대사·목소리
- 2026-12-12 사용자 선택("1 1 1"): 이름 OAK, 소개 문구 "Grows on you.", 말투 = 느긋하고 다정한 짧은 말 + 나무·계절 비유. 다음: 대사·목소리·게임 연결
