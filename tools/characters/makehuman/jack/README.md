# 잭 (남자 캐릭터, 2026-12-07~08 확정, 게임에는 넣지 않음)

케이(`../README.md`)와 같은 MakeHuman 스크립트로 만든 남자 캐릭터입니다.

## 정한 모습 (사용자 요청 2026-12-07)

- 이탈리아인(2026-12-07 2차, 처음엔 미국·한국 혼혈): `caucasian-male-young` 1.0, 콧대 조금 높고 길게(`nose-hump-incr` 0.25, `nose-scale-vert-incr` 0.15), 피부는 백인 남성 피부에 올리브빛
- 키 180cm(맨발, `make_jack.sh`가 크기를 자동 계산), 체중 90kg: 체중 평균→최대 55%, 근육은 2차에서 줄임(평균→최대 50%→15%)
- 어깨: 2026-12-07 사용자 선택 "2 보통"(어깨 거리 1.0·어깨 근육 1.0·등 0.6·V자 0.6·위팔 0.3·상체 폭 0.1 decr, jack.json에 넣음)
- 검은 짧은 머리(`short02`를 검게 칠함, 2026-12-07 후보 4개 중 사용자 확정), 갈색 눈(`brown_eye`), 진한 눈썹
- 안경: 2026-12-07 사용자 요청으로 뺌. 뿔테 안경 스크립트(`glasses.py`)는 남겨 두었고 `GLASSES=1`이면 다시 씌운다
- 머리 후보(`HAIR=`): short02(기본, 짧은 머리), short04(옆으로 넘긴 머리), h2445(커뮤니티 "Hair 05", culturalibre, CC0, 웨이브), h2809(커뮤니티 "Short Messy Hair", Cortu, CC0). 커뮤니티 머리는 `sys/comm/h<번호>/`에 받아 둔다(받는 법은 ../README.md 1번). "male short hair"(220)와 "mhair02"(2892)는 파일 머리글이 AGPL3라 쓰지 않음
- 흰 와이셔츠 + 검은 슬랙스: 기본 `male_casualsuit01`(셔츠+청바지)을 다시 칠함(`tex_jack.py`), 검은 구두 `shoes04`

## 만들기

- `bash make_jack.sh <재료폴더> <출력폴더>`(15초쯤). 재료 받는 곳은 `../README.md` 1번. 결과: 고해상도 `jack.json`(뼈대 53개, 표정 34개, 이·혀, 안경)과 가벼운 `game/jack_game.json`(삼각형 10,606개, 표정 없음)
- 저장소에는 가벼운 모델 `game/`만 둔다(그림 포함 약 1.1MB). 고해상도는 스크립트로 다시 만든다
- 사진: `MHDIR=<출력> MODEL=jack.json python3 ../gallery/run.py <shots.json> <접두어>`

## 결과

- `preview/jack_v1.jpg`: 1차 시안(혼혈, 근육 적당)
- 기본 서 있는 자세(2026-12-07 사용자 선택, 여러 번 다듬음): 다리 5.5도 모음, 쇄골 7도 내림, 위팔 raise -21·twist 0·fwd -3(어깨로만 몸에서 뗌. 사용자 기준 -18=10cm, -33=붙음으로 보고 8cm), 아래팔은 장면 post 끝에서 손목이 팔꿈치 바로 아래로 오도록 직접 돌려 위아래 일자로 세움(위팔을 105도 돌려 팔꿈치를 안으로 접는 방법은 셔츠 위팔이 크게 부풀어 버림), 손 mid(조금 오므림). 6컷 설정 `stand_shots.json`, 결과 `preview/jack_v8.jpg`(10cm jack_v6.jpg, 5cm jack_v7.jpg), 전후 `preview/jack_forearm.jpg`·`preview/jack_gap.jpg`
- 기본 미소: `smiles.json`의 s1 "은은한 미소"(2026-12-08 사용자 선택). `stand_shots.json`의 웃는 컷에 넣음, 결과 `preview/jack_v9.jpg`
- `preview/jack_smile.jpg`: 따뜻한 미소 후보 4개(표정 값 `smiles.json` s1~s4: 은은한·따뜻한·살짝 이 보이는·활짝 눈웃음). 장면의 P.face에 그 객체를 넣어 찍는다
- `preview/jack_arms.jpg`: 팔 떼기 후보(팔꿈치는 굽히지 않고 어깨만 써서: twist 0·elbow 8·fwd -3, raise 0 지금 -33(twist -15) / 1 -18 / 2 -11 / 3 -4). 팔꿈치 높이에서 팔 안쪽 면과 셔츠 옆선 사이를 4·7·10cm로 계산함(셔츠 옆선 몸 중심에서 16.9cm, 소매 반지름 약 4cm로 어림. 팔꿈치 x = 몸 중심 + 0.185 + 0.0045×(raise+33)m)
- `preview/jack_pose.jpg`: 서 있는 자세 후보(다리 모으기 0·4·7·10도, 팔꿈치 39(그대로)·25·15·6, 손 relax·c1·c2·c3 조금씩 더 오므림). 장면 설정 `pose_shots.json`(다리는 장면의 post에서 허벅지를 안으로 돌리고 발은 되돌림, 손 모양은 pre에서 HANDS에 더함). 찍기: `MHDIR=<출력> MODEL=jack.json python3 ../gallery/run.py pose_shots.json <접두어>`
- `preview/jack_shoulder.jpg`: 어깨 줄이기 후보(0 지금 / 1 조금: 어깨 거리 0.7·어깨 근육 0.6·등 0.4·V자 0.3·위팔 0.15 / 2 보통: 1.0·1.0·0.6·0.6·0.3·상체 폭 0.1 / 3 많이: 1.0·1.0·0.8·1.0·0.45·상체 폭 0.25, 모두 decr 목표). 고른 뒤 jack.json에 넣는다. 다른 설정으로 만들기: `CFG=<설정.json> bash make_jack.sh ...`
- `preview/jack_hair.jpg`: 머리 후보 4개(안경 뺀 뒤), `preview/jack_kay.jpg`: 최신 케이(Room1009 고해상도 몸 + tee_01 옷, `kay_latest.py`로 합침)와 키 비교
- `preview/jack_v3.jpg`: 3차 확정본(이탈리아인, 근육 적게, 안경 없음, 짧은 머리, 어깨 보통). 가벼운 모델 삼각형 9,852개
- `preview/jack_v2.jpg`: 2차 시안(이탈리아인, 근육 줄임). 같은 순서: 정면, 3/4, 옆, 뒤, 얼굴 정면, 얼굴 3/4 미소

## 알려진 한계

- 셔츠 그림이 원래 청바지 세트라 셔츠가 바지 밖으로 나와 있고 조금 헐렁하다(넣어 입은 모습 아님)
- 머리카락 가장자리(이마 위)에 두피가 밝게 비친다
- 정면 사진의 허벅지 검은 무늬는 손 그림자다(팔을 벌리면 사라짐)
- 가벼운 모델은 안경테가 조금 각지고, 셔츠 깃 옆에 살이 살짝 비친다

## 인수인계 (2026-12-08, "Jack 남자캐릭터 설정" → "잭2")

- 잭 모델 확정. 작업 브랜치 `ccr-ab147f47-qy20o3`, 확정 커밋 ba12233, main 합친 커밋 2fcda1d를 배포 세션에 보냄(도구·문서만, 사이트 변화 없음). 실제 반영 여부는 아직 확인 안 함 → `git fetch origin main` 후 `git log origin/main --oneline | grep -i 잭`으로 확인
- 잭 도시 대사 77줄: `docs/JACK_LINES.md`, 브랜치 `claude/jack-city-lines` 커밋 f2a0ee1b(미배포). 음성·게임 연결은 PO 쪽(PO3 세션)이 엔진 연결 때 맡기로 함
- 다시 만들기: `bash make_jack.sh <재료> <출력>` → 사진 `MHDIR=<출력> MODEL=jack.json python3 ../gallery/run.py stand_shots.json <접두어>`. 재료(MakeHuman 자산)는 컨테이너가 바뀌면 다시 받아야 함(위 "만드는 법" 참고)
- 남은 일: 사용자가 새로 정함. 알려진 한계(셔츠가 바지 밖, 이마 두피 비침)가 후보

## 벨트·밝은 표정 (2026-12-08, "잭2" 세션, 사용자 선택: 벨트 적용, 표정 2번)

- 벨트: `python3 belt_jack.py <jack.json> <벨트 없는 suit.jpg> <출력 suit.jpg>` — 셔츠 끝단 선을 따라 검은 가죽 벨트(폭 3.4cm) + 은색 네모 버클을 옷 그림에 칠한다. make_jack.sh가 크기 맞춘 뒤 자동으로 칠한다. 게임 그림 `chars/jack/suit.jpg`도 바꿈(모양 json은 그대로)
- 밝은 표정 후보 5개: `bright.json` b1 입 다문 활짝 미소 / b2 눈썹 올린 밝은 얼굴 / b3 이 살짝 / b4 환한 미소 / b5 활짝 웃음. 시안 `preview/jack_belt_smile.jpg`. 사용자가 b2(눈썹 올린 밝은 얼굴)를 기본 미소로 고름 → `smiles.json`의 b2, `stand_shots.json` 웃는 컷, 결과 `preview/jack_v10.jpg`. 게임 모델은 표정이 없어 사진·영상에만 쓰인다
- 이 그림이 회색이라 웃으면 칙칙해서 `tex_jack.py`가 이를 상아색으로 밝힌다(잇몸은 그대로)

## 게임 속 잭 자세 (2026-12-08~10, "잭2" 세션 → "잭3"·"잭의상1")

- 게임은 케이의 걷기·달리기 코드(index.html `kayWalk`)를 함께 쓴다. 캐릭터별 팔 값은 `window.__KA`(kayWalk 바로 위): 서 있기 r·f·e·t, 쇄골 cl, 아래팔 안쪽 fz, 달릴 때 비틀기 기준 rt, 달릴 때 run(팔 값)·clr(쇄골 되돌림)·swr(흔들기 배율)·fzr. 케이 값은 손대지 않음
- 사용자 승인: 어깨 뾰족함 고침(쇄골 -7, twist 0) → 팔꿈치 일자 2번(fz -18) → 달리기 팔 4번(run r -36·e 24, swr 1.25, clr 1, fzr .5). 전후 그림 docs/mockups/jack_shoulder_fix.png·jack_elbow_fix.png·jack_run_arm_fix.png
- 달릴 때 바지가 천막처럼 펴지던 것은 어려운 일 세션이 바지에 가로 줄을 넣어 고침(0.313 배포)
- 남은 것: 뒤에서 보면 달릴 때 셔츠 자락이 엉덩이 옆으로 네모나게 튀어나옴, 운전석 잭 미확인, 실제 휴대폰 미확인
- 확인 방법: 서버 `python3 -m http.server 8802 --bind 127.0.0.1` 후 Playwright로 localStorage `ca-player`={char:'jack',pid:'qa0',name:'ClaudeTest',sent:1}(addInitScript 인자로 넘길 것), 주소 `?city=manhattan&hour=14&wx=clear&kay=1&char=jack`, #tapStart→#start→F키, `window.__kf={ph,sp}`로 멈춰 찍기(sp 0 서기·2 걷기·7 달리기), `__walker.camYaw`로 각도. 예: tools/tests/kay_run_sheet.js

## 옷 갈아입히기용 기본 몸 + 옷 파일 (2026-12-10, "잭 의상" 세션, 게임에는 아직 안 붙임)

- 사용자 선택: 케이처럼 기본 몸과 옷 파일을 나눈다. 첫 옷은 지금 옷을 다시 짠 것, 둘째는 하늘색 버튼다운 셔츠 + 베이지 면바지 + 갈색 벨트(시안 `docs/mockups/jack_longshirt.png` 2번, 구두는 검은 구두 그대로)
- 기본 몸: `bash make_jack_base.sh <재료> <출력>`(셔츠·바지만 뺌) → 게임용 `HEADY=7.9 TARGET='{"body":7200,"eyes":320,"brows":192,"lashes":368,"shoes":480,"hair":1100}' python3 ../decimate.py <출력>/jack.json tmp.json && python3 ../textures_game.py tmp.json <출력>/game/`
- 옷 모양: `python3 suit.py <game/hero_game.json> <suit.json>` — 셔츠·바지·벨트 메시 3개, 삼각형 약 8천. 잭 몸을 케이 좌표(골반·목 높이)로 옮겨 ../outfits/garment.py를 그대로 쓰고 되돌린다. 그림: `python3 tex_suit.py <폴더> 01|02`
- 결과: `chars/jack/outfits/`(base.json, suit.json, list.json, 그림). 형식은 `docs/room1009_outfits.md`와 같다. 확인 사진 `docs/mockups/jack_suit02_3d.jpg`
- 확인: ../outfits/view.html과 lib/three.min.js를 한 폴더에 두고 그 폴더만 서버로 열어 `view.html?base=<base.json>&outfit=<suit.json>&texmap=shirt:shirt_02.jpg,pants:pants_02.jpg,belt:belt_02.jpg&P={"cl":-7,"arms":{"l":A,"r":A}}`, A = `{"raise":-21,"fwd":-3,"elbow":8,"twist":0,"fz":-18}`(게임 잭 서 있는 자세, index.html `KA.jack`. view.html에 쇄골 cl·아래팔 접기 fz를 2026-12-10 더함. 케이 값으로 팔을 내리면 아래팔이 꺾여 보였음). 찍기 `node shot_outfit.js <접두어> <쿼리…>`
- 어깨 계단 고침(2026-12-10, 어려운 일 13): 원인은 소매 머리가 위팔 뼈에 통째로 묶여 팔을 내릴 때 어깨 위로 돌아 나온 것. suit.py에서 ① 몸판은 팔 뼈를 따르지 않게(쇄골·등뼈만, `noarm`) ② 소매는 어깨(t=`GA0` 0.05)에서 몸판과 같이 있다가 위팔 가운데(t=`GA1` 0.6)까지 서서히 팔 뼈로 넘어가게 ③ 소매 머리를 조여 몸판 속으로(`SL0` -0.15, `SHTUCK` 0.2) ④ 어깨 위 살 숨김 범위를 넓힘(`PITX` 0.75, `PITY` 6.5). 예전 `SKINW` 방식은 뺌. 팔 -75·-50·0·+40도, 앞·옆·뒤 확인: `docs/mockups/jack_shoulder_fix2.jpg`(윗줄 맨 왼쪽이 고치기 전). scipy 필요(`pip install scipy`)
- 남은 것: 목 앞 깃 끝이 조금 거침. 게임(index.html kayModel) 연결은 아직(사용자에게 어디에 넣을지 물어서 정함)

## 인수인계 "잭 의상" → "잭의상2" (2026-12-10)

- 브랜치 `claude/jack-outfits`. 사용자 결정: 기본 몸+옷 파일 방식, 옷 두 벌(suit_01 흰 셔츠+검은 바지+검은 벨트, suit_02 하늘색 버튼다운+베이지 면바지+갈색 벨트, 검은 구두 그대로), 넣을 곳은 게임(질문 4의 1번). Room1009·사진은 고르지 않음
- 게임 연결: index.html `kayModel`에서 잭도 `chars/jack/outfits/base.json` + `kayFit`(list.json에서 무작위 한 벌, 시험 `?char=jack&fit=suit_02`). list.json의 `tex`가 메시별 객체면 `F.tex[m.name]`을 씀. 캐릭터 고르기 카드(chars/idle.js)는 예전 jack_game.json 그대로
- 게임 시험: 서버 8802 + `node tools/characters/makehuman/jack/game_shot.js <접두어> <fit>`(이 문서 위 "확인 방법"과 같은 순서, 서기·걷기·달리기 × 앞·옆·뒤)
- 게임 시험 결과(docs/mockups/jack_outfits_game.jpg, 오류 없음): 두 벌 모두 서기·걷기·달리기 정상. 달릴 때 옆에서 보면 등·어깨 셔츠가 혹처럼 부풂(예전 옷에도 있던 것인지 비교 필요)
- 남은 것: 사용자에게 게임 사진 보여 주고 배포 여부 묻기, 달릴 때 등 부풂, 운전석 잭 확인, 목 앞 깃 끝 거침. 배포는 승인 뒤 main 합쳐 배포 세션에

## 잭의상2 (2026-12-10)

- 달릴 때 등·어깨 셔츠 부풂: suit.py `GA0` 0·`GA1` 0.12(소매가 어깨에서 바로 팔 뼈를 따름). 전후 `docs/mockups/jack_run_bulge_fix.jpg`
- 상체 근육 "보통"(사용자 선택, 후보 `docs/mockups/jack_muscle.jpg` 2번, 값 `muscle_cands.json` "2"): 가슴 pectoral-incr 1.0, 등 dorsi-incr 0.4, V자 vshape-incr 0.3, 위팔 muscle-incr 1.0. jack.json에 넣고 base.json·suit.json·bare.json 다시 만듦. 캐릭터 고르기 카드용 jack_game.json은 예전 몸 그대로
- 옷 네 벌(list.json): suit_01 흰 셔츠, suit_02 하늘색, suit_03 검은 셔츠(tex_suit.py 03)+검은 바지, bare_01 웃통 벗음(`NOSHIRT=1 python3 suit.py … bare.json`)+검은 바지. 게임 시험 `docs/mockups/jack_outfits_game.jpg`(4줄, 오류 없음)
- 남은 것: 배포 여부(사용자 결정), 운전석 잭 확인, 목 앞 깃 끝 거침

## 인수인계 "잭의상2" → "잭의상3" (2026-12-10)

- 브랜치 `claude/jack-outfits`. 게임 목록(list.json)에 네 벌(suit_01 흰, suit_02 하늘색, suit_03 검은 셔츠, bare_01 웃통 벗음+검은 바지), 상체 근육 보통 적용, 배포 안 함(사용자가 배포 여부를 아직 고르지 않음)
- 사용자가 새로 고른 의상 7벌(추천 목록 번호): 23 정원사(체크 셔츠+멜빵바지+밀짚모자), 28 축구 선수(반팔 유니폼+반바지+긴 양말+축구화), 32 테니스(흰 폴로+흰 반바지+손목 밴드+머리띠), 33 중세 기사(갑옷+망토+투구), 35 로마 병사(가죽 갑옷 치마+붉은 망토+투구), 36 조선 선비(흰 도포+갓+짚신), 40 줄무늬 잠옷
- 진행 순서(사용자에게 알림): ① suit 모양 그대로 그림만: 40 잠옷(`tex_extra.py 04`), 23 정원사(`tex_extra.py 05`, 가슴판·멜빵을 셔츠 그림에 그림, 밀짚모자는 아직) ② 반팔·반바지 새 모양: 28·32 ③ 새 모양 어려움: 33·35·36
- tex_extra.py 04·05는 만들었고 view.html로 찍기만 했다(아직 사진을 보지 않음, 시안 사용자에게 안 보냄). 찍기: 스크래치 폴더에 view.html·three.min.js·chars/jack/outfits/* 복사, 서버 8123, `node shot_outfit.js <접두어> "base=base.json&outfit=suit.json&texmap=shirt:shirt_04.jpg,pants:pants_04.jpg,belt:belt_04.jpg&P={\"cl\":-7,\"arms\":{\"l\":A,\"r\":A}}"`(A는 위 "확인" 줄). 시안은 DSF=2로 찍어 보여 주고 승인받은 뒤 list.json에 넣는다
- MakeHuman 재료는 컨테이너가 바뀌면 다시 받는다(../README.md 1번, curl이 끊기면 `--retry 3 -C -`로 다시). `make_jack_base.sh`는 이제 `CFG=`를 받는다. scipy 필요
- 구두는 기본 몸에 붙어 있어(shoes04) 잠옷·축구·테니스·선비도 지금은 검은 구두. 신발을 옷마다 바꾸려면 base에서 shoes를 빼고 옷 쪽으로 옮겨야 함

## 잭의상3 (2026-12-10)

- 사용자 결정: 잠옷·정원사 취소, 축구 취소, 테니스 승인(남색 줄 뺌) → list.json tennis_01(다섯 벌). 옷마다 신발 그림: list.json `"base":{"shoes":"shoes_07.jpg"}`(index.html kayModel), 테니스는 흰 운동화+흰 양말(구두 모양 그대로, 그림 오른쪽 위 띠가 양말)
- suit.py에 더한 것(기본값이면 예전과 같은 결과 확인): 반팔 `SL1`, 반바지 `SHORTS`·`PFLARE`, 양말 `SOCK`, 깃 없음 `NOCOL`, 긴 옷 `LONG`(skirt_weights, 다리는 숨기지 않음)·`RFLARE`·`HANG`, 넓은 소매 `SLW`, 띠 높이 `BELTY`, 맨다리 `NOPANTS`, 망토 `CAPE`, 모자 `HAT=gat|galea|helm`(투구는 bb_cap.py 방식). 입력 몸은 chars/jack/outfits/base.json으로 충분
- 그림: tex_sport.py(06 축구·07 테니스), tex_hist.py(08 선비·09 로마·10 기사, 맨 위에 모양 명령). view.html에 `btex=shoes:…`(몸 쪽 그림 바꾸기)
- 선비 승인(2026-12-10, 다듬은 시안 docs/mockups/jack_seonbi2.jpg) → list.json seonbi_01. 로마·기사는 사용자가 고르지 않음(첫 시안 docs/mockups/jack_seonbi_roman_knight.jpg), list.json에 안 넣음. 넣을 때 tex에 cape·hat도 적고 base shoes도 적을 것. 걷기·달리기에서 긴 옷자락·망토가 다리를 뚫는지 게임 시험 필요
- 미 해병대(2026-12-10): tex_usmc.py 11 정복·12 전투복·13 근무복(맨 위에 모양 명령). 사용자 승인 12·13 → list.json usmc_util·usmc_svc. 11 정복은 고르지 않음(시안 docs/mockups/jack_usmc.jpg, 모자가 수병 모자처럼 높음). suit.py `HAT=peak|cover`(앞 챙), `PMIR=1`(오른다리 바지 그림 거울: 옆선 줄이 두 다리 모두 바깥), garment.py torso_tube는 발목 아래 단면이 비면 위 줄을 씀

## 인수인계 "잭의상3" → "잭의상4" (2026-12-11)

- 브랜치 `claude/jack-outfits`. 게임 옷 목록(chars/jack/outfits/list.json) 여덟 벌: suit_01·02·03, bare_01, tennis_01, seonbi_01, usmc_util, usmc_svc. 실제 주소에는 0.340에 여섯 벌(선비까지) 올라간 것을 확인함. 해병대 두 벌은 커밋 99d652c로 배포 요청함(반영 확인 안 함)
- 선비 갓 1.5배(사용자 선택 3번, 시안 docs/mockups/jack_seonbi_gat_sizes.jpg): seonbi.json 다시 만듦(tex_hist.py 맨 위 명령), 게임 시험 오류 없음. 이 커밋으로 배포 요청함(반영 확인 안 함)
- 사용자가 고르지 않은 것(하지 않음): 로마 병사·중세 기사(docs/mockups/jack_seonbi_roman_knight.jpg), 해병대 정복(1번, 모자가 수병 모자처럼 높음), 운전석 잭 확인
- 시험: 서버 8802(저장소 루트) + `node tools/characters/makehuman/jack/game_shot.js <접두어> <fit>`. 옷 모양 확인은 스크래치 폴더에 view.html·three.min.js·chars/jack/outfits/* 복사 후 서버 8123 + shot_outfit.js. 파이썬은 `PYTHONDONTWRITEBYTECODE=1`(outfits/__pycache__가 생기면 지움)

## 인수인계 "잭의상4" → "잭의상5" (2026-12-11)

- 사무라이 시안 3벌(docs/mockups/jack_samurai3.jpg): 사용자가 고르지 않음(하지 않음). suit.py HAT=kabuto·kasa, SODE, SWORD, 그림 tex_samurai.py
- 미 해병대 완전군장(usmc_full, 아직 list.json에 안 넣음): 우드랜드 위장복(긴 소매, 소매 무늬 비율 맞춤) + 코요테 조끼·탄창 주머니 3개·둥근 배낭 + 헬멧(고글 2배) + 회색 무릎 보호대 + 코요테 장갑(body_17.jpg 손 자리) + 사실적인 긴 총열 자동소총(gun.py build_real, GUN=11)을 등에 비스듬히(CARRY=4, 멜빵 두 어깨). 모두 사용자 선택. 만드는 명령은 tex_usmc_full.py 맨 위
- 시안: jack_usmc_full*.jpg, jack_usmc_goggle_knee10.jpg(6번 선택), jack_usmc_guns10.jpg(3번 선택), jack_usmc_gun_real.jpg, jack_usmc_carry10.jpg(4번 선택)
- 남은 것: 게임 연결(list.json에 base body 그림 바꾸기 `"base":{"body":"body_17.jpg","shoes":"shoes_17.jpg"}`, tex에 vest·gear·knee·gun 추가) 뒤 걷기·달리기 시험(배낭·총·무릎 보호대가 팔·다리를 뚫는지)
- 확인 안 한 것: 잭의상3이 배포 요청한 62dc0e0(해병대 두 벌·큰 갓) 실제 주소 반영 여부
- 시험 준비: 스크래치 폴더에 view.html·three.min.js·chars/jack/outfits/* 복사 → 그 폴더에서 tex_usmc_full.py 맨 위 명령 + `python3 gun.py . real` + `python3 tex_usmc_full.py . 17`(base.json이 있으면 body_17.jpg도 만듦) → 서버 8123 + shot_outfit.js. texmap에 knee:gear_17.jpg, gun은 gun_real.jpg 기본. scipy 필요

## 잭의상5 (2026-12-11)

- 사용자 요청 "원래 군복 대신 완전군장": list.json usmc_util(전투복) → usmc_full(완전군장 17). 파일 usmc_full.json·*_17.jpg·body_17.jpg(장갑)·gun_real.jpg, knee는 gear_17.jpg. 예전 usmc_util.json·*_12.jpg·img/outfits/jack_usmc_util.webp 지움(tex_usmc.py 12로 다시 만들 수 있음)
- 게임 시험(서기·걷기·달리기 × 앞·옆·뒤) 오류 없음, 배낭·총·무릎 보호대가 팔다리를 뚫지 않음. 카드 사진 img/outfits/jack_usmc_full.webp(game_shot.js를 앞모습 한 장, clip x50 y378 290×387 → 180×240)
- 총 메기 4번(등 비스듬히) → 7번(오른 어깨에 걸고 옆구리, 총구 위, 사용자 요청, 시안 docs/mockups/jack_usmc_carry10.jpg 7번). tex_usmc_full.py 맨 위 명령의 CARRY=4 대신 CARRY=7로 만듦. 게임 시험 오류 없음, 총이 팔 바깥이라 팔이 뚫지 않음
- 총 7번 → 11번(오른 어깨에 걸고 팔 뒤, 배낭 오른쪽 옆면에 붙여 총구 위, 사용자 요청). suit.py CARRY=11(GX 배낭 옆 간격·GZ 앞뒤·GT 기울기). 게임 시험 오류 없음, 팔이 뚫지 않음
- 셔츠 어깨 이음(2026-12-15 어려운 일 23): suit.py → `hide_armpit.py` → `shirt_shoulder.py`(맨 위 주석에 까닭·값). 확인: 서버 8802 + `FIT=suit_01 CAMB=1.5,1.6,0,1.4 ONLY=guard_0,jab_hit,hook_hit MOVES=tools/tests/jack_shadow/moves100.json YAWS=2.0,1.0,2.9 node tools/tests/jack_shadow_shots.js <폴더> 2`. 조각이 어디서 겹치는지 보려면 셔츠 `col`을 조각마다 다른 값으로 잠깐 바꿔 찍는다
