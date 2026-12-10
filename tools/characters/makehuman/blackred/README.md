# 블랙레드 (가면 쓴 용병 캐릭터, 2026-12-10 시작, 게임에는 아직 넣지 않음)

- 사용자 선택: 데드풀 분위기의 새 캐릭터(이름·로고는 새로), 시안 `docs/mockups/merc_char.png` B안(검은 전신, 빨간 후드·두건), 이름 블랙레드(카드 표기 BLACKRED)
- 이번 범위: 3D 모델 시안까지만. 대사·목소리·게임 연결은 모습 확정 뒤
- 만들기: `bash make_br.sh <재료폴더> <출력폴더>`(재료 받는 곳은 `../README.md` 1번, 약 20초). 사진: `MHDIR=<출력> MODEL=blackred.json python3 ../gallery/run.py ../jack/stand_shots.json <접두어>`
- 몸: 잭과 같은 남자 몸, 근육 45%·체중 25%, V자 상체 조금, 키 183cm(`blackred.json`). 옷 없이 맨몸을 슈트처럼 칠함
- `paint_br.py`: 몸 그림을 3D 위치로 칠함. 검은 슈트(기본 재료 special_suit(CC0)의 천 결·테두리를 빌려 테두리는 진한 빨강), 옆구리·다리 바깥·팔 위 빨간 띠, 벨트+금색 버클, 검은 장갑, 머리는 검정, 코 아래 빨간 두건, 후드가 덮는 곳은 빨강
- `gear_br.py`: 후드(cap, 머리 살갗을 부풀린 껍질, 얼굴 앞 타원은 뚫음), 등의 칼 두 자루(swords, 검은 칼집·빨간 끝·빨간 코등이, spine_03에 붙음), 흰 눈 렌즈(lens, 얼굴에서 띄운 판), 부츠 윗단 올림(다리와의 틈). 그림은 `br_gear.png` 한 장(은·검·빨·흰)
- 신발: shoes03(검은 부츠)를 검게 칠함
- 1차 시안: `blackred_v1.jpg`

## 시안 5개 (2026-12-10 사용자 요청 "시안5개")

- 모양 값은 `looks/v1~v5.json`, `BR_LOOK=looks/v2.json bash make_br.sh ...`로 만든다. 값: rx·ry·cy(후드가 뚫린 얼굴 타원), yb(후드 아래 끝), peak(꼭대기 뾰족), drape(어깨 망토, 칠로만), puff(후드 두께), down(후드 벗음), band·bandon(두건 위 끝 높이·켜기), lens([폭, 위, 아래, 기울기])
- 그림: `docs/mockups/blackred_v2_5.jpg`. 1 뾰족 후드·망토+입 두건 / 2 뾰족 후드+전체 검은 가면 / 3 두꺼운 후드+코까지 두건·날카로운 눈 / 4 후드 벗음+코까지 두건 / 5 깊은 후드+둥근 눈
- 대사는 "데드풀대사1" 세션이 맡음(사용자 지시). 이 폴더는 모습만
- 알려진 흠: 꼭대기 뾰족함이 약함(앞에서는 거의 안 보임), 두건 위로 코·입술 모양이 드러남(천 껍질로 덮어 보았으나 얼굴에 파묻혀 뺌, `bandmesh:1`로 켬), 귀가 후드 밖으로 비침
- 5번 + 배 빨강(사용자 요청): looks/v5_belly1~3.json(belly 1 네모·2 역삼각·3 앞판 전체), 그림 docs/mockups/blackred_v3_belly.jpg
- 확정(2026-12-10 사용자 선택): 5번 + 배 빨강 3 앞판 전체 = looks/final.json(make_br.sh 기본값), 그림 docs/mockups/blackred_final.jpg. 후드 다듬음(사용자 선택 1): peak 0.8→0.35·꼭대기 두께 절반·껍질을 얼굴 가장자리까지 늘려 패임 메움

## 게임용 가벼운 모델 (2026-12-10, 사용자 선택 1)

- make_br.sh 마지막에 decimate.py + textures_game.py로 만든다 → `chars/blackred/blackred_game.json` + 그림(합계 약 760KB). 게임에는 아직 연결 안 함
- 삼각형 39,188 → 7,624(몸 5,200·눈 200·부츠 480·후드 900·칼 96·렌즈 168, 이·혀 뺌). 잭 9,852보다 약 23% 적음. 후드·부츠 속 몸 면은 지움(칼·렌즈는 덮개로 안 봄)
- 비교 그림 `docs/mockups/blackred_game_cmp.jpg`(위 고해상도, 아래 게임용). 겉모습 차이 거의 없음
- 실제 휴대폰 확인은 안 함(게임 연결 뒤 ped_perf 등으로 잴 것). cap·swords·lens 그림이 같은 그림 3장(각 8KB)이라 연결할 때 하나로 합쳐도 됨

## 고르기 카드 시안 (2026-12-10, 사용자 선택 1)

- `docs/mockups/blackred_card.jpg`: 실제 고르기 화면에 BLACKRED 카드를 임시로 끼워 찍음(평소·목 풀기·허리 돌리기). 도구 `tools/tests/blackred_card_shot.js`(서버 8802)
- 연결할 때 바꿀 것: index.html CHARS에 `{id:'blackred',name:'BLACKRED',tag:...}`, idle.js WHO에 blackred(잭 값 복사, file blackred_game.json), idle.js K.top 계산에서 swords 빼기(칼 손잡이가 머리보다 높아 틀이 커짐), 카드 폭 같게 `#chList button{flex:1 1 0;min-width:0}`(BLACKRED 이름이 길어 카드가 넓어짐), 긴 이름 글자 15px, 대체 사진 img/chars/blackred.webp 만들기
- 소개 문구: "Mercenary with a mouth"로 확정(사용자 선택 3, 임시 "Talks too much" 대체). index.html CHARS tag에 넣는 일은 PO8 세션. 대사는 데드풀대사1 세션 session_01CejgdDyturvXn9hUEHdTsQ
- 게임 연결은 PO8 세션(session_01CejgdELsV6an8Wx1KL81dc)에 요청함(2026-12-10, 커밋 f720ea4). 이 폴더 세션은 index.html·idle.js를 건드리지 않음. 결과는 git fetch로 확인
