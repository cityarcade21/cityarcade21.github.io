# 인수인계: 유키 (케이를 복제한 두 번째 MakeHuman 인물)

유키 작업을 이어 갈 때만 읽는 문서입니다. 브랜치 `claude/yuki`(케이 영상 브랜치에서 갈라짐, main과 합치면 index.html·HANDOFF에서 충돌 → 합치지 않음). 케이 파일(preview_v2, game, room1009 등)은 건드리지 않는다.

## 사용자가 고른 모습 (2026-12-05)

- 참고 사진 6장(사용자가 보낸 AI 사진, 저장소에는 없음) 쪽으로 "전부 다 하기": 얼굴형은 케이와 다르게, 동양 얼굴형 + 둥근 동안형(지금 20%), 눈꼬리 살짝 내림, 눈 조금 크게
- 머리: 짙은 갈색 단발(끝이 안으로 말림, 자료 1689 Curled Under Bob with Bangs, CC0, MargaretToigo), 가는 시스루 앞머리(가운데 살짝 가름, 눈썹 아래까지)
- 피부는 케이 것(skin_r18.jpg) 그대로, 눈은 갈색(brown_eye.png), 눈썹은 케이 눈썹을 연하게(brow_y.png)
- 키 약 158cm(SC 0.874), 허리 가늘게, 가슴·엉덩이 케이보다 조금 크게(size.py BUST 1.1 BUTT 1.12)
- 옷: 케이와 같은 흰 티 + 핑크 반바지 + 흰 운동화. 다른 옷(남색 니트 + 줄무늬 스카프, 하늘색 셔츠 + 흰 치마)은 나중에
- 용도: 사진용 + 게임용 가벼운 모델 둘 다(아직 안 만듦)

## 파일 (`tools/characters/makehuman/yuki/`)

- `make_yuki.sh <작업폴더>`: 원재료(약 330MB) 받기부터 조립까지. 결과 `<작업폴더>/out/h0.json`(앞머리 전 단계)
- `make_cfg.py`: 케이 설정(hero_v2.json)에서 유키 설정 만들기. 얼굴 후보 A(둥근 동안)·B(동양형)·C(고양이상)·D(지금 쓰는 것). 환경 변수 ONLY, HAIR, CURVY, AMIX, EYE_ADD
- `pipe.sh`: 케이 pipe7.sh에서 MPFB 경로만 환경 변수로 바꾼 것
- `hairtex_y.py`: 머리 그림 색(HAIR_COL=brown/black)
- `bangs_carve.py`(Fable 세션이 만듦): 원래 앞머리를 늘리고 그림 투명도를 가닥 모양으로 파서 시스루뱅. 지금 쓰는 것. `bangs_new.py`(띠 붙이기)·`bangs_thin.py`는 실패작
- `hairbob.py`(Fable 세션, 지금 쓰는 것): 좁히지 않은 원래 머리(make_yuki.sh HT="")에서 높이별 목표 윤곽에 맞춤(귀 덮는 반폭 0.82, y 6.1 아래 안으로 말림, 뒤통수 0.57→0.47). 환경 변수 W(0.82)·BACK(0.47)·CURL(1)·Y_TOP(7.15). make_yuki.sh에서 size.py 다음 단계. hairslim 한 모델에는 쓰지 못함(hairslim이 귀 높이는 불룩, 턱 아래는 목 따라 좁게 접어서 꺾였던 것). 결과 `draft/yuki_d3.json`(앞머리 전), `draft/p.json`(d3 + bangs_carve). 이마 비침은 bangs_carve의 THIN·Y0
- `hairfine.py`(2026-12-05): hairbob 뒤에 옆머리 들어간 자리를 바깥으로만 메우고(IT 30), 머리 면을 4배로 나눠 윤곽을 둥글게. `python3 hairfine.py draft/yuki_d3.json draft/yuki_d5.json`. 게임용은 면 수를 다시 줄여야 함
- `bangsin.py`(2026-12-05, 사용자 요청 "앞머리가 튀어나오지 않게 안으로 조금"): headshort 뒤에 (처음 방식: 모양 그대로 A 0.11만큼 밂 → 17차에서 이마 면 기준으로 떠 있는 거리를 F 0.35배로 줄이는 방식으로 바꿈) `python3 bangsin.py draft/p7.json draft/p8.json`. 이마와 떠 있던 거리가 0.15쯤이라 더 넣을 여유는 거의 없음
- `headnarrow.py`(2026-12-05, 사용자 요청 "머리통 지름 길이 80%"): bangsin 뒤에 목 위(y 5.55~5.85에서 서서히) 살·머리카락·눈·이 등을 가로·앞뒤로 K(0.95)배(사용자가 80% → 90% → 95%로 바꿈). 높이 그대로, 표정 변형도 같이 줄임. `python3 headnarrow.py draft/p8.json draft/p9.json`
- `face14.env` + `skin_y.py` + `finish.sh`(2026-12-05, 14차): 얼굴 값 덧쓰기(make_cfg.py의 FACE_EXTRA: 볼살·턱·입술·눈썹 각도·눈꼬리), 피부 밝고 매끈하게(SKIN=1), 눈썹 더 연하게(BROW_A 0.6). 처음부터 만들기: `set -a; . face14.env; set +a; bash make_yuki.sh <폴더>; bash finish.sh <폴더>/out <결과.json>`(finish.sh = hairfine → bangs_carve → headshort → bangsin → headnarrow 0.95). 원재료 받기 포함 약 2분
- `headshort.py`(2026-12-05, 사용자 요청 "머리통이 위아래로 너무 김, 70%"): 눈썹 위(Y0 6.95) 두상(살+머리카락)을 K(0.7)배로 낮춤. 얼굴·머리 길이는 그대로. `python3 headshort.py draft/p.json draft/p5.json`. 7차 시안에 씀(확정 전)
- `hairshort.py`(2026-12-05, 사용자 요청 "머리가 위아래로 너무 김, 70%"): hairbob 뒤에 옆·뒷머리만 위로 당겨 전체 높이를 K(0.7)배로. 사용자가 뜻한 것은 머리카락 길이가 아니라 머리통이어서 쓰지 않음(6차 시안 yuki_ref6은 버림, 결과 모델은 지움). 흠: 옆면이 귀 높이에서 구겨짐, 끝선이 고르지 않음
- `hairsmooth.py`: 옆머리 꺾임 고르기 시도, 실패(시안에 안 씀)
- `look.js`: 사진 찍을 때 머리 윤기 줄이기(`EXTRA=../yuki/look.js`로 gallery/run.py에 넣음. enh.js의 `window.HAIR_ROUGH`, 케이 기본값 0.38은 그대로)
- `draft/yuki_d2.json` + 그림: 지금 얼굴판(앞머리 전). 앞머리: `python3 bangs_carve.py draft/yuki_d2.json draft/p.json`
- 찍기(저장소 루트): `EXTRA=../yuki/look.js VW=360 VH=540 MHDIR=<폴더> MODEL=p.json python3 tools/characters/makehuman/gallery/run.py <shots.json> <접두어>`. 얼굴 정면 컷 `"o":{"d":1.1,"ty":1.42}`, 전신 `"o":{"d":4.6,"ty":0.8}`

## 시안 (`docs/mockups/`)

- `yuki_faces.html/png`(1차, 검은 일자 단발, 얼굴 3종) → `yuki_ref.html`(2차, 참고 사진 쪽) → `yuki_ref3`(새 앞머리) → `yuki_ref4`(얼굴 덜 통통, 눈 크게, 윤기 줄임) → `yuki_ref19`(지금: 사용자가 옆모습 사진(귀 뒤로 넘긴 둥근 단발)을 보내며 "귀에다 걸고 전체적으로 동그랗게" → hairbob.py `SHAPE=round`(make_yuki.sh 앞에 붙임) + `eartuck.py`(finish.sh에 `EAR=1`: 귀 앞 옆머리를 투명하게 비움) + look.js 안쪽 면 밝기 0.45. 만들기: `set -a; . face14.env; set +a; FACE_EXTRA="$(python3 eyes10.py 11)" SHAPE=round bash make_yuki.sh <폴더>` → eyetex_y.py → 18차 finish 명령 앞에 `EAR=1`. 모델 `draft/p15.json`(머리 그림 hn_y1689_r.png), 조립 직후 `draft/h0_f15r.json`, 사진 yuki/U_*.jpg) → `yuki_ref18`( 사용자가 앞머리 사진을 다시 보내며 "머리카락이 양옆으로 늘어져서 이마 양쪽을 가린다" → bangs_carve wisp에 SIDE_D(옆 가닥 굵게)·SIDE_L·SIDE_LX(옆 길게)·FAN(바깥으로 흐름) 추가. 만들기: 17차 명령 앞에 `SIDE_D=3 SIDE_L=0.3 FAN=0.15`. 모델 `draft/p14.json`(머리 그림 hn_y1689_s.png), 조립 직후 모델 `draft/h0_f15.json`(얼굴 14차 + 눈 11번, finish.sh 입력용으로 h0.json이라는 이름으로 복사해 씀), 사진 yuki/T_*.jpg. 양옆이 길게 늘어지는 것은 2번 해도 덜 돼서 Fable 세션에 넘김) → `yuki_ref17`( 16차 + bangsin.py를 이마 면 기준 비율(F 0.35) 방식으로 다시 씀(사용자 "앞머리 부분이 튀어나오지 않게" 두 번째 요청). 모델 `draft/p13.json`, 사진 yuki/S_*.jpg. p10~p12는 지우거나 옛것) → `yuki_ref16`( 사용자가 앞머리 참고 사진(가는 가닥 시스루뱅)을 보냄 → bangs_carve의 `STYLE=wisp`. 만들기: `STYLE=wisp BN=26 BFEA=0.004 Y0=7.2 Y_END=6.64 WT0=0.008 WT1=0.018 ROOT=0.25 LVAR=0.04 bash finish.sh ...`. 모델 `draft/p12.json`(머리 그림 hn_y1689_w.png), 사진 yuki/R_*.jpg) → `yuki_ref15`( 사용자가 눈 10종 대신 눈 참고 사진(가로로 긴 눈, 검은빛 큰 눈동자, 얇은 속쌍꺼풀, 애교살)을 보냄 → `eyes10.py 11`의 눈 값 + `eyetex_y.py`(눈동자 1.2배·짙게, eye_dark.png). 모델 `draft/p11.json`, 사진 yuki/Q_*.jpg) → `yuki_ref14`( 13차 + 얼굴 5가지, 모델 `draft/p10.json`(그림 skin_y.jpg, brow_y2.png, hn_y1689_c.png), 사진 yuki/P_*.jpg. 중간 모델 p5·p7~p9는 지움) → `yuki_ref13`(지름 95%, 사진 yuki/O_*.jpg) → `yuki_ref12`(지름 90%, 사진 yuki/N_*.jpg) → `yuki_ref11`(지름 80%: 10차 + headnarrow + 모든 컷 무표정(사용자 요청, 시안 컷은 face neutral), 모델 `draft/p9.json`, 사진 yuki/M_*.jpg) → `yuki_ref10`( 9차 + bangsin, 모델 `draft/p8.json`, 사진 yuki/L_*.jpg) → `yuki_ref9`( 사용자가 8차에서 "앞머리 더 가늘게 + 옆 윤곽·귀 뒤 접힌 자리" 고름: yuki_d3 → hairfine → yuki_d5 → `TEXSUF=_c N=34 THIN=0.62 W0=1.15 FEA=0.008 SHEER=0.75 bangs_carve` → p6 → `ROUND=0.22 headshort` → `draft/p7.json`(p6는 지움), 사진 yuki/K_*.jpg) → `yuki_ref8`(7차 + 헤어스타일 손봄. `TEXSUF=_c N=30 THIN=0.45 W0=1.3 FEA=0.008 python3 bangs_carve.py draft/yuki_d3.json draft/p6.json` → `ROUND=0.22 python3 headshort.py draft/p6.json draft/p7.json`, 사진 yuki/J_*.jpg. look.js가 머리 안쪽 면을 어둡게 함: 게임용 모델에도 같은 처리가 필요) → `yuki_ref7`(두상 70%, p5.json, 사진 yuki/I_*.jpg) → `yuki_ref5`(바로 전: 옆머리 꺾임 고침, hairbob.py, 모델 draft/p.json = yuki_d3 + bangs_carve, 사진 yuki/G_*.jpg는 720×1080으로 찍어 자름)

## 남은 일 (2026-12-05 유키2 세션 끝, 유키3으로 넘김)

- 옆머리 꺾임: Fable 세션이 hairbob.py로 고침(e438c58). 머리 부피가 조금 커짐(W 0.80 아래는 귀 자리가 튀어나옴). 5차 시안으로 사용자에게 보여 줌
- 사용자 답 기다리는 질문: 18차 시안(앞머리 양옆) 괜찮은지. Fable 세션 결과(양옆 가닥 길게 늘어뜨리기)가 오면 시안 다시 찍기. 남은 흠: 속눈썹 점선, 눈썹 가는 선, 눈동자 회색 테.
- 확정 뒤: 케이 순서(HANDOFF_KAY.md 맨 위 기록)대로 decimate.py → textures_game.py로 게임용 가벼운 모델. 케이 전용(mole.py 점, earrings.py 귀걸이, beanie.py 이마, hairframe.py)은 유키에 쓰지 않음(물어보고 결정)
- 영상은 사용자가 말할 때까지 만들지 않는다

## 앞머리 양옆 드리우기 (2026-12-05, Fable 세션)

- bangs_carve.py에 `SIDE_DROP` 추가(0이면 예전과 같음). |x| > DRAPE_X(0.27)인 앞머리 점을 옆으로 갈수록 길게(끝 높이 Y_END - SIDE_DROP·s^1.3) 늘리고, 내려가며 바깥으로 흐르게(SIDE_FAN 0.14) 한다. 얼굴(광대·볼)에서 DRAPE_OFF(0.04) 띄움
- 예전 SIDE_L이 안 됐던 까닭 3가지: ① 앞머리 면은 양 끝으로 갈수록 원래 짧아(끝이 높아) 같은 비율로는 못 내려옴 → 자리(|x|)·좌우별로 원래 끝 높이를 재서 늘림 ② 머리 그림이 가닥 끝에서 원래 투명해서 면을 늘려도 아래쪽이 안 보임 → 드리운 칸은 무늬 값을 그대로 알파로 쓰고 색은 같은 세로줄 위쪽 머리 색으로 채움 ③ FAN은 무늬만 바깥으로 흘려서 면과 어긋나 옆 가닥을 지움 → 드리울 때는 면이 흐르고 무늬는 흐르기 전 자리로 계산
- 만들기: 18차 명령에서 `SIDE_L=0.3`을 `SIDE_L=0 SIDE_DROP=0.42`로. 결과 모델 `draft/p_drape.json`(머리 그림 hn_y1689_d.png. p15.json은 유키2 세션 것), 사진 `docs/mockups/yuki_drape.jpg`(정면, 3/4)
- 조절: 더 길게/짧게 SIDE_DROP, 더 바깥으로 SIDE_FAN, 더 가운데부터 시작 DRAPE_X. bangsin.py는 y 6.55 아래를 안 건드리므로 드리운 아래쪽은 그대로 남는다

- 지금 시안은 19차(`docs/mockups/yuki_ref19.png`, 모델 `draft/p15.json`). 사용자가 확정이라고 말한 적은 없다. 시안은 `docs/mockups/yuki_ref19.html`을 베껴 숫자만 올려 만들고(390 너비, 배율 2 전체 화면 캡처), 사진은 720×1080으로 찍어 정면 (70,160,550,760)·3/4 (130,160,610,760)·전신 (215,100,505,1000)·옆 (230,160,710,760)으로 자른다. 모든 컷 무표정(사용자 요청)
- 사용자 답 기다리는 질문(19차): 1 방향 유지하고 Fable 결과 기다리기 / 2 뒤통수 아래 끝선 더 둥글게 / 3 머리색 밝은 갈색 / 4 귀 덜 드러내기 / 5 18차로 되돌리기 / 6 2·3 전부. 고르지 않은 것은 하지 않는다
- "어려운 일 (Fable)" 세션(session_01CejgdB86T2KXDgCHVWbT49)에 넘긴 것(커밋 c6ad4ab 기준): 관자놀이의 얼굴 옆 가닥 끝이 가위로 자른 듯 반듯한 것을 가늘게 흘러내리게, 앞머리와 계단 없이, 귀 위 머리 선 계단도. 결과 커밋이 오면 시안을 다시 찍어 보여 준다. 그동안 bangs_carve.py·finish.sh·eartuck.py는 고치지 않는다
- 사용자가 보낸 참고 사진 4장(눈, 앞머리 2장, 옆모습)은 저장소에 없다(공개 저장소라 올리지 않음). 읽은 특징: 눈은 가로로 길고 검은빛 큰 눈동자·얇은 속쌍꺼풀·애교살 / 앞머리는 정수리 가르마에서 부채꼴, 가운데는 가는 가닥 사이로 이마가 비치고 양옆은 굵게 덮으며 관자놀이로 늘어짐 / 옆모습은 귀 뒤로 넘긴 턱선 길이 둥근 단발, 밝은 갈색
- 아직 안 한 것(사용자가 고르지 않음): 눈썹을 부드럽고 도톰한 일자로, 속눈썹 가늘고 촘촘하게, 눈동자 회색 테, 머리색 밝게, 귀 뒤 접힌 자리
- 확정 뒤: 케이 순서(HANDOFF_KAY.md 맨 위 기록)대로 decimate.py → textures_game.py로 게임용 가벼운 모델. 머리 면이 4배(hairfine)라 줄여야 하고, look.js의 머리 안쪽 면 어둡게 하기를 게임 쪽에도 넣어야 함. 케이 전용(mole.py, earrings.py, beanie.py, hairframe.py)은 유키에 쓰지 않음(물어보고 결정)
- 영상은 사용자가 말할 때까지 만들지 않는다. 만들게 되면 소리를 꼭 넣는다(2026-12-05 전체 공지, CLAUDE.md)

## 19차 기준(귀 넘긴 둥근 단발)에서 옆 가닥·귀 위 선 (2026-12-05, Fable 세션)

- 넘겨받은 것: 관자놀이의 얼굴 옆 가닥 끝이 가위로 자른 듯 반듯함, 앞머리와의 계단, 귀 위 머리 선 계단
- 반듯한 끝은 eartuck의 가닥이 아니라 앞머리 면의 양 끝(bangs_carve가 다루는 면)이었다 → 위 "앞머리 양옆 드리우기"(SIDE_DROP)가 그대로 답: 19차 명령에서 `SIDE_L=0.3`을 `SIDE_L=0 SIDE_DROP=0.42`로 바꾸면 그 끝이 뾰족하게 광대 높이까지 흘러내리고 앞머리와 계단이 없다
- eartuck.py: 가장자리의 고른 사인 톱니(계단으로 보였음)를 가닥 끝 모양으로 바꿈(폭 SW 0.018짜리 가닥마다 길이가 제각각, 선 아래로 WISP 0.07까지 뾰족하게). 가로로 지나는 귀 위 선에만 적용(세로 가장자리에 넣으면 가는 세로줄이 남는다). 얼굴 옆 가닥은 TAPER 0.4 구간에서 귀 쪽부터 좁아져 끝남(LOCKX·LOCKW). 가장자리 흐림 EFEA 0.03 → 0.012
- 결과 모델 `draft/p16.json`(머리 그림 hn_y1689_f.png = EAR=1 + SIDE_DROP 0.42), 사진 `docs/mockups/yuki_drape19.jpg`(정면, 3/4, 옆). 18차 기준 결과는 `draft/p_drape.json`


## 20차 시안 (2026-12-05, 유키3 세션)

- `docs/mockups/yuki_ref20.html/png`: 모델 `draft/p16.json`(Fable 세션 결과)을 19차와 전후 비교. 사진 yuki/V_*.jpg. 찍은 설정: 포즈 팔 raise -33 fwd 4 무표정, mood day, 정면 `d 1.1 ty 1.42`, 3/4는 yaw 30, 옆은 yaw 90, 전신 `d 4.6 ty 0.8`
- 사용자에게 물은 것(답 기다림): 1 20차로 가기 / 2 옆 가닥 짧고 가늘게 / 3 19차로 되돌리기 / 4 뒤통수 끝선 둥글게 / 5 머리색 밝은 갈색 / 6 귀 덜 드러내기 / 7 2·4·5 전부. 고르지 않은 것은 하지 않는다

## 21차 시안: 귀 뒤로 넘긴 머리 다발 (2026-12-05, 유키3 세션)

- 사용자가 "머리에 귀를 걸 수 있을까" → 절충안(귀 앞 머리는 비운 채, 넘긴 다발만 덧붙이기)을 고름
- `eartuft.py`(새 파일): finish.sh까지 끝난 모델에 "관자놀이 → 귀 위 → 귀 뒤 → 목덜미"로 휘는 머리 띠를 양쪽에 덧붙임. `python3 eartuft.py draft/p16.json draft/p17.json`. 값: 폭 WID 0.26, 솟음 LIFT 0.013, 바깥 묻힘 SINK 0.035, 귀 쪽 넘침 OVER 0.09, 밝기 COL 1.5
- 알게 된 것: 머리 그림의 u 0.05~0.33, v 0.07~0.47은 eartuck이 비운 자리라 새 면이 쓰면 안 됨(띠는 u 0.925~0.995). 귀 쪽 가장자리는 묻으면 톱니 가닥 뒤에 숨어서 띄워야 함. 띠가 주변보다 어둡게 찍히는 까닭은 못 찾아 COL로 올림
- 시안 `docs/mockups/yuki_ref21.html/png`(20차와 전후 비교), 모델 `draft/p17.json`, 사진 yuki/W_*.jpg
- 흠: 다발 바깥 가장자리가 또렷해 붙인 조각처럼 보일 수 있음, 색이 주변과 조금 다름, 정면은 거의 차이 없음
- 사용자에게 물은 것(답 기다림): 1 21차로 가기 / 2 다발 가장자리 흐리게·색 맞추기 / 3 다발 가늘게 / 4 다발 빼고 20차로 / 5 양옆 가닥 짧고 가늘게 / 6 뒤통수 끝선 둥글게 / 7 머리색 밝은 갈색 / 8 2·5·6·7 전부. 고르지 않은 것은 하지 않는다

## 22차 시안: 귀 다시 덮기 (2026-12-05, 유키3 세션)

- 사용자가 21차(귀 뒤 다발)를 보고 "귀를 다시 덮는 걸로" → EAR=1과 eartuft를 뺌. 둥근 윤곽(h0_f15r.json)은 그대로
- 모델 `draft/p18a.json`(옆 가닥 길게: 16차 값 + `SIDE_D=3 FAN=0.15 SIDE_L=0 SIDE_DROP=0.42`, 머리 그림 hn_y1689_g.png) · `draft/p18b.json`(옆 가닥 예전 길이: `SIDE_L=0.3`, hn_y1689_h.png). 만든 법: h0_f15r.json을 h0.json으로 복사한 폴더에서 finish.sh(EAR 없이) → 그림 이름을 p16.json과 같게 바꿈(skin_y.jpg, eye_dark.png, brow_y2.png)
- 시안 `docs/mockups/yuki_ref22.html/png`, 사진 yuki/Xa_*.jpg · Xb_*.jpg
- 사용자에게 물은 것(답 기다림): 1 A로 / 2 B로 / 3 A와 B 중간 길이 / 4 뒤통수 끝선 둥글게 / 5 머리색 밝은 갈색 / 6 4·5 전부. 고르지 않은 것은 하지 않는다
- eartuck.py·eartuft.py·p16.json·p17.json은 남겨 둠(귀 보이는 쪽으로 돌아갈 때 씀)

## 23차 시안: 입술 (2026-12-05, 유키3 세션)

- 사용자가 입술 참고 사진(도톰하고 입술산이 또렷한 차분한 장밋빛, 가장자리 부드럽고 촉촉함)을 보내며 "입술 적용". 22차 A·B 질문에는 답하지 않아 머리는 미정(시안은 A 머리로 찍음)
- 모양: 얼굴 값 덧쓰기(eyes10.py 11의 값에 더함) `mouth-upperlip-volume-decr 0, lowerlip-volume-decr 0, upperlip-volume-incr 0.25, lowerlip-volume-incr 0.45, cupidsbow-incr 0.5, scale-vert-decr 0`(가로 줄임 0.4는 그대로) → make_yuki.sh로 처음부터 조립(SHAPE=round). face14.env는 고치지 않았다(확정되면 옮길 것)
- 색: `lips_y.py`(새 파일) `python3 lips_y.py <조립 폴더>/out/skin.jpg draft/skin_y2.jpg`. 목표 색 LIP_COL 190,112,120. 피부 그림에서 얼굴은 오른쪽에 90도 돌아가 있고 입술은 1024 기준 x 918~946, y 515~544로 아주 작다
- 모델 `draft/p19a.json`(22차 A 머리 + 새 입술, 피부 그림 skin_y2.jpg). 조립 직후 모델은 저장소에 안 넣음(위 값으로 다시 만들 수 있음)
- 시안 `docs/mockups/yuki_ref23.html/png`, 사진 yuki/Y_*.jpg, 입술 확대 Xa_lip.jpg(전)·Y_lip.jpg(후). 입술 확대 구도: `d 0.5 ty 1.385`를 720×1080으로 찍어 (110,240,610,600)으로 자름
- 흠: 윤기·입술 주름 없음, 입술 사이로 이가 흰 줄로 비침(전부터), 색이 사진보다 분홍
- 사용자에게 물은 것(답 기다림): 1 이 입술로 / 2 더 도톰하게 / 3 덜 도톰하게 / 4 색 더 진하게 / 5 이 비침 고치기 / 6 예전 입술로 / 머리: 7 A / 8 B / 9 4·5 전부. 고르지 않은 것은 하지 않는다

- 2026-12-05 사용자 "22-A": 머리는 22차 A(옆 가닥 길게, p18a.json 방식)로 정함. 입술(23차)은 아직 답 없음 → 다시 물음: 1 23차 입술 / 2 예전 입술(22차 A 그대로) / 3 더 도톰 / 4 덜 도톰 / 5 색 진하게 / 6 이 비침 고치기 / 7 5·6 전부

## 24차 시안: 눈동자 작게 + 미묘한 표정 (2026-12-05, 유키3 세션)

- 사용자 "눈동자를 좀 작게 하고, 지금 화난 표정인데 미묘한 표정으로". 입술 질문에는 두 번 답이 없어(그사이 "22-A"라고만 함) 23차 입술은 넣지 않고 22차 A(p18a.json, 예전 입술) 기준으로 만듦. p19a.json·lips_y.py는 남겨 둠
- 눈동자: `IRIS=1.07 python3 eyetex_y.py draft/eye_brown.png draft/eye_dark2.png`(전에는 1.2). 모델 `draft/p20a.json` = p18a + eye_dark2.png
- 표정(모델이 아니라 찍을 때 P.face에 넣는 값): 가 `{"mouth-corner-puller":0.32,"eyebrows-left-inner-up":0.3,"eyebrows-right-inner-up":0.3,"eyebrows-left-up":0.1,"eyebrows-right-up":0.1,"eye-left-slit":0.08,"eye-right-slit":0.08}` · 나 `{"mouth-corner-puller":0.16,"eyebrows-left-inner-up":0.45,"eyebrows-right-inner-up":0.45,"eye-left-slit":0.14,"eye-right-slit":0.14}`. 예전 "무표정"은 enh.js FACES.neutral(입꼬리 0.12)
- 시안 `docs/mockups/yuki_ref24.html/png`, 사진 yuki/Zn_front(눈동자만)·Za_*(가)·Zb_*(나)·Xa_eye/Za_eye(눈 확대: `d 0.5 ty 1.46`을 (60,400,660,700)으로 자름)
- 사용자에게 물은 것(답 기다림): 1 표정 가 / 2 표정 나 / 3 표정 더 뚜렷하게 / 4 눈동자 더 작게 / 5 눈동자 조금 다시 크게 / 6 눈썹 각도 펴기 / 7 이 비침 고치기 / 8 23차 입술 넣기 / 9 6·7 전부. 고르지 않은 것은 하지 않는다

## 25차 시안: 표정 뚜렷하게 + 눈썹 펴기 + 이 비침 + 23차 입술 (2026-12-05, 유키3 세션)

- 사용자가 24차에서 3·6·7·8을 고름(표정 가/나는 고르지 않아 둘 다 보여 줌)
- 얼굴 값: `lip23.py`(새 파일) = eyes10.py 11 + 23차 입술 값 + `eyebrows-angle-down 0`. 만들기: `set -a; . face14.env; set +a; FACE_EXTRA="$(python3 lip23.py)" SHAPE=round bash make_yuki.sh <폴더>` → 22차 A finish 명령(`STYLE=wisp BN=26 BFEA=0.004 Y0=7.2 Y_END=6.64 WT0=0.008 WT1=0.018 ROOT=0.25 LVAR=0.04 SIDE_D=3 FAN=0.15 SIDE_L=0 SIDE_DROP=0.42 bash finish.sh <폴더>/out <결과>`) → `lips_y.py`로 skin_y2.jpg → 그림 이름을 p20a.json과 같게(눈 eye_dark2.png) → `mouthclose.py`
- `mouthclose.py`(새 파일): 표정 변형 mouth-open을 -0.09만큼 기본 모양에 구워 입술을 맞닿게 함. 이를 옮기는 방법은 소용없었다(입술 틈 높이 y 6.28에 윗니가 있음)
- 표정(P.face): 가 `{"mouth-corner-puller":0.5,"mouth-elevation":0.08,"eyebrows-left-inner-up":0.4,"eyebrows-right-inner-up":0.4,"eyebrows-left-up":0.15,"eyebrows-right-up":0.15,"eye-left-slit":0.12,"eye-right-slit":0.12}` · 나 `{"mouth-corner-puller":0.22,"eyebrows-left-inner-up":0.7,"eyebrows-right-inner-up":0.7,"eye-left-slit":0.22,"eye-right-slit":0.22}`
- 모델 `draft/p21a.json`, 시안 `docs/mockups/yuki_ref25.html/png`, 사진 yuki/AA*.jpg
- 사용자에게 물은 것(답 기다림): 1 표정 가 / 2 표정 나 / 3 이대로 확정하고 게임용 모델 만들기 / 4 표정 더 뚜렷하게 / 5 표정 덜하게(24차 정도) / 6 입술 색 더 진하게 / 7 눈썹이 보이게 앞머리 숱 줄이기. 고르지 않은 것은 하지 않는다

## 26차 시안: 표정 나 + 입술 진하게 + 앞머리 숱 줄이기 (2026-12-05, 유키3 세션)

- 사용자가 25차에서 2·6·7을 고름. 표정은 "나"(25차 값)로 정해짐: 시안은 모두 이 표정으로 찍는다(게임·영상의 기본 표정 후보)
- 25차 만들기에서 바뀐 값: finish 명령의 `BN=26 WT0=0.008 WT1=0.018` → `BN=18 WT0=0.006 WT1=0.013`(머리 그림 hn_y1689_i.png), 입술 `LIP_COL=176,92,102 python3 lips_y.py ... draft/skin_y3.jpg`
- 모델 `draft/p22a.json`, 시안 `docs/mockups/yuki_ref26.html/png`, 사진 yuki/AC_*.jpg(후)·AB_*.jpg(전, p21a를 표정 나로)
- 사용자에게 물은 것(답 기다림): 1 이대로 확정하고 게임용 모델 만들기 / 2 눈썹 진하게 / 3 앞머리 숱 25차와 중간 / 4 앞머리 숱 더 줄이기 / 5 입술 색 25차와 중간 / 6 머리색 밝은 갈색 / 7 뒤통수 끝선 둥글게. 고르지 않은 것은 하지 않는다

## 27차 시안: 앞머리 숱 10종 (2026-12-05, 유키3 세션)

- 사용자 "앞머리 숱 다르게 10종". 26차(p22a) 만들기에서 finish 명령의 `BN WT0 WT1 SIDE_D`만 바꿈(나머지 같음). 모델은 저장소에 넣지 않음(값으로 다시 만든다), 사진만 `docs/mockups/yuki/bangs/b1~b10.jpg`
- 값(BN WT0 WT1 SIDE_D): 1 `12 0.005 0.010 3` / 2 `14 0.006 0.012 3` / 3 `16 0.008 0.016 3` / 4 `18 0.006 0.013 3`(=26차) / 5 `20 0.005 0.011 3` / 6 `22 0.007 0.015 3` / 7 `26 0.008 0.018 3`(=25차) / 8 `30 0.006 0.012 3` / 9 `34 0.008 0.016 3` / 10 `20 0.004 0.009 6`
- 시안 `docs/mockups/yuki_ref27.html/png`. 사용자에게 1~10 중 고르게 물음(답 기다림). 고른 번호로 모델을 다시 만들어 draft에 넣을 것

## 28차 시안: 앞머리 5번 (2026-12-05, 유키3 세션)

- 사용자가 27차 10종 가운데 추천을 묻고 5번(`BN=20 WT0=0.005 WT1=0.011 SIDE_D=3`)을 고름
- **지금 시안 모델 `draft/p23a.json`**(머리 그림 hn_y1689_j.png, 피부 skin_y3.jpg, 눈 eye_dark2.png) = lip23.py 얼굴 값 + SHAPE=round + 위 앞머리 값의 finish(EAR 없음, SIDE_L=0 SIDE_DROP=0.42) + lips_y(176,92,102) + mouthclose. 표정은 "나"(25차 절의 값)
- 시안 `docs/mockups/yuki_ref28.html/png`, 사진 yuki/AD_*.jpg
- 사용자에게 물은 것(답 기다림): 1 이대로 확정하고 게임용 모델 만들기 / 2 눈썹 진하게 / 3 머리색 밝은 갈색 / 4 뒤통수 끝선 둥글게 / 5 2·3·4 전부. 고르지 않은 것은 하지 않는다
- 지금 안 쓰는 모델(p12, p14, p15, p16, p17, p18a/b, p19a, p20a, p21a, p22a, p_drape)은 확정 뒤 지워도 됨(물어보고)

## 29차 시안: 앞머리 자연스럽게 (2026-12-05, 유키3 세션)

- 사용자 "앞머리가 붙인 것같이 보여서 자연스럽게". 까닭: 틈이 모두 같은 높이(Y0)에서 같은 세모꼴로 벌어져 톱니로 오린 종이 같았음
- bangs_carve.py에 `NAT=1` 추가(wisp일 때만, 끄면 예전과 같음): 틈 시작 높이를 가닥마다 다르게(Y0VAR), 가닥 2~3개가 끝에서 한 다발로(CLUMP 0.75, CLUMP_P 0.5), 뿌리 폭 줄어드는 빠르기 제각각, 끝 흐리게(TIP 0.07), 더 휘게, 잔머리 NF 12가닥(FW 0.0035, FALPHA 0.75), 배치 SEED2 5
- 만들기: 28차 finish 명령 앞에 `NAT=1 Y0VAR=0.05`. **지금 시안 모델 `draft/p24a.json`**(머리 그림 hn_y1689_k.png, 나머지는 p23a와 같음)
- 시안 `docs/mockups/yuki_ref29.html/png`, 사진 yuki/AE_*.jpg, 앞머리 확대 AD_bang(전)·AE_bang(후)
- 남은 흠: 3/4에서 앞머리 면과 옆머리 사이 세로 턱(앞머리 면이 OFF만큼 앞에 얹힘), 다발로 모여 눈썹이 덜 비침
- 사용자에게 물은 것(답 기다림): 1 이대로 / 2 더 성기게(눈썹 보이게) / 3 다른 배치 5종 / 4 앞머리·옆머리 사이 턱 다듬기 / 5 28차로 되돌리기 / 6 2·4 전부. 고르지 않은 것은 하지 않는다

- 2026-12-05 사용자 "전신": 29차 모델 전신 4방향 `docs/mockups/yuki_full29.html/png`(사진 yuki/AF_*.jpg, `d 4.6 ty 0.8` yaw 0·30·90·180을 (180,90,540,1010)으로 자름). 29차 질문은 아직 답 없음

## 30차 시안: 가슴 위치 (2026-12-05, 유키3 세션)

- 사용자 "가슴 위치가 좀더 위로 그리고 좀더 안쪽으로 모이게"
- `bustpos.py`(새 파일): `python3 bustpos.py draft/p24a.json draft/p25a.json`. UP 0.15(약 1.3cm), IN 0.10(폭의 10%). 티셔츠 아래에는 몸 면이 없어(가려진 면은 지워짐) 실제로는 티셔츠 면만 옮겨진다 → 다른 옷에는 다시 적용해야 함
- **지금 시안 모델 `draft/p25a.json`**(그림은 p24a와 같음). 시안 `docs/mockups/yuki_ref30.html/png`, 사진 yuki/AG_*(전)·AH_*(후), 상체 구도 `d 2.6 ty 1.12`를 (120,140,600,740)으로 자름
- 사용자에게 물은 것(답 기다림): 1 이대로 / 2 더 위로 / 3 더 모으기 / 4 29차로 되돌리기 / 5 확정하고 게임용 모델 / 6 머리 조금 키우기 / 7 2·3 전부. 29차의 앞머리 질문(성기게, 턱진 선)도 아직 답 없음. 고르지 않은 것은 하지 않는다

## 31차 시안: 머리통 102% (2026-12-05, 유키3 세션)

- 사용자 "머리통을 전체적으로 현재에 비해 102%로 크게"(30차 가슴 질문에는 답 없음 → 30차 위치 그대로 둠)
- headnarrow.py에 `KY`(높이 배율, 기본 1) 추가. `K=1.02 KY=1.02 python3 headnarrow.py draft/p25a.json draft/p26a.json`(목 y 5.55 기준). 지금까지 누적: 지름 0.95×1.02, 높이는 두상 70%(headshort) 뒤 전체 1.02
- **지금 시안 모델 `draft/p26a.json`**. 시안 `docs/mockups/yuki_ref31.html/png`, 사진 yuki/AI_*(전)·AJ_*(후)
- 사용자에게 물은 것(답 기다림): 1 이대로 / 2 104%로 / 3 106%로 / 4 30차로 되돌리기 / 5 확정하고 게임용 모델. 고르지 않은 것은 하지 않는다

## 32차 시안: 가슴 크기 90%·위로 5cm·가운데로 20% (2026-12-05, 유키3 세션)

- 사용자 "가슴크기 90% 위로 5cm이동 가운데로 20%모음". 처음 위치(29차 p24a) 기준 합계로 해석해 p24a에서 다시 만듦(지금 위치 기준인지는 사용자에게 물음)
- 만들기(makehuman 폴더에서): `BUST=0.9 BUTT=1 python3 size.py yuki/draft/p24a.json t.json` → `UP=0.572 IN=0.2 python3 yuki/bustpos.py t.json t.json`(5cm = 0.572: 단위 0.1m × 키 배율 0.874) → `K=1.02 KY=1.02 python3 yuki/headnarrow.py t.json yuki/draft/p27a.json`
- bustpos.py 올리기 방식을 바꿈: 앞으로 나온 점만 올리면 5cm에서 면이 접혀 선반처럼 꺾임 → 앞면 전체를 높이에 따라 매끈하게 밂(가슴 꼭대기 APEX 3.55에서 UP, 밑단 2.75·목둘레 5.1에서 0). 모으기(IN)는 예전처럼 나온 만큼
- **지금 시안 모델 `draft/p27a.json`**. 시안 `docs/mockups/yuki_ref32.html/png`, 사진 yuki/AK_*(전)·AL_*(후)
- 흠: 가슴이 겨드랑이 높이 가까이로 높고 위아래로 길쭉함
- 사용자에게 물은 것(답 기다림): 1 이대로 / 2 위로 3cm쯤으로 낮추기 / 3 31차 위치로 / 4 지금 위치 기준으로 더(6.3cm·30%) / 5 확정하고 게임용 모델. 고르지 않은 것은 하지 않는다

## 33차 시안: 가슴 모양 고치기 (2026-12-05, 유키3 세션)

- 사용자가 32차를 보고 "가슴 모양이 이상해짐". 까닭: 5cm를 올리며 아래쪽이 1.7배로 늘어나 위아래로 길쭉해짐
- 시험하고 버린 것: 점은 그대로 두고 "나온 깊이 지도"를 옮겨 읽는 방식(bustmove.py, 지움) → 울퉁불퉁. 티셔츠 그림(tee.jpg)에 가슴 아래 그늘이 원래 자리에 그려져 있고 티셔츠 면이 성겨서(띠 하나에 점 100개쯤). 그래서 이 티셔츠로는 2~3cm가 한계
- 33차: `BUST=0.9 BUTT=1 size.py p24a` → `UP=0.29 IN=0.2 bustpos.py`(2.5cm) → `K=1.02 KY=1.02 headnarrow.py` → **지금 시안 모델 `draft/p28a.json`**. 시안 `docs/mockups/yuki_ref33.html/png`, 사진 yuki/AM_*
- 사용자에게 물은 것(답 기다림): 1 이대로 / 2 조금 더 위로(3.5cm) / 3 조금 아래로(1.5cm) / 4 덜 모으기(10%) / 5 크기 100%로 / 6 확정하고 게임용 모델. 고르지 않은 것은 하지 않는다

- 2026-12-05 사용자 "모양 조정하게 벗겨 보세요": 알몸은 찍지 않기로 하고(이 모델은 옷에 가려진 몸 면이 지워져 티셔츠 면이 곧 몸 모양이기도 함), 대신 티셔츠 그림을 뺀 민무늬로 모양만 보이게 찍음. `clay.js`(새 파일, `EXTRA=../yuki/look.js,../yuki/clay.js`), 구도 `d 2.2 ty 1.08` yaw 0·35·90을 (120,200,600,800)으로 자름. `docs/mockups/yuki_shape33.html/png`, 사진 yuki/AO_*. 이후 가슴 모양 시안은 이 방식으로 보여 줄 것

## 34차 시안: 가슴 모양 6종 (2026-12-05, 유키3 세션)

- 사용자가 민무늬 그림을 보고 2~8을 모두 고름: 바깥 폭 줄이기, 더 모으기, 아래쪽 받치기, 위로 1.5cm, 크기 80%, 후보 6종, 눈금선
- `bustshape.py`(새 파일): IN(모으기) · NARROW(꼭대기 바깥쪽 폭 줄이기) · UNDER(아랫면 볼록 + 아래 선 또렷). 순서(makehuman 폴더): `BUST=0.8 BUTT=1 python3 size.py yuki/draft/p24a.json t.json` → `UP=0.17 IN=0 python3 yuki/bustpos.py t.json t.json` → `IN=.. NARROW=.. UNDER=.. python3 yuki/bustshape.py t.json t.json` → `K=1.02 KY=1.02 python3 yuki/headnarrow.py t.json <결과>`
- 6종 값(IN NARROW UNDER): 1 `0.3 0.15 0` / 2 `0.3 0.15 0.5` / 3 `0.3 0.3 0.5` / 4 `0.4 0.3 0.5` / 5 `0.3 0.15 1.0` / 6 `0.4 0.4 1.0`. 모델은 저장소에 넣지 않음(값으로 다시 만든다)
- 시안 `docs/mockups/yuki_ref34.html/png`, 사진 `docs/mockups/yuki/bust/s1~s6_{front,side,q,top}.jpg`. 구도: `d 2.2 ty 1.08` yaw 0·90·35를 (120,200,600,800)으로 자름, 위에서는 `d 1.3 ty 1.15 cy 2.5`. 눈금 5cm = 57.7px(d 2.2, 화각 24도, 세로 1080 기준 1154px/m)
- 사용자에게 1~6 중 고르게 물음(답 기다림). 고른 번호로 모델을 만들어 draft에 넣고 티셔츠 그림을 입힌 모습도 보여 줄 것. 지금 시안 모델은 아직 `draft/p28a.json`(33차)

## 35차 시안: 가슴 자연스럽게 (2026-12-05, 유키3 세션)

- 사용자가 34차 6종을 고르지 않고 "가슴 크기를 줄여서라도 자연스럽게"
- bustshape.py에 `SMOOTH`(깊이를 이웃과 고르게 하는 횟수) 추가. 순서는 34차와 같고 값만: A `BUST=0.65` / B `BUST=0.55`, 둘 다 `UP=0.115`(1cm) → `IN=0.15 NARROW=0.35 UNDER=0.3 SMOOTH=3` → 머리 102%
- 모델 `draft/p29a.json`(65%) · `draft/p29b.json`(55%). 시안 `docs/mockups/yuki_ref35.html/png`, 사진 `docs/mockups/yuki/bust/na_*·nb_*`(c로 시작하는 것은 민무늬)
- 사용자에게 물은 것(답 기다림): 1 A / 2 B / 3 중간(60%) / 4 더 작게(45%) / 5 33차로. 고르지 않은 것은 하지 않는다. 고르면 그 모델이 시안 모델이 됨(그 전까지는 p28a)

## 36차 시안: 부피감 있게, 퍼지지 않게 (2026-12-05, 유키3 세션)

- 사용자가 35차를 보고 "부피감이 있어야 되는데 퍼져 있다". 까닭: size.py는 깊이만 줄여 납작하고 넓어짐
- bustshape.py에 `WIDTH`(밑넓이 배율: 꼭대기 중심으로 좌우 WIDTH배, 위아래 (1+WIDTH)/2배) 추가. 값: A `BUST=0.9` + `WIDTH=0.8` / B `BUST=1.0` + `WIDTH=0.72`, 둘 다 `UP=0.115` → `IN=0.1 NARROW=0 UNDER=0.5 SMOOTH=2` → 머리 102%
- 모델 `draft/p30a.json` · `draft/p30b.json`. 시안 `docs/mockups/yuki_ref36.html/png`, 사진 `docs/mockups/yuki/bust/va_*·vb_*`
- 사용자에게 물은 것(답 기다림): 1 A / 2 B / 3 밑넓이 더 좁게 / 4 깊이 더(110%) / 5 가운데로 더 모으기 / 6 35차로. 고르지 않은 것은 하지 않는다. 시안 모델은 고를 때까지 p28a

## 37차 시안: 밑넓이 줄이기 3배 (2026-12-05, 유키3 세션)

- 사용자 "깊이는 살리고 밑넓이를 줄여 좁고 봉긋하게 x 3". 36차 A(WIDTH 0.8)의 줄인 양 20%를 3배로 읽음 → `WIDTH=0.4`, 깊이 `BUST=1.0`. 비교용 2배 `WIDTH=0.6`. 나머지는 36차와 같음
- 모델 `draft/p31a.json`(3배) · `draft/p31b.json`(2배). 시안 `docs/mockups/yuki_ref37.html/png`, 사진 `docs/mockups/yuki/bust/wa_*·wb_*`
- 흠: 3배는 원뿔처럼 뾰족하고 둘레에 당겨진 골이 생김
- 사용자에게 물은 것(답 기다림): 1 3배 / 2 2배 / 3 2.5배 / 4 3배에서 꼭대기 둥글게 / 5 36차 A로. 고르지 않은 것은 하지 않는다. 시안 모델은 고를 때까지 p28a
- 가슴 후보 모델이 많아짐(p27a, p28a, p29a/b, p30a/b, p31a/b): 정해지면 나머지는 지울 것(물어보고)

## 38차 시안: 남은 손질 4가지 (2026-12-05, 유키4 세션)

- 사용자가 37차 1번(3배)으로 가슴을 정하고, 다음 일 "전부 다 하기"(초안 지우기, 게임용 모델, 남은 손질 시안)를 고름
- `final.sh`(새 파일): 조립 직후 h0.json에서 확정 모델까지 전체 순서(finish 값 → 그림 이름 → mouthclose → size → bustpos → bustshape → headnarrow). 다시 만든 결과가 p31a.json과 점 하나까지 같음을 확인. `final.env`는 확정 얼굴 값
- 손질별 만들기(모델은 저장소에 넣지 않음, 값으로 다시 만든다):
  - 눈썹 진하게: `BROW_A=0.95 BROW_TINT=0.1 python3 brows.py <폴더>`(brow010.png를 brows.png로 복사한 폴더) → brow_y3.png를 brows 그림으로
  - 밝은 갈색: `HAIR_COL=light`(hairtex_y.py에 추가, make_yuki.sh도 HAIR_COL을 받음)로 hn_y1689.png를 다시 만들고 final.sh
  - 앞머리 성기게: `BN=14 WT0=0.004 WT1=0.009 bash final.sh ...`
  - 끝선 둥글게: `NAPE=0.12 FZMIN=0.45`(hairbob.py에 추가, 기본 0·0.7은 예전과 같음)로 make_yuki.sh부터 다시. 뒷머리 끝이 목 쪽으로 0.1쯤 더 말림
- 턱진 선(앞머리·옆머리 사이): 실패 3번. ① 앞머리 둘레 옆머리 점을 앞으로 따라 나오게(반경 0.15) ② 같은 방식 반경 0.35 → 거의 안 바뀜(선은 드리운 옆 가닥 면의 바깥 가장자리가 옆머리 위에 얹힌 것) ③ 가장자리 0.08을 서서히 투명하게 → 그 아래에 옆머리가 없어 관자놀이 살이 비침. 코드는 되돌림. "어려운 일" 세션에 넘김 → 결과는 아래 "턱진 선 없애기: SEAM=1" 절(bangs_carve.py는 고치지 않았고 새 파일 bangseam.py)
- 시안 `docs/mockups/yuki_ref38.html/png`, 사진 `docs/mockups/yuki/tweak/`(o 지금, a 눈썹, b 머리색, c 앞머리, e 끝선). 얼굴 구도 `d 1.1 ty 1.42`를 720×1080으로 찍어 (120,130,600,770)으로 자름
- 사용자에게 물은 것(답 기다림): 1 눈썹 진하게 / 2 밝은 갈색 / 3 앞머리 성기게 / 4 끝선 둥글게 / 5 손질 없이 지금 모습으로 / 6 1~4 전부. 고르지 않은 것은 하지 않는다. 답이 오면 고른 것을 넣어 확정 모델을 다시 만들고 게임용 가벼운 모델로
- 안 쓰는 draft 모델 22개(p12~p23a, p25a~p31b, p_drape)는 지움(사용자 선택). 남긴 것: p31a(확정), p24a(가슴 전 바탕), p.json, h0_f15·h0_f15r, yuki_d

## 39차: 손질 2가지 확정 + 게임용 가벼운 모델 (2026-12-05, 유키4 세션)

- 사용자가 38차에서 3·4를 고름: 앞머리 성기게(BN 14, WT 0.004~0.009) + 뒤통수 끝선 둥글게(NAPE 0.12, FZMIN 0.45). 눈썹 진하게·밝은 갈색은 고르지 않음(하지 않는다)
- **확정 모델 `draft/p32a.json`**(머리 그림 hn_y1689_m.png). final.env(NAPE·FZMIN 추가)·final.sh(앞머리 기본값)가 이 모델을 만든다. p31a.json은 지움
- 게임용: `yuki/game/yuki_game.json` + 그림 8장. 삼각형 12,995개(몸 4,999 · 머리 4,976 · 티셔츠 1,300), 모델 1.1MB + 그림 0.27MB. 표정 "나"를 모양에 굳힘(`bakeface.py`, 새 파일), 이·혀 없음
- 만들기(makehuman 폴더): `NOSUB=1 bash yuki/final.sh <out> t.json` → `python3 yuki/bakeface.py t.json t.json` → `HEADY=5.6 TARGET='{"body":5000,"eyes":320,"brows":192,"lashes":368,"shorts":360,"tee":1300,"shoes":480,"hair":4976}' python3 decimate.py t.json pre.json` → `LIPS=0 SHARP=0 BROW=1 python3 textures_game.py pre.json yuki/game/` → hero_game.json을 yuki_game.json으로 이름 바꿈
- 겪은 것: ① decimate.py의 HEADY 기본 6.75는 케이 키 기준이라 유키(키 0.874배, 얼굴 y 5.9~7.0)는 얼굴이 보호되지 않아 코·눈·입이 뭉개짐 → `HEADY=5.6` ② 머리카락을 줄이면(4배로 나눈 것을 1,600·2,200으로, 나누지 않은 것을 2,000으로) 뒷머리 가운데 그림이 지그재그·줄무늬로 일그러짐 → hairfine.py에 `NOSUB=1`(면 나누기 건너뜀)을 넣고 머리는 줄이지 않음(4,976). 그래서 케이(9,391 + 귀걸이 1,920)보다 조금 많다
- 남은 흠: 볼·턱에 면 자국이 조금 보임(가까이서), 눈동자가 검게만 보임(256색 256px). 비교 그림 `docs/mockups/yuki_game39.png`(왼쪽 사진용 · 오른쪽 게임용)
- 게임(index.html)에는 아직 넣지 않았다(사용자가 말하면). 케이 전용 장식(점, 귀걸이 등)은 쓰지 않음

## 턱진 선 없애기: `SEAM=1` (2026-12-05, 어려운 일 2 세션. 시안용, 사용자가 아직 고르지 않음)

- 켜는 법: `SEAM=1 bash yuki/final.sh <폴더>/out <결과.json>`. 끄면(기본) 확정 모델 p32a.json과 점 하나까지 같다(다시 만들어 확인). 새 파일 `yuki/bangseam.py`가 final.sh 맨 끝에서 돈다. 머리 그림은 `<이름>_s.png`로 따로 생긴다(원본 그대로). 이미 만든 모델에 바로 써도 된다: `python3 yuki/bangseam.py draft/p32a.json <결과.json>`(그림은 결과 옆 폴더에 생김, 약 1분)
- 원인 둘: ① 앞머리는 따로 떨어진 조각(정수리 앞~앞머리, 점 2,582개)이고 그 바깥 가장자리가 옆머리 겉면에서 5~12mm 떠 있었다(눈 높이. 늘린 자리는 면이 구겨져 방향이 뒤집힌 곳도 있음) ② 길게 드리운 옆 가닥 면(SIDE_DROP)은 머리 그림의 좁은 칸(세로 72픽셀)에 "위쪽 색을 내려 채운" 색을 써서 결 없는 어두운 판으로 보였다. 무늬를 빼고 찍으면 선이 거의 안 보인다 = 모양보다 색 문제가 컸다(앞선 실패 1·2가 점을 옮겨도 안 바뀐 까닭)
- 고친 방법: ① 가장자리 둘레(0.2)를 옆머리 겉면에 붙임(1.2mm 띄움, 안쪽으로 서서히) ② 옮긴 양과 안쪽 점 자리를 고르게(가닥 끝과 살 위 가장자리는 그대로 → 정면 가닥 길이 유지) ③ 눈 위 0.4 아래의 가장자리 둘레 0.3을 옆머리 그림의 결·밝기로 다시 칠함(실제 위치 → 옆머리 그림 자리. 옆머리 밖은 그림 왼쪽 끝이라 거울처럼 접어 씀) ④ 가장자리 끝 0.05를 투명하게, 단 밑에 옆머리가 가장자리에서 0.07 넘게 안쪽으로 깔린 곳만(실패 3의 살 비침을 막음)
- 값(환경 변수): `SEAM_R` 0.2 붙이는 폭, `SEAM_EPS` 0.012, `SEAM_COL` 1 다시 칠하는 정도(0이면 안 칠함), `SEAM_RC` 0.3, `SEAM_YC` 0.4, `SEAM_FADE` 0.05(0이면 투명 띠 없음), `SEAM_UM` 0.07, `SEAM_YCAP`(주면 그 높이 위 정수리는 안 건드림)
- 조심: 정수리에서 옆머리 조각에 구멍이 있어(작은 조각들이 덮는 자리) 그 위 점을 당기면 가장자리가 삐져나온다 → 밑에 옆머리가 없는 정수리 점은 당기지 않음. 좌우 앞머리가 그림의 같은 칸을 함께 쓴다(다시 칠한 색은 양쪽 평균)
- 결과: 사진 `docs/mockups/yuki/seam/`(before·after × y35·y60·front, compare.jpg). 비스듬히(yaw 35·60) 어두운 판과 모서리가 사라지고, 정면 가닥 길이·앞머리 모양은 같다. 달라지는 것: 드리운 옆 가닥이 옆머리와 같은 밝기가 되어 정면에서 따로 어둡게 보이지 않는다
- 남은 것: 정수리 쪽 선은 옅어졌지만 부드러운 그늘 줄로 조금 남는다. 왼쪽(화면 오른쪽, yaw -35·-60)은 드리운 가닥과 옆머리 사이로 관자놀이 살이 가늘게 보이는데 이것은 손대기 전부터 있던 것(좌우 메시가 달라서)이고 이번에 고치지 않았다. 게임용 가벼운 모델로 줄일 때는 bangseam을 줄이기 전에 돌릴 것

## 40차: 턱진 선 손질 넣음 + 삼각형 줄이기 시안 (2026-12-05, 유키5 세션)

- 사용자가 1(턱진 선 손질 넣기)·3(삼각형 줄이기 시안)을 고름. 2(게임용 얼굴 흠 다듬기)는 고르지 않음(하지 않는다)
- **확정 모델 `draft/p33a.json`**(= p32a + bangseam, 머리 그림 hn_y1689_m_s.png). p32a.json은 지움. final.sh는 이제 SEAM이 기본으로 켜져 있다(`SEAM=0`이면 끔)
- 게임용 `yuki/game/`도 손질을 넣어 다시 만듦(삼각형 12,995개 그대로, 39차 절의 명령 그대로). 겪은 것: 게임용(NOSUB=1) 머리는 면이 성겨, 기본값(SEAM_UM 0.07)으로는 정수리 양쪽에 살이 세로로 가늘게 비친다 → `SEAM_UM=0.2`(final.sh가 NOSUB=1이면 알아서 넣음). `SEAM_FADE=0`도 같은 효과. `HAIR_LAYERS=1`(두피 면 지우기)은 이마·눈 둘레가 뚫려 못 쓴다
- 삼각형 줄이기 시안 `docs/mockups/yuki_ref40.html/png`(그림 yuki/g40/): ① 지금 12,995 ② 11,615(`TARGET` body 4000·tee 920, `FACEW=3000`) ③ 11,133(body 3700·tee 900·eyes 240·shorts 280·shoes 360, `FACEW=3000`). 나머지 값은 39차 명령과 같음(HEADY=5.6, hair 4976). FACEW 기본값(400)으로 body 3400까지 줄이면 입이 비뚤어지고 볼에 자국이 생김 → 얼굴 지키는 값을 3000으로. 사용자 답 기다림(①·②·③ 중 하나). 고르면 그 값으로 다시 만들어 yuki/game/에 넣는다(시안 모델은 저장소에 두지 않음)
- 찍은 값: 얼굴 `d 1.1 ty 1.42`(yaw 0·35·-35), 전신 `d 4.6 ty 0.8`, 윗몸 `d 2.6 ty 1.12 yaw 30`, 뒤 `d 1.6 ty 1.45 yaw 180`, 720×1080. 게임용은 무표정(표정이 모양에 굳어 있음), 사진용은 표정 "나"

## 41차 시안: 가슴 다시 다듬기 (2026-12-05, 유키5 세션)

- 사용자가 40차에서 삼각형 수는 ①(12,995개 그대로)을 고르고 "유키 가슴 부분 다시 다듬기"를 요청
- 원인: 37차의 WIDTH 0.4(점을 좌우·위아래로 당겨 모음)가 면을 구겨 주름(골)과 각을 만들었다. 꼭대기 반쯤 깊이에서 폭이 3cm뿐인 원뿔. 티셔츠 면을 4배로 나눠도(teefine.py) 주름이 더 또렷해질 뿐이고, bustshape에 꼭대기 둥글게 값을 넣어 봐도 소용없었다(버림)
- 새 방식: `yuki/teefine.py`(티셔츠 면 4배, 2,280 → 9,120) → `yuki/bustdome.py`(가슴 구역을 갈비뼈 앞면까지 평평하게 한 뒤 매끈한 봉우리를 z로만 올림. size·bustpos·bustshape 대신). 값: H 깊이(0.41 = 지금과 같음), RX 밑넓이 반지름, UPK·DNK 위·아래 배율, XC·YC 자리(0.63, 3.49 = 지금과 같음), BRIDGE 사이 걸침, FIT(아래 선 누르기, 주름져서 안 씀)
- 후보: A `RX=0.45`(기본값) / B `RX=0.55` / C `RX=0.55 H=0.36 UPK=1.8`. 시안 `docs/mockups/yuki_ref41.html/png`, 그림 yuki/g41/(o=지금, cf·cq·cs 민무늬 정면·비스듬히·옆, tf·tq 티셔츠)
- 만들기(makehuman 폴더): `SEAM=0 PRE=<pre.json> bash yuki/final.sh <out> <아무.json>`(PRE: 가슴 손질 전 단계를 남김) → `python3 yuki/teefine.py pre.json pre_f.json` → `[값] python3 yuki/bustdome.py pre_f.json t.json` → `K=1.02 KY=1.02 python3 yuki/headnarrow.py t.json <결과>` (→ 확정 때는 bangseam.py도)
- 사용자 답 기다림(A·B·C·지금 그대로). **아직 넣지 않았다**: 확정 모델은 그대로 p33a.json, final.sh도 예전 가슴 순서 그대로. 고르면 final.sh의 size·bustpos·bustshape 세 줄을 teefine·bustdome으로 바꾸고 사진용(p34a)·게임용을 다시 만든다(게임용 티셔츠는 1,300개로 다시 줄어듦)

## 42차 시안: 가슴 모아서 한 덩이로 (2026-12-05, 유키5 세션)

- 사용자가 41차를 보고 A·B·C를 고르지 않고 "가슴이 모아져서 한 덩이 느낌 나게"
- bustdome.py: 사이 다리(BRIDGE)를 큰 쪽 고르기에서 부드러운 합치기(4제곱 합)로 바꿈(이음매 울퉁불퉁 줄임). 41차 B(`RX=0.55`) 바탕에 ① `XC=0.52 BRIDGE=0.6` / ② `XC=0.46 BRIDGE=0.8 SMOOTH=10` / ③ `XC=0.46 BRIDGE=0.95 SMOOTH=10`
- 시안 `docs/mockups/yuki_ref42.html/png`, 그림 yuki/g42/(B=41차 B, D·E·F=①②③). 흠: 가운데 아래쪽 잔물결(평평하게 한 바탕에 남은 원래 티셔츠 굴곡)
- 사용자 답 기다림(①②③·더 고치기). 아직 넣지 않음(41차 절 끝 줄과 같음)

## 43차 시안: 참고 사진처럼 한 덩이로 (2026-12-05, 유키5 세션)

- 사용자가 42차를 보고 "너무 이상한데 양쪽에 처지는 부분 삭제", 이어서 참고 사진(몸에 붙는 니트 윗옷, 크고 둥글게 한 덩이로 이어진 가슴)을 보냄. 사진은 저장소에 넣지 않음
- 42차가 이상했던 까닭 셋(모두 bustdome.py에서 고침): ① 고르기(SMOOTH)가 오히려 혹을 만들었다(점 간격이 고르지 않은데 이웃 z 평균을 내서 경사면이 울퉁불퉁) → 기본 0, 쓰지 말 것 ② 구역 아래 끝(y 2.75~3.0)에서 원래 가슴 아랫부분이 덜 펴져 밑선 양옆에 혹(처진 부분)이 남음 → `YLO` 2.45 ③ 갈비뼈 앞면보다 살짝 들어간 가운데 점이 봉우리에서 빠져 지그재그 그늘 → 몸 앞쪽이면 다 올림. 바깥쪽 반지름 `RXO` 추가
- 후보(공통 `UPK=1.5 DNK=0.95 POW=1.5 YC=3.62`): ① `H=0.48 RX=0.64 XC=0.62 RXO=0.56 BRIDGE=0.8` / ② `H=0.6 RX=0.72 XC=0.68 RXO=0.62 BRIDGE=0.8` / ③ `H=0.75 RX=0.8 XC=0.72 RXO=0.66 BRIDGE=0.85`
- 시안 `docs/mockups/yuki_ref43.html/png`, 그림 yuki/g43/(S1~S3). 사용자 답 기다림. 아직 넣지 않음(41차 절 끝 줄과 같음)

## 44차: 가슴 ② 중간 + 끝부분 정리, 모델에 넣음 (2026-12-05, 유키5 세션)

- 사용자가 43차에서 ②(중간)를 고르고 "끝부분 정리 필요". 끝부분을 가슴 가장자리로 읽고 둘을 고침(bustdome.py): `KSM`(팔 쪽 경계를 이웃과 고르게, 기본 12: 겨드랑이 옆에서 봉우리가 뚝 끊겨 접힌 선이 보이던 것) · `DRAPE`(가슴 밑에서 옷이 허리 쪽 YB 2.5로 비스듬히 내려오게, 0.35: 밑이 선반처럼 꺾여 들어가던 것). 바깥 반지름 RXO 0.62 → 0.58
- **확정 모델 `draft/p34a.json`**(p33a는 지움). final.sh의 가슴 순서를 teefine → bustdome으로 바꿈(값은 final.sh에 적힘: `H 0.6 RX 0.72 XC 0.68 RXO 0.58 BRIDGE 0.8 DRAPE 0.35 UPK 1.5 DNK 0.95 POW 1.5 YC 3.62`). size.py·bustpos.py·bustshape.py는 유키 확정 순서에서 더 쓰지 않음(옛 시안용)
- 게임용 `yuki/game/`도 다시 만듦(12,995개 그대로, 티셔츠는 9,120 → 1,300으로 줄임). 결과 그림 `docs/mockups/yuki_ref44.html/png`, yuki/g44/
- 사용자가 "끝부분"을 티셔츠 밑단(왼쪽 아래가 삐죽 나옴) 뜻으로 말했을 수도 있어 다시 물어봄(답 기다림)

## 45차: 티셔츠 밑단 정리 (2026-12-05, 유키5 세션)

- 사용자가 44차 질문에 2(티셔츠 밑단 정리)만 고르고 "게임용은 나중에 따로". 가슴 밑선 더 완만하게·게임용 티셔츠 매끈하게는 고르지 않음(하지 않는다)
- `yuki/teehem.py`(새 파일): ① 좌우 중 안쪽 것에 맞춤(원본 티셔츠가 비대칭이라 오른쪽(-x) 앞 옆구리 밑단이 1.5cm 삐죽 나옴) ② 밑단이 몸에서 뜬 틈을 1cm로(옆·뒤에서 2~3cm 떠서 벌어져 보임, `HEM_GAP`). final.sh에서 bustdome 다음에 돈다
- 확정 모델 `draft/p34a.json`에 넣음(같은 이름으로 덮어씀). 전후 그림 `docs/mockups/yuki_hem45.jpg`(위 전 · 아래 후, 정면·비스듬히·옆·뒤)
- **게임용 `yuki/game/`은 밑단 정리 전(44차) 그대로다.** 사용자가 말하면 39차 절의 명령으로 다시 만든다(final.sh에 teehem이 들어 있어 저절로 반영됨). 게임(index.html)에 넣는 것도 그때

## 46차 시안: 가슴 테두리 자연스럽게 (2026-12-05, 유키5 세션)

- 사용자 "티셔츠 가슴 나온 부분의 테두리 부분이 부자연스러운데"
- 원인과 고친 것(bustdome.py): ① 가슴 밑 배 쪽의 들어간 점을 갈비뼈 면까지 올리던 줄이 테두리에 턱을 만들었다 → 그 줄을 뺌 ② 팔 쪽 경계 고르기를 처음 4번만 안쪽으로 넓히고 그다음은 그냥 고르게 ③ 봉우리 꼴 `(1-r²)^1.5`는 가장자리에서 급히 꺾임 → POW를 키우고 반지름을 같이 키워 완만한 치마 꼴 가장자리로
- teehem.py도 고침: 밑단 양쪽 모서리가 삐죽 남던 것(틈 줄이기가 팔·손 점의 반지름에 맞춰짐) → 반지름 1.05 넘는 몸 점은 빼고 가까운 4점의 가운데값으로
- 후보(공통 `UPK=1.5 DNK=0.95 YC=3.62 H=0.6 XC=0.68 BRIDGE=0.8`): 지금 `POW=1.5 RX=0.72 RXO=0.58 DRAPE=0.35` / A `POW=2.5 RX=0.88 RXO=0.72 DRAPE=0.45` / B `POW=3.5 RX=1.0 RXO=0.82 DRAPE=0.6 YB=2.4`
- 시안 `docs/mockups/yuki_ref46.html/png`, 그림 yuki/g46/(U0=지금, V1=A, V2=B). 사용자 답 기다림. **확정 모델 p34a.json과 final.sh의 값은 아직 "지금" 그대로다**(bustdome.py·teehem.py 고친 것은 올라가 있으므로 final.sh를 다시 돌리면 턱·밑단 모서리는 고쳐진 채로 나온다)

## 47차 시안: 가슴과 몸이 만나는 곳 (2026-12-05, 유키5 세션. 사용자가 아직 고르지 않음)

- 사용자 말: "가슴 뛰어나온 부분과 몸이 만나는 곳이 부자연스럽다". 46차(테두리 기울기만 풀기)로는 안 풀렸다
- 원인(진단으로 확인): `bustdome.py`가 원래 가슴을 판에 펼 때 옆벽·밑면의 면 96개가 납작하게 접혀 겹침. 그 줄이 가슴 밑·겨드랑이 쪽의 꺾인 선
- 고침(`bustdome.py`, 커밋 b775f81): ① 편 자리의 점을 면 안에서 고르게 퍼뜨림(RELAX 40) ② 판을 옆구리 쪽에서 뒤로 굽힘(CX0·CXW·CRD) ③ 봉우리 가로 자리를 x 대신 몸통 둘레 거리로 재고 몸통 면의 바깥 방향으로 올림(EA·ZC). 급하게 꺾인 선 94곳 → 11~13곳(남은 것은 소매 쪽 원래 것)
- 시안 `docs/mockups/yuki_ref47.html`·`.png`, 그림 `docs/mockups/yuki/g47/`(P 지금, W0 = 1번, W1 = 2번)
  - 1번 선만 없앰: `final.sh`의 지금 값 그대로(POW 1.5 RX 0.72 RXO 0.58 DRAPE 0.35). 고르면 `final.sh`는 고칠 것 없이 `p34a.json`만 다시 만들면 됨
  - 2번 선 없앰+완만: `POW=2.5 RX=0.88 RXO=0.72 DRAPE=0.45`(final.sh의 bustdome 줄 값을 바꿔야 함)
  - 3번 지금 유지: `bustdome.py`를 bbb415c 것으로 되돌릴 것(지금 파일은 새 방식이라 다시 만들면 모양이 바뀜)
- 아쉬운 점: 가슴 밑 배 쪽 잔물결이 조금 남음, 한 덩이 느낌이 더 강해짐
- **`draft/p34a.json`은 아직 옛 방식(접힌 선 있음) 그대로다.** 46차 질문(A/B)은 47차로 대체됨
- 꺾인 선 세는 법: 티셔츠 면에서 이웃한 두 면의 각이 41도 넘는 변을 y 2.4~4.9, z > 0.2에서 셈(스크립트는 스크래치에 있었음. 필요하면 다시 짠다)

## 48차 시안: 가슴을 몸과 이어지게, 방식 바꿈 (2026-12-05, 어려운 일 2 세션. 사용자가 아직 고르지 않음)

- 유키6이 넘김: 46·47차로도 "누가 붙여 놓은 듯한" 흔적이 남음. 꺾인 선 수를 줄이는 것으로는 부족했다
- 원인: `bustdome.py`의 틀 자체. ① 평평한 판으로 편 뒤 봉우리 꼴 `(1-r²)^POW`를 더하는데, 이 꼴은 테두리에서 높이가 갑자기 0이 되고 굽은 정도가 끝없이 커져 테두리를 따라 그늘 줄이 생긴다(POW·반지름을 키워도 줄의 자리만 옮겨 감) ② 판과 원래 몸통이 만나는 곳, 옛 옷 주름이 남은 곳에 잔물결 ③ 티셔츠 그림 이음매(옆선·소매 둘레)에서 점이 둘씩이라 보는 쪽이 계산한 빛 방향이 끊겨 줄이 보임
- 새 방식 `yuki/bustcloth.py`(bustdome 대신) + `yuki/teenorm.py`(맨 끝):
  - 티셔츠 앞면을 몸통 둘레 좌표(둘레 거리·높이·중심 거리)로 옮기고, 가슴 없는 몸통 면을 만든다(원래 가슴 자리를 타원 둘로 비우고 둘레 값에서 막처럼 이어 채운 뒤 고르게)
  - 몸의 가슴 꼴은 bustdome과 같은 봉우리(정해진 값 그대로: UPK 1.5 DNK 0.95 YC 3.62 XC 0.68 RX 0.72 RXO 0.58 POW 1.5 BRIDGE 0.8)
  - 그 위에 천을 당겨 씌운다: "가슴 꼴보다 낮을 수 없고, 몸에서 뜬 만큼 몸 쪽으로 당겨지는 막"을 격자에서 푼다. 천이 테두리에 닿기 전에 떠서 몸통에 비스듬히 내려앉으므로 테두리 줄이 없고, 가슴 밑 걸침(옛 DRAPE)·사이 다리도 저절로 나온다
  - 꼭대기 앞뒤 자리는 지금 확정 모델과 같게 맞춘다(`ZAPEX` 1.77. 몸통 면이 평평한 판보다 깊어 높이 값은 0.6 → 0.80으로 저절로 커짐. 앞으로 나온 정도는 같다)
  - `teenorm.py`: 같은 자리 점을 묶어 계산한 빛 방향을 `n`으로 넣음(gallery.js는 `n`이 있으면 그대로 씀). 점을 옮기는 teehem 뒤에 돌릴 것
- 겪은 것: 비우는 자리를 네모로 넓게 잡거나 소매 둘레 가까운 몸통 점(팔 뼈 무게가 섞인 점)을 몸통 면 계산에서 빼면, 소매와 만나는 선에 턱이 생긴다 → 타원으로 좁히고 그 점들도 무게만큼 넣음. 점 퍼뜨리기는 원래 가슴 자리 둘레에서만
- 후보: 1 몸에 붙게 `TENT=0.14 TENTD=0.3`(기본값) / 2 더 완만하게 `TENT=0.24 TENTD=0.5`. TENT는 위·옆으로, TENTD는 가슴 밑에서 천이 뜨는 길이(0.1m 단위)
- 만들기(makehuman 폴더): `SEAM=0 PRE=<pre.json> bash yuki/final.sh <out> <아무.json>` → `python3 yuki/teefine.py pre.json pre_f.json` → `[TENT=.. TENTD=..] python3 yuki/bustcloth.py pre_f.json t.json` → `python3 yuki/teehem.py t.json t.json` → `K=1.02 KY=1.02 python3 yuki/headnarrow.py t.json <결과>` → `python3 yuki/teenorm.py <결과> <결과>` (확정 때는 bangseam.py도)
- 시안 `docs/mockups/yuki_ref48.html`·`.png`, 그림 `docs/mockups/yuki/g48/`(P 지금 p34a, C1 = 1번, C2 = 2번 × cf 정면·cq 비스듬히·cs 옆·cu 아래에서(`cy 0.45`)·tq·tu 티셔츠)
- 꺾인 선(47차 세는 법): p34a 31곳, 47차 1번 14곳, 48차 1번 11곳, 2번 8곳(남은 것은 소매 쪽)
- **모델에는 넣지 않았다.** `final.sh`·`draft/p34a.json`·게임용은 그대로. 고르면 final.sh의 bustdome 줄을 bustcloth로 바꾸고 맨 끝에 teenorm을 넣는다. 47차 질문(1·2·3)은 48차로 대체
- 남은 흠: 가슴 옆(겨드랑이 아래)에서 옆구리와 만나는 골이 1번에서는 조금 또렷하다(2번은 더 부드러움). 게임용(NOSUB=1) 모델에서는 시험하지 않았다. `n`이 들어간 티셔츠를 decimate.py가 어떻게 다루는지도 확인하지 않았다

## 49차 시안: 옆으로 튀어나온 가슴 (2026-12-05, 유키6 세션. 사용자가 아직 고르지 않음)

- 사용자가 48차 **1번(몸에 붙게)을 고르고** "양옆으로 튀어나온 가슴도 안 튀어나오도록" 요청
- 잰 것(팔 쪽 점을 뺀 티셔츠 옆 폭 |x|, 높이 y 3.0·3.2·3.4·3.6·3.8·4.0): 가슴 없는 몸통 1.02 1.10 1.15 1.23 0.97 0.94 / 48차 1번 1.03 1.10 1.26 1.35 1.33 1.03 / 1번 후보 1.04 1.10 1.19 1.23 1.14 1.01 / 2번 후보 1.03 1.10 1.19 1.23 1.10 1.01
- 후보(bustcloth.py 환경 변수, 나머지는 48차 1번 기본값): 1 옆 줄임 `RXO=0.38 XC=0.62` / 2 옆 더 줄임 `RXO=0.30 XC=0.62 TENT=0.08` / 3 48차 1번 그대로
- 시안 `docs/mockups/yuki_ref49.html`·`.png`, 그림 `docs/mockups/yuki/g49/`(A0 48차 1번, A1 1번, A2 2번). 찍기: mood day, 자세 `{}`, 민무늬 d 2.2 ty 1.08 yaw 0·35·90·(35, cy 0.45)를 (120,200,600,800), 티셔츠 d 2.6 ty 1.12 yaw 30·(30, cy 0.45)를 (120,140,600,740)으로 잘라 390×488
- 고르면: final.sh의 bustdome 줄을 bustcloth(고른 값)로 바꾸고 맨 끝에 teenorm.py → p34a.json 다시 만들기. 아직 모델·final.sh는 그대로

## 50차 시안: 가슴 옆을 둥글게 줄이기 (2026-12-05, 어려운 일 3 세션. 사용자가 아직 고르지 않음)

- 유키6이 넘김: 49차(바깥 반지름 RXO·XC 줄이기)는 폭은 줄지만 바깥쪽이 납작하게 깎이거나 가운데로 모여 보임. 사용자 말 "옆을 자연스럽게 동그랗게 줄여야 된다"
- 원인: `bustcloth.py`가 봉우리를 몸통 둘레의 바깥 방향으로 올린다. 가슴 바깥쪽 절반(둘레 각 50~60도)은 그 방향이 거의 옆(+x)이라, 둥근 꼴 그대로 옆으로 밀려 몸통 옆선 밖으로 나온다. 반지름을 줄이면 꼴이 깎일 뿐 방향은 그대로다
- 고침: `bustcloth.py`에 `FWD`(기본 0 = 48차와 똑같음). 올리는 방향의 각을 (1-FWD)배로 앞(+z)쪽으로 기울인다. 봉우리 꼴·반지름·천 씌우기는 그대로, 꼭대기 앞뒤 자리(ZAPEX 1.77)·높이(YC)도 그대로(높이 값 H는 ZAPEX에 맞춰 저절로 0.80 → 0.72·0.69)
- 잰 것(49차와 같은 법, y 3.0·3.2·3.4·3.6·3.8·4.0): 가슴 없는 몸통 1.02 1.10 1.15 1.23 0.97 0.94 / 48차 1번 1.03 1.10 1.26 1.35 1.33 1.05 / 1번 `FWD=0.4` 1.03 1.10 1.16 1.23 1.18 0.94 / 2번 `FWD=0.6` 1.03 1.10 1.15 1.23 1.11 0.94 (FWD=1은 몸통과 같아지지만 비스듬히 볼 때 가슴이 네모나게 보여 버림)
- 후보(나머지는 48차 1번 기본값): 1 조금 둥글게 `FWD=0.4` / 2 옆선 안으로 `FWD=0.6` / 3 48차 1번 그대로
- 시안 `docs/mockups/yuki_ref50.html`·`.png`, 그림 `docs/mockups/yuki/g50/`(B0 48차 1번, B1 1번, B2 2번). 찍기는 49차 절과 같음(표정 "나")
- 고르면: final.sh의 bustdome 줄을 `FWD=<값> python3 yuki/bustcloth.py`로 바꾸고 맨 끝에 teenorm.py → p34a.json 다시 만들기. **아직 모델·final.sh는 그대로.** 게임용(NOSUB=1)에서는 시험하지 않음

## 50차 결정: 1번 조금 둥글게, 사진용 모델에 넣음 (2026-12-05, 유키6 세션)

- 사용자가 50차 **1번(FWD 0.4)** 선택. 48차 1번(bustcloth, TENT 0.14 TENTD 0.3) + 가슴 솟는 방향을 앞으로 기울임
- `final.sh`: bustdome 줄을 `FWD=${FWD:-0.4} python3 yuki/bustcloth.py`(48차 기본값 그대로)로 바꾸고, headnarrow 뒤에 `teenorm.py`를 넣음. 예전 DRAPE·BH 값은 안 씀
- `draft/p34a.json`을 이 final.sh로 다시 만듦(SEAM 켬, H 0.716, 꼭대기 z 1.77). 시안 g50/B1과 같은 모습인지 찍어서 확인함
- 게임용(`game/yuki_game.json`, NOSUB=1)은 아직 옛 가슴. 사용자가 "나중에 따로". 그때 bustcloth·teenorm이 성긴 면과 decimate.py에서 괜찮은지 먼저 볼 것

## 51차·52차 시안 (2026-12-05, 유키6 세션. 사용자가 아직 고르지 않음)

- 사용자가 확정 모델 확인 뒤 "전부 다 하기"(이마 줄·눈썹 다듬기 + 게임용에 새 가슴)를 고름
- 51차 이마 줄 원인: ① NAT=1의 잔머리 12가닥(bangs_carve.py `NF`, 기본 12) ② 머리 그림에서 면이 덮지 않는 테두리 바깥 칸이 불투명한 머리색이라 가르마 자리 이음매(좌우 거울 UV, u 712·721·752 부근)로 번짐. 그림자 아님(그림자 끄고 확인), 피부·눈썹 면 아님
  - 고침: `NF=0 bash yuki/final.sh ...` 다음 `PAD=40 python3 yuki/hairpad.py <모델> <결과>`(새 파일: 덮지 않는 칸을 이웃 덮인 칸 값으로 PAD칸까지 채움, 그림은 `<이름>_p.png`). 아주 크게 확대하면 가르마 자리에 옅은 줄 하나가 남음
  - 눈썹: 1 `brow010.png`를 BROW_A 0.95 BROW_TINT 0.1(38차 a와 같음) / 2 거기에 원래 결을 흐리게(가우스 6px) 0.55배로 깔아 도톰하게. 그림은 스크래치에서 만들었음(고르면 저장소 draft/에 brow_y3.png 등으로 넣을 것)
  - 시안 `docs/mockups/yuki_ref51.html/png`, 그림 `yuki/g51/`(N 지금, A1, A2). 보기: 1 진하게 / 2 진하고 도톰 / 3 이마 줄만 / 4 그대로
- 52차 게임용: 39차 만들기 순서 그대로(final.sh가 이제 bustcloth·teenorm 포함). decimate.py는 tee의 'n'을 줄이기 전 값으로 남김(지우면 더 각짐). 티셔츠 1,300개는 비스듬히 볼 때 각지고 납작 → 2,200개(TARGET의 tee)로 늘리면 사진용과 거의 같음(모델 1.15 → 1.23MB)
  - 시안 `docs/mockups/yuki_ref52.html/png`, 그림 `yuki/g52/`(O 지금 게임용, B1 1,300, B2 2,200). `yuki/game/`은 아직 그대로. 51차를 고르면 그 얼굴도 같이 넣어 다시 만들 것

## 53차 시안: 만세 포즈 (2026-12-05, 어려운 일 3 세션. 사용자가 아직 고르지 않음)

- 유키6이 넘김: pose10/04_cheer.jpg 개선(소매가 어깨 뽕처럼 네모남, 목둘레 네모나게 벌어짐, 팔이 뻣뻣하고 손 잘림, 혀 보임)
- 원인: setPose는 팔 올리기를 위팔뼈 하나로만 돌린다(raise 140). 어깨뼈(clavicle)는 그대로라 어깨·소매·목둘레 천이 한쪽으로 끌려가 각진다
- 고침(모델·코드는 안 바꿈, 찍는 값만): 올리는 각을 어깨뼈와 나눔 — `o.post`에 `BB.clavicle_l.quaternion.copy(qa(Z,25));BB.clavicle_r.quaternion.copy(qa(Z,-25))`, 위팔 raise는 95로. 팔꿈치 60으로 살짝 굽힌 V자. 표정은 cheer 대신 `{"mouth-corner-puller":0.75,"mouth-elevation":0.25,"mouth-open":0.18,"eyebrows-left-up":0.4,"eyebrows-right-up":0.4,"eye-left-slit":0.3,"eye-right-slit":0.3}`. 구도 d 4.75 ty 0.9(손 안 잘림), 가까이 d 2.3 ty 1.32
- 후보: 1 V자 만세 `arms l·r {raise 95, elbow 60}, head [-8,0,0], spine [-4,0,0]`, 어깨뼈 25 / 2 살짝 기울여 `l {raise 102, elbow 52} r {raise 84, elbow 72, fwd 6}, head [-7,6,5], spine [-4,4,3], hipRoll -4, dx -0.03, kneeR 8`, 어깨뼈 l 27 r 22 / 3 지금 그대로
- 시안 `docs/mockups/yuki_ref53.html`·`.png`, 그림 `docs/mockups/yuki/g53/`(P0 지금, P1, P2 × full·up). 720×1080을 (90,40,630,1040)으로 자름
- 해 보고 버린 것: 팔꿈치를 많이 굽힌 "주먹 쥔 만세"(elbow 125)는 팔꿈치가 앞으로 꺾여 어색
- 남은 흠: 소매 끝이 팔에서 조금 뜨고 겨드랑이 쪽 천이 살짝 각짐(티셔츠 면·묶음값을 고쳐야 함, 이번엔 안 함). 고르면 gallery/shots.json 10번째와 pose10/04_cheer.jpg를 바꾸면 됨

## 52차 결정: 게임용에 새 가슴 + 티셔츠 2,200개 (2026-12-05, 유키6 세션)

- 사용자가 52차 **2번** 선택. `yuki/game/yuki_game.json` + 그림 8장을 새로 만듦: 삼각형 13,895개(몸 4,999 · 머리 4,976 · 티셔츠 2,200 · 나머지 그대로), 모델 1.23MB + 그림 0.27MB. 얼굴은 확정 사진용과 같음(51차는 아직 안 고름)
- 만들기(makehuman 폴더): `NOSUB=1 bash yuki/final.sh <out> t.json` → `python3 yuki/bakeface.py t.json t.json` → `HEADY=5.6 TARGET='{"body":5000,"eyes":320,"brows":192,"lashes":368,"shorts":700,"tee":2200,"shoes":480,"hair":4976}' python3 decimate.py t.json pre.json` → `LIPS=0 SHARP=0 BROW=1 python3 textures_game.py pre.json yuki/game/` → hero_game.json을 yuki_game.json으로. 티셔츠의 'n'(줄이기 전 빛 방향)은 그대로 둘 것(지우면 각짐)
- 게임(index.html)에는 아직 넣지 않음
- 남은 질문: 51차(이마 줄·눈썹), 53차 만세(사용자가 만세 컷을 "일단 삭제", 시안은 기록으로 남김)

## 54차 시안: 유키에 맞춘 표정 (2026-12-05, 유키6 세션. 사용자가 아직 고르지 않음)

- 사용자가 "표정 다듬기, 시안 많이"를 고름. 표정 7가지(미소·활짝 웃음·놀람·슬픔·화남·윙크·새침) × (0 지금 케이 값 + 후보 3개)
- 후보 값과 고개 각도는 `tools/characters/makehuman/yuki/expr54.json`. 시안 `docs/mockups/yuki_ref54.html/png`, 그림 `yuki/g54/<표정>_<0~3>.jpg`
- 고르면: 사진 찍을 때 쓰는 값이라 모델은 안 바뀜. yuki용 표정 모음(예: yuki/faces.js로 window.FACES 덮어쓰기, EXTRA에 넣음)을 만들 것. 케이 enh.js는 건드리지 않는다. 게임용은 "나"가 굳어 있어 무관
- 만세 컷(53차)은 사용자가 "일단 삭제"
- 56차: "차분을 기본 표정으로" 비교 시안(yuki_ref56) 뒤 사용자가 3번(지금 "나" 그대로) 선택. 기본 표정·게임용은 그대로
- 55차: 사용자 "화난 표정을 차분한 표정으로 개선" → 후보 4개(1 차분, 2 진지, 3 단호, 4 담담한 미소기), 값은 expr54.json의 calm55. 시안 `docs/mockups/yuki_ref55.html/png`, 그림 `yuki/g55/`(f 정면, q 비스듬히, 0 지금 화남)

## 57차 시안: 의상 10벌 시험 (2026-12-05, 유키6 세션. 사용자가 아직 고르지 않음)

- 사용자 "의상 10개 테스트". MakeHuman 커뮤니티 옷(assets.json의 nid): 1 111 / 2 141 / 3 1187+1194 / 4 1158+417 / 5 1613 / 6 1640 / 7 674+807 / 8 1606+1668+1658 / 9 561+562(CC-BY) / 10 443+391(CC-BY)
- 만든 법(스크래치 ot/one.sh, 저장소엔 안 넣음): yuki_D_1689.json에서 shorts·tee를 빼고 옷 파트(이름 cl0~, inflate 0.04)를 넣어 pipe.sh → hips·size(새 옷 이름 cl*도 키우게 고친 사본) → hairbob → final.sh 순서에서 티셔츠 단계만 뺀 것 → 옷이 살 바깥쪽 바로 앞(거리 0.25, 각 cos 0.88)을 덮는 몸 면만 지움. 옷 그림의 투명 칸은 mhmat diffuseColor(회색이면 평균색)로 채움
- 겪은 것: ① hips.py·size.py는 body·shorts·tee만 키워 새 옷을 살이 뚫음 ② build.py hide_under(높이 띠 기준)는 V넥·트인 앞섶의 살까지 지워 구멍 → 위의 방향 판정으로 바꿈
- 흠: 가슴은 MakeHuman 원래 모양(50차 가슴은 tee 면에만 있음). 1번 원래 그림 파일(sari1.jpg)이 자료에 없음. 큰 자세는 시험 안 함
- 시안 `docs/mockups/yuki_ref57.html`(캡처는 길어서 57a·57b 두 장), 그림 `yuki/g57/o<번호>_<f 앞|b 뒤|u 상체>.jpg`

## 58차 시안: 똑바로 선 자세 + 차분한 표정 (2026-12-06, 어려운 일 3 세션. 사용자가 아직 고르지 않음)

- 사용자 말: "서 있는 자세가 너무 삐딱하다. 똑바로 서고, 다리 모으고, 팔꿈치 펴고, 손도 펴고, 표정은 차분하고 평온한 표정"
- 자세(1·2번 같음): P `{"arms": {"l": {"raise": -30, "elbow": 6, "fwd": 4, "twist": 25}, "r": {"raise": -30, "elbow": 6, "fwd": 4, "twist": 25}}}` + 손 `hl·hr "open"` + 다리 모으기 `o.post` = `BB.thigh_l.quaternion.multiply(qa(Z,-8));BB.thigh_r.quaternion.multiply(qa(Z,8));BB.foot_l.quaternion.multiply(qa(Z,8));BB.foot_r.quaternion.multiply(qa(Z,-8))`
  - 옛 자세의 kneeL·hipRoll(삐딱함)을 뺌. elbow는 0을 주면 기본값(39, 굽음)으로 떨어지므로 6으로. twist 25는 손바닥이 허벅지를 보게. 다리는 setPose에 모으는 값이 없어 post로 허벅지를 8도 안쪽으로 돌리고 발은 되돌림(7이면 틈이 남고 9면 신발이 겹침)
- 표정(P.face, 모델에 굽지 않음): 1 차분 `{"eye-left-slit": 0.1, "eye-right-slit": 0.1, "mouth-corner-puller": 0.12}` / 2 평온 `{"eye-left-slit": 0.2, "eye-right-slit": 0.2, "mouth-corner-puller": 0.28, "mouth-compression": 0.06, "eyebrows-left-inner-up": 0.2, "eyebrows-right-inner-up": 0.2}`
- 시안 `docs/mockups/yuki_ref58.html`·`.png`, 그림 `docs/mockups/yuki/g58/`(S0 지금, S1, S2 × f 앞·s 옆·face). 구도: 전신 d 4.6 ty 0.8 yaw 0·90을 (180,90,540,1010), 얼굴 `{"d":1.25,"at":"head"}`를 (135,195,585,885)
- 고르면 유키6이 57차 의상 10벌을 이 값으로 다시 찍는다. p34a.json·게임용 모델은 그대로

## 59차 시안: 부드러운 표정 5가지 (2026-12-06, 어려운 일 3 세션. 사용자가 이 세션에 직접 요청. 4번으로 결정)

- 58차 자세 그대로, 표정(P.face)과 고개(P.head)만 다름. 모델에 굽지 않음
- 1 옅은 미소: face `{"mouth-corner-puller": 0.32, "eye-left-slit": 0.2, "eye-right-slit": 0.2}`, head `[0, 0, 0]`
- 2 눈웃음: face `{"mouth-corner-puller": 0.42, "mouth-elevation": 0.1, "eye-left-slit": 0.42, "eye-right-slit": 0.42}`, head `[0, 0, 0]`
- 3 다정하게: face `{"mouth-corner-puller": 0.3, "eye-left-slit": 0.25, "eye-right-slit": 0.25, "eyebrows-left-inner-up": 0.4, "eyebrows-right-inner-up": 0.4}`, head `[2, 0, 4]`
- 4 수줍게: face `{"mouth-corner-puller": 0.26, "mouth-compression": 0.15, "eye-left-slit": 0.32, "eye-right-slit": 0.32, "eyebrows-left-inner-up": 0.25, "eyebrows-right-inner-up": 0.25}`, head `[7, -5, 4]`
- 5 포근하게: face `{"mouth-corner-puller": 0.42, "mouth-open": 0.07, "mouth-elevation": 0.08, "eye-left-slit": 0.26, "eye-right-slit": 0.26, "eyebrows-left-up": 0.12, "eyebrows-right-up": 0.12}`, head `[-2, 0, -3]`
- **결정(2026-12-06 사용자)**: 4번 "수줍게"(고개를 조금 숙이고 입을 다문 미소). 사진용 서 있는 표정은 이 값 + head [7,-5,4] + 58차 자세. 모델에는 굽지 않음
- 시안 `docs/mockups/yuki_ref59.html`·`.png`, 그림 `docs/mockups/yuki/g59/`(F1~F5 × face·up). 얼굴 `{"d":1.25,"at":"head"}` → (135,195,585,885), 상체 d 2.6 ty 1.12 yaw 0 → (135,140,585,830)

## 60차 시안: 참고 사진 쪽으로 얼굴 다시 (2026-12-06, 어려운 일 3 세션. 사용자가 이 세션에 직접 요청, 아직 고르지 않음)

- 사용자가 새 참고 사진(둥근 얼굴, 도톰한 일자 눈썹, 작은 코·입, 이마가 비치는 앞머리, 밝은 갈색 단발)을 주고 "얼굴과 표정을 최대한 비슷하게" → 얼굴형·눈·눈썹·입·코 + 앞머리·머리색까지 시안으로. 참고 사진은 공개 저장소에 넣지 않는다
- 얼굴 값: `yuki/face60.json`(final.env의 FACE_EXTRA 위에 덧씀). 만들기: FACE_EXTRA에 face60.json을 합쳐 `make_yuki.sh` → `final.sh <out> <결과> <머리 그림 이름>`(약 1분). 후보를 여럿 만들 때 머리 그림 이름을 다르게 줄 것(같은 이름이면 앞머리 그림이 서로 덮어써짐)
- 겪은 것: 처음 값(둥글기 0.45·눈 0.95·턱 줄임 0.5)은 아기처럼 과해서 절반쯤으로 낮춤. `eyebrows-angle-down`은 눈썹 안쪽이 내려가 화난 인상 → 일자로 펴려면 `eyebrows-angle-up`
- 눈썹 그림: brow010.png의 불투명도를 넓히고(MaxFilter 5 + 흐림 1.8) 갈색(92,68,54)으로 칠한 것(스크래치 brow_y4.png, 저장소엔 아직 없음). 2번 머리색: 머리 그림 RGB × (1.2,1.12,1.04) + (8,5,2)
- 후보: 1 얼굴만 / 2 얼굴 + 가는 앞머리(`BN=28 WT0=0.003 WT1=0.006`)·밝은 머리색 / 3 지금 그대로 / 4 더 다듬기
- 찍기: 표정 `{"mouth-corner-puller":0.24,"eye-left-slit":0.2,"eye-right-slit":0.2,"mouth-compression":0.08}`, head [0,0,-2], `{"d":1.15,"at":"head"}` yaw 0·30 → (120,230,600,728)
- 시안 `docs/mockups/yuki_ref60.html`·`.png`, 그림 `docs/mockups/yuki/g60/`(R0 지금, R1, R2 × f·q). **확정 모델 p34a.json·final.env는 그대로**

## 61차: 60차 얼굴 더 다듬기 (2026-12-06, 어려운 일 3 세션. 사용자가 아직 고르지 않음)

- 사용자: 60차 "4 더 다듬기" + "얼굴형 좀 더 갸름하게, 눈 사이 조금 멀게, 눈 가로 길이 조금 짧게, 입 가로 길이 조금 더 길게"
- 값 `yuki/face61.json`(face60에서: head-round 0.25→0.08, head-oval 0.3→0.5, head-scale-horiz-decr 0.2, head-fat-decr 0.1, 볼 채움 0, chin-width-decr 0.55 / eye-trans-in 0.3→0.12 / eye-scale-incr 0.8→0.62 + height2-incr 0.22(눈 가로만 줄이는 값이 없어 전체를 줄이고 세로를 되살림) / mouth-scale-horiz-decr 0.5→0.3)
- 비교 그림은 참고 사진이 들어 있어 저장소에 넣지 않음(사용자에게 직접 보냄). 앞머리·머리색(60차 2번)은 아직 안 정함

## 62차: 더 세게 + 가는 앞머리·밝은 머리색 (2026-12-06, 어려운 일 3 세션. 사용자가 아직 고르지 않음)

- 사용자: 61차에서 "2번(같은 방향으로 더 세게)에 3번(가는 앞머리·밝은 머리색) 추가"
- 값 `yuki/face62.json`(face61에서: head-round 0, head-oval 0.6, head-scale-horiz-decr 0.35, head-fat-decr 0.2, chin-width-decr 0.7 / eye-scale-incr 0.48 + height2-incr 0.32 / mouth-scale-horiz-decr 0.12). 눈 사이(eye-trans-in 0.12)는 61차 그대로
- 앞머리 `BN=28 WT0=0.003 WT1=0.006`, 머리 그림 RGB × (1.2,1.12,1.04) + (8,5,2), 눈썹 그림은 60차 절의 것. 비교 그림은 참고 사진이 있어 저장소에 넣지 않음

## 63차: 눈꼬리·눈 사이·코와 입 사이 + 앞머리 다듬기 (2026-12-06, 어려운 일 3 세션. 사용자가 아직 고르지 않음)

- 사용자: 62차에서 "2(앞머리 세로 틈 다듬기) + 눈꼬리 내리기, 눈 사이 좀 더 멀게, 코랑 입 사이 좀 더 가깝게"
- 값 `yuki/face63.json`(face62에서: eye-corner2-down 0.1→0.45 / eye-trans-in 0.12→0 + eye-trans-out 0.25 / mouth-trans-up 0.45 + nose-trans-down 0.15)
- 앞머리: `BN=24 Y0=7.0 Y0VAR=0.12 WT0=0.003 WT1=0.007 LVAR=0.08`(가닥이 갈라지기 시작하는 높이 Y0를 7.2→7.0으로 낮추고 가닥마다 높이·길이를 더 다르게 → 긴 세로 틈이 없어지고 끝만 갈라짐. 이마는 62차보다 덜 비침). 머리색·눈썹은 62차와 같음

## 62차로 되돌리고 눈 사이만 더 멀게 (2026-12-06, 어려운 일 3 세션. 사용자가 아직 확정하지 않음)

- 사용자: 63차를 보고 "얼굴은 62차로, 눈 사이 더 멀게". 63차(눈꼬리 내림·코와 입 가깝게·앞머리 다듬기)는 버림
- 값 `yuki/face62b.json`(face62에서 eye-trans-in 0.12→0, eye-trans-out 0.35만). 앞머리·머리색·눈썹은 62차와 같음(`BN=28 WT0=0.003 WT1=0.006`)

- 이어서(같은 날): "눈 사이 더 멀게(끝까지) + 인중 더 짧게" → `yuki/face62c.json`(face62b에서 eye-trans-out 0.35→1.0, mouth-trans-up 0.55, mouth-upperlip-height-incr 0.2). 아직 확정 전

- 이어서: face62c는 "눈 사이 너무 멀고 인중 너무 짧다" → 62b와 62c의 중간 `yuki/face62d.json`(eye-trans-out 0.65, mouth-trans-up 0.27, mouth-upperlip-height-incr 0.1). 아직 확정 전

## 지금 상태 요약 (2026-12-05 유키5 세션) — 이어받으면 여기부터 읽는다

- **가장 새 내용은 바로 위 40차 절이다.** 확정 모델은 p34a.json(턱진 선 손질 + 새 가슴, 44차 절). 삼각형 수는 ①(그대로)로 정해짐. 가슴은 43차 ② + 끝부분 정리로 넣음(44차). 밑단 정리도 넣음(45차). 답 기다리는 질문은 46차 테두리 후보(A·B). 남은 것: 게임용 다시 만들기·게임에 넣기(사용자가 "나중에 따로"). 아래 줄 가운데 "답 기다리는 질문"·"턱진 선 결과"·p32a 이야기는 지난 내용이다

- 답 기다리는 질문(39차 뒤, 유키4가 물음): 1 게임용 얼굴 흠 다듬기(볼·턱 면 자국, 검은 눈동자. 추천) / 2 삼각형 수를 케이 수준(11,000개쯤)으로 더 줄이기(시안으로) / 3 턱진 선 결과 기다리기 / 4 이대로 마무리 / 5 전부(1·2 하고 3 기다림). 고르지 않은 것은 하지 않는다
- 턱진 선 결과는 "어려운 일 2" 세션이 유키4(session_01CejgdA5cb5NwpkVTGoZZAs)로 보낼 수 있다. 유키5에 오지 않으면 claude/yuki의 새 커밋과 bangs_carve.py를 확인한다

- 위의 옛 "남은 일" 절(유키2 끝)은 지난 내용이다. 지금은 아래가 맞다
- 정해진 것: 귀 덮은 둥근 단발(SHAPE=round, EAR 없음) + 옆 가닥 길게(SIDE_DROP 0.42) / 앞머리 5번(BN 20) + 자연스럽게(NAT=1 Y0VAR=0.05) / 표정 "나"(25차 절의 값) / 23차 입술 모양 + 진한 장밋빛(skin_y3.jpg) / 입술 맞닿게(mouthclose) / 눈썹 각도 폄 / 눈동자 1.07배(eye_dark2.png) / 머리통 전체 102%
- 가슴도 정해짐(2026-12-05 사용자가 37차 1번 선택): 밑넓이 3배 줄이기(WIDTH 0.4, BUST 1.0, 37차 절). 그 뒤 39차에서 손질 2가지를 더해 **확정 모델은 `draft/p32a.json`**. 흠(원뿔처럼 뾰족, 둘레 골)은 사용자가 시안을 보고 고른 것이라 그대로 둠
- 확정 얼굴 값은 `yuki/final.env`에 합쳐 둠(face14.env + 눈 11번 + lip23.py, SHAPE=round 포함). face14.env·lip23.py·eyes10.py는 옛 시안 다시 만들 때만 씀
- 가슴 시안은 민무늬(clay.js)와 티셔츠 입힌 것을 함께 보여 준다. 알몸 그림은 만들지 않는다
- 한계: 티셔츠 면이 성기고(띠 하나에 점 100개쯤) 티셔츠 그림에 가슴 아래 그늘이 원래 자리에 그려져 있다
- 38차 질문은 답 받음(3·4). 턱진 선은 "어려운 일 2" 세션 결과가 옴(위 "턱진 선 없애기: SEAM=1" 절, 시안용. 사용자에게 전후 사진을 보여 주고 고르게 할 것): 사용자가 넣기로 하면 사진용·게임용 모두 다시 만들어야 함
- 게임용 가벼운 모델·초안 지우기는 끝냄(39차 절). 남은 일은 사용자에게 물어보고 고른 것만
- 원재료는 컨테이너마다 다시 받아야 한다: `set -a; . final.env; set +a; bash make_yuki.sh <스크래치>`(약 2분) → `bash final.sh <스크래치>/out <결과.json>`(makehuman 폴더에서). 받다가 끊기면 `<스크래치>/dl/sy`·`mp`를 지우고 다시(덜 풀린 폴더가 남으면 조용히 실패). 가슴만 고칠 때는 p24a.json에서 시작하면 되어 받을 필요 없음
- 찍는 값: 상체 `d 2.6 ty 1.12`(yaw 0·30·90)를 (120,140,600,740)으로, 민무늬 `d 2.2 ty 1.08`(yaw 0·90·35)를 (120,200,600,800)으로, 전신 `d 4.6 ty 0.8`을 (180,90,540,1010)으로 자름. 시안 페이지는 `docs/mockups/yuki_ref37.html`을 베껴 만든다(390 너비, 배율 2 전체 캡처)
- (유키6) 47~50차는 끝남: 확정 가슴은 50차 1번(위 절). 남은 일은 게임용 모델을 사용자가 요청할 때만
- (유키5 끝, 지난 내용) 남은 일: 47차 질문의 답 받기(1 선만 없앰 / 2 선 없앰+완만 / 3 지금 유지) → 고른 것만 사진용 모델에 넣기. 게임용 모델은 "나중에 따로"(사용자 말)라서 요청이 있을 때만. 확정 모델은 `draft/p34a.json`(p32a 아님)

## 64~66차 하의: 짧은 회색 미니스커트 (2026-12-06 사용자 선택)

- 원래 흰 티셔츠는 그대로, 반바지 자리에 짧은 회색 미니스커트(밝기 108, 64차 128과 65차-1 88 사이). 사진용 `draft/p34a.json`·게임용 `game/yuki_game.json` 모두 반영
- 치마는 커뮤니티 c421(Black Mini Skirt, CC-BY punkduck)을 회색으로 칠하고, `skirttight.py`로 몸 윤곽(+0.1)에 붙이고, 엉덩이 바로 아래(y -0.8)까지 줄이고, `skirthem.py`로 아랫단을 고름. 결과 모양은 `yuki/skirt64.json`, 그림은 `draft/skirt.jpg`
- `final.sh` 끝에 `skirtswap.py`(SKIRT=0이면 반바지). 이름은 게임 코드와 맞추려고 `shorts` 그대로
- 게임용은 TARGET의 shorts를 700으로(360이면 뒤 아랫단이 찢어진 듯 보임). 14,235개, 1.24MB
- 남은 흠: 옆모습에서 엉덩이가 뾰족하게 튀어나와 보임 → 어려운 일 3에 넘김(사용자 요청). 앞 아랫단 양 끝이 살짝 각짐
- 61·62차 의상 시안(10벌, 흰 크롭티+아이보리 치마)은 쓰지 않음

## 67차 시안: 치마 옆모습 엉덩이 둥글게 (2026-12-06, 어려운 일 3 세션. 2번으로 결정, 반영함)

- 사용자: "옆모습 엉덩이가 뾰족하게 튀어나온 부분 자연스럽게 개선"
- 원인: skirttight.py가 높이마다 따로 몸에 붙여서 꼭대기 바로 위에 턱(허리에서 갑자기 튀어나옴)이 지고 엉덩이 밑으로 천이 파고듦. 몸은 뾰족하지 않음(엉덩이 자리의 몸 면은 치마 밑이라 지워져 있음)
- 새 도구 `yuki/skirtround.py`(치마 메시 = 이름 shorts): 몸 가운데 축 둘레 거리로 보고 ① 뒤쪽 점을 위아래로 고르게(SY) ② 꼭대기 아래는 꼭대기~밑단을 잇는 선 쪽으로(TAUT) ③ 안쪽으로는 INMAX까지만(살 비침 방지) ④ 허리띠(TOPW 0.9에 걸쳐 서서히)·밑단은 그대로
- 겪은 것: 세게 고르면(SY 0.3 TAUT 0.7, 안쪽 제한 없음) 윤곽이 네모난 비탈이 되고 허리띠 밑에 턱·등 쪽 살 비침이 생김
- 후보: 1 둥글게(기본값 SY 0.16 TAUT 0.35 INMAX 0.05) / 2 더 완만하게(`SY=0.22 TAUT=0.5 INMAX=0.08`) / 3 지금 그대로
- 시안 `docs/mockups/yuki_ref67.html`·`.png`, 그림 `docs/mockups/yuki/g67/`(H0 지금, H1, H2 × s 옆·q 비스듬히 뒤·b 뒤). 찍기: 59차 자세·표정, d 2.4 ty 0.95 yaw 90·135·180 → (90,180,630,900)
- **결정·반영(2026-12-06 사용자 "더 완만하게")**: 2번 값(`SY=0.22 TAUT=0.5 INMAX=0.08`)으로 `yuki/draft/p34a.json`, `yuki/game/yuki_game.json`에 skirtround.py를 돌렸고, `yuki/skirt64.json`의 pos도 새 모양으로 바꿈(final.sh → skirtswap.py가 그대로 새 치마를 넣음. skirt64.json에 skirtround를 다시 돌리지 말 것). 게임용은 면이 성겨 비스듬히 볼 때 등 쪽에 옅은 골이 조금 보임. 적용 뒤 그림 `docs/mockups/yuki/g67/after.jpg`(위 사진용, 아래 게임용)
- 고르면: `python3 yuki/skirtround.py p34a.json p34a.json`(또는 skirt64.json을 새 모양으로 다시 저장해 skirtswap이 쓰게) → 게임용도 같은 식으로. **아직 모델·skirt64.json은 그대로**

## 69차 시안: 치마 엉덩이 더 많이 완만하게 (2026-12-06, 어려운 일 3 세션. 사용자가 아직 고르지 않음)

- 사용자: 67차 2번 뒤 "더 많이 완만하게". 유키6의 68차(skirtround 세기만 올림)는 볼록함이 남거나 허리띠 밑에 모서리가 생김
- 원인: skirtround는 고르기만 해서 볼록함 자체는 남는다. 또 치마는 살 밖에만 둘 수 있어(허리~엉덩이 위쪽에 몸 면이 남아 있음) 더 줄일 수 없었다
- 새 도구 `yuki/skirtflat.py`(skirtround를 거친 모델에 씀): 뒤쪽 점마다 허리띠~밑단을 곧게 잇는 선을 기준으로, 그 선에서 볼록 나온 만큼을 K배로(1 그대로, 0 곧은 선). 줄인 치마 밖에 남는 몸 면은 지움(치마 속이라 안 보이는 면. 밑단에서 HEMKEEP 0.4 안쪽은 남김 — 0.1이면 들쭉날쭉한 밑단 틈으로 구멍이 보였다)
- 후보: 1 많이 완만하게 `K=0.55`(몸 면 127개 지움) / 2 거의 곧게 `K=0.3`(158개) / 3 지금(67차 2번)
- 시안 `docs/mockups/yuki_ref69.html`·`.png`, 그림 `docs/mockups/yuki/g69/`(J0 지금, J1, J2 × s·q·b). 찍기: 59차 자세, d 2.6 ty 0.72 yaw 90·150·180 → (150,200,570,800)
- **아직 모델·skirt64.json은 67차 2번 그대로.** 고르면 사진용·게임용에 skirtflat을 돌리고 skirt64.json pos를 바꾼다. 몸 면을 지우는 단계는 final.sh에 없으므로(skirtswap 뒤에 skirtflat을 K=1로 돌리면 치마는 그대로 두고 몸 면만 지움) 그때 final.sh 끝에 넣을 것
- **결정·반영(2026-12-06)**: 사용자가 "많이 말고 조금만" → "아주 조금만 완만하게" → `K=0.9`로 `yuki/draft/p34a.json`(몸 면 67개 지움), `yuki/game/yuki_game.json`(지울 면 없음), `yuki/skirt64.json`(pos)에 반영. final.sh의 skirtswap 뒤에 `NOMOVE=1 skirtflat.py`(치마는 그대로, 몸 면만 지움)를 넣음. K=0.9라도 고르기(SY 0.2) 때문에 꼭대기는 0.2쯤 낮아진다. skirt64.json에 skirtround·skirtflat(NOMOVE 없이)를 다시 돌리지 말 것. 반영 뒤 그림 `docs/mockups/yuki/g69/after.jpg`(위 이전, 가운데 사진용, 아래 게임용). 밑단 들쭉날쭉은 사용자가 고르지 않아 그대로

## 70차: 새 얼굴 확정·반영 (2026-12-06, 어려운 일 3 세션)

- 사용자가 얼굴 후보 모음(1~9)에서 **8번**을 고름 = `yuki/face62d.json`(60→61→62차로 다듬은 얼굴에 눈 사이·인중을 중간으로) + 이마가 비치는 가는 앞머리 + 조금 밝은 갈색 머리 + 도톰한 갈색 일자 눈썹
- 반영: `yuki/final.env`의 FACE_EXTRA에 face62d를 합침 / `yuki/final.sh` 앞머리 기본값 BN 28·WT0 0.003·WT1 0.006(예전 14·0.004·0.009), 눈썹 그림 `brow_y4.png`(새 `yuki/browthick.py`가 brow010.png에서 만듦), 머리색 밝히기(새 `yuki/hairlight.py`, bangseam 뒤. HAIRLIGHT=0이면 끔)
- **사진용 `yuki/draft/p34a.json`을 make_yuki.sh → final.sh로 처음부터 다시 조립함**(가슴 50차 1번·치마·치마 엉덩이 K 0.9·몸 면 67개 지움 모두 그대로 나옴). 확인 그림 `docs/mockups/yuki/g70/final_face8.jpg`(앞·옆·뒤·얼굴·상체, 59차 수줍게 자세)
- **게임용 `yuki/game/yuki_game.json`은 아직 옛 얼굴이다.** 39차 순서(NOSUB=1 final.sh → bakeface → decimate …)로 다시 만들어야 함. 의상 10벌 사진도 새 얼굴로 다시 찍어야 함
- face60·61·62·62b·62c·63.json은 시안 값(지나온 단계)이라 지워도 됨. 참고 사진은 저장소에 없음(공개 저장소에 올리지 않음)

## 70차 아랫단·71차 새 얼굴로 다시 만들기 (2026-12-06, 유키6, 사용자 선택 5 "전부")

- 치마 아랫단 톱니: 원인은 64차 skirthem.py가 가운데값보다 낮은 점만 올려 높은 점(-0.67)과 낮은 점(-0.8)이 번갈아 남은 것. 새 `yuki/skirthem2.py`가 아랫단 둘레를 모두 가장 낮은 높이로 맞춤. `final.sh`에서 skirtswap 바로 뒤. 사진용 p34a.json에는 그 자리에서 돌림
- 게임용 `game/yuki_game.json`: 새 얼굴(8번)로 39차 순서 그대로 다시 만듦(make_yuki.sh → NOSUB=1 final.sh → bakeface → decimate shorts 700 → textures_game). 몸 5,000·치마 700·티 2,200, 1.25MB. 원재료 폴더에 skin_y3.jpg·eye_dark2.png가 없으면 textures_game.py가 멈추므로 draft/에서 복사해 둘 것
- 포즈 사진 `docs/mockups/yuki/pose10/` 9장 새 얼굴로 다시 찍음(자르기 90,40,630,1040 / 얼굴 컷은 자르지 않음)
- 의상 10벌 새 얼굴: `docs/mockups/yuki_ref71a/b.png`(59차 수줍게 자세)
- **남은 흠(확인함)**: 걷기·쪼그려 앉기 포즈에서 치마가 다리 따라 갈라져 반바지처럼 보임. 치마가 반바지 묶음값(다리 뼈)을 그대로 쓰기 때문. 고치려면 치마 묶음값을 골반 위주로 다시 줘야 함(게임에서 걸을 때도 같은 문제)
- 놀람 얼굴 컷(09)은 새 얼굴에서 화난 듯 보임
- 72~74차 놀람 표정(사용자 선택 74차 1번): 새 얼굴은 눈썹이 도톰·바깥 올라간 모양이라 원래 surprise 값이면 화나 보임. 눈썹 안쪽 1.2·전체 0.55, 눈 0.9, 입 open 0.13·pursing 0.6(이 살짝). 값은 `yuki/surprise72.json`의 "74_1". pose10/09_face_surprise.jpg 바꿈
- 75차 슬픔 2번 확정(사용자 선택): 눈썹 안쪽 1.5, 눈 0.45, 입 depression 0.45·compression 0.45·pursing 0.15. 값은 `yuki/expr75.json` sad[2]. pose10/10_face_sad.jpg 바꿈
- 76차(사용자 선택 5): 웃을 때 입꼬리 내림. 활짝 웃음 = grin에서 corner 0.6·elevation 0.12·open 0.14·retraction 0.12(`expr75.json` grin76[1]) → pose10/02_wave, 08_face_grin. 미소 = corner 0.42·elevation 0.03·slit 0.2(smile76[1]) → pose10/01_smile
- 치마 갈라짐 고침(2026-12-06 어려운 일 5, 사용자 선택 3번): 치마 점의 허벅지 묶음값을 x 위치로 좌우에 부드럽게 섞음(`yuki/skirtweight.py`, BL 0.95·PV 0). `draft/p34a.json`·`game/yuki_game.json`의 shorts 메시에 적용했고 `final.sh`에도 한 줄 넣음. BL 1.3 이상이나 PV>0은 앞으로 나온 허벅지가 치마를 뚫음. 시안 `docs/mockups/yuki/skirt76_weight.jpg`. 포즈 사진(pose10 등)은 다시 찍지 않았음
- 77차 이마 줄(사용자 선택 1, 2026-12-06): 새 얼굴에도 미간 위 가는 세로 줄 남음(원인 51차와 같음, 머리 그림 이음매). `PAD=40 python3 yuki/hairpad.py`로 없어짐(시안 yuki_ref77·77b). **치마 갈라짐(어려운 일 5에 다시 맡김) 끝난 뒤** 사진용·게임용에 반영하고 final.sh 끝(bangseam·hairlight 뒤)에 넣을 것. 지금은 아직 안 넣음

## 치마 한 통 2탄: 도움 뼈 후보 (2026-12-06, 어려운 일 5. **아직 모델에 적용 안 함, 사용자가 고르면 적용**)

- skirtweight(BL 0.95)는 효과가 거의 없었다. 까닭: 좌우를 섞어도 평균일 뿐이고, 밑단이 다리마다 따로 기울어 반바지 가랑이처럼 보임
- 새 방법 `yuki/skirtbones.py`: 뼈 목록 맨 뒤에 골반 자식 `skirt_f`(앞판)·`skirt_b`(뒤판)를 붙이고(53→55개, 다른 메시 번호 그대로) 치마 점의 허벅지 몫을 앞판·뒤판 뼈로 옮김(옆선은 자기 쪽 허벅지 그대로). 포즈 줄 때 앞판 = 더 앞으로 간 허벅지, 뒤판 = 더 뒤로 간 허벅지를 따라 돌림 → `yuki/skirtbones.js`의 `skirtFix()`(run.py에 `EXTRA=../yuki/look.js,../yuki/skirtbones.js`. snap마다 저절로 부름. 뼈 없는 모델에는 아무 일도 안 함)
- 치마 속 몸 면은 지워져 있어(y 0 위로 허벅지·골반 없음) 치마가 다리에서 뜨면 구멍(하늘색)이 보였다. 그래서 예전 치마(다리를 따르는 것)의 아래쪽(관절−0.35 아래)을 어두운 안감으로 같은 shorts 메시에 남김(점 색 `col` 0.3, `lining` = 안감이 시작하는 점 번호). 사진용 +222점, 게임용 +143점(면 700→893)
- 후보(`CAND=`): 1 `BACKK=1` 앉으면 다리에 감김(앉기는 지금과 같음) / 2 `0.6` / 3 `0.3` / 4 `0` 앉아도 뒤판이 곧게 늘어짐. 걷기는 넷 다 같음
- 시안 `docs/mockups/yuki/skirt_onepiece_cands.jpg`. 다시 만들기(저장소 맨 위): `python3 tools/characters/makehuman/yuki/skirtcands.py <작업 폴더> docs/mockups/yuki/skirt_onepiece_cands.jpg` (`CHECK=1`이면 확인용 각도 13장씩만 찍음, `SRC=…/yuki_game.json`이면 게임용으로)
- 고른 뒤 적용(makehuman 폴더에서): `CAND=<번호> python3 yuki/skirtbones.py yuki/draft/p34a.json yuki/draft/p34a.json`, 같은 명령을 `yuki/game/yuki_game.json`에도. `final.sh`의 skirtweight 줄 바로 뒤에도 같은 줄을 넣을 것(skirtweight는 남겨 둠, 안감이 그 묶음값을 씀). 게임용을 39차 순서로 다시 만들 때는 decimate 뒤에 돌릴 것. 그 뒤 사진은 모두 EXTRA에 skirtbones.js를 넣어 찍어야 한다(안 넣으면 치마 아래쪽이 다리를 안 따라가 허벅지가 뚫음)
- 게임에 넣을 때 더 필요한 것: ① 걷기 코드에서 다리 뼈를 돌린 뒤 skirtFix와 같은 계산 한 번(허벅지 두 개 각도 읽기 → 뼈 두 개 회전·자리, 10줄쯤) ② 모델 읽는 코드가 shorts의 `col`(점 색)을 써야 안감이 어둡게 나옴(머리카락 col과 같은 방식. 안 쓰면 안감이 치마와 같은 회색)
- 확인한 것(사진용 540×810·720×1080, 게임용 540×810): 걷기 옆·반대 옆·앞 비스듬·뒤, 앉기 앞·옆·뒤, 서기 앞·옆·뒤, 골반 흔들기, 한 다리 70도 들기. 걷기는 한 통으로 보임. 서 있는 모습은 그대로. 살이 치마를 뚫는 곳 없음
- 남은 흠: 앞으로 든 다리 때문에 앞판이 들리면 반대쪽 허벅지 위로 어두운 안감이 띠처럼 보임(앞 비스듬·아래에서 볼 때). 안감 밑단에 살이 점처럼 비치는 곳이 조금 있음(치마 그늘 안). 뒤판을 늘어뜨리는 후보(2~4)는 앉으면 옆 천이 부채처럼 늘어남
- 해 보고 버린 것: 옆선 없이 앞판·뒤판 두 뼈만(SIDE=0) → 앞으로 나간 허벅지 바깥쪽이 뚫음. 좌우 기울기를 가운데 축으로만 돌리기 → 골반을 흔들면 허벅지가 앞판을 뚫음(그래서 따라가는 허벅지의 관절을 축으로 자리 보정). 관절 위(배)까지 앞판을 따르게 → 허리띠 밑에 어두운 접힘

### 치마 한 통 적용(2026-12-06 어려운 일 6, 사용자 선택 2번 "앉으면 뒤가 조금 늘어짐")
- `CAND=2`(BACKK 0.6)로 `yuki/draft/p34a.json`(치마 점 779 + 안감 222), `yuki/game/yuki_game.json`(475 + 143)에 skirtbones.py를 돌림. 뼈 55개(맨 뒤 skirt_f·skirt_b). `final.sh`의 skirtweight 줄 바로 뒤에 같은 줄을 넣음
- **이제 유키 사진은 모두 `EXTRA=../yuki/look.js,../yuki/skirtbones.js`로 찍을 것**(안 넣으면 치마 아래쪽이 다리를 안 따라가 허벅지가 뚫음). 이 두 모델에 skirtbones.py를 다시 돌리지 말 것(두 번째부터 안감이 다리를 안 따름. 값을 바꾸려면 적용 전 파일에서)
- 확인 그림 `docs/mockups/yuki/skirt_onepiece_applied.jpg`: 걷기 8단계(옆·앞 비스듬·뒤 비스듬, 사진용 + 게임용), 의자 앉기, 쪼그려 앉기, 서기. 걷기는 한 통으로 보이고 서기는 전과 같음
- 남은 흠(고치지 않음): ① 앞 비스듬에서 걸을 때 들린 앞판 밑으로 어두운 안감이 보임(속바지처럼 보임) ② 안감에 살색 작은 구멍이 한 점 보일 때가 있음(다리를 70도 들 때) ③ 의자 앉기(허벅지 85도)에서는 뒤판이 허벅지 밑으로 자루처럼 처져 의자가 있으면 뚫고 내려감 → 의자 장면은 그 포즈에서만 `M.skirt.backK=1`(다리에 감김)로 바꿔 찍으면 됨(shots의 post 맨 앞에 `__S.M.skirt.backK=1;`. 시험해 봄, 뒤판이 허벅지에 붙음. 값이 남으므로 다음 컷 post에서 0.6으로 되돌릴 것)
- 게임에 넣을 때 필요한 것은 위 2탄 항목 그대로(걷기 코드에 skirtFix 계산, shorts의 col 지원). 아직 게임 코드에는 안 넣음
- 77차 이마 줄 반영(치마 한 통 뒤, 2026-12-06): 사진용 p34a.json에 hairpad(PAD 40) → 머리 그림 hn_y1689_m_s_p.png, 줄 사라짐 확인. final.sh 맨 끝에 hairpad 줄(HAIRPAD=0이면 끔). 게임용은 hair.png만 같은 처리로 바꿈(json 그대로) → **옅은 줄 2개가 조금 남음**(채우기 전보다 약간 옅어짐, PAD 120도 같음). 게임용은 원인이 다름(512px로 줄인 그림·줄인 면의 이음매로 짐작, 확인 안 함)

## 82차 턱 짧게 적용 (2026-12-06, 사용자 선택 1번)
- final.env의 `chin/chin-height-decr` 0.2 → 0.5. 사진용 p34a.json은 final.sh 전체로 다시 만들어 교체(머리 그림 hn_y1689_m*.png도 새로 만든 것으로)
- 게임용 yuki_game.json도 새 얼굴로 다시 만듦. 순서: `NOSUB=1 SKIRTBONES=0 final.sh` → bakeface → decimate(shorts 700) → textures_game → **그 뒤** `CAND=2 python3 yuki/skirtbones.py`(치마 475점+안감 143, 면 893) → hair.png에 hairpad(PAD 40, json 그대로)
- final.sh에 `SKIRTBONES=0` 스위치 추가: decimate 앞에서 안감을 붙이면 `lining` 번호가 줄인 점 수보다 커져 안감이 깨지므로 게임용은 꼭 끄고 만들 것
- 확인 그림 docs/mockups/yuki/chin82_applied.jpg (윗줄 예전 게임용, 가운데 새 게임용, 아래 새 사진용)

## 83차 웃는 얼굴·눈썹 적용 (2026-12-06, 사용자 선택 2·7번)
- 웃는 얼굴: 이 조금 덜 보이게(mouth-open 0.14→0.10, retraction 0.12→0.08). expr75.json에 `grin83` 추가, pose20_shots.json의 활짝 웃는 장(2장)도 같은 값으로
- 눈썹: final.env `eyebrows/eyebrows-angle-up` 0.4 → 0.1(눈썹이 평평해지고 바깥이 내려감). 사진용 p34a.json·게임용 yuki_game.json 모두 다시 만듦(82차와 같은 순서, SKIRTBONES=0 → decimate 뒤 skirtbones → hair.png hairpad)
- 시안 docs/mockups/yuki/yuki_ref83_grin.png, yuki_ref83_brow.png, 적용 확인 yuki83_applied.png(윗줄 사진용, 아랫줄 게임용. 게임용은 이 메시가 없어 웃어도 이가 안 보임)
