# 작은 장난꾸러기 요정 (2026-12-10 시작, 게임에는 넣지 않음)

**원칙**: 특정 작품 캐릭터(팅커벨 등)를 닮게 만들지 않는다. 금발 올림머리 + 초록 잎 드레스 + 방울 신발 조합은 쓰지 않는다. 분위기(작고 장난스러움, 투명 날개, 반짝이, 뾰족 귀, 꽃잎 옷)만 살린 새 디자인이다.

## 지금 모습 (시안 docs/mockups/pixie3d_v1.png)
- 산호빛 구릿색 단발(`hair/bob01`, 200,95,60), 산호색 옷(기본 `female_elegantsuit01`에 색만 칠함, 임시), 흰 신발 `shoes05`(임시)
- `pixie.js`(장면에 덧붙임): 투명 날개 4장, 뾰족 귀, 꽃잎 치마 두 겹, 반짝이 가루

## 다시 만들기
1. 재료 받기: `../README.md` 1번(MPFB2, 기본 재료 zip)을 `<R>/mpfb`, `<R>/sys`에 풀기
2. `python3 ../tex.py <R>/sys <O>`(피부·눈 등) 뒤 `python3 hairtint.py <R>/sys/hair/bob01/bob01_diffuse.png <O>/hair.png 200,95,60 1.3`, `python3 flat.py <R>/sys/clothes/female_elegantsuit01/female_elegantsuit01_diffuse.png <O>/outfit.jpg 245,140,125`, `python3 flat.py <R>/sys/clothes/shoes05/shoes05_diffuse.png <O>/shoes.jpg 235,225,215`
3. `cd ..; python3 -I build.py <R>/mpfb/mpfb/data <R>/sys <O> pixie/cfg_pix.json; python3 -I rig.py <R>/mpfb/mpfb/data <O> <O>/model.json <O>/r.json; python3 -I expr.py <R>/mpfb/mpfb/data <O> <O>/model.json <O>/r.json <O>/m.json`
4. 찍기: `cd gallery; MHDIR=<O> MODEL=m.json EXTRA=$PWD/../pixie/pixie.js python3 run.py ../pixie/s_pix.json <출력접두어>` (_0001부터 정면·뒤·얼굴)

## v2 시안 (docs/mockups/pixie3d_v2.png, 사용자 선택 대기)
- 옷: `dress.py`가 몸통을 감싸는 꽃잎 원피스를 직접 만든다(윗단·아랫단 꽃잎 모양, 텍스처 `dresstex.py`). 기본 옷·신발은 뺌(`cfg_pix2.json`)
- 머리 후보: 1 short02, 2 short04, 3 short01, 4 bob02 (모두 hairtint 200,95,60)
- 신: A 꽃잎 신(`addPixie({shoes:1})`), B 맨발(`addPixie()`)
- 다시 만들기: 2번의 옷·신발 색칠 대신 `python3 -I dresstex.py <O>/dress.jpg`, 3번 build 뒤에 `python3 -I pixie/dress.py <mpfb/data> <O> <O>/model.json <O>/model2.json` 하고 rig·expr에는 model2.json을 넣는다. cfg의 hair `dir`만 바꿔 후보를 만든다

## v3 확정 (docs/mockups/pixie3d_v3.png, 2026-12-10 사용자 선택)
- 머리: `short02`를 파스텔 민트(hairtint 190,245,215 1.4, v5에서 은색→민트)로, `python3 -I hairlen.py <O>/model.json <O>/model.json 2.4`로 옆·뒷머리를 턱 아래까지 늘림(앞머리는 그대로)
- 옷: 흰 꽃잎 원피스(`dresstex.py <O>/dress.jpg 246,244,240`), 치마 꽃잎 흰색·옅은 은빛
- 신: 맨발(`addPixie()`), 꽃잎 신은 `addPixie({shoes:1})`로 남겨 둠
- 순서: build → hairlen → dress.py → rig → expr

## v6 피부 후보 (docs/mockups/pixie3d_v6_skin.png)
- 흰 피부: `skinwhite.py <skin.jpg> <결과> <섞기>` 뒤 `scalp.py <model2.json> <결과> <hair.png> <skin.jpg>` (순서 중요: 하얗게 만든 뒤 두피 칠하기), 빛은 `addPixie({glow:값})`
- 후보 (섞기, 빛): 1 (0.25,0.05) 2 (0.4,0.1) 3 (0.55,0.16) 4 (0.7,0.22)
- 뒷머리 점 원인: 머리카락 빈틈으로 비치는 두피 → scalp.py로 머리색 칠함

## 지금 확정된 모습 (2026-12-10 기준, 다시 만드는 전체 순서)
`<R>`=재료 폴더, `<O>`=출력 폴더, `<D>`=`<R>/mpfb/mpfb/data`, makehuman 폴더에서 실행
1. 재료 받기(위 1번), `python3 ../tex.py <R>/sys <O>` (pixie 폴더에서)
2. 머리 텍스처: `python3 pixie/hairtint.py <R>/sys/hair/short02/short02_diffuse.png <O>/hair.png 190,245,215 1.4` (파스텔 민트)
3. 원피스 텍스처: `python3 -I pixie/dresstex.py <O>/dress.jpg 246,244,240` (지금 흰색)
4. cfg: `pixie/cfg_pix2.json`에서 hair `dir`을 `hair/short02`로 바꾼 것 → `python3 -I build.py <D> <R>/sys <O> <cfg>`
5. `python3 -I pixie/hairlen.py <O>/model.json <O>/model.json 2.4` (턱 아래 길이)
6. `python3 -I pixie/dress.py <D> <O> <O>/model.json <O>/model2.json`, 그 뒤 rig.py·expr.py에 model2.json
7. 피부: tex.py가 만든 skin.jpg를 원본으로 보관 → `skinwhite.py` → `scalp.py` 순서 (v6 참고)
8. 찍기: s_pix.json의 post를 `addPixie({glow:값})`로 (맨발, 꽃잎 신은 `shoes:1`)

## v7 얼굴 후보 (docs/mockups/pixie3d_v7_face.png, 2026-12-10 사용자 선택 대기)
- 사용자 요청 3가지 반영: 여자 얼굴(후보 4개), 연한 블루 원피스, 아주 얇은 눈썹
- 얼굴: 여주인공(`../hero_v2.json`)의 얼굴 조절값을 바탕으로 한 `cfg_face1~4.json`(머리는 short02). 1 기본 갸름형, 2 앳된 얼굴(`S=1.5 youth.py`), 3 큰 눈 둥근형(`S=0.6 youth.py`), 4 올라간 눈꼬리(`S=0.5 youth.py`). youth.py는 expr 뒤 m.json에 적용
- 입술·볼 색: build 직후 `LID=0.25 python3 -I ../makeup.py <D> <O> <O>/model.json skin_mk.jpg 0.8` (skin.jpg는 원본이어야 함). 그 뒤 scalp.py는 skin_mk.jpg를 복사한 것을 넣고 skin_mk.jpg로 쓴다
- 눈썹: `python3 -I browthin.py <brow 원본> <O>/brow.png 0.3` (위아래 두 줄을 따로 가운데로 모아 얇게)
- 원피스: `dresstex.py <O>/dress.jpg 178,212,246`, 치마 꽃잎 pixie.js pm 0x5a84c6·pm2 0x4672b8(조명이 세서 밝은 색을 넣으면 하얗게 날아감)
- scalp.py: 볼·턱 옆 제외 조건 추가(갸름한 얼굴에서 볼에 머리색 얼룩이 생겼음)
- 순서: build(cfg_faceN) → makeup → hairlen → dress → rig → expr → youth → scalp

## v8 얼굴 후보 (docs/mockups/pixie3d_v8_face.png, 2026-12-10 사용자 선택 대기)
- v7 후보 4개는 사용자가 모두 고르지 않음. 피부는 v6의 2번(섞기 0.4, 빛 0.1)으로 확정
- `cfg_face1~4.json`을 새 후보로 바꿈: 1 큰 눈 갸름형(youth S=0.4), 2 부드러운 둥근형(S=0.7), 3 도톰한 입술형(S=0.5), 4 동양풍 부드러운형(asian 0.55 섞음, S=0.5, 키가 조금 작아짐). youth는 모두 `CHEEK=0`(볼이 처져 보여서), eyesize.py는 쓰지 않음(눈알이 튀어나와 보임)
- 피부 순서: `skinwhite.py <원본> skin.jpg 0.4` → build → `LID=0.12 makeup.py ... skin_mk.jpg 0.9` → (뒤 단계) → scalp. 하얗게 한 뒤에 화장을 올려야 입술 색이 남는다
- 표정: 시안은 `{'mouth-corner-puller':0.4,'mouth-elevation':0.1}`(기본 smile은 한쪽으로 비웃는 듯 보였음), `addPixie({glow:0.1})`

## v8 확정 (2026-12-10 사용자 선택: 얼굴 1번 큰 눈 갸름형, 피부 2번)
`<R>`=재료, `<O>`=출력, `<D>`=`<R>/mpfb/mpfb/data`, makehuman 폴더에서 실행. 지금 모습을 만드는 전체 순서:
1. 재료 받기, `(cd pixie && python3 ../tex.py <R>/sys <O>)`, skin.jpg와 brow.png를 원본으로 따로 보관
2. `python3 pixie/hairtint.py <R>/sys/hair/short02/short02_diffuse.png <O>/hair.png 190,245,215 1.4`
3. `python3 -I pixie/dresstex.py <O>/dress.jpg 178,212,246`, `python3 -I pixie/browthin.py <brow 원본> <O>/brow.png 0.3`, `python3 -I pixie/skinwhite.py <skin 원본> <O>/skin.jpg 0.4`
4. `python3 -I build.py <D> <R>/sys <O> pixie/cfg_face1.json`
5. `LID=0.12 python3 -I makeup.py <D> <O> <O>/model.json skin_mk.jpg 0.9`
6. `python3 -I pixie/hairlen.py <O>/model.json <O>/model.json 2.4` → `python3 -I pixie/dress.py <D> <O> <O>/model.json <O>/model2.json` → `rig.py`(model2.json → r.json) → `expr.py`(→ m.json)
7. `CHEEK=0 S=0.4 python3 -I youth.py <O>/m.json <O>/m.json`
8. skin_mk.jpg를 복사해 `python3 -I pixie/scalp.py <O>/model2.json <복사본> <O>/hair.png <O>/skin_mk.jpg`
9. 찍기: s_pix.json의 post를 `addPixie({glow:0.1})`, face를 `{'mouth-corner-puller':0.4,'mouth-elevation':0.1}`로
- 남은 흠: 어깨·가슴이 조명에 하얗게 날아감, 눈가 붉은 기, 늘린 머리 끝 갈라짐

## 다음 할 일 (사용자에게 번호로 물을 것)
- 위 남은 흠 고치기
- 요정답게 작게 줄인 모습

## 재현 확인 (2026-12-10 밤, 새 세션)
- 위 'v8 확정' 순서 그대로 다시 만들어 같은 모습이 나오는 것을 확인함. 시안 `docs/mockups/pixie3d_v8_confirmed.png`(정면·뒤·얼굴)
- 찍을 때 s_pix.json은 그대로 두고, post·face만 v8 값으로 바꾼 복사본을 썼다(9번)

## v9 날씬한 체형 후보 (docs/mockups/pixie3d_v9_slim.png, 2026-12-10 사용자 선택 대기)
- 사용자 요청: "완전히 날씬하게, 팔다리도 가늘고, 드레스도 타이트하게"
- 체형: `python3 -I pixie/slim.py pixie/cfg_face1.json <cfg> <1~4>` (1 날씬, 2 아주 날씬, 3 가녀린 요정, 4 가녀리고 긴 다리). 팔 둘레를 0.9까지 줄이면 팔꿈치가 울퉁불퉁해져 0.75로 낮춤
- 원피스: `FLARE=0 GAP=0.02 SM=12 HEMD=6.0`으로 dress.py 실행(몸을 따라 붙고 허벅지 중간까지), 꽃잎 치마는 `addPixie({glow:0.1,skirt:{off:1}})`로 뺌. 꽃잎 치마를 좁혀 남기는 방법(`skirt:{r,tilt,w,len}`)은 틈이 벌어져 쓰지 않음
- 한 벌 만들기: `FLARE=0 GAP=0.02 SM=12 HEMD=6.0 bash pixie/make.sh <R> <텍스처 폴더> <새 출력> <cfg>` (v8 확정 4~8번을 묶음)

## v10 체형 확정·자세 후보 (docs/mockups/pixie3d_v10_pose.png, 2026-12-10 자세는 사용자 선택 대기)
- 체형 확정(2026-12-10 사용자 선택): v9의 1번 "날씬"(`slim.py ... 1`) + 타이트 원피스. 처음에 사용자의 "4"(보기 4번 = 그림 1번)를 그림 4번으로 잘못 읽어 다시 함. 앞으로 보기 번호와 그림 번호를 똑같이 맞춰 묻는다
- 자세: `pose.js`의 `pxLeg()`가 까치발·한 발 들기를 만들고 딛는 발에 맞춰 몸을 올린다. 후보 4개는 `s_pose.json`(A 까치발 짜잔, B 한 발 들기, C 발끝 콕 인사, D 날아오를 듯)
- 찍기: `MHDIR=<O> MODEL=m.json EXTRA=$PWD/../pixie/pixie.js,$PWD/../pixie/pose.js python3 run.py ../pixie/s_pose.json <접두어>`
- 안 된 것: 뒷짐(팔 twist·fwd로는 팔꿈치가 바깥으로 꺾임), 볼에 손 대기(가는 몸에서는 팔이 머리 뒤로 감)

## v11 자세 확정·눈 후보 20개 (docs/mockups/pixie3d_v11_eyes.png, 2026-12-10 눈은 사용자 선택 대기)
- 자세 확정: A 까치발 짜잔(`s_pose.json`의 첫 장)
- 눈 후보(두 번째): 처음 낸 "모양 5 × 색 4"는 사용자가 "다 비슷하다"고 함 → 눈 크기·눈 사이·모양을 크게 다르게 한 20개로 다시 냄. `python3 -I pixie/eyes20.py <날씬 cfg> <폴더>`가 cfg_A~T.json과 이름(names.json)을 만든다. 조절값은 1을 넘겨(최대 2.2) 써야 차이가 보인다
- 흠: L 구슬 눈·N 세로로 큰 인형 눈은 눈알이 튀어나오고 눈 둘레가 검게 패임, O 점 눈은 눈썹·눈두덩이 일그러짐(값이 너무 큼). 고르면 값을 줄여 다듬을 것
- 눈동자 색은 `eyecolor.py`(에메랄드 150·보라 275·호박색 38)로 따로 고르게 할 것
- 찍기: `VW=480 VH=400`, `s_eye.json`(얼굴 가까이 d 0.62)

## v12 사진 참고 눈 후보 (docs/mockups/pixie3d_v12_eyes_ref.png, 2026-12-11 사용자 선택 대기)
- 사용자가 20개 중에서 고르지 않고 얼굴 사진 한 장(크고 또렷한 옅은 회청색 눈, 눈꼬리 살짝 올라감, 진한 윗눈 선)을 참고로 보냄. 사진 속 사람을 닮게 만들지는 않고 눈의 특징만 가져옴
- 눈동자: `eyecolor.py <파랑 원본> <결과> 207 0.5 1.25`(옅은 회청색). 기본 재료의 ice·grey는 녹회색으로 나와 쓰지 않음
- 후보 `cfg_ref_A~D.json`: 눈 크기 1.3/1.6/1.6/1.9, 눈꼬리 올림 0.6~0.9, 속눈썹 02(C만 04, 인조 속눈썹처럼 짙음), 눈화장 `LID` 0.3/0.45/0.3/0.45(make.sh가 LID 환경변수를 받음)
- 속눈썹을 바꾸면 lash.png도 같은 번호 그림으로 바꿔야 한다

## v13 고양이 눈·점 눈 느낌 후보 (docs/mockups/pixie3d_v13_eyes_cat.png, 2026-12-11 사용자 선택 대기)
- v12(사진 참고 후보)는 사용자가 취소함(cfg_ref 파일 지움). 대신 v11의 H 고양이 눈이나 O 점 눈 느낌으로 요청
- 처음 낸 4개(눈 사이를 벌린 후보)는 사용자가 "멀리는 말고 10종으로"라고 함 → 눈 사이는 그대로 두고 10종으로 다시 냄
- 후보: `python3 -I pixie/eyes10.py <날씬 cfg> <폴더>`가 cfg_A~J.json을 만든다(A 고양이 눈 = v11 H, B 더 큰, C 왕, D 살짝 올라간 큰 눈, E 확 치켜 올라간, F 가늘고 긴, G 동그란, H 중간 크기, I 작은, J 점 눈)
- 흠: G 동그란 고양이 눈은 눈알이 튀어나와 보임(h2 1.0이 큼)

## v14 작고 가는 올라간 눈 10종 (docs/mockups/pixie3d_v14_eyes_small.png, 2026-12-11 사용자 선택 대기)
- v13의 10종에서 사용자가 A·B·C·D·G(큰 눈 계열)를 빼고 "나머지(E·F·H·I·J)와 비슷하게 다시 10종"을 요청 → 큰 눈은 싫어하고 작거나 가늘고 눈꼬리가 올라간 눈을 좋아함
- `eyes10.py`를 새 10종으로 바꿈(A 치켜 올라간 중간 눈 ~ J 아주 작은 점 눈). 눈 크기 0.8 ~ -1.6, 눈꼬리 올림 1.0 ~ 3.0

## v14 확정 (2026-12-11 사용자 선택, 시안 docs/mockups/pixie3d_v14_confirmed.png)
- 확정: 날씬 체형(slim 1) + 타이트 원피스 + 자세 A 까치발 짜잔 + 눈 G 작고 살짝 올라간 눈(크기 -0.5, 눈꼬리 올림 1.0). 설정은 `cfg_v14.json`(체형·눈 포함) 하나로 모음
- 다시 만들기: v8 확정 1~3번(텍스처) 뒤 `FLARE=0 GAP=0.02 SM=12 HEMD=6.0 bash pixie/make.sh <R> <텍스처 폴더> <O> pixie/cfg_v14.json`
- 찍기: `MHDIR=<O> MODEL=m.json EXTRA=$PWD/../pixie/pixie.js,$PWD/../pixie/pose.js python3 run.py ../pixie/s_v14.json <접두어>` (정면·뒤·얼굴)
- 남은 흠: 어깨·가슴·얼굴이 조명에 하얗게 날아감, 눈가 붉은 기, 머리 끝 갈라짐, 치맛단 들쭉날쭉. 눈동자 색은 아직 파랑(색 후보는 `eyecolor.py`)

## v15 흠 고침 (2026-12-11, 시안 docs/mockups/pixie3d_v15_fixed.png) · 눈동자 색 후보(pixie3d_v15_eyecolor.png, 사용자 선택 대기)
- 만들기: `EYEFIX=0.7 FRONT=0 SCALPK=1.2 SCALPSIDE=0 FLARE=0 GAP=0.02 SM=40 HEMD=6.0 bash pixie/make.sh <R> <텍스처 폴더> <O> pixie/cfg_v14.json`, 찍기는 `s_v15.json`(post `addPixie({glow:0.04,dim:0.8,skirt:{off:1}})`)
- 하얗게 날아감: 조명 합이 1을 넘어 잘리는 것(톤 매핑 없음) → pixie.js `dim:0.8`로 피부 밝기를 낮추고 빛을 0.1→0.04로
- 눈가 붉은 기: makeup.py `EYEFIX`(눈 둘레 색을 바깥 피부색에 맞춤, 밝기는 그대로)
- 치맛단 들쭉날쭉: dress.py 주름 펴기 SM 12→40
- 머리: hairlen.py `FRONT=0`(앞으로 올수록 덜 늘려 볼 옆 가는 가닥을 없앰), scalp.py `SCALPK=1.2`(정수리 어두운 얼룩을 밝게), `SCALPSIDE=0`(귀 아래 머리색 얼룩 막음)
- 남은 흠: 정수리에 옅은 얼룩이 조금 보임, 옆머리가 짧아져 사람 귀가 뾰족 귀 아래로 조금 보임
- 눈동자 색 후보: A 파랑(지금) B 에메랄드 150 C 보라 275 D 호박색 38 E 은회색(207 0.5 1.25) F 분홍(330 1.0 1.2)

## 인수인계 (2026-12-11, '요정4' → '요정5' 세션)
- 지금 확정된 모습 = v15: 얼굴 1번(cfg_face1 바탕), 피부 2번, 연한 블루 타이트 원피스, 얇은 눈썹, 파스텔 민트 머리, 맨발, 날씬 체형(slim 1), 자세 A 까치발 짜잔, 눈 G(작고 살짝 올라간 눈), 흠 네 가지 고침. 설정은 `cfg_v14.json`, 만드는 명령은 'v15 흠 고침' 항목
- 전체 재현 순서: 'v8 확정' 1~3번(재료 받기·텍스처) → 'v15 흠 고침'의 make.sh 한 줄 → `s_v15.json`으로 찍기. 재료·출력은 세션 임시 폴더에 있어 새 세션에서는 다시 받아야 한다
- 사용자 선택 대기: 눈동자 색(A 파랑 지금, B 에메랄드 권장, C 보라, D 호박색, E 은회색, F 분홍. 시안 `docs/mockups/pixie3d_v15_eyecolor.png`). 고르지 않았으므로 지금은 파랑 그대로
- 남은 일: 눈동자 색 반영, 정수리 옅은 얼룩, 뾰족 귀 아래로 보이는 사람 귀, 요정답게 작게 줄인 모습
- 사용자 취향(이번 세션에서 드러남): 큰 눈·눈 사이 먼 눈은 싫어함, 작거나 가늘고 눈꼬리 올라간 눈을 좋아함. 후보는 서로 확 다르게 내야 함(색만 바꾼 후보는 "다 비슷하다"고 함). 시안 이름표는 A·B·C, 보기는 숫자(CLAUDE.md)

## 재현 확인 (2026-12-11, 요정5 세션)
- 재료를 다시 받아 인수인계 순서(v8 1~3번 → v15 make.sh → s_v15.json)대로 만들어 v15와 같은 모습이 나오는 것을 확인함. 찍기 전에 출력 폴더를 먼저 만들어야 한다(run.py가 폴더를 만들지 않음). 눈동자 색은 사용자 선택 대기 그대로

## v16 눈동자 E 은회색 확정 · 얼굴·입 작게 후보 (docs/mockups/pixie3d_v16_face.png, 2026-12-11 사용자 선택 대기)
- 눈동자: 사용자가 E 은회색 선택 → `python3 -I pixie/eyecolor.py <eye.png 원본> <O0>/eye.png 207 0.5 1.25` (텍스처 폴더의 eye.png를 바꾼 뒤 make.sh)
- 사용자 요청 "얼굴을 좀 더 작게, 입도 좀 작게" 후보(cfg_v14 바탕, 바꾼 값만). 머리 크기는 찍을 때 post 맨 앞에 `__S.BB.head.scale.setScalar(값);__S.g2.updateWorldMatrix(true,true);`(귀도 같이 따라옴)
  - A 조금 작게: 머리 0.93, mouth-scale-horiz-decr 0.75, mouth-scale-vert-decr 0.2
  - B 확 작게: 머리 0.86, horiz-decr 1.1, vert-decr 0.45, upperlip-volume-incr 0.3, lowerlip-volume-incr 0.25
  - C 갸름하게: 머리 1, horiz-decr 0.9, vert-decr 0.3, head-scale-horiz-decr 0.75, head-scale-vert-decr 0.5, chin-height-decr 0.6, head-fat-decr 0.6
  - D 앵두 입: 머리 0.88, horiz-decr 1.6, vert-decr 0.1
- 고른 뒤에는 머리 크기를 post가 아니라 모델에 굽는 편이 낫다(게임에 넣을 때를 위해)

## v17 얼굴 A 확정 · 작은 입 20종 (docs/mockups/pixie3d_v17_mouth20.png, 2026-12-11 사용자 선택 대기)
- 확정: v16의 A(머리 0.93). 입은 사용자 요청 "작은 입으로만, 두툼하지 않게 20개"로 다시 고르는 중
- 후보 만들기: `python3 -I pixie/mouth20.py pixie/cfg_v14.json <폴더>` → cfg_A~T.json(바탕의 입 크기·두께 값은 지우고 다시 넣음). 각각 make.sh 뒤 s_v15.json 얼굴 장면(post 앞에 머리 0.93)으로 찍음
- 흠: C·D·G는 입 둘레가 조금 일그러져 보임(값이 큼). 고르면 다듬어야 함

## v17 확정 (2026-12-11 사용자 선택, 시안 docs/mockups/pixie3d_v17_confirmed.png)
- 확정: 눈동자 E 은회색 + 얼굴 A(머리 0.93) + 입 Q 위가 좁은 세모 입. 설정은 `cfg_v17.json`(cfg_v14에 입 Q를 넣은 것), 찍기는 `s_v17.json`(s_v15에 머리 0.93을 넣은 것)
- 다시 만들기: 'v8 확정' 1~3번(텍스처) → eye.png를 eyecolor.py `207 0.5 1.25`로 바꿈 → v15의 make.sh 한 줄에 cfg만 `pixie/cfg_v17.json` → `s_v17.json`으로 찍기
- 남은 일: 정수리 옅은 얼룩, 뾰족 귀 아래로 보이는 사람 귀, 요정답게 작게 줄인 모습, 머리 크기 0.93을 모델에 굽기

## v18 확정 (2026-12-11 사용자 선택 "전부 다 하기, 크기는 아주 조금만", 시안 docs/mockups/pixie3d_v18_confirmed.png)
- 설정 `cfg_v18.json`(cfg_v17 + 사람 귀 줄임: ears/l·r-ear-scale-decr·lobe-decr·flap-decr·wing-decr 1.0), 찍기 `s_v18.json`(post `addPixie({glow:0.04,dim:0.8,hs:0.93,skirt:{off:1}})`, hs는 뾰족 귀를 머리 배율에 맞춤)
- 만들기: v17 순서에서 make.sh를 `EYEFIX=0.7 FRONT=0 SCALPK=1.28 SCALPTEX=0.35 SCALPSIDE=0 FLARE=0 GAP=0.02 SM=40 HEMD=6.0 bash pixie/make.sh <R> <텍스처> <O> pixie/cfg_v18.json` → `python3 -I pixie/headscale.py <O>/m.json <O>/m.json 0.93`(머리 크기를 모델에 구움) → `python3 -I scale.py <O>/m.json <O>/m.json 0.95`(몸 전체 95%, 운전해야 해서 조금만)
- 고친 것: 뾰족 귀 아래 사람 귀 없앰, 정수리 얼룩(SCALPK 1.28 + scalp.py `SCALPTEX` 결 무늬), 머리 0.93·몸 0.95를 모델에 구움
- 입꼬리: 정면에서 보면 좌우가 같음. 비뚤어 보인 것은 비스듬한 각도 때문이라 그대로 둠
- 남은 흠: 뒤통수를 위·뒤에서 가까이 보면 머리 틈으로 두피가 옅은 점 두 개로 보임(머리카락 그리는 방식·부품 숨기기로는 안 없어짐, 두피 색 차이). 멀리서는 안 보임

## v19 뒤통수 점 고침 · 큰 귀 후보 (docs/mockups/pixie3d_v19_ears.png, 2026-12-11 사용자 선택 대기)
- 뒤통수 점: 두피가 머리카락 밖으로 비친 것 → `python3 -I pixie/skullin.py <O>/m.json <O>/m.json 0.95`(뒤통수를 안으로 5% 당김)를 make.sh 뒤, headscale.py 앞에 넣는다. 위·뒤에서 봐도 점이 안 보임
- 사용자 요청 "귀를 더 크고 사실적으로" 후보. A~C는 원뿔 귀를 빼고(`addPixie({ears:0})`) 몸의 진짜 귀를 조절값으로 뾰족하게(cfg_earA~C.json = cfg_v17 + ears/*-ear-shape-pointed·scale-incr 등), D는 cfg_v18에 pixie.js `ears:'leaf'`(귓바퀴 두께와 분홍 귓속이 있는 잎 모양, `earLen` 길이 배율)
  - A 작은 진짜 귀: pointed 1.5, scale-incr 0.8
  - B 길쭉한 진짜 귀: pointed 2.5, scale-incr 1.6, scale-vert-incr 0.8
  - C 옆으로 선 귀: pointed 2.0, scale-incr 1.2, wing-incr 1.5, rot-backward 0.6
  - D 잎 모양 큰 귀: `addPixie({...,hs:0.93,ears:'leaf'})`

## v20 얇고 긴 귀 후보 (docs/mockups/pixie3d_v20_ears_thin.png, 2026-12-11 사용자 선택 대기)
- v19 귀 후보는 고르지 않고 "얇고 길게"라고 함(cfg_earA~C는 지움, 값은 v19 항목에 있음). 새 후보 cfg_ear2A~C.json = cfg_v17 + 진짜 귀 조절값(원뿔 귀 없이 `ears:0`)
  - A 위로 곧게: pointed 3.5, scale-incr 0.9, scale-vert-incr 1.6, scale-depth-decr 1.0, lobe-decr 1.0
  - B 뒤로 누운: pointed 3.2, scale-incr 0.9, vert-incr 1.2, depth-decr 1.0, lobe-decr 1.0, rot-backward 1.6
  - C 옆으로 선: pointed 3.5, scale-incr 0.9, vert-incr 1.4, depth-decr 0.8, lobe-decr 1.0, wing-incr 2.0, rot-backward 0.5
  - D 가는 잎 귀: cfg_v18 + `addPixie({...,hs:0.93,ears:'leaf',earW:0.55,earLen:1.35})`

## v21 확정 (2026-12-11 사용자 선택: 귀 A 위로 곧게, 시안 docs/mockups/pixie3d_v21_angles.png 여덟 각도)
- 지금 확정 모습: v18 + 뒤통수 점 고침 + 얇고 긴 진짜 귀(원뿔 귀 없음). 설정 `cfg_v21.json`, 찍기 `s_v21.json`(post `addPixie({glow:0.04,dim:0.8,ears:0,skirt:{off:1}})`)
- 만들기: 텍스처(v8 1~3번, eye.png는 은회색) → `EYEFIX=0.7 FRONT=0 SCALPK=1.28 SCALPTEX=0.35 SCALPSIDE=0 FLARE=0 GAP=0.02 SM=40 HEMD=6.0 bash pixie/make.sh <R> <텍스처> <O> pixie/cfg_v21.json` → `skullin.py 0.95` → `headscale.py 0.93` → `scale.py 0.95` (모두 `<O>/m.json`에)
- 눈에 띄는 점: 얼굴 정면에서는 귀 끝이 머리카락 뒤로 가늘게 솟아 보임
- 남은 일: 게임에 넣을 준비(삼각형 수 줄이기 등). 게임에는 아직 넣지 않음
- v22(2026-12-11 사용자 선택 "바깥으로 아주 조금만"): cfg_v21.json에 ears/l·r-ear-wing-incr 0.5를 더함. 정면에서 귀 아래쪽이 조금 보임. 시안 docs/mockups/pixie3d_v22_angles.png

## v23 귀 조금 더 벌림 · 어려 보이는 입 20종 (docs/mockups/pixie3d_v23_mouth_young.png, 2026-12-11 사용자 선택 대기)
- 귀: 사용자 "조금 더 벌리기" → cfg_v21.json의 ear-wing-incr 0.75(1.0은 정면에서 너무 넓게 보여 낮춤)
- 사용자: "입 모양이 너무 나이 들어 보인다, 어려 보이는 입으로 20개, 얼굴 전체 샷으로". 후보는 `python3 -I pixie/mouth20y.py pixie/cfg_v21.json <폴더>` → cfg_A~T.json, smile.json(후보마다 웃음 세기가 달라 찍을 때 face의 mouth-corner-puller에 넣음, 0이면 face 비움)
- 나이 들어 보인 까닭(내 판단): 웃음 0.45가 세서 팔자 주름이 생기고, 윗입술이 좁아 입이 벌어져 보였음. 새 후보는 웃음을 0~0.35로 낮추고 입을 코 쪽으로 올림(인중 짧게)
- 찍기: s_v21.json 얼굴 장면에 `d:1.25, ty:1.66, yaw:-12`, 머리는 headscale.py 0.93만 적용

## 인수인계 (2026-12-11, '요정5' → '요정6' 세션)
- 지금 모습: 얼굴 1번 바탕, 피부 2번, 연한 블루 타이트 원피스, 얇은 눈썹, 파스텔 민트 머리, 맨발, 날씬 체형, 자세 A 까치발 짜잔, 눈 G, 눈동자 E 은회색, 머리 0.93, 몸 0.95, 얇고 긴 진짜 귀(위로 곧게, 바깥으로 0.75 벌림), 뒤통수 점·정수리 얼룩·사람 귀 고침. 설정 `cfg_v21.json`, 찍기 `s_v21.json`
- 전체 재현 순서: 재료 받기(`../README.md` 1번의 zip 두 개를 `<R>/mpfb`, `<R>/sys`에 풀기) → 'v8 확정' 1~3번(텍스처) → eye.png를 `eyecolor.py <원본> <결과> 207 0.5 1.25`로 은회색 → 'v21 확정'의 make.sh 한 줄 → `skullin.py 0.95` → `headscale.py 0.93` → `scale.py 0.95` → `s_v21.json`으로 찍기. 찍기 전에 출력 폴더를 먼저 만들 것. 재료·출력은 세션 임시 폴더라 새 세션에서는 다시 받아야 한다
- 입은 아직 정하지 못함. 지금 cfg_v21의 입은 v17의 Q(위가 좁은 세모 입)인데 사용자가 "너무 나이 들어 보인다"고 함. v23 어린 입 20종(작은 입)은 고르지 않고 "입이 너무 작으면 이상한가, 작지 않게 20개 더"라고 함
- 할 일: 작지 않은(보통 크기) 어려 보이는 입 20종을 얼굴 전체 샷으로 내고 번호로 묻기. `mouth20y.py`를 본떠 w(가로 줄임)를 0~0.4쯤으로 두고 모양·두께·입꼬리·웃음 세기를 서로 확 다르게. 찍는 법은 'v23' 항목. 20종은 7개씩 나눠 한꺼번에 만들면 약 8분
- 귀 벌림 0.75는 사용자가 아직 확인하지 않음(v23 시안에 들어가 있음). 입을 고른 뒤 여러 각도 시안으로 다시 보여 주며 확인받을 것
- 그 뒤 남은 일: 게임에 넣을 준비(삼각형 수 줄이기 등). 게임에는 아직 넣지 않음
- 사용자 취향: 큰 눈·눈 사이 먼 눈 싫어함, 후보가 서로 비슷하면 싫어함, 입은 두툼하지 않게(v17 때), 귀는 얇고 길게, 몸 크기는 운전해야 해서 조금만 줄임. 시안 이름표는 A·B·C, 보기는 숫자로 순서를 맞춤

## v24 보통 크기 어려 보이는 입 20종 (docs/mockups/pixie3d_v24_mouth_normal.png, 2026-12-11 사용자 선택 대기, 요정6 세션)
- 사용자: "입이 너무 작으면 이상한가, 작지 않게 20개 더". 후보는 `python3 -I pixie/mouth20n.py pixie/cfg_v21.json <폴더>`(w 0~0.4, 나머지는 mouth20y.py와 같은 방식). 찍는 법은 'v23' 항목과 같음
- 재현 확인: 재료를 다시 받아 인수인계 순서대로 만들어 v23 바탕과 같은 모습이 나옴. 21벌(바탕+20종)을 7개씩 만들면 약 4분, 찍기는 4개씩
- 입은 아직 확정하지 않음. 고른 뒤 귀 벌림 0.75와 함께 여러 각도 시안으로 확인받을 것

## v25 입 N 통통한 입 선택 (2026-12-11 사용자 선택 14번, 시안 docs/mockups/pixie3d_v25_angles.png 여덟 각도, 귀 벌림 확인 대기)
- 설정 `cfg_v25.json` = cfg_v21 + v24의 N(w .4, uv .5, lv .55, ty .5). 찍을 때 face는 `{'mouth-corner-puller':0.05,'mouth-elevation':0.1}`(s_v21.json의 0.45·0.4를 0.05로 바꿔 씀)
- 만들기는 'v21 확정'과 같고 cfg만 cfg_v25.json으로. 여덟 각도: 전신 yaw 0·-35·-90·180, 얼굴 d 1.25 ty 1.577 yaw 0·-40·-90, 뒤통수 d 1.5 yaw 180
- 귀 벌림 0.75는 이 시안으로 사용자 확인을 묻는 중

## v26 귀 끝만 벌리기 후보 (docs/mockups/pixie3d_v26_eartip.png, 2026-12-11 사용자 선택 대기)
- 사용자: "귀 아랫부분이 아니라 끝부분만 벌어져야 하는데 전체가 벌어져 얼굴이 가로로 넓어졌다". ear-wing-incr는 귀 전체를 돌려 귀뿌리까지 밀어냄
- 고침: cfg_v25에서 ear-wing-incr를 뺀 모델(W0)과 넣은 모델(0.75)의 차이를 귀 높이에 따라 곱하는 `eartip.py <W0 m.json> <0.75 m.json> <출력> <세기> [시작 높이]`. make.sh 뒤, skullin·headscale·scale 앞에 쓴다
- 후보: A 세기 1.0·시작 0.45, B 2.0·0.45, C 3.2·0.45, D 2.0·0.2(중간부터 부드럽게). 줄은 얼굴 정면·비스듬히·뒤통수

## v28 귀밑 턱 모서리 살 고치기 후보 (docs/mockups/pixie3d_v28_jaw.png, 2026-12-11 사용자 선택 대기)
- 사용자: "귀 밑 턱 끝 살이 부자연스럽다, 개선해서 5가지로". 까닭: 귀를 키우는 조절값(ear-scale)이 귀 아래쪽까지 키워 귓불이 턱 모서리에 살덩이처럼 붙음. 턱 조절값만 바꿔서는(chin-bones-decr, head-invertedtriangular, jaw-drop, diamond) 거의 안 고쳐짐
- 도구: `earlow.py`(귀 아래쪽만 사람 귀 크기로 되돌림, 귀 조절을 뺀 모델 E0가 필요), `jawsmooth.py`(귓불 아래를 매끈하게). 순서: make.sh(귀 벌림 없는 cfg) → earlow → eartip → jawsmooth → skullin → headscale → scale
- 후보: A earlow 0.15 0.45만, B A+jawsmooth 0.6, C A+chin-bones-decr 0.8, D A+jawsmooth 0.6+chin-bones-decr 0.8, E jawsmooth 0.9+chin-bones-decr 1.0+head-invertedtriangular 0.4
- 귀 끝 벌림은 사용자가 아직 고르지 않아 시안에는 v26의 B(세기 2.0)를 임시로 넣음

## v29 턱 D 확정 · 귀 아랫부분 안쪽으로 넣기 후보 (docs/mockups/pixie3d_v29_earin.png, 2026-12-11 사용자 선택 대기)
- 사용자 선택: v28의 D(earlow 0.15 0.45 + jawsmooth 0.6 + chin-bones-decr 0.8). 이어서 "귀 아랫부분을 좀 더 안쪽으로"
- 도구 `earin.py`(귀 아래쪽이 머리 옆면보다 나온 거리를 비율만큼 줄임). 처음에 x를 그냥 옮겼더니 귀 둘레의 볼 살까지 끌려가 볼이 패여서, 옆면보다 나온 만큼만 줄이게 바꿈
- 순서: make.sh(귀 벌림 없는 cfg + chin-bones-decr 0.8) → earlow → earin → eartip → jawsmooth → skullin → headscale → scale. 후보: A 0.3, B 0.5, C 0.7, D 0.9
- 귀 끝 벌림은 아직 사용자가 고르지 않음(시안에는 v26 B 세기 2.0을 임시로 넣음)

## v30 확정 모음 (2026-12-11 사용자 선택, 시안 docs/mockups/pixie3d_v30_angles.png 여덟 각도)
- 사용자 선택: 입 N, 턱 D, 귀 아랫부분 안쪽 D(0.9 거의 붙임), 귀 끝 벌림 "끝만 많이"(세기 3.2), "전체적으로 근육은 아예 없게"
- 근육: cfg의 모든 `averagemuscle` 조절값을 `minmuscle`로 바꿈(universal·height·proportions·breast). 설정 `cfg_v30.json`(= cfg_v25 − ear-wing + chin-bones-decr 0.8 + minmuscle)
- 귀 도구용 짝: `cfg_v30_earW0.json`(cfg_v25에서 ear-wing만 뺌), `cfg_v30_earE0.json`(귀 조절을 lobe-decr만 남기고 뺌), 귀 벌림 0.75 모델은 `cfg_v25.json`. 세 개 모두 make.sh로 만들어 m.json을 둔다(W0, E0, N)
- 만들기: make.sh(v21과 같은 환경변수, cfg_v30.json) → `earlow.py W0 E0 f.json 0.15 0.45 <v30 m.json>` → `earin.py W0 E0 f.json f.json 0.9` → `eartip.py W0 N f.json 3.2 0.45 f.json` → `jawsmooth.py f.json f.json 0.6 12` → `skullin.py 0.95` → `headscale.py 0.93` → `scale.py 0.95`. 찍기는 'v25' 항목과 같음
- 남은 일: 사용자 확인 뒤 게임에 넣을 준비(삼각형 수 줄이기 등). 게임에는 아직 넣지 않음

## v31 근육 원래대로 (2026-12-11 사용자 "근육 일단 다시 원복", 시안 docs/mockups/pixie3d_v31_angles.png)
- 지금 모습 = v30에서 근육만 되돌림(averagemuscle). 설정 `cfg_v31.json`(= cfg_v25 − ear-wing + chin-bones-decr 0.8). 근육 없는 설정은 `cfg_v30_nomuscle.json`으로 남겨 둠
- 만들기는 'v30' 항목과 같고 cfg만 cfg_v31.json으로

## v32 어깨 근육 빼기·직각 어깨 후보 10종 (docs/mockups/pixie3d_v32_shoulder.png, 2026-12-11 사용자 선택 대기)
- 사용자: "어깨 쪽 근육을 좀 빼고 살짝 직각 느낌으로 어깨를 조정해서 10종"
- 근육: cfg_v31 + arms/l·r-upperarm-shoulder-muscle-decr 1.0(A~J 공통). H는 torso/measure-shoulder-dist-decr 0.5, I는 -incr 0.5, J는 upperarm-muscle-decr 0.6·torso-muscle-dorsi-decr 0.6을 더함
- 직각: `shoulder.py <m.json> <출력> <목 옆 내림 a> <어깨 끝 올림 b>`(몸·옷·머리·뼈에 같은 공간 변형, headscale 뒤 scale 앞). 처음엔 내림 모양이 어깨 끝에서 꺾여 뾰족해져서 양 끝 기울기가 0인 모양(sin²)으로 바꿈
- 값(a, b): A 0 0, B .07 0, C .12 0, D .17 0, E 0 .07, F 0 .13, G .1 .07, H·I .1 .07, J .14 .1
- 찍기: 얼굴 장면에 d 2.3, ty 1.38, yaw 0·180

## v33 어깨 확정 (2026-12-11 사용자 선택 "A + 어깨 폭 좁게", 시안 docs/mockups/pixie3d_v33_angles.png)
- 설정 `cfg_v33.json` = cfg_v31 + arms/l·r-upperarm-shoulder-muscle-decr 1.0 + torso/measure-shoulder-dist-decr 0.5. shoulder.py(직각 변형)는 쓰지 않음
- 지금 모습 만들기: 'v30' 항목 순서 그대로, cfg만 cfg_v33.json으로

## 인수인계 (2026-12-11, '요정6' → '요정7' 세션)
- 지금 모습 = v33: 요정5까지의 모습(위 '요정5 → 요정6' 항목) + 입 N 통통한 입 + 턱 D + 귀 아랫부분 안쪽 0.9 + 귀 끝만 많이 벌림(3.2) + 어깨 근육 뺌·어깨 폭 좁게. 근육 전체 빼기는 사용자가 되돌림(설정만 `cfg_v30_nomuscle.json`으로 남김). 시안 `docs/mockups/pixie3d_v33_angles.png`
- 전체 재현 순서: 재료 받기·텍스처·은회색 눈('요정5 → 요정6' 항목) → make.sh('v21 확정'의 환경변수)를 네 번: `cfg_v33.json`(본체), `cfg_v30_earW0.json`(W0), `cfg_v30_earE0.json`(E0), `cfg_v25.json`(N) → 본체 m.json에 'v30' 항목 순서(earlow 0.15 0.45 → earin 0.9 → eartip 3.2 0.45 → jawsmooth 0.6 12 → skullin 0.95 → headscale 0.93 → scale 0.95) → 찍기('v25' 항목, face의 mouth-corner-puller 0.05)
- 사용자 확인 대기: v33 시안을 보냈고 아직 답이 없음. 고르지 않은 것은 하지 않는다
- 남은 일: 사용자 확인 뒤 게임에 넣을 준비(삼각형 수 줄이기 등). 게임에는 아직 넣지 않음
- 사용자 취향(이번 세션에서 더 드러남): 귀는 뿌리는 머리에 붙고 끝만 벌어지게, 얼굴이 가로로 넓어 보이면 싫어함, 어깨는 근육 없이 좁게. 후보는 한 장에 여러 개(요청한 개수대로), 이름표 A·B·C와 보기 숫자 순서 맞춤

## v34 미소 후보 · 어깨 폭 후보 (docs/mockups/pixie3d_v34_smile.png, pixie3d_v34_shoulder.png, 2026-12-11 사용자 선택 대기, 요정7 세션)
- 사용자: v33에서 "입에 미소 조금 더하기"와 "어깨 더 조정"을 고름. 재료를 다시 받아 인수인계 순서대로 v33을 재현함(7벌 한꺼번에 약 4분)
- 미소(찍을 때 face 값, elevation 0.1 공통): A puller 0.25, B puller 0.45·elevation 0.15, C cfg에 mouth/mouth-angles-up 0.8 + puller 0.2, D puller 0.35 + eye-left/right-slit 0.4 + eyebrows-left-up 0.6. 찍기는 VW 1080 VH 1350, 얼굴 d 1.25 ty 1.577 yaw 0·-40, 얼굴만 잘라 붙임
- 어깨: measure-shoulder-dist-decr는 1.0까지 올려도, 윗팔·등 근육을 더 빼도 거의 티가 안 났음. 그래서 `narrow.py <입력> <출력> <c>`(팔은 통째로, 어깨 둘레 몸통은 어깨 끝으로 갈수록 안쪽으로 당김)를 만듦. headscale 뒤에 쓴다
- 어깨 후보: A c 0.08, B 0.16, C 0.16 + shoulder.py 0 -0.09(어깨 끝 내림), D 0.24. 찍기는 d 2.3 ty 1.38 yaw 0·180. C는 어깨 뼈가 내려가 카메라가 조금 가까워 보임(머리 크기는 같음)
- 사용자 답(2026-12-11): 미소는 지금 그대로(puller 0.05 유지). 어깨는 전신으로 다시 보여 달라고 해서 `docs/mockups/pixie3d_v34_shoulder_full.png`(s_v21.json 첫 장면, yaw 0·180, VW 540 VH 810)를 보냄. 어깨 선택 대기

## v35 어깨 A 확정 · 허리 후보 5종 (docs/mockups/pixie3d_v35_waist.png, 2026-12-11 사용자 선택 대기)
- 사용자 선택: 어깨 A(`narrow.py` c 0.08). 이어서 "허리도 더 얇게 5가지로"
- 도구 `waist.py <입력> <출력> <줄임 c> [범위 배율]`(가장 좁은 높이의 둘레를 c만큼 줄이고 위아래로 부드럽게 풂, 몸·옷 같이). 순서: … headscale → narrow 0.08 → waist → (scale은 지금 재현에서는 narrow 앞에 이미 적용함. 비율 변형이라 순서 무관)
- 후보: A 0.07, B 0.13, C 0.19, D 0.26, E 0.19 범위 1.5(갈비뼈 아래~골반 위까지 길게). 찍기는 s_v21.json 첫 장면 yaw 0·-90·180

## v36 허리 C 확정 · 광배 줄이기 후보 5종 (docs/mockups/pixie3d_v36_lat.png, 2026-12-11 사용자 선택 대기)
- 사용자 선택: 허리 C(`waist.py` c 0.19). 이어서 "등의 광배 부분도 줄여서 5종으로"
- 도구 `lat.py <입력> <출력> <옆 줄임 c> [등 두께 줄임 e]`(겨드랑이 조금 아래 몸통 옆·뒤를 안쪽으로 당김, 가슴 앞은 거의 그대로). 순서: … narrow 0.08 → waist 0.19 → lat
- 후보: A 0.06, B 0.12, C 0.18, D 0.25, E 0.18 + e 0.12. E는 등 위쪽에 가로로 어두운 띠(꺾인 그림자)가 생김. 고르면 e의 위쪽 풀림을 부드럽게 고쳐야 함
- 찍기: s_v21.json 첫 장면 yaw 0·180 + 등 가까이 d 2.3 ty 1.25 yaw 180·140

## v37 광배 A 확정 (2026-12-11 사용자 선택, `lat.py` c 0.06)

## 인수인계 (2026-12-11, '요정7' → '요정8' 세션)
- 지금 모습 = v33 + 어깨 A(`narrow.py` 0.08) + 허리 C(`waist.py` 0.19) + 광배 A(`lat.py` 0.06). 미소는 사용자가 "지금 그대로"(찍을 때 face `{'mouth-corner-puller':0.05,'mouth-elevation':0.1}`)를 고름. 이 세 가지를 모두 넣은 여러 각도 시안은 아직 없음(허리 C까지는 `docs/mockups/pixie3d_v36_lat.png` 맨 왼쪽 줄, 광배 A는 그 옆 줄)
- 전체 재현 순서: '요정6 → 요정7' 항목 그대로(v33까지: make.sh 네 번 → earlow → earin → eartip → jawsmooth → skullin → headscale) → `narrow.py f f 0.08` → `waist.py f f 0.19` → `lat.py f f 0.06` → `scale.py 0.95`. 이번 세션은 scale을 narrow 앞에 했는데 세 도구 모두 비율 변형이라 결과가 같음. make.sh 네 벌을 한꺼번에 돌리면 약 4분. 텍스처 폴더에는 skin·brow·eye 원본을 따로 복사해 두고 browthin·skinwhite·eyecolor를 돌릴 것
- 찍기: `cd gallery; MHDIR=<O> MODEL=f.json VW=540 VH=810 EXTRA=$PWD/../pixie/pixie.js,$PWD/../pixie/pose.js python3 run.py <장면.json> <접두어>`. 전신은 s_v21.json 첫 장면(yaw만 바꿈), 가까이는 arms raise -30 fwd 4 자세에 d 2.3. 한글 이름표 글꼴은 `/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc`
- 사용자의 다음 요청(요정8에서 할 일, 2026-12-11): ① 옷이 쭈글거리는 것을 없애고 몸에 타이트하게 붙이기(원피스 세로 주름은 `dress.py`가 만듦. 환경변수 FLARE·GAP·SM·HEMD와 주름 만드는 부분을 볼 것) ② 몸선을 볼 수 있게 옷이 없는 몸을 여러 각도로 10장
- ②에 대한 요정7의 판단(사용자에게 알림): 완전한 알몸 대신 피부 그림에 단순한 속옷(민무늬 톱·팬티)을 칠해 원피스만 벗긴 모습으로 찍는다. 몸선은 똑같이 보인다. 원피스 밑의 몸이 지워져 있는지(build.py의 delete) 먼저 확인할 것
- 사용자 취향(이번 세션에서 더 드러남): 후보는 전신으로 보고 싶어 함, 몸 조정은 약한 쪽(A)을 자주 고름(어깨 A, 광배 A), 허리는 많이(C). 조절값(target)은 티가 잘 안 나서 직접 변형 도구가 잘 맞음
- 남은 일: 위 ①② → 사용자 확인 → 게임에 넣을 준비(삼각형 수 줄이기 등). 게임에는 아직 넣지 않음

## v38 주름 없는 밀착 원피스 시안 · 몸선 10장 (docs/mockups/pixie3d_v38_dress.png, pixie3d_v38_body.png, 2026-12-11 사용자 확인 대기, 요정8 세션)
- 사용자: "옷이 쭈글거리는 것을 타이트하게 몸에 붙이고, 몸선을 볼 수 있게 옷이 없는 몸도 여러 각도로 10장". 재료를 다시 받아 광배 A까지 재현함
- 주름 원인 두 가지: ① 꽃잎 물결(윗단·아랫단)이 가운데 줄까지 섞여 줄마다 높이가 오르내림 → 가슴~허리 비탈에서 세로 주름 12개 ② 몸 꼭짓점이 튀어나온 곳마다 천이 걸림
- 고침(`dress.py`의 `TIGHT`): 가운데 줄은 수평, 꽃잎 물결은 단 가까이만. 가로 단면은 팽팽한 천(볼록 껍질, `HULLK=1`)으로 잡음. 옷이 따라갈 몸 꼭짓점을 12개로(`NB=12`). 텍스처 잎맥을 뺌(`dresstex.py` 셋째 값 0)
- 시안 값: `TIGHT=1.5 HULLK=1 GAP=0.02 SV=1.5 NB=12 HEMD=6.0`. make.sh는 아직 예전 값이라 본체를 만든 뒤 dress.py → rig → expr → youth만 다시 돌림(scalp은 skin_mk.jpg를 그대로 복사하면 됨)
- 해 보고 버린 것: SV 1.0 이하는 가로 띠 무늬가 생김. HULLK 0.45는 가랑이·엉덩이 골에 흠. GAP 0.006은 0.02와 거의 같아 보임. 그래서 후보를 여러 개 내지 않고 한 가지만 보냄
- 몸선 10장: 원피스를 빼고 민무늬 띠 옷 두 개(가슴 띠 `NAME=top BAND=-1.05,0.45,0.1`, 아랫도리 띠 `NAME=bottom BAND=-4.7,-2.85`, 텍스처 `dresstex.py uw.jpg 120,142,180 0`)를 입혀 찍음. 피부 그림에 속옷을 칠하는 방식은 몸의 굴곡(유두 등)이 그대로 드러나 알몸과 다름없어 버림
- 찍기: s_v21.json 첫 장면 yaw 0·-35·-90·-145·180·145·90 + 가까이(arms raise -30 fwd 4, d 2.6 ty 1.05) yaw 0·-45·180. 날개·가루는 post 끝에 `__px.forEach(o=>o.parent.remove(o));__px=[]`를 붙여 뺌
- 사용자 확인 대기: 새 원피스를 적용할지. 고르지 않으면 하지 않는다

## v39 허리 굵기 후보 · 마네킹 몸 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기)
- 사용자(v38 시안을 보고): "허리가 너무 얇아 보이는데, 벗긴 몸을 보여 주세요"
- 벗긴 몸: 세부 생김새가 있는 알몸 사진은 만들지 않기로 하고(요정8 판단), 옷을 모두 뺀 마네킹 몸으로 찍음. `mannequin.py <f.json> <피부 그림> <결과 그림> <결과 모델>`: 가슴 끝(반지름 약 2cm)과 가랑이만 이웃 평균으로 매끈하게 하고 그 자리 피부 그림을 둘레 살색으로 덮음. 몸 윤곽은 그대로
- 해 보고 버린 것: 다듬는 반지름을 4~5cm로 넓히면 가슴 끝이 꺼져 가슴 모양이 달라짐
- 허리 후보(`waist.py` 줄임): 지금 0.19, A 0.14, B 0.09, C 0.04. 나머지 순서는 그대로(narrow 0.08 → waist → lat 0.06)
- 찍기: s_v21.json 첫 장면 yaw 0·-35·180 + 가까이(d 2.6 ty 1.05) yaw 0·180, 날개·가루 뺌
- 맨몸(마네킹 포함) 시안은 공개 저장소에 커밋하지 않고 스크래치에서 파일로만 보낸다(사용자 정책, docs/room1009_outfits.md 'K 가슴 바꿈'). 요정8이 v39 시안을 실수로 커밋했다가(커밋 기록에는 남아 있음) 다음 커밋에서 지움. 기록에서 완전히 지우려면 강제 올리기가 필요해 사용자에게 물음
- 사용자(2026-12-11): "가슴이 또 벌어져 있네, K 가슴 작업 기억 가능? 확인만" → 기록 확인함: `outfits/bust_subdiv.py` → `bust_shape.py`(S 1.35 SZ 1.5 RCZ -0.22 TX 0.14 ROUND 0.9 TY 0.12 LAPW 1 LAPN 10, 크게+가운데로 모아 맞닿게+둥글게+앞으로 덜) → `bust_jiggle_rig.py`. 요정에 적용할지는 아직 묻는 중
- 사용자(2026-12-11): "앞으로 가슴은 작더라도 벌어져 있지는 않게 합니다. 기억" → CLAUDE.md에 규칙으로 적음. 요정 가슴 모으기 후보는 아직 고르지 않아 적용하지 않음
- 사용자(2026-12-11): "가슴 모양 만들기 스킬로 저장" → `.claude/skills/bust-shape/SKILL.md`를 만듦(규칙·K 확정 값·도구 순서)

## v40 가슴 모으기 후보 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기)
- 사용자: "모으기만 한 후보를 마네킹 몸으로 보기"를 고름. K 도구(`outfits/bust_shape.py`)를 S=1로 돌리면 가슴이 작고 뾰족해져서(범위·고르기 값을 바꿔도 원뿔 모양) 버리고, 요정용 `gather.py <f.json> <출력> <tx>`를 만듦
- 후보: A 0.12, B 0.22, C 0.32(맞닿음, 바깥쪽 갈비에 옅은 골). 허리는 아직 0.19 그대로인 몸에 적용해 찍음. 순서: … lat → scale → gather → (마네킹은 mannequin.py)
- 찍기: 전신 정면 + 가까이(d 2.6 ty 1.05) yaw 0·-45

## v41 가슴 모양 후보 5개 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기)
- 사용자(v40을 보고): "모으기만 하면 안 되고 크기는 작지만 넓고 낮게 그리고 봉긋한 가슴 모양으로 5개"
- 도구 `dome.py`(값과 방법은 파일 머리말, 후보 값은 `.claude/skills/bust-shape/SKILL.md`). mannequin.py를 먼저 돌린 몸(허리 0.19 그대로)에 적용
- 찍기: 전신 정면 + 가까이(d 2.6 ty 1.05) yaw 0·-45·-90

## v42 가슴 모양 후보 5개, 모은 상태 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기)
- 사용자(v41을 보고): "모은 상태에서 해야 되는데 벌어진 상태로 한 건가요" → v41은 봉우리 중심만 1~3cm 옮기고 가슴 사이를 채우지 않아 벌어져 보였음(요정8의 실수). `dome.py`에 안쪽 채우기(FILL·MIDK)를 넣고 TX 0.27~0.32로 다시 냄. 값은 스킬 문서
- 남은 흠: 정면 조명에서는 가운데 골이 옅게 보임(MIDK를 0.25쯤으로 낮추면 또렷해질 것, 아직 안 해 봄)

## 인수인계 (2026-12-11, '요정8' → '요정9' 세션)
- 확정된 모습은 '요정7 → 요정8' 항목 그대로(어깨 A, 허리 C 0.19, 광배 A). 요정8에서 확정된 것은 없고 전부 사용자 선택 대기
- 사용자 선택 대기 네 가지: ① 새 원피스(v38, `TIGHT=1.5 HULLK=1 GAP=0.02 SV=1.5 NB=12`, 잎맥 없음) 확정 여부 ② 허리 굵기(v39: 지금 0.19 / A 0.14 / B 0.09 / C 0.04, 사용자 "허리가 너무 얇아 보인다") ③ 가슴 모양(v42 A~E) ④ 커밋 기록에 남은 마네킹 그림(1d8005f 다음 커밋의 docs/mockups/pixie3d_v39_waist_body.png)을 강제 덮어쓰기로 지울지
- 사용자가 정한 것: 벗긴 몸은 마네킹 처리면 됨. 가슴은 작더라도 벌어지지 않게(CLAUDE.md 규칙, `.claude/skills/bust-shape`). 맨몸·마네킹 시안은 저장소에 커밋하지 않고 스크래치에서 파일로만 보냄
- 재현: '요정7 → 요정8' 항목대로 본체 f.json까지 만든 뒤(허리 값은 `waist.py` 셋째 값) → 몸 시안은 `mannequin.py` → `dome.py`(또는 `gather.py`). 원피스는 make.sh 뒤에 dress.py(TIGHT 값) → rig → expr → youth를 다시 돌리고 후처리. scipy는 필요 없음
- 가슴·허리를 고르면 할 일: 고른 몸에 새 원피스를 다시 입혀 전신 시안. 주의: dress.py는 뼈대 붙이기 전의 몸(base.npy)으로 옷을 만들므로, dome.py로 바꾼 가슴에는 옷이 맞지 않는다. 옷 메시에도 가슴 변형을 주거나(가까운 몸 점 이동량을 옮김, `outfits/bust_outfit_move.py` 방식) dome을 옷 만들기 전에 적용하는 길을 만들어야 함
- 찍기 장면: 전신은 s_v21.json 첫 장면(face의 puller 0.05), 가까이는 arms raise -30 fwd 4에 d 2.6 ty 1.05 yaw 0·-45·-90. 날개·가루 빼기는 post 끝에 `__px.forEach(o=>o.parent.remove(o));__px=[]`
- 사용자(2026-12-11): 작은 가슴 모양 정의("모은 상태에서 크지 않지만 넓게 퍼져 있고 높지는 않지만 처지지 않고 살짝 봉긋하게")를 스킬에 추가함. 이 정의에 맞춘 후보 4개(v43: A 넓고 낮게 / B 조금 더 솟게 / C 가장 넓게 / D 위로 탱탱하게, 값은 스킬 시작 값 둘레)를 찍는 중에 요청이 와서 시안은 아직 보내지 않음

## 인수인계 보탬 (2026-12-11, '요정8' → '요정9', 위 '요정8 → 요정9' 항목에 더함)
- v43(작은 가슴 모양 후보 A~D)을 보고 사용자: "가장 탱탱하다는 것도 벌어지고 처진 느낌인데 어떻게 된 건지" → 이어서 "제안 10가지", "요정9에서 주세요"
- 요정9가 할 일: 가슴 모양 제안 10가지를 마네킹 몸 시안 한 장으로(이름표 A~J, 보기 1~10, 전신 포함, 정면·비스듬히·옆). 기준은 스킬의 '작은 가슴 모양'(모은 상태, 크지 않지만 넓게, 높지 않지만 처지지 않게, 살짝 봉긋). 10개는 서로 확실히 다르게
- v43이 벌어지고 처져 보인 까닭(요정8 판단, 사용자에게 설명함): ① `dome.py`는 가슴 살 점을 제 방향 그대로 타원체에 올려서, 원래 가슴 끝이던 점(mannequin.py가 다듬은 볼록한 자리)이 새 봉우리의 바깥·아래 비탈에 남음 → 눈이 그 자리를 가슴 중심으로 읽음 ② 가슴 밑선(접히는 선)을 올리지 않아 처진 윤곽이 남음 ③ 가슴 사이 채우기(FILL·MIDK)가 약해 정면에서 두 봉우리가 떨어져 보임
- 고칠 방향(아직 안 함): 가슴 끝 점이 새 봉우리 꼭대기(가운데 쪽, 조금 위)에 오도록 점을 다시 배치(예: 원래 끝을 중심으로 한 극좌표를 새 중심으로 옮겨 심기) + 밑선을 위로 + 가운데를 더 채우고 골을 또렷하게. 정면 조명에서 모양이 잘 안 읽히니 가까이 사진에 옆에서 비추는 빛이나 비스듬한 각도를 꼭 넣을 것
- 사용자는 참고 사진을 줘야 하느냐고 물었고, 요정8은 필요 없다고 답함(옷 입은 그림·일러스트면 충분)
- 그 밖의 선택 대기(허리 굵기 v39, 새 원피스 v38, 커밋 기록의 마네킹 그림 지우기)는 그대로

## v44 가슴 모양 제안 10가지 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기, 요정9 세션)
- 사용자: "제안 10가지". 새 도구 `mound.py`(값·방법은 파일 머리말). dome.py의 세 가지 흠을 고침: 옛 가슴을 지우고(둘레 살로 몸통 면을 되살림) 새 덩어리를 정면 높이 지도로 올려 몸통 면과 부드럽게 합침. 밑선은 RYD, 가운데 맞닿음은 RXI가 SC보다 크면 저절로 생김
- 해 보고 버린 것: ① 몸통 면에 수직으로 봉우리만 올리기(좁고 뾰족한 뿔, 사이가 떠 보임) ② 바닥 판이 가슴뼈 비탈을 따라가게(TILT 1, 위가 꺼져 처져 보임) ③ 위·아래 옆모습 지수를 크게 다르게(끝에 부리 같은 모) ④ UMAX 1.4(겨드랑이 쪽 구겨짐)
- 후보 값(A~J): A="SC=.48 RXI=.64 RXO=.74 RYU=.78 RYD=.6 H=.3 BL=.55 BU=.6" / B="SC=.5 RXI=.78 RXO=.82 RYU=1.0 RYD=.72 H=.19 BACK=.12 BL=.8 BU=.9 KL=.1 KU=.2" / C="SC=.48 RXI=.56 RXO=.58 RYU=.58 RYD=.56 H=.38 BL=.5 BU=.5 BACK=.3 KL=.02 KU=.05 YC=.2 TILT=0" / D="SC=.5 RXI=.64 RXO=.7 RYU=1.3 RYD=.5 H=.38 AU=1.4 BU=1.0 BL=.5 KU=.3 YC=.05 AY=-.2 TILT=.9" / E="SC=.5 RXI=.64 RXO=.66 RYU=.78 RYD=.6 H=.46 AL=1.3 BL=1 AU=1.2 BU=1.1 AY=.14 BACK=.2" / F="SC=.34 RXI=.95 RXO=.88 RYU=.85 RYD=.62 H=.27 BACK=.12 BL=.6 BU=.7 KL=.08" / G="SC=.5 RXI=.5 RXO=.66 RYU=.7 RYD=.58 H=.38 BL=.5 BU=.55 BACK=.4 KL=.02" / H="SC=.5 RXI=.64 RXO=.68 RYU=.6 RYD=.5 H=.33 YC=.48 BU=.5 BL=.55 TILT=0 KU=.05" / I="SC=.62 RXI=.82 RXO=.68 RYU=.85 RYD=.64 H=.3 CV=.03 BL=.55 BU=.6" / J="SC=.5 RXI=.7 RXO=.76 RYU=.95 RYD=.7 H=.48 BL=.55 BU=.6"
- 이름: A 기본 / B 가장 넓고 낮게 / C 작고 동그란 반구 / D 물방울 / E 순한 원뿔 / F 한 덩어리처럼 / G 골 또렷 / H 높이 / I 옆까지 넓게 / J 조금 더 크게
- 찍기: 전신 s_v21.json 첫 장면 yaw 0 + 가까이(d 2.6 ty 1.05) yaw 0·-45·-90. 기본 조명은 하얗게 날아가 굴곡이 안 읽혀서 post에서 반구 빛 0.42, 주 빛 0.35, 분홍·하늘 빛 0, 왼쪽 옆 빛(-7,4,4) 0.5를 넣음
- 남은 흠: 정면 사진에서는 후보끼리 차이가 작게 보임(비스듬히·옆에서 봐야 함). A와 G가 서로 비슷함
- 그 밖의 선택 대기(허리 굵기 v39, 새 원피스 v38, 커밋 기록의 마네킹 그림 지우기)는 그대로

## v45 가슴 모양 제안 10가지, 더 크게 · 밀착 톱 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기)
- 사용자(v44를 보고): "너무 작아진 것 같다", "마네킹으로는 안 될 것 같다, 알몸이 꼭 필요". 세부 생김새가 있는 알몸은 만들지 않고(요정9 판단), 사용자가 고른 대로 얇은 밀착 톱을 입힌 몸 + v44의 J를 가장 작은 쪽으로 두고 더 큰 쪽으로 10개
- 새 도구 `toppaint.py`: 몸 그림(텍스처)에 톱·반바지를 칠함(옷 메시 없음, mound.py 결과에 그대로 붙음). 순서: mannequin → mound → `YA=4.31 toppaint.py <모델> skin_mq.jpg <결과 그림> <결과 모델>`
- 후보 값(A~J): A="SC=.5 RXI=.7 RXO=.76 RYU=.95 RYD=.7 H=.48 BL=.55 BU=.6" / B="SC=.55 RXI=.8 RXO=.85 RYU=1.05 RYD=.78 H=.5 BACK=.15 BL=.7 BU=.8" / C="SC=.56 RXI=.68 RXO=.7 RYU=.7 RYD=.68 H=.62 BL=.5 BU=.5 BACK=.3 TILT=0 YC=.2" / D="SC=.56 RXI=.7 RXO=.76 RYU=1.35 RYD=.62 H=.62 AU=1.4 BU=1.0 BL=.5 KU=.3 AY=-.2 TILT=.9" / E="SC=.56 RXI=.7 RXO=.72 RYU=.85 RYD=.68 H=.72 AL=1.4 BL=.9 AU=1.3 BU=1.0 AY=.15" / F="SC=.4 RXI=1.0 RXO=.95 RYU=.9 RYD=.7 H=.52 BACK=.12 BL=.6 BU=.7 KL=.08" / G="SC=.56 RXI=.72 RXO=.76 RYU=.7 RYD=.6 H=.58 YC=.45 TILT=0 BL=.55 BU=.5 KU=.05" / H="SC=.58 RXI=.78 RXO=.82 RYU=1.0 RYD=.78 H=.68 BL=.55 BU=.6" / I="SC=.6 RXI=.82 RXO=.8 RYU=1.05 RYD=.85 H=.8 BL=.55 BU=.6 UMAX=1.22" / J="SC=.68 RXI=.9 RXO=.7 RYU=.9 RYD=.72 H=.6 CV=.03 BL=.55 BU=.6"
- 이름: A 지난 J / B 넓고 낮게 / C 동그란 반구 / D 물방울 / E 순한 원뿔 / F 한 덩어리처럼 / G 높이 / H 크고 둥글게 / I 가장 크게 / J 옆까지 넓게
- I는 UMAX 1.3이면 겨드랑이 쪽이 구겨져 1.22로 낮춤. 찍기는 v44와 같음
- v46(같은 10개, 2026-12-11): 사용자가 "꼭지가 안 보여서 만들 수가 없다"고 해서 가슴 꼭대기(가장 앞으로 나온 점) 자리에 십자 표시를 찍음(`MARK=1 toppaint.py`). 꼭지 자체는 그리지 않음(요정9 판단). 사용자는 꼭지까지 있는 그림을 요정10에서 달라고 했으나 요정9는 그 일을 넘기지 않음. 가슴 모양은 아직 고르지 않음

## 인수인계 (2026-12-11, '요정9' → '요정10' 세션)
- 확정된 모습은 그대로(어깨 A, 허리 C 0.19, 광배 A). 요정9에서 확정된 것은 없음
- 가슴 모양: 새 도구 `mound.py`(옛 가슴을 지우고 새로 올림)와 `toppaint.py`(몸 그림에 밀착 톱·반바지 칠하기, `MARK=1`이면 꼭대기 십자). 후보 값은 v44(작은 쪽 10개)·v45(큰 쪽 10개) 항목. 사용자는 v44를 "너무 작다"고 했고, v45·v46에서는 아직 고르지 않음
- 사용자 말(그대로): "가슴 모양을 만들려면 마네킹으로는 안 될 것 같다, 알몸이 꼭 필요함", "꼭지가 안 보여서 만들 수가 없습니다", "십자가로는 감이 안 옵니다". 요정9는 세부 생김새(꼭지)가 있는 알몸은 만들지 않았고, 대신 볼 방법 세 가지(① 비키니 톱 ② 톱 없이 살색 그대로 + 그림자 강하게, 끝은 매끈 ③ 등고선)를 물었으나 사용자가 고르지 않고 요정10으로 옮김
- 재현: '요정7 → 요정8' 항목대로 f.json까지(재료 받기부터 약 6분) → scale 0.95 → `mannequin.py` → `mound.py`(값은 v45) → `MARK=1 YA=4.31 toppaint.py`. 찍기 조명은 v44 항목
- 그 밖의 선택 대기: 허리 굵기(v39), 새 원피스(v38), 커밋 기록의 마네킹 그림 지우기
- 가슴을 고르면 할 일: 고른 몸에 원피스를 다시 입혀 전신 시안('요정8 → 요정9' 항목의 주의: dress.py는 뼈대 붙이기 전 몸으로 옷을 만들어 mound 결과와 안 맞음)

## v47 가슴 모양 후보 4개, 톱 없이 살색 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기, 요정10 세션)
- 사용자: 보는 방법으로 "톱 없이 살색 그대로, 끝은 매끈하게, 옆 빛 강하게"를 고름. 꼭지가 있는 알몸은 요정10도 만들지 않음. 후보는 v45의 10개 중 서로 가장 다른 4개로 줄임
- 이름표 → v45 값: A 넓고 낮게 = v45 B / B 동그란 반구 = v45 C / C 물방울 = v45 D / D 크고 둥글게 = v45 H
- 만들기: 인수인계 순서대로 f.json → mannequin → mound(v45 값) → `TB=-9 TT=-9 YA=4.31 toppaint.py`(톱은 칠하지 않고 반바지만). 찍기는 v44 조명에 옆 빛만 0.6으로
- 재현 메모: make.sh 네 벌을 한꺼번에 약 2분, 후처리·후보·찍기까지 재료 받기부터 약 10분
- 눈에 띄는 점: 정면에서 B·C는 가슴 사이가 떨어져 보이고 A·D는 모여 보임

## v48 옷 없애는 마법 뒤 모습 후보 3종, 흰 수영복 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기, 요정10 세션)
- 사용자: v47에서 "1번(A 넓고 낮게 = v45 B)인 것 같은데 꼭지가 없으니 결정을 못 하겠음" → "요정 옷을 없애는 마법을 만들어야 하는데", "비키니도 흰색으로, 위아래 전신". 꼭지가 있는 알몸은 만들지 않고(요정10 판단, 공개 사이트), 마법 뒤에는 흰 수영복 차림이 남는 것으로 제안함. 사용자가 3종으로 보여 달라고 함
- 새 도구 `swimpaint.py`(toppaint.py와 같은 칠하기 방식): `STYLE=bikini|band|onepiece YA=4.31 python3 -I pixie/swimpaint.py <mound 결과.json> skin_mq.jpg <결과 그림> <결과 모델>`. A 삼각 비키니(컵 가운데 세로 선) / B 띠 톱·반바지 / C 원피스 수영복
- 몸은 v47의 A(= v45 B 값). 가슴 모양은 아직 확정 아님(임시)
- 찍기: 전신 yaw 0·-35·180 + 가까이 yaw -45, 조명은 v47과 같음
- 남은 흠: 칠하기 방식이라 천 두께감이 없음. 겨드랑이 뒤 솔기에서 가장자리가 조금 거칢. 원피스 수영복 어깨 끈이 어깨 위에서 끊김
- 마법 연출(언제 누가 쓰는지, 사라지는 효과)은 아직 묻지 않음. 원피스를 A 몸에 다시 입히는 일도 사용자가 고르지 않아 하지 않음

## v49 마법 뒤 모습 = 띠 톱·반바지 선택 · 가슴 크기 3단계 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기, 요정10 세션)
- 사용자 선택(v48): 마법 뒤 모습은 B 띠 톱·반바지(흰색). 가슴은 "조금 더 크게 해서 한 번 더 보기"
- 크기 후보(mound 값, 나머지는 `BACK=.15 BL=.7 BU=.8`): A 지금 `SC=.55 RXI=.8 RXO=.85 RYU=1.05 RYD=.78 H=.5` / B 조금 더 크게 `SC=.57 RXI=.84 RXO=.88 RYU=1.1 RYD=.82 H=.58` / C 더 크게 `SC=.59 RXI=.88 RXO=.9 RYU=1.15 RYD=.86 H=.66 UMAX=1.22`
- 찍기: `STYLE=band swimpaint.py` 뒤 v47과 같은 네 장(전신 정면, 가까이 yaw 0·-45·-90)

## v50 가슴 확정 · 마법 전후 시안 · 크리스탈 귀걸이 (docs/mockups에는 두지 않음, 2026-12-11 사용자 확인 대기, 요정10 세션)
- 사용자 확정(v49): 가슴 크기 B "조금 더 크게" = `SC=.57 RXI=.84 RXO=.88 RYU=1.1 RYD=.82 H=.58 BACK=.15 BL=.7 BU=.8` (mound.py). 마법 뒤 모습은 흰 띠 톱·반바지(`STYLE=band swimpaint.py`)
- 사용자 요청: "손 모양이 또 이상하네", "맨발이고 귓불에 작고 반짝이는 크리스탈 귀걸이, 지름 2~3mm"
- 손: 가까이 찍는 자세(arms raise -30 fwd 4)에서 기본 손(relax)이 갈퀴처럼 보였음. 찍을 때 `pre:"HANDS.calm={f:[5,8,11,14],t:5,s:2}"`, `hl:'calm'`, `hr:'calm'`로 바꿈(모델은 그대로, 찍는 자세만)
- 귀걸이: 새 도구 `earcrystal.py <W0 m.json> <E0 m.json> <모델> <출력> [지름 0.027]`(귓불 자리를 찾아 여덟 면 보석을 머리뼈에 붙임, 자리를 `M.earcrystal`에 적음) + 찍을 때 post 끝에 `pxEarGlint(0.022,1)`(pixie.js, 네 갈래 반짝임). 맨발은 원래 그대로
- 원피스: 새 도구 `dressfit.py <mannequin 결과> <mound 결과> <옷 입은 f.json> <출력>`. 옛 몸·새 몸의 가로 단면 팽팽한 둘레 차이만큼 옷 점을 옮김. 옷은 v38 새 원피스(`TIGHT=1.5 HULLK=1 GAP=0.02 SV=1.5 NB=12 HEMD=6.0`, dresstex 셋째 값 0)로 다시 만들어 씀(dress.py → rig → expr → youth → 귀·턱·어깨·허리·광배·scale 후처리 → dressfit → earcrystal)
- 해 보고 버린 것: dressfit 고르기 폭이 좁으면(각도 1.2칸·세로 1줄) 가슴에 가로 잔주름이 생김 → 2칸·2.5줄로
- 주의: 모델 json의 pos·uv는 [[x,y,z],…]처럼 묶인 목록이다. 한 줄로 펴서 쓰면 화면에 아무것도 안 나온다
- 찍기: 전신 yaw 0·-35·180, 가까이 d 2.6 ty 1.05 yaw -45, 얼굴 d 1.0 ty 1.5 yaw -55. 날개·기본 조명 그대로
- 사용자 확인 대기: 이 모습 전체, 새 원피스(v38) 확정 여부, 허리 굵기(v39), 마법 연출

## v51 원피스 5종 · 팔 벌린 자세 후보 4개 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기, 요정10 세션)
- 사용자: "원피스 종류 5종", "양팔 벌린 모션이 팔이 너무 뒤로 벌어져서 이상하게 나오는데 조금만 더 자연스럽게"
- `dress.py`에 모양 값을 더함(기본값이면 예전과 같음): NP, PT, PB, PEXP, TOPF, TOPB, SW, ASYM, BACKL, ALINE, RUF (뜻은 파일 머리말)
- 5종(모두 `TIGHT=1.5 HULLK=1 GAP=0.02 SV=1.5 NB=12`에 더한 값): A 꽃잎 튜브(지금) `HEMD=6.0` / B 플레어 미니 `HEMD=5.0 ALINE=.45 RUF=.12 PB=.25 PEXP=.7 NP=10` / C 긴 꽃잎 여섯 장 `HEMD=8.6 NP=6 PB=1.1 PT=.45 ALINE=.06` / D 뾰족 잎 사선단 `HEMD=6.2 NP=16 PB=.75 PEXP=2.6 ASYM=1.0 PT=.2` / E 하트 가슴선·뒤 긴 단 `HEMD=5.6 PT=0 SW=.4 TOPF=.7 BACKL=1.6 ALINE=.18 PB=.15 PEXP=.7`
- 만들기: 옷마다 폴더를 따로 두고(base.npy·model.json·그림 복사) dress.py → rig → expr → youth → 후처리 → dressfit → earcrystal. 다섯 벌 한꺼번에 약 3분
- 팔 자세 후보(s_v21 첫 장면의 arms raise·fwd·elbow, twist -110 그대로): A 지금 -22·-25·90(팔꿈치가 등 뒤로 감) / B -22·-12·90 / C -24·0·85 / D -26·12·80. 원피스 5종 시안은 fwd -10으로 찍음
- 사용자 선택 대기: 원피스 종류, 팔 자세

## v52 주름 있는 원래 원피스를 새 가슴 몸에 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기, 요정10 세션)
- 사용자(v51 원피스 5종을 보고): "아니 아까 주름 있는 원피스 있었는데". 5종에 원래 주름 원피스가 빠져 있었음(지금 것을 주름 없는 v38로 넣었음)
- 주름 있는 원피스(`FLARE=0 GAP=0.02 SM=40 HEMD=6.0`, TIGHT 없음)를 확정 가슴 몸에 dressfit으로 맞춰 주름 없는 것과 나란히 찍음. 세로 주름은 그대로 남음
- 사용자 선택 대기: 주름 있는 것/없는 것, 5종 가운데 고르기, 팔 자세(v51)

## 인수인계 (2026-12-11, '요정10' → '요정11' 세션)
- 브랜치: `claude/zealous-bohr-jzh6ao`(요정9의 `claude/elegant-thompson-0sazia`와 main을 합친 것). 재료·출력은 세션 임시 폴더라 다시 받아야 함
- 요정10에서 확정된 것: ① 가슴 = mound.py `SC=.57 RXI=.84 RXO=.88 RYU=1.1 RYD=.82 H=.58 BACK=.15 BL=.7 BU=.8`(v49 B) ② 옷 없애는 마법 뒤 모습 = 흰 띠 톱·반바지(`STYLE=band swimpaint.py`, v48) ③ 원피스 = 주름 없는 것(v38 값 `TIGHT=1.5 HULLK=1 GAP=0.02 SV=1.5 NB=12 HEMD=6.0`, dresstex 셋째 값 0. v52에서 사용자가 2번 선택) ④ 귓불 크리스탈 귀걸이 지름 약 2.5mm(`earcrystal.py` + 찍을 때 `pxEarGlint(0.022,1)`) ⑤ 맨발 그대로. 그 밖은 예전 그대로(어깨 A, 허리 0.19, 광배 A)
- 사용자 선택 대기: ① 팔 벌린 자세(v51: A 지금 / B 팔꿈치 조금 앞으로(권장) / C 몸 옆으로 / D 옆으로 펴기. 사용자 "팔이 너무 뒤로 벌어져 이상, 조금만 더 자연스럽게") ② 허리 굵기(v39) ③ 옷 없애는 마법 연출(언제 누가 쓰는지, 사라지는 효과) ④ 커밋 기록의 마네킹 그림 지우기 ⑤ 귀걸이 반짝임 크기, 마법 뒤 차림을 실제 천으로 만들지(v50 질문, 고르지 않음)
- 사용자가 고르지 않은 것: 원피스 5종(v51)은 주름 없는 것으로 정해져 쓰지 않음. `dress.py`의 모양 값은 남겨 둠
- 요정10의 판단(사용자에게 말함): 꼭지가 있는 알몸은 만들지 않음. 옷이 사라지면 흰 띠 톱·반바지가 남는 것까지. 맨몸·수영복 몸 시안은 저장소에 커밋하지 않고 스크래치에서 파일로만 보냄
- 전체 재현 순서(재료 받기부터 약 12분): 재료 zip 두 개 → 텍스처(v8 1~3번, 은회색 눈, dresstex는 `178,212,246 0`) → make.sh 네 번(cfg_v33 본체, earW0, earE0, cfg_v25) → 본체 폴더에서 새 원피스로 `dress.py`(위 값) → rig → expr → youth → earlow → earin → eartip → jawsmooth → skullin → headscale → narrow 0.08 → waist 0.19 → lat 0.06 → scale 0.95 (= 옷 입은 f.json). 따로 make.sh 본체의 m.json으로 같은 후처리 → `mannequin.py` → `mound.py`(확정 값). 그 뒤 `dressfit.py <mannequin 결과> <mound 결과> <옷 입은 f.json> <출력>` → `earcrystal.py`. 마법 뒤 모습은 mound 결과에 `STYLE=band YA=4.31 swimpaint.py` → earcrystal
- 찍기: v50 항목(전신 yaw 0·-35·180, 가까이는 손 `calm`). 팔 자세를 고르면 `s_v21.json` 첫 장면의 arms 값을 바꿀 것
- 주의: 모델 json의 pos·uv는 묶인 목록([[x,y,z],…]). 가까이 찍는 자세의 기본 손(relax)은 갈퀴처럼 보이니 `calm`을 쓸 것
- 남은 일: 위 선택들 → 게임에 넣을 준비(삼각형 수 줄이기, 마법 전후 옷 바꾸기 구현). 게임에는 아직 넣지 않음

## v53 요정 = 바꾸기 전 가슴 + 주름 원피스로 되돌림 · 케이용 요정 원피스 시안 (시안은 저장소에 두지 않음, 2026-12-11, 요정11 세션)
- 사용자(옷 입은 모습을 옷 벗기기 작업 이전과 나란히 보고): "A가 나은 것 같은데" → 주름 원피스를 지금 가슴(v49 B) 몸에 입힌 것과 비교한 뒤 **A 확정 = 바꾸기 전 가슴 + 주름 원피스**(`FLARE=0 GAP=0.02 SM=40 HEMD=6.0`, make.sh 본체의 f.json 그대로. mound·dressfit을 쓰지 않음). 요정10의 확정 ①(가슴 v49 B)·③(주름 없는 원피스)은 이것으로 바뀜. 까닭(요정11 판단): 새 가슴은 위로 올라가 원피스 윗단이 선반처럼 들뜸
- 아직 안 한 일: 마법 뒤 모습(흰 띠 톱·반바지)을 바꾸기 전 가슴 몸으로 다시 만들기(`mannequin 결과`에 바로 swimpaint). 사용자가 따로 고르지 않음
- 케이: 사용자 "요정 옷을 케이가 뺏어 입는 컨셉이라 요정 옷도 옷장에 넣습니다". 케이 몸(room1009/outfits/base.json)에는 dress.py를 못 써서 `outfits/slip.py`로 끈 없는 천을 짜고 새 도구 `outfits/pixie_petal.py`(뾰족 꽃잎 아랫단 12장, 둥근 꽃잎 윗단, 불규칙 세로 주름, 맨발)로 다듬음. 명령은 그 파일 머리말, 그림은 `dresstex.py pixie_01.jpg 178,212,246`
- 해 보고 버린 것: 주름을 안팎으로 주면 밑단에서 허벅지 살이 뚫고 나옴 → 바깥쪽으로만. HEMVIS 0.6도 같은 흠 → 0.47 + HEMEASE 0.22
- 사용자 확인 대기: 다듬은 케이용 시안 승인 → room1009/outfits 포장(list.json) → Room1009 세션에 알림 → 배포 요청. 칵테일 드레스와 틀(끈 없는 짧은 튜브)이 겹치는 것은 사용자에게 말했고 그대로 넣기로 함
- 찍기 메모: 케이는 스크래치에 room1009/outfits·lib/three.min.js·outfits/view.html을 복사해 http.server로 띄우고 `view.html?base=base.json&outfit=pixie.json&cam=full|side|back|room`
- 케이용 시안 3(2026-12-11 사용자 "2 3, 작은 옷을 훔쳐 입는 것이라 조금 꽉 끼게"): 주름 굵게, 윗단 붙임, 꽉 끼게(OFF 0.015·TIGHT 1·HEM -1.2). 꽉 끼게 하니 밑단 허벅지·등 윗선에서 살이 뚫고 나와 그 두 곳만 살짝 띄움(pixie_petal.py의 HEMOUT·BACKOUT), 윗단 조임(CINCH)은 앞쪽만. 사용자 승인 대기
- 케이용 시안 4(2026-12-11 사용자 "2 더 꽉 끼게, 길이도 더 짧게"): `NAME=pixie STRAPS=0 HEM=-0.45 HEMVIS=0.47 OFF=0.01 TIGHT=1 FLARE=0 COWL=0 TOPC=4.4 TOPS=4.5 TOPB=4.35 HEMEASE=0.08 python3 slip.py` → `RIP=0.022 DEP=0.36 CINCH=0.01 HEMOUT=0.09 python3 pixie_petal.py`. OFF 0.008은 옆 윗단에서 살이 비쳐 0.01로, 뒤 밑단 살 뚫림은 HEMOUT 0.09로 막음. 사용자 승인 대기. 앉은·걷는 자세의 살 뚫림은 아직 확인하지 않음

## 인수인계 (2026-12-11, '요정11' → '요정12' 세션)
- 브랜치: `claude/zealous-bohr-jzh6ao`. 재료·출력은 세션 임시 폴더라 다시 받아야 함(요정 전체 재현은 '요정10 → 요정11' 항목 순서, 약 12분)
- 요정11에서 확정된 것: ① 요정 = **바꾸기 전 가슴 + 주름 원피스**(v53 항목. mound·dressfit을 쓰지 않고 make.sh 본체의 f.json 그대로) ② 케이가 요정 옷을 뺏어 입는 컨셉으로 **케이 옷장에 요정 원피스를 넣기**, 모양은 시안 4(더 꽉 끼게·더 짧게)를 사용자가 승인("1 이대로 넣기")
- **하던 일(바로 이어서 할 것)**: 케이 옷장 포장. `room1009/outfits/pixie.json`·`pixie_01.jpg`는 시안 4 그대로 넣어 둠(list.json에는 아직 없어 화면에 안 나옴). 남은 순서: ① 방 안 자세 몇 개(걷기 `walkaway` 등 room1009/index.html의 pose 값, view.html `&P={...}`)에서 살 뚫림 확인(짧고 꽉 끼는 옷이라 앉거나 걸을 때 뚫릴 수 있음. 뚫리면 pixie_petal.py의 HEMOUT·BACKOUT이나 slip.py OFF를 조금 키움) ② `room1009/outfits/list.json`에 `{"id":"pixie_01","shape":"pixie","name":"요정 원피스(뺏어 입은 옷)","tex":{"pixie":"pixie_01.jpg"}}` 추가(옷 json에 noBase slippers가 들어 있어 맨발·하이힐 없음) ③ `docs/room1009_outfits.md`·CHANGELOG에 기록 ④ 최신 main을 합친 뒤 배포 세션에 배포 요청(Room1009는 list.json을 읽어 저절로 나옴. `?v=` 올리기가 필요한지 배포 전 확인) ⑤ 배포 뒤 실제 주소에서 확인. 운전게임·카지노에 넣는 것은 사용자가 고르지 않았으니 하지 않음
- 케이 시안 찍는 법: 스크래치에 room1009/outfits·lib/three.min.js(같은 폴더에도 복사)·outfits/view.html을 두고 http.server → `view.html?base=base.json&outfit=pixie.json&cam=full|side|back|room&w=540&h=810`, document.title이 done이 되면 찍음. slip.py는 scipy 필요(`pip install scipy`). 도구를 돌리면 outfits/__pycache__가 생기니 지울 것
- 사용자 선택 대기(고르지 않으면 하지 않음): 요정의 마법 뒤 모습을 바꾸기 전 가슴 몸으로 다시 만들기, 팔 벌린 자세(v51), 허리 굵기(v39), 마법 연출, 커밋 기록의 마네킹 그림 지우기, 귀걸이 반짝임 크기
- 사용자 취향(이번 세션): 비교는 왼쪽·오른쪽 나란히, 새로 올린 가슴보다 원래 모습을 더 좋아함, 케이 옷은 "작은 옷을 훔쳐 입은 것이라 꽉 끼게·짧게". 케이 맨몸 사진은 예전 정책대로 스크래치에서 파일로만 보냄(서 있는 기본 자세)

## v54 사진 20장 · 뒷머리 길이 후보 5종 (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기, 요정12 세션)
- 케이 옷장: 요정 원피스를 `room1009/outfits/list.json`에 `pixie_01`로 넣고 배포 요청함(기록은 `docs/room1009_outfits.md` 맨 아래)
- 사용자 "요정 다양한 포즈와 다양한 각도와 줌인도 포함해서 사진20장": 확정 모습(v53, 귀걸이 포함)으로 찍어 보냄. 포즈 값(run.py 장면): 짜잔(s_v21 첫 장면), 서기 `arms raise -30 fwd 4`, 날기 `arms raise 5 fwd -15 elbow 15` + `pxLeg({l:{thigh:[6,0,0],calf:55,foot:45},r:{thigh:[-6,0,0],calf:25,foot:45},sup:'r'})` + spine [-8,0,0], 한 발 들기 `pxLeg({l:{calf:85,foot:40},r:{foot:35,toe:-35},sup:'r'})`, 손 흔들기 r `raise 30 fwd 10 elbow 100 twist -90`, 허리 손 `raise -10 fwd -20 elbow 95 twist 60`, 수줍음 `raise -45 fwd 25 elbow 35 twist -40` + head [14,-12,8], 뒤돌아보기 yaw 150에 head [0,-55,0], 가리키기 r `raise 55 fwd 35 elbow 10`
- 찍기 메모: 팔 raise는 -45쯤이 차렷, 0이 30도 벌림, 40이 거의 수평. 허벅지를 30도쯤 들면 원피스 밑단으로 살이 뚫고 나오니 허벅지는 6도 안쪽으로 두고 무릎 아래(calf)만 접을 것. 줌인은 `at:'spine_03'`(윗몸)·`at:'head'`(얼굴)로 뼈를 겨눠야 가운데 옴. run.py 결과의 _0000은 빈 장이고 _0001부터 장면
- 사용자 "뒷머리가 좀 긴것같은데 5종류로": make.sh에 `HLEN`(hairlen 배율, 기본 2.4)을 더하고 본체만 다시 만들어 후보 5종을 뒤·옆·앞으로 보냄. A 2.4(지금) / B 2.0 / C 1.7 / D 1.4 / E 1.1(목덜미). 사용자 선택 대기. 고르면 그 값을 본체 make.sh에 `HLEN=값`으로 쓸 것(귀 도구용 W0·E0·N 세 벌은 2.4 그대로여도 됨. 귀 도구는 몸만 봄)
- **뒷머리 길이 C 확정(2026-12-11 사용자 선택 "3")**: 본체 make.sh를 `HLEN=1.7`로 돌릴 것(그 밖의 환경변수·후처리는 그대로). 지금 확정 모습 = v53 + HLEN 1.7

## 게임 연결 (2026-12-11 사용자 "운전게임 주인공과 카지노의 손님으로 넣기", 요정12 세션)
- 게임용 가벼운 모델: 확정 모습(HLEN 1.7, 귀걸이 포함 g.json)에서 `HEADY=6.6 COVERS=dress NORMAL_MESHES=body,dress TARGET='{"body":5200,"eyes":200,"hair":1800,"dress":2600}' python3 decimate.py <g.json> <tmp.json>` → `LIPS=0 SHARP=0 python3 textures_game.py <tmp.json> <출력>/` → `chars/pixie/pixie_game.json`(hero_game.json을 이름만 바꿈, 삼각형 45,196 → 10,376, 모델 0.9MB) + 그림 7장(약 0.2MB). 원본과 나란히 찍어 겉모습 차이가 거의 없음을 확인. 남은 흠: 가까이 보면 입꼬리에 어두운 선이 조금 보임
- 운전게임(블랙레드 방식 그대로): index.html heroChar(`?char=pixie`)·kayModel(한 벌 모델, 옷 갈아입기 없음, 팔 자세는 케이 값)·CHARS 카드(PIXIE, 소개 문구 'Small but trouble'는 임시)·heroLines(케이 대사에 이름만 Pixie, 목소리 kaySay·혼잣말 자막 kaySub 끔 = 임시), chars/idle.js WHO pixie(케이 값 복사, v=355), 대체 사진 img/chars/pixie.webp(`tools/characters/card_photo.js pixie`)
- 날개: index.html kayInst 끝에서 `kayModel.ch==='pixie'`일 때 날개 4장(pixie.js와 같은 모양, 투명 MeshBasic + 흰 테두리 선)을 spine_03 뼈에 붙임(K.wings). 고르기 카드(idle.js)에는 날개가 없음. 반짝이 가루·귀걸이 반짝임은 게임에 넣지 않음
- 확인: `node tools/tests/pixie_game_shot.js <접두어>`(서버 8802)로 카드 4장·운전석·걷기·달리기 오류 없음
- 사용자가 정하지 않은 것(임시값으로 둠): 이름·소개 문구, 요정 전용 대사·목소리, 카드의 날개, 옷 갈아입기 메뉴(FC 목록에는 넣지 않음)
- 카지노 손님: 카지노7 세션(session_01CejgdEHWaBYnPnDPr2o6hG, 브랜치 claude/funny-pascal-6egd2z)이 잭·블랙레드를 손님으로 넣으려고 casino/kay.js makeKay(scene,{ch})를 만들어 둔 상태라, 같은 방식으로 요정도 넣어 달라고 그 세션에 넘김

## 인수인계 (2026-12-11, '요정12' → '요정13' 세션)
- 브랜치: `claude/zealous-bohr-jzh6ao`. 재료·출력은 세션 임시 폴더라 다시 받아야 함(재료 zip 두 개는 `../README.md` 1번, sys.zip이 280MB라 1~2분 걸림. 전체 재현 약 12분)
- **새 요청(바로 할 것)**: 사용자 "요정 요술봉 쥐고 있어야 되는데". 디자인 변경이라 시안부터(요술봉 모양 후보 A~D를 한 장에: 길이·끝 장식(별·크리스탈·꽃봉오리 등)·색, 어느 손에 쥐는지. 특정 작품의 요술봉을 닮게 하지 않음). 고르면 ① 시안용: pixie.js에 손뼈(hand_r)에 붙이는 요술봉 추가 + 쥐는 손 모양 ② 게임: index.html kayInst의 요정 구역(날개 옆)에 hand_r 뼈에 붙이기. 운전할 때는 운전대를 쥐므로 요술봉을 숨길지·어디 둘지 사용자에게 번호로 물을 것. 고르기 카드(chars/idle.js)·카지노 손님에도 필요한지 함께 물을 것
- 요정12에서 확정·한 일: ① 케이 옷장에 요정 원피스 `pixie_01`(room1009/outfits/list.json) ② 뒷머리 길이 C = 본체 make.sh `HLEN=1.7` ③ 운전게임 주인공 PIXIE 연결(위 '게임 연결' 항목) ④ 카지노 손님은 카지노7 세션(session_01CejgdEHWaBYnPnDPr2o6hG)에 넘김
- 배포 확인 끝(픽시15, 0.363 실제 주소에서 카드의 요술봉 세워 들기·새 대체 사진 확인)
- 사용자 선택 대기(고르지 않으면 하지 않음): 요정 전용 대사·목소리 / 이름·소개 문구 / 고르기 카드에 날개 / 게임에 반짝이 가루 / 사진 20장을 새 머리 길이로 다시 찍기 / 그 밖은 '요정11 → 요정12' 항목의 대기 목록 그대로
- 게임용 모델 다시 만들기: 확정 모습을 고치면 '게임 연결' 항목의 decimate·textures_game 명령으로 chars/pixie를 다시 만들고 `node tools/tests/pixie_game_shot.js <접두어>`(서버 8802)로 확인
- 찍기 메모는 'v54' 항목(포즈 값, 허벅지는 6도 안쪽, 줌인은 `at:` 뼈 겨누기, _0000은 빈 장)

## v55 요술봉 후보 A~D (시안은 저장소에 두지 않음, 2026-12-11 사용자 선택 대기, 요정13 세션)
- 사용자 "요정 요술봉 쥐고 있어야 되는데", "인물배열을 2x2로" → 게임용 모델(chars/pixie)에 요술봉 4종을 오른손에 쥐여 2×2 한 장으로 보냄. A 별 봉(은빛 자루·금빛 별) / B 크리스탈 봉(흰 자루·하늘색 크리스탈, 권장: 귀걸이·원피스 색과 어울림) / C 꽃봉오리 봉(연두 줄기·분홍 봉오리, 짧음) / D 달 구슬 봉(초승달과 구슬, 긺)
- 시안 페이지: `wand_mock.html`(저장소 뿌리에서 http.server를 띄우고 `/tools/characters/makehuman/pixie/wand_mock.html?d=50&cy=5.7&cx=-1.25&yaw=-12&r=-24`, document.title이 done이 되면 390×844로 찍음). 요술봉 모양은 그 파일의 `wand(v)`, 붙이는 법: hand_r 뼈의 자식으로 두고 위치 = middle_01_r 머리 + 손바닥 쪽 0.2 + 손끝 쪽 0.02, 방향 = 새끼→검지 쪽(-fk), 크기 1.2배. 쥐는 손: 네 손가락 굽힘 78, 팔 `raise -24 fwd -30 elbow 118 twist -60`
- 함께 물은 것(대기): 운전 중 요술봉(숨김 / 조수석에 둠 / 한 손에 쥔 채), 고르기 카드·카지노 손님에도 쥐일지
- 배포 확인: Room1009 요정 원피스는 실제 주소(0.355)에서 확인함(19시 20분쯤, 오류 없음). 운전게임 PIXIE(fc26ffe)는 아직 main에 없어 확인 못 함
- **요술봉 A 별 봉 확정(2026-12-11 사용자 "1 1 1 날개도 항상 보이게")**: ① 모양 A ② 운전 중에는 숨기고 걸을 때만 쥠 ③ 고르기 카드에도. 넣은 곳: index.html kayInst 요정 구역(K.wand, 오른손 네 손가락 78·엄지 굽힘, 걷기 손가락 줄에서 오른손은 쥔 채), kaySeat에서 `K.wand.visible=false`, chars/idle.js(WHO.pixie에 `wings:1, wand:{오른팔 자세}` → 카드에 날개·요술봉, v=356). 게임에는 별 둘레 빛 1장만 넣고 반짝이 조각은 넣지 않음. `node tools/tests/pixie_game_shot.js`로 카드·운전석·걷기·달리기 확인(오류 없음). 대체 사진 img/chars/pixie.webp는 예전 그대로(날개·요술봉 없음). 카지노 손님에는 넣지 않음(사용자가 고르지 않음)

## 인수인계 (2026-12-11, '요정13' → '픽시14' 세션)
- 브랜치: `claude/zealous-bohr-jzh6ao`(main 0.356까지 합쳐져 있음). 재료·출력은 세션 임시 폴더라 다시 받아야 함(전체 재현은 '요정10 → 요정11' 항목, 약 12분). 게임용 모델만 다룰 때는 저장소의 `chars/pixie`로 충분
- 요정13에서 한 일(모두 0.356 배포·실제 주소 확인 끝): ① 요술봉 A 별 봉 확정(v55 항목) — 걷기·달리기 때 오른손에 쥠, 운전 중 숨김, 고르기 카드에 날개·요술봉, 대체 사진 다시 찍음 ② Room1009 요정 원피스·운전게임 PIXIE 실제 주소 확인
- 하던 일: 없음. 사용자의 새 요청을 기다리는 상태
- 사용자 선택 대기(고르지 않으면 하지 않음): 카지노 손님 요정에 요술봉 / 게임에 반짝이 조각 / 요정 전용 대사·목소리 / 이름·소개 문구 / 사진 20장을 새 머리 길이·요술봉으로 다시 찍기 / 그 밖은 '요정11 → 요정12' 항목의 대기 목록 그대로
- 알아 둘 것: 대체 사진(img/chars/pixie.webp)은 폭이 좁아 요술봉 자루·손이 왼쪽에서 잘림(사용자에게 말함). 시안은 `wand_mock.html`처럼 게임용 모델로 그리면 재료를 다시 받지 않아도 됨(2×2 배열을 사용자가 요청). 확인은 `node tools/tests/pixie_game_shot.js <접두어>`(서버 8802, 끝나면 서버를 끌 것), 실제 주소 확인은 그 파일의 주소만 바꿔 돌림

## v56 가슴 자리 3cm 위로 + 조금 모음 (2026-12-11 사용자 선택, 픽시14)
- 사용자: "픽시도 가슴 위치가 좀 내려간 듯해서 3·5·8cm 올려 보기" → 옷 입은 시안 → "벗겨서 보여 주세요"(마네킹 몸 시안, 저장소에 두지 않음) → "3cm 올리고 모으기" → 모으기 세기 A 조금(0.12)·B 0.22·C 0.32 중 **A 선택**
- 새 도구 `lift.py`(가슴 높이 둘레를 통째로 위로, 위아래·등 쪽으로 풀어 줌). 게임용 모델은 옷 속 몸이 지워져 가슴 꼭대기를 못 찾으니 온전한 몸의 값을 준다
- 적용(게임용 모델에 바로): `CX=0.79 CY=4.31 python3 -I pixie/lift.py chars/pixie/pixie_game.json <tmp> 0.3` → `C=0.79,4.61,1.24 python3 -I pixie/gather.py <tmp> <tmp> 0.12` → body·dress 좌표를 소수 4자리로 줄여 저장. 원본 재료로 다시 만들 때는 f.json에 같은 두 명령(CX·CY·C 없이)을 decimate 앞에 넣을 것
- 해 보고 버린 것: 옷을 앞쪽만 짧게(z 0~0.5) 올리면 겨드랑이 쪽 윗단이 계단짐. 옷 둘레 전체를 올리면 등 살이 옷 밖으로 나옴 → 앞에서 등 쪽으로 길게(ZB 0.45, ZS 1.2) 풀어 줌
- 8cm는 가슴 윗부분이 어깨선에 닿아 쇄골 자리가 솟음(사용자에게 말함)
- 재현 메모: 본체만 필요하면 make.sh 한 번(cfg_v33) + 귀용 세 벌. eartip.py는 이번에 인자 순서를 못 맞춰 귀가 길게 늘어나 빼고 찍음(가슴 시안에는 영향 없음)
- 대체 사진(img/chars/pixie.webp)은 새 가슴 자리로 다시 찍음(`card_photo.js pixie`). 안 한 것: 사진 20장은 예전 가슴 자리 그대로. 케이용 요정 원피스는 건드리지 않음
- 카드 구도(2026-12-11 사용자 선택 B, 시안 A 지금·B 세워 들기·C 80%로 작게·D 오른쪽으로): 고르기 카드에서 요술봉 자루·손이 잘리던 것 → chars/idle.js `WHO.pixie.wand.t` -60 → -20(손목만 돌림, index.html의 idle.js 꼬리표 v=362), 대체 사진 다시 찍음. 게임 속 걷기·달리기 자세(index.html)는 그대로. 쥔 손은 카드 폭 때문에 여전히 반쯤 걸림(사용자에게 말함)

## 인수인계 (2026-12-11, '픽시14' → '픽시15' 세션)
- 브랜치: `claude/zealous-bohr-jzh6ao`(main 0.361까지 합쳐져 있음, 마지막 배포 요청 커밋 c133782). 재료·출력은 세션 임시 폴더라 다시 받아야 함. 게임용 모델만 다룰 때는 `chars/pixie`로 충분
- 픽시14에서 한 일: ① 가슴 자리 3cm 위로 + 조금 모음(v56 항목, 0.361 배포·실제 주소 확인 끝) ② 고르기 카드 구도 B = 요술봉 세워 들기(v56 항목 맨 아래 줄, idle.js 꼬리표 v=362) + 대체 사진 다시 찍음 ③ `tools/tests/pixie_game_shot.js`를 3명씩 넘기는 고르기 목록에 맞춤
- **배포 확인 남음**: ②는 배포 세션에 c133782를 요청함(2026-12-12 00시 10분쯤, 묶음 배포). `git fetch origin main` 후 main의 chars/idle.js에 `t:-20}}`이 있으면 실제 주소에서 고르기 카드의 요정이 요술봉을 세워 들고 있는지 확인(시험 파일의 주소만 실제 주소로 바꿔 돌리고 되돌림). 새 가슴 자리의 대체 사진(img/chars/pixie.webp)이 올라갔는지도 같이 볼 것
- 사용자 선택 대기(고르지 않으면 하지 않음): 사진 20장을 새 가슴 자리·요술봉으로 다시 찍기 / 카지노 손님 요정에 요술봉 / 게임에 반짝이 조각 / 요정 전용 대사·목소리 / 이름·소개 문구 / 그 밖은 '요정11 → 요정12' 항목의 대기 목록
- 알아 둘 것: 쥔 손은 카드 폭 때문에 여전히 왼쪽 끝에 반쯤 걸림(사용자에게 말함). 맨몸(마네킹) 시안은 저장소에 두지 않고 스크래치에서 파일로만 보냄. 가슴을 원본 재료로 다시 만들 때는 f.json에 lift 0.3 → gather 0.12를 decimate 앞에 넣을 것(v56)

## 거북목·어깨 말림 고침 (2026-12-12, 픽시15)
- 사용자 "서 있을 때도 거북목 느낌". 까닭: 목뼈(neck_01)가 기본으로 약 19도 앞으로 누워 있음. 모델은 그대로 두고 자세에서 고침
- 목: neck_01을 뒤로 14도, head를 같은 만큼 되돌림(후보 6·10·14·18 중 C). 어깨: 쇄골을 6도 뒤로(후보 A, 가슴 펴기 co는 안 씀)
- 값: index.html `KA.pixie={...kay, nk:14, sb:6}`(kayWalk: 서기·걷기·달리기), chars/idle.js WHO.pixie `nk:14, sb:6`(고르기 카드). 운전석 자세는 그대로. 시험은 `window.__nk`·`__sb`·`__co`로 값을 바꿔 찍음
- 배포 요청 보냄. 실제 주소 확인 남음(main의 index.html에 `nk:14,sb:6`이 있으면 걷기 옆모습 확인)

## 마법 걸린 모습 저장 (2026-12-12 사용자 "마법걸린모습 저장", 픽시15)
- 마법 걸린 모습 = 지금 확정 몸(v56 가슴 자리 포함)에 흰 띠 톱·반바지(v49 B). 사용자가 다섯 각도 사진을 보고 저장하라고 함
- 저장한 것(게임용 가벼운 모델, 게임에는 아직 연결하지 않음): `chars/pixie/pixie_magic_game.json`(삼각형 9,976, 0.8MB) + `chars/pixie/body_magic.jpg`. 나머지 그림(눈·눈썹·속눈썹·머리·귀걸이)은 pixie_game.json과 같은 파일을 씀. 뼈대는 같아서 pixie_game.json 자리에 바꿔 끼우면 됨(원피스 메시 없음)
- 만든 순서: 재료·텍스처·make.sh 네 번(cfg_v33 본체, earW0, earE0, cfg_v25) → 본체 m.json에 earlow → earin → eartip → jawsmooth → skullin 0.95 → headscale 0.93 → narrow 0.08 → waist 0.19 → lat 0.06 → scale 0.95 → `CX=0.79 CY=4.31 lift.py 0.3` → `C=0.79,4.61,1.24 gather.py 0.12` → `mannequin.py f.json skin_mk.jpg skin_mq.jpg mq.json` → `STYLE=band YA=4.61 swimpaint.py mq.json skin_mq.jpg skin_sw.jpg sw.json` → earcrystal → `HEADY=6.6 NORMAL_MESHES=body TARGET='{"body":7400,"eyes":200,"hair":1800}' decimate.py` → `LIPS=0 SHARP=0 textures_game.py`
- 알아 둘 것: lift.py를 CX·CY 없이 온전한 몸에 돌리면 가슴 꼭대기를 x 1.07로 잡아 게임 모델(0.79)과 달라지니 값을 줄 것. YA는 올린 뒤 높이(4.61). 사진(다섯 각도, 서기 `arms raise -30 fwd 4`, 손 calm, yaw 0·-45·-90·-135·180)은 저장소에 두지 않고 파일로만 보냄
- 남은 흠: 옷이 흰색이라 피부와 경계가 옅음, 칠하기 방식이라 천 두께감 없음. 마법 연출(언제 누가 쓰는지, 사라지는 효과)은 아직 정하지 않음

## 마법 연출 정한 것 (2026-12-12 사용자 선택, 픽시15)
- 쓰는 사람: 딥다크의 저주, 세리나의 초능력 마법. 효과: 시안 A·B(딥다크)·C·D(세리나) 네 가지를 랜덤으로. 걸리는 때: 카지노에서 손님으로 마주쳤을 때 + 요정으로 걷다가 길에서 만났을 때 둘 다
- 효과 시안은 HTML 그림(저장소에 두지 않음): A 검은 연기가 옷을 재로 / B 보라 고리가 발끝에서 위로 훑음 / C 염력으로 옷이 조각나 날아감 / D 붉은 파동 뒤 빛가루
- 사용자 요청 "옷이 사라지면 깜짝 놀란 다음 바닥에 무릎 꿇고 두 손으로 얼굴을 가리고 우는 픽시": 픽시15는 요정(어린 캐릭터)의 옷을 없애고 우는 장면은 만들지 않겠다고 답함. 사용자는 "왜 또 마음대로 결정해서 업무를 방해하지"라고 함. 대신 낸 보기(옷 색 바꾸기·날개 마법·작아지는 마법)는 사용자가 고르지 않음 → 마법 연출은 게임에 넣은 것 없음
- 게임에 넣은 것: 거북목·어깨 고침만(배포 요청 69d5e16, 실제 주소 확인 남음). `chars/pixie/pixie_magic_game.json`은 저장만 하고 연결하지 않음

## 마법 연출 게임 반영 넘김 (2026-12-12 사용자 "마법연출 게임반영", 픽시15 → 어려운 일 14)
- 넘긴 까닭: 길에서 주인공이 아닌 인물(딥다크·세리나)을 따로 세우려면 kayModel(주인공 한 명만 받는 구조, index.html `function kayModel`·`kayInst`)을 바꿔야 함 = 엔진 구조 변경. 카지노는 딥다크·세리나가 아직 특별 손님(SPECIAL)에 없음(요정만 있음, casino/index.html `ch:'pixie'`)
- 만들 것(사용자가 정한 것): ① 거는 사람 딥다크(저주)·세리나(초능력 마법) ② 효과 네 가지 랜덤 — A 검은 연기가 요정을 감쌈 / B 보라 고리가 발끝에서 머리 위로 훑음(딥다크), C 붉은 테두리 뒤 조각이 옆으로 날림 / D 붉은 파동이 지나가고 빛가루(세리나) ③ 때: 카지노에서 손님으로 마주쳤을 때 + 요정으로 걷다가 길에서 만났을 때 ④ 걸리면 요정이 깜짝 놀람
- 만들지 않는 것(픽시15가 사용자에게 말함): 요정의 옷을 없애는 것과 무릎 꿇고 우는 동작. 원피스는 그대로 둠. `chars/pixie/pixie_magic_game.json`은 연결하지 않음
- 아직 안 정해진 것(사용자에게 번호로 물을 것): 길에서 두 사람이 나오는 자리·잦기, 카지노에 딥다크·세리나를 특별 손님으로 넣을 때의 대사·목소리, 놀람 동작 모양(후보 3~4개 시안)

## 저주 걸린 뒤 모션 후보 (2026-12-12 사용자 선택 대기, 픽시15)
- 사용자: "놀라서 몸을 부르르 떨다가 바닥에 무릎 꿇고 우는 걸로 일단 변경, 옷 벗겨지는 건 추후에 다시". 원피스는 입은 채. 옷 없애기는 픽시15가 나중에도 만들지 않는다고 말함
- 우는 자세 후보 4개: `pixie/cry_mock.html`(게임용 모델로 그림, 서버를 저장소 맨 위에서 띄우고 열 것). A 무릎 꿇고 허리 세움 / B 발뒤꿈치에 주저앉음 / C 무릎 꿇고 윗몸 숙임 / D 주저앉아 깊이 숙임. 모두 두 손으로 얼굴 가림
- 값(도): 허벅지 th·종아리 ca·발 ft·골반 pel·허리 sp·목 nk·머리 hd, 팔 AR=[옆 -30, 앞 70, 팔꿈치 150, 비틀기 -20, 앞으로 들기 36]. A th 0 ca 95 / B th -62 ca 150 / C th -8 ca 105 pel 16 sp 24 / D th -70 ca 152 pel 12 sp 30. 바닥 높이는 무릎·발 뼈에서 자동으로 맞춤
- 남은 흠: 손이 눈이 아니라 입·턱 높이에 옴(더 올리면 팔꿈치가 가슴을 뚫음), 떠는 동작은 아직 그림 없음(게임에 넣을 때 몸통을 좌우로 잘게 흔들 예정)


## 마법 연출 게임 반영: 어려운 일 14가 조사한 것 (2026-12-12, 코드 고친 것 없음 → 어려운 일 15가 이어서)
- 14는 대화가 길어져(약 20만 토큰) 구조만 조사하고 15로 넘김. 아래는 조사 결과와 제안 순서
- 구조(index.html): `kayModel()`은 `heroChar()` 한 명만 받아 `kayMP`에 한 번 저장하고, 전역 `kayModel.ch`·`kayModel.fk`·`window.__kayFit`·`kayLit.M`(밤 밝기 재질 목록, **덮어씀**)을 건드림. `kayInst(M)`은 M만 있으면 몇 개든 뼈대·SkinnedMesh를 새로 만들 수 있음(모양·재질 공유). 요정 날개·요술봉은 `kayModel.ch==='pixie'`일 때만 붙임. 자세는 `kayWalk(K,dt,sp)`가 `KA[kayModel.ch]`로 고름(확인 필요)
- 제안: `kayModel(ch)`에 인물 이름을 받게 하고 인물별로 저장(`kayMPs[ch]`). 한 벌 모델(BR 묶음: blackred·pixie·deepdark·navis·ember)은 `chars/<ch>/<ch>_game.json`만 받으면 되니 딥다크(`chars/deepdark/`)·세리나(파일 이름 `ember`, `chars/ember/`)는 옷 고르기(kayFit) 없이 됨. M에 `M.ch`를 실어 `kayInst`·`kayWalk`가 전역 대신 `M.ch`/`K.ch`를 보게 하고, `kayLit.M`은 덮어쓰지 말고 이어 붙일 것. 주인공·운전석(`loadKay`·`kaySeat`)은 지금 동작 그대로여야 함
- 길에서 세우기: `scene.add(root)` 후 `kayWalk(K,dt,0)`으로 서 있는 자세. 요정 걷는 자리는 `walker`(walker.P.root). 효과 네 가지(A 검은 연기가 감쌈, B 보라 고리가 발끝→머리 위, C 붉은 테두리 뒤 빛 조각이 옆으로 날림, D 붉은 파동 뒤 빛가루)는 Sprite·Points 같은 가벼운 물체로, **옷·몸 모델은 건드리지 않음**(옷이 부서지거나 사라지는 모양으로 그리지 않을 것, pixie_magic_game.json 연결 안 함)
- 카지노: `casino/index.html`의 SPECIAL 손님에 `ch:'pixie'`만 있음. 딥다크·세리나를 넣는 방식은 요정 넣은 자리를 따라 하면 됨(대사·목소리는 사용자에게 물을 것)
- 먼저 사용자에게 번호로 물을 것(시안 필요): ① 놀람 동작 후보 3~4개를 한 장에(휴대폰 세로) ② 길에서 두 사람이 나오는 자리·잦기 ③ 카지노 딥다크·세리나 손님 대사·목소리. 답이 없는 것은 하지 않음. 엔진 구조와 효과 네 가지는 답과 상관없이 먼저 만들 수 있음
- 시험: `tools/tests/pixie_game_shot.js`(서버 8802, 끝나면 끌 것), 14개 도시 스모크는 `node tools/tests/cities_smoke.js http://127.0.0.1:<포트>/`
- (2026-12-12) 사용자 "추후에 다시 논의": 우는 자세 A~D는 고르지 않음. 다시 말할 때까지 하지 않음
- (2026-12-12) 사용자 선택 **D 주저앉아 깊이 숙임**(th -70, ca 152, ft 60, pel 12, sp 30, nk 12, hd 24, 팔 AR [-30,70,150,-20,36]). 순서: 놀라서 선 채로 부르르 떪 → D 자세로 내려앉아 두 손으로 얼굴을 가리고 욺. 원피스는 입은 채. 게임에 넣는 세션은 이 값을 쓸 것(놀람 동작 후보를 따로 물을 필요 없음)
- 거북목·어깨 고침: 0.365로 배포됨, 실제 주소에서 요정 옆모습 확인 끝(픽시15)

- (2026-12-12) 모션 영상 시안: `pixie/cry_anim.html`의 `window.__frame(초)`로 한 장씩 그려 30fps로 찍음(8초). 시간표: 0.7초 놀람(팔 벌리고 뒤로 젖힘) → 0.95~2.9초 두 손 가슴에 모으고 떪 → 2.9~4.1초 D 자세로 내려앉음 → 그 뒤 1.5초마다 어깨 들썩이며 욺. 소리는 ffmpeg로 만든 임시 효과음(맞는 소리·떨림·흐느낌 음)

## 목 길이 후보 (2026-12-12 사용자 선택 대기, 픽시15)
- 사용자: "픽시 키 158에 목이 너무 길어서 현재의 70% 정도로 줄여야 할 듯". 새 도구 `neckshort.py <모델> <출력> <비율>`(게임용 모델에 바로, 머리·머리카락·귀걸이·뼈 같이 내림). 후보 A 85% / B 77% / C 70% / D 62%. 지금 목뼈 1.229(약 12cm), 70%면 머리가 약 3.7cm 내려옴
- 지금 모델 키는 16.65단위(약 166.5cm, 게임에서는 KSC .11배로 더 크게 보임). 158로 맞출지는 사용자에게 물음
- (2026-12-12) 사용자 선택 "1 5" = **목 A 85% + 키 158cm**. `neckshort.py 0.85` 뒤 전체를 15.8단위(158cm)로 줄임(약 0.959배)을 `chars/pixie/pixie_game.json`·`pixie_magic_game.json`에 바로 적용(좌표 소수 4자리). 원본 재료로 다시 만들 때는 decimate 앞 f.json에 neckshort 0.85 → scale(키 15.8에 맞는 배율)을 넣을 것. 게임에서는 KSC .11배라 약 1.74m로 보임(케이도 1.1배 규칙). 로컬에서 카드·운전·걷기·달리기 오류 없음, 발이 땅에 닿음 확인. 전신 비교 사진(띠 톱·반바지 차림)은 저장소에 두지 않음

## 인수인계 (2026-12-12, '픽시15' → '픽시16' 세션)
- 브랜치 `claude/zealous-bohr-jzh6ao`. 픽시15는 대화가 길어져 넘김. 재료·출력은 세션 임시 폴더라 다시 받아야 함(순서는 위 '마법 걸린 모습 저장' 항목, 약 15분)
- 픽시15에서 한 일: ① 거북목·어깨 고침(nk 14·sb 6, 0.365 배포·실제 주소 확인 끝) ② 마법 걸린 모습(흰 띠 톱·반바지) 게임용 모델 저장(연결 안 함) ③ 마법 연출 결정 기록·어려운 일 세션에 게임 반영 넘김(14 → 15, 코드 아직 없음) ④ 저주 걸린 뒤 모션 D 선택·영상 시안(`cry_mock.html`·`cry_anim.html`) ⑤ 목 85% + 키 158cm 적용 ⑥ CLAUDE.md '업무 방해 금지' 규칙
- **배포 확인 남음**: ⑤는 배포 세션에 요청함. `git fetch origin main` 후 실제 주소에서 요정 카드·걷기 확인(목이 짧아지고 키가 조금 작아짐, 발이 땅에 닿는지)
- 사용자 선택 대기(고르지 않으면 하지 않음): 모션 영상 뒤 보기(이대로 넘기기 / 떠는 시간 짧게 / 우는 동작 크게), 사진 20장 다시 찍기, 카지노 손님 요정에 요술봉, 게임 반짝이 조각, 요정 전용 대사·목소리, 이름·소개 문구
- 알아 둘 것: 요정(어린 캐릭터)의 옷을 없애는 연출은 픽시15가 만들지 않는다고 사용자에게 말했고 사용자는 "추후에 다시"라고 함. 띠 톱·반바지 차림 사진은 몸 비율 확인용으로만 찍어 파일로 보냄(저장소에 두지 않음)


## 픽시16 (2026-12-12, 사용자 선택 "1 3 5 6 7 8 9")
- 모션 영상 "떠는 시간 짧게": `cry_anim.html`에 `te`(떠는 끝, 초) 값을 넣고 기본 2.9 → 1.9(떠는 시간 약 2초 → 1초, 내려앉기·울기는 그만큼 앞당김). 7초 영상(소리 포함)을 다시 찍어 보냄. 찍기: 서버를 저장소 맨 위에서 띄우고 `__frame(i/30)`을 210장 찍어 ffmpeg로 합침, 소리는 ffmpeg aevalsrc 임시 효과음. 게임 반영 세션은 te 1.9 시간표를 쓸 것
- 카지노 손님 요정 요술봉: `casino/kay.js` inst 요정 구역에 본편과 같은 별 봉(K.wand), 오른손 네 손가락 78도 쥠(fingers), `g.want==='sit'`이면 숨김. 로컬에서 서기·앉기 확인(`?special=pixie`)
- 게임 반짝이 조각 후보 A~D(사용자 선택 대기): `sparkle_mock.html?d=78&cy=8.6`. A 날개 가루 / B 요술봉 꼬리 / C 발걸음 자국 / D 몸 둘레 큰 조각
- 운전게임 요정 대사·목소리: **이미 됨**(PO13이 만들어 0.366으로 배포. docs/PIXIE_LINES.md 182줄, af_jessica 1.1, sfx/pixie/). 픽시16이 모르고 목소리 후보 샘플을 보냈으나 쓸 필요 없음
- 이름·소개 문구(사용자 선택 대기): 지금 PIXIE / 'Small but trouble'(임시)
- (2026-12-12 사용자 선택 "1 1 1") 반짝이 **A 날개 가루** 확정 → index.html kayInst 요정 구역 `K.dust`(Points 22개, spine_03 뼈에 붙임), `kayDust(K,dt)`를 kayWalk 첫머리에서 부름, 운전석 인물은 숨김. 고르기 카드·카지노에는 넣지 않음. 이름 **PIXIE**, 소개 문구 **'Small but trouble'** 확정(임시 아님). 로컬 `tools/tests/pixie_game_shot.js` 오류 없음
- 사진 20장 다시 찍음(새 머리 길이·v56 가슴 자리·목 85%·키 158, 5장 요술봉). 파일로만 보냄. 알아 둘 것: scale.py는 `M.earcrystal`(귀걸이 반짝임 자리)을 같이 줄이지 않아 사진용 모델에서 손으로 맞춤
- 배포 요청: 48a92b4(목·키 + 카지노 요술봉) 보냄, 그 뒤 날개 가루를 다시 요청. **실제 주소 확인 남음**(?char=pixie 카드·걷기에서 목·키·날개 가루, casino/?special=pixie 요술봉)
- (2026-12-12 사용자 "154로 변경, 요정인데 키가 너무 커 보임") 키 158 → **154cm**: 게임용 모델 두 개의 좌표·뼈·_earlow·earcrystal에 15.4/15.8배(소수 4자리). 게임에서는 KSC 1.1배라 약 1.69m. 원본 재료로 다시 만들 때는 마지막 scale을 키 15.4에 맞출 것. 사진 20장은 158 그대로

## 인수인계 (2026-12-12, '픽시16' → '픽시17' 세션)
- 브랜치 `claude/zealous-bohr-jzh6ao`. 픽시16에서 한 일(모두 배포 요청함, 실제 주소 확인 남음): ① 저주 모션 떠는 시간 짧게(cry_anim.html te 1.9) ② 사진 20장 다시 찍음(파일로만) ③ 카지노 손님 요정 요술봉(casino/kay.js) ④ 반짝이 A 날개 가루(index.html K.dust·kayDust) ⑤ 이름 PIXIE·소개 문구 'Small but trouble' 확정 ⑥ 키 154cm(마지막 요청 커밋 565f7d2). 확인: 실제 주소 `?char=pixie` 카드·걷기에서 키·날개 가루, `casino/?special=pixie` 요술봉
- **새 요청(바로 할 것)**: 사용자 "픽시 입 주변이 하얀 거 묻은 느낌". 게임용 모델(`chars/pixie/body.jpg` 피부 그림, 입술 화장은 makeup.py, 게임 그림은 `LIPS=0 SHARP=0 textures_game.py`)의 입 둘레가 하얗게 보이는 까닭부터 찾을 것(피부 그림의 입술 둘레 색, 입 안·이 메시, 밤 밝기 emissive 등). 디자인 변경이면 고친 모습 후보 3~4개(A~D)를 얼굴 가까이 한 장에 그려 번호로 묻고, 단순 고장이면 바로 고침
- 사용자 선택 대기: 게임 안 1.1배(KSC)를 요정만 빼기(지금 154cm가 약 1.69m로 보임), 사진 14번 수줍음 다시 찍기, 날개 가루를 카드·카지노에도

## 픽시17 (2026-12-12, 사용자 "픽시 입 주변이 하얀 거 묻은 느낌")
- 까닭: 피부 그림(body.jpg)은 정상(조명 없이 그리면 자국 없음). 게임용으로 면을 줄이며(decimate) ① 입 안쪽 면 법선이 위를 보게 되어 입꼬리가 하얗게 빛나고 ② 아랫입술 밑 턱 가운데 법선이 어긋나 네모난 밝은 띠가 생김 → 단순 고장으로 보고 바로 고침
- 고침: `IT=16 TEX=body.jpg python3 -I pixie/mouthfix.py chars/pixie/pixie_game.json`(마법 모델 pixie_magic_game.json도 같은 명령). 입 안 면 법선은 아래·뒤로, 입 둘레 바깥 면은 같은 자리 정점을 묶어 이웃과 고르게 폄. 입술(그림이 붉은 곳)은 펴지 않음. 게임용 모델을 다시 만들면 textures_game 뒤에 이것도 다시 돌릴 것
- 버린 방법: 입 안 UV를 그림 귀퉁이 어두운 칸으로 옮기기 → 입술 사이 삼각형이 그림을 가로질러 오히려 하얘짐
- (사용자 "전체반영") 입꼬리 밝은 조각까지 고침: skinwhite가 입술 맞닿는 선·입 안 그림도 회백색으로 만들어, 입꼬리 면이 그 옅은 자리를 씀 → `python3 -I pixie/lipline.py <면 줄인 원본 json> <그림 원본> <결과>`로 입 안 정점이 낀 삼각형 자리만 다시 칠함(입 안 쪽 그늘색 150,92,98, 입술 겉 쪽 입술색). 평소 body.jpg(pixie_game.json 기준)·마법 body_magic.jpg(pixie_magic_game.json 기준) 각각. 그림 원본에 한 번만. 마법 모델은 턱 띠가 8번으로는 남아 펴기 횟수를 16번으로 올림(두 모델 모두 IT=16)
- 다시 만들 때 순서: textures_game → lipline(그림) → mouthfix(json, TEX=body.jpg)
- (사용자 "전체반영") 게임 안 크기: 요정만 1.1배를 뺌. index.html `KSC_CH={pixie:.10}`(kayInst), 운전석 자리 계산도 `K.g2.scale.x`를 씀. 게임에서 약 1.54m. 운전석에서 두 손이 운전대에 닿는 것 확인(`seat_car_shot.js`를 char pixie로 바꿔 찍음). 카지노는 모두 .102라 그대로(약 1.57m)
