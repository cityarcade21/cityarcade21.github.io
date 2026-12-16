# 새 인물 메이파커 (2026-12-16 시작, 게임에는 아직 넣지 않음)

- 사용자 요청: "새인물 메이파커" → "스파이더맨 이모 메이 파커와 비슷하게" → "40세 여성 동안". 그대로 옮긴 인물이 아닌 비슷한 느낌의 새 인물(네이비스·오크와 같은 방식)
- 후보 값 `looks.json`(A 긴머리·청바지 / B 단발·꽃치마 / C 묶은머리·진주 / D 짧은머리·바지). 공통: age 0.53(40세쯤), 피부는 young(`skingrp`, 동안), 안경, 카디건
- 만들기: `bash maypark/make_may.sh <재료폴더> <출력폴더> <id>`(재료는 `../README.md` 1번, king/make_king.sh와 같고 안경만 더함). 사진: king 폴더에서 `MHDIR=<출력> MODEL=king.json python3 ../gallery/run.py shots.json <접두어>`(_0001 전신, _0002 얼굴)
- king/dress_king.py에 더한 것: 무늬 `pat:'cardigan'`(앞이 열린 카디건 + 블라우스 `shirt`), 치마 `pat:'floral'`(잔꽃), `neckl:'pearl'`, `tights`(치마 아래 다리 색, 옷 껍질 없이 칠만), `cloth_flat`(옷 껍질 기준 살갗을 펴서 가슴 돌기가 비치지 않게). prep_king.py에 `skingrp`
- 시안 그림은 스크래치에서만 보냄. 사용자 선택 기다림
- 2차(2026-12-16 사용자 사진 참고): 사진의 옷·머리·분위기만 따름(얼굴은 새 얼굴). 긴 갈색 머리, 빨강→보라→파랑 물든 셔츠(`pat:'ombre'`, V깃·단추·걷은 소매 `cuff`), 허리 앞 매듭(`knot`), 연청 바지, 금색 링 귀걸이(`hoops`, `lobe.py`로 귓불 재서 `earrings.py HOOP_LOBE`), 안경 없음, 웃는 얼굴(`expr.py` 표정 + `shots_smile.json`). 후보 A 사진대로 / B 진한 색 / C 밝은 머리·연한 색 / D 더 동안(age .47)
- 3차(2026-12-16): 사용자 선택 A. 허리 매듭을 천 조각으로(`knot` 3D 덩이+두 자락). 허리 두 치수 줄여 봤다가(`targets` measure-waist-circ-decr .6, 57.9→52.7cm, `waist.py`) 사용자 요청으로 원래대로. prep_king.py에 `targets`(세부 몸매 값). 몸선 확인 사진은 `NUDE`(신발 없음)로 prep→build→rig→expr→scale만 하고 skin_base를 skin.jpg로 써서 찍음(스크래치에서만)
- 4차(2026-12-16): 가슴 후보(A 지금 / B gather .2 / C gather .3 R0 .8 R1 1.8 / D dome TX .25 TY .06 RX .95 RYU .95 RYD .75 H .5 RO .9 MIDK .35, 몸은 `nude.sh`로), 몸매 후보 looks NB 다리 길게 / NC 엉덩이·골반 / ND 어깨 좁고 팔 가늘게, 얼굴형 후보 looks FA 지금 / FB 달걀형 / FC 갸름 / FD 아주 갸름(값은 looks.json `targets`). 사진은 `shots_face.json`. 셋 다 사용자 선택 기다림
- 5차(2026-12-16): 사용자 선택 "444" = 가슴 D(dome, looks `bust` → make_may.sh가 scale 뒤 dome.py) · 몸매 D(어깨 좁고 팔 가늘게) · 얼굴형 D(아주 갸름 V). 합친 것 looks `MAY`. 사용자 "입도 변경" → 입 후보 MAY(지금) / MAY_B 도톰한 입술 / MAY_C 넓게+크게 웃기 / MAY_D 활짝(이 보이게, 입꼬리에 붉은 틈 보임). 웃는 정도는 스크래치 sh_MA~MD.json의 face 값(C: corner-puller 1, open .3, upward-retraction .3 / D: open .5, upward-retraction .5). 선택 기다림
- 6차(2026-12-16): 사용자 "얼굴이 이상해짐" → "기존 얼굴에서 사각턱만 깎은 얼굴로". 얼굴 targets(head·chin·cheek)를 빼고 새 도구 `jaw.py`(입 높이 아래 얼굴 옆 턱 모서리만 가운데로, looks `jaw` 값 → make_may.sh가 dress 전에 돌림). 후보 JA 기존 / JB .2 / JC .35 / JD .5. 가슴 D·몸매 D는 그대로. 선택 기다림, 입 후보는 그 뒤에 다시
- 7차(2026-12-16): 사용자가 얼굴선 사진을 보냄("이런 얼굴라인") → 후보 LA 턱선 매끈(jaw .5 + chin-width-decr .4) / LB +얼굴 길게(head-scale-vert-incr .2, chin-height-incr .25) / LC +광대 살짝(jaw .6, cheek-bones-incr .35) / LD +달걀형·턱끝(head-oval .4, chin-triangle .2). 찍기는 웃는 얼굴(스크래치 sh_MC.json). 선택 기다림
- **확정(2026-12-16 "1")**: 얼굴선 A(LA: jaw .5 + chin-width-decr .4). 지금 확정 모습 = looks `MAY`(A_photo 옷 + 가슴 D dome + 몸매 D 어깨 좁고 팔 가늘게 + 얼굴선 A). 다시 만들기: `bash maypark/make_may.sh <재료> <출력> MAY`(재료는 ../README.md 1번: mpfb2-latest.zip, makehuman_system_assets_cc0.zip을 받아 <재료>/mpfb, <재료>/sys로)
- 남은 일(메이2): ① 입 후보(도톰한 입술 lips = mouth upper/lower-volume-incr .6, cupidsbow-incr .3, angles-up .3 / 넓게 scale-horiz-incr .3~.4, 웃는 face 값은 위 5차 줄)를 MAY 위에 다시 A~D로 ② 그 뒤 게임용 모델(king README의 decimate·textures_game 순서, chars/maypark/), 카드 이름·소개 문구, 대사·목소리, 게임 연결은 사용자에게 번호로 묻기 ③ 세계관 설정(docs/WORLD.md에 아직 없음, 사용자에게 묻기)
- 알려진 흠: 허리 매듭 천 조각은 pelvis 뼈에만 붙어 다리를 움직이면 뚫릴 수 있음, 셔츠 V깃 가장자리가 들쭉날쭉, 맨몸 사진은 스크래치에서만
