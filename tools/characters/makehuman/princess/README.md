# 공주 (새 캐릭터, 2026-12-11 시작, 게임에는 아직 넣지 않음)

- 사용자 선택: 콘셉트 시안 `docs/mockups/princess_char.png` 후보 A(정통 드레스 공주). 이름 LILY·문구는 임시. 실제 공주 캐릭터를 닮게 하지 않음(분홍 드레스+금발은 피하려고 갈색 올림머리)
- 만들기: `python3 make_princess.py <저장소>/room1009/outfits <출력> looks/v1.json` → `<출력>/princess.json`. 사진: `MHDIR=<출력> MODEL=princess.json python3 ../gallery/run.py ../jack/stand_shots.json <접두어>`. 재료 내려받기는 필요 없음(scipy·PIL만)
- 지금은 케이의 게임용 기본 몸(room1009/outfits/base.json)을 빌림 → **얼굴이 케이**. 새 얼굴·몸은 아직 안 만듦
- 드레스: `../outfits/cocktail.py`를 길게 뽑아(NK=3 캡 소매, NK=0 어깨 드러냄) 종 모양으로 부풀리고 큰 주름. 치마는 골반 뼈에만 묶고 속 다리 면은 지움(다리가 치마를 뚫을 일이 없음). 퍼프 소매는 캡 소매를 부풀림
- 장갑은 몸 그림에 흰색 칠, 머리는 케이 단발을 갈색으로 물들이고 둥근 쪽(bun) 추가, 티아라는 얇은 판 한 겹(가까이서 종이 같음)
- 3D 후보 4개 `docs/mockups/princess_3d_v1_4.jpg`(looks/v1~v4.json): 1 분홍 / 2 라벤더·은 티아라 / 3 어깨 드러냄·더 풍성 / 4 종아리 길이 민트(맨발 상태, 구두 없음)
- 남은 일: 사용자 선택 뒤 얼굴 새로 만들기, 티아라 입체, 구두, 운전석에 앉을 때 치마, 게임용 줄이기(지금 삼각형 약 4만), 게임 연결

## 새 얼굴 (2026-12-11, 사용자 "얼굴이 케이 그대로")

- 얼굴 후보 4개 `docs/mockups/princess_face_v1_4.jpg`(맨 위는 케이, 비교용). 값은 `faces/f1~f4.json`(케이 값 hero_v2.json에 덮어쓸 targets): 1 둥글고 앳됨 / 2 갸름·올라간 눈꼬리·높은 광대 / 3 순한 눈매·작은 입 / 4 하트형·큰 눈·도톰한 입술. 눈동자는 갈색, 눈썹은 머리색
- 만드는 순서(재료 필요: MPFB2 zip을 `<재료>/mpfb`, 기본 재료 zip을 `<재료>/sysx`에 풂. 주소는 ../README.md 1번):
  1. `bash make_base_p.sh <재료> <작업>/t0 <작업>/b0 faces/f0.json`(케이 기준), 같은 식으로 t1(f1.json)… → `<작업>/tN/out/f.json`
  2. `python3 face_morph.py <저장소>/room1009/outfits <작업>/t0/out/f.json <작업>/t1/out/f.json <작업>/m1 1.4` → 케이의 완성 몸에 얼굴 모양 차이만 더한 `m1/base.json`(세기 1.4배)
  3. `python3 make_princess.py <작업>/m1 <출력> looks/v1.json`
- make_base_p.sh가 만든 b0·b1의 base.json은 쓰지 않는다: 처음부터 조립하면 케이에게 나중에 한 얼굴 다듬기가 빠져 눈매가 밋밋했다. 그래서 2번 방식(모양 차이만 옮기기)을 씀
- 인종 큰 틀(macrodetails/asian 등)을 바꾸면 몸 비율까지 변해 머리카락·목이 어긋난다 → 얼굴 부위 값만 쓴다
- 한계: 피부·화장 그림은 케이와 같음(모양·눈 색·머리색만 다름)

## 입술 10종 (2026-12-11, 사용자 선택: 얼굴 2번 + "입술 종류 다르게 10종")

- 시안 `docs/mockups/princess_lips_10.jpg`, 값 `faces/lips/l01~l10.json`(2번 얼굴 + 입 값): 1 얇음 / 2 도톰 / 3 아랫입술만 도톰 / 4 윗입술 도톰(하트) / 5 작은 앵두 입 / 6 넓은 입 / 7 입꼬리 올라감 / 8 윗입술 산 또렷 / 9 둥글고 매끈 / 10 앞으로 나온 도톰
- 얼굴만 찍기: `VW=1080 VH=1620 MHDIR=<출력> MODEL=princess.json python3 ../gallery/run.py face_shot.json <접두어>`
- 입술 색은 모두 같음(케이 화장 그림). 모양만 다름

## 헤어스타일 10종 (2026-12-11, 사용자 선택: 입술 4번 윗입술 도톰 = faces/lips/l04.json, "헤어스타일 10종")

- 시안 `docs/mockups/princess_hair_10.jpg`(줄마다 정면·비스듬히·뒤). 모두 CC0, 갈색으로 물들임
  1 Messy Bun(자료 번호 3542) / 2 Brown hair with bun(2477) / 3 Reverse French Braid Bun(1337) / 4 French Braid(1335) / 5 Double Braid(1336) / 6 Four Strand Braid(200) / 7 Southern Belle Ringlets(176) / 8 fhair01(2893) / 9 기본 재료 long01 / 10 기본 재료 ponytail01
- 받기: ../README.md 1번의 assets.json에서 nid로 찾아 obj·mhclo·mhmat·diffuse를 `<재료>/sysx/comm/h<번호>/`에 둔다
- 만들기: `HAIR=comm/h3542 ONLYF=1 bash make_base_p.sh <재료> <작업>/t <작업>/b faces/lips/l04.json` → `python3 hair_swap.py <얼굴 옮긴 몸 m04> <작업>/t/out/f.json <머리 그림> <작업>/h` → `python3 make_princess.py <작업>/h <출력> looks/v1_nobun.json` → 사진 `hair_shot.json`
- looks 값 추가: scalp(머리카락 밑 두피를 머리색으로 칠하는 거리), tiara_on:"skull"(티아라를 머리뼈 모양에 얹음), tiara_off
- 뺀 것: O4saken long01(1471, 가닥이 흩어져 지저분), Princess Irulan Wig(126, 다른 작품 인물 이름)
- 알려진 흠: 두피 칠 가장자리가 계단처럼 각짐(1·6·10번 이마선), 3~5번은 앞머리가 한쪽 눈썹을 덮음, 삼각형 4천~1만(6번 19,214)이라 게임용은 줄여야 함

## 얼굴 폭 4단계 (2026-12-11, 사용자 선택: 머리 2번 = comm/h2477 단정한 올림머리, "얼굴이 넓적하다, 갸름하게")

- 시안 `docs/mockups/princess_slim_4.jpg`(맨 위 NOW = 지금), 값 `faces/slim/s1~s4.json`(l04 + 얼굴 폭): 1 조금 갸름 / 2 갸름 / 3 많이 갸름·뾰족한 턱 / 4 갸름 + 볼살 빼고 조금 길게
- 넓어 보인 까닭: 2번 얼굴의 높은 광대 값(cheek-bones-incr .45), 차이를 1.4배로 키운 것, 올림머리라 얼굴 옆선이 다 드러난 것
- 만들기: `HAIR=comm/h2477 ONLYF=1 bash make_base_p.sh … faces/slim/sN.json` 한 번으로 얼굴(face_morph.py)과 머리(hair_swap.py)를 같이 만든다
- **고침(사용자: "눈코입 그대로고 얼굴만 좁혀야")**: 위 slim/s1~s4(head-scale-horiz)는 눈·코·입까지 좁아져 쓰지 않는다. 대신 `face_narrow.py <기본 몸> <출력> <k 눈높이> <k 턱>`: 이목구비 구역(|x| < 0.56~0.36)은 그대로, 바깥 옆선만 눌러 넣음. 시안 `docs/mockups/princess_slim_4.jpg`를 이 방식으로 다시 그림(기본 몸 = l04 얼굴 + 머리 2477): 1 = 0.2/0.3, 2 = 0.35/0.5, 3 = 0.5/0.65, 4 = 0.2/0.6(광대는 조금, 턱선만 많이)

## 지금까지 정해진 모습 (2026-12-11)

- 얼굴 2번 + 입술 4번(`faces/lips/l04.json`, face_morph 세기 1.4) + 머리 2번(comm/h2477) + 옆선 좁히기 `face_narrow.py … 0.1 0.15`(사용자: "지금과 1번 사이"). 그림 `docs/mockups/princess_face_final.jpg`
- 드레스 모양(looks v1~v4)은 사용자가 아직 고르지 않음(임시로 분홍 v1)
- **한 번에 다시 만들기**: `bash make_all.sh <작업폴더>`(재료 받기부터 princess.json까지 약 1분+내려받기). 드레스를 바꾸려면 둘째 인자에 looks 파일(예: v2.json에 `"bun":0,"scalp":0.14,"tiara_on":"skull","tiara_off":0.1`을 더한 것)

## "공주2" 세션에 넘긴 일 (2026-12-11 사용자: "공주2에서 전반적으로 잘 다듬고 전신사진 3장")

- 다듬을 곳(이 세션이 본 흠): ① 이마선 두피 칠이 계단처럼 각짐(make_princess.py scalp) ② 티아라가 얇은 판 한 겹(종이 같음), 보석이 줄무늬 ③ 구두 없음(밑단 아래 맨발) ④ 드레스 목선·소매 끝 각짐, 윗판이 밋밋(한 가지 색) ⑤ 장갑 윗단 경계가 삼각형 톱니 ⑥ 눈썹이 가늘고 옅음 ⑦ 치마 주름이 약하고 앞판 금색 선이 굵기 고르지 않음
- 드레스 색·모양은 사용자가 고르지 않음 → 분홍(v1) 그대로 두고, 바꿀지는 사진을 보여 준 뒤 물을 것
- 전신사진 3장: 배율 2, 정면·비스듬히·뒤(또는 포즈 다르게). 케이 사진 방식은 ../gallery(run.py, shots.json, helpers.js의 mood)
- 그 뒤 남는 일: 운전석에 앉을 때 치마, 게임용 줄이기(지금 약 4만 삼각형), 게임 연결(블랙레드 때는 PO 세션에 요청함), 이름·대사

## 공주2 세션: 전반 다듬기 + 전신사진 3장 (2026-12-11)

- 결과 사진(1440×2160): `docs/mockups/princess_full_front.jpg`(정면) / `princess_full_side.jpg`(비스듬히) / `princess_full_back.jpg`(뒤). 분홍(v1) 그대로
- 다시 찍기: `bash make_all.sh <작업>` → `VW=1440 VH=2160 MHDIR=<작업>/out MODEL=princess.json python3 ../gallery/run.py princess_shots.json <접두어>`(_0001~_0003). 자세는 두 손을 허리 앞에 모음(팔을 내리면 손이 치마 속에 묻힘)
- `make_princess.py`를 2판으로 새로 씀(1판은 `make_princess_v1.py`, 예전 시안을 다시 그릴 때만). 고친 것:
  - 드레스: 격자를 64→208칸으로 매끈하게 다시 뽑음(3차 곡선). 주름 13개를 불규칙하게, 허리 바로 아래부터 잡히고 밑단이 살짝 물결. 그림 2048, 모든 경계 흐림 처리
  - 앞판 금선: 치마 둘레에 맞춰 굵기를 계산해 위아래가 같음. 판 안에 작은 금 마름모 무늬
  - 윗판: 가운데 밝은 판 + 금테 + 금실 V 줄 + 금 단추, 세로 이음선, 앞이 뾰족한 금 허리띠. 목선 금테는 그림이 아니라 입체 줄(`piping` 조각)
  - 소매: 촘촘히 다시 뽑고 바깥·위쪽만 부풀림(겨드랑이 쪽까지 부풀리면 몸판을 뚫고 뿔처럼 나옴), 잔주름, 팔에 붙는 흰 단 + 금선
  - 장갑·두피: 삼각형을 통째로 칠하지 않고 점 값을 삼각형 안에서 보간해 칠함(`raster`) → 톱니·계단 없음. 몸 그림은 2048로 키움. 장갑 윗단 금테. 이마선은 가운데가 높고 관자놀이로 둥글게
  - 티아라: 금 줄 세공(밑 띠 + 뾰족 아치 5개 + 속 아치) + 분홍 보석 5개 + 진주, 모두 입체
  - 구두: 발 치수를 재서 만든 납작 새틴 구두 + 코 금 장식(`shoes` 조각). 서 있으면 치마에 가려 사진에는 안 보임
  - 눈썹: 가는 털 사이를 메워 굵게(looks `brow`, 0.4. 1.0은 너무 짙어 화난 인상)
  - 표정 데이터(morph)를 지우지 않음 → 사진에서 옅은 미소. 눈·코·입 모양과 위치는 그대로
- `../gallery/gallery.js`에 조각별 재질 값(`mat`: roughness·metalness·emissive·double) 읽기 한 줄 추가. `mat`가 없는 기존 모델은 그대로
- 삼각형: 드레스 약 5만, 티아라 7천, 모두 약 9만 5천 → 게임용은 looks의 `C2`·`R2`(격자 칸 수)를 줄이고 티아라 관 면 수를 줄여야 함
- 남은 흠: 모은 두 손의 손가락이 서로 겹침 / 목선 금테가 어깨 모서리에서 조금 울퉁불퉁 / 뒤판은 이음선뿐이라 단순 / 피부·화장 그림은 케이와 같음
- 남은 일: 드레스 색·모양 사용자 선택, 운전석에 앉을 때 치마, 게임용 줄이기, 게임 연결, 이름·대사

## 얼굴 폭 다시 (2026-12-11 사용자: "공주얼굴이 너무 넓적함")

- 시안 `docs/mockups/princess_slim2_4.jpg`(NOW = 0.1/0.15). face_narrow.py 값(눈높이/턱): 1 = 0.3/0.4, 2 = 0.42/0.55, 3 = 0.55/0.7, 4 = 0.3/0.7. 눈·코·입은 그대로
- 본 것: 2부터 귀 밑 볼이 움푹 들어가 보이고, 3·4는 볼이 패고 턱이 네모로 남아 어색함. 사용자 선택을 기다림
- **고침(사용자: "볼이 패이지않게 다시")**: 새 스크립트 `face_oval.py <기본 몸> <출력> <s> [p=2.2]`. 높이마다 얼굴 앞면 폭을 재서 달걀형 목표선으로 옮김(경계에서 꺾이지 않음, 귀·옆머리는 눌리지 않고 같이 이동, 턱 아래 목은 그대로). 시안 `docs/mockups/princess_slim3_4.jpg`(NOW = face_narrow 0.1/0.15): 1 = s 0.06, 2 = 0.10, 3 = 0.14, 4 = 0.10 + p 1.7(턱 더 갸름). 기본 몸은 face_narrow를 거치지 않은 `<작업>/h`
- 해 보고 버린 것: face_narrow.py에 SOFT(서서히 누르기)를 넣은 것 → 여전히 귀 밑이 들어가 보임(코드는 남아 있으나 쓰지 않음). 몸의 저장된 면 방향(n)을 지우면 목에 세로 줄이 생김
- **사용자 선택(2026-12-11): 4번(s 0.10, p 1.7) + "광대뼈도 들어가게"** → face_oval.py에 셋째 값 c(광대 높이 둘레만 더 줄임)를 넣음. 시안 `docs/mockups/princess_cheek_2.jpg`: NOW / 4 / A = c 0.07 / B = c 0.12. 우선 A로 `make_all.sh`를 바꾸고(face_narrow 대신 `face_oval.py … 0.10 1.7 0.07`) 전신사진 3장(`princess_full_*.jpg`)도 A 얼굴로 다시 찍음. A·B 중 선택을 기다림
- **광대 앞뒤(2026-12-11 사용자: A 대신 "광대가 앞으로 나온 것도 줄이기")**: face_oval.py에 여섯째·일곱째 값(cz 깊이, 범위)을 넣음. 눈 아래 볼 위쪽(높이 7.22, 옆 0.55)만 뒤로 밀고 눈·코·입 자리는 범위 밖. 시안 `docs/mockups/princess_cheekz_4.jpg`(위 비스듬히 38도 / 가운데 70도 / 아래 정면, NOW = A): 1 = 0.03, 2 = 0.06, 3 = 0.09, 4 = 0.06 + 범위 0.2. 가장 많이 민 3번이 약 9mm라 사진에서는 차이가 작게 보임. 선택을 기다림(make_all.sh는 아직 A)
- **확정(2026-12-11 사용자 선택 3번)**: 얼굴 윤곽 = `face_oval.py <작업>/h <작업>/n 0.10 1.7 0.07 0.09`(달걀형 4번 + 광대 좌우 A + 광대 앞뒤 3번). make_all.sh에 반영, 전신사진 3장 `docs/mockups/princess_full_*.jpg`을 이 얼굴로 다시 찍음

## 얼굴 손보기 (2026-12-11 사용자: 가까이 사진 `docs/mockups/princess_face_close.jpg`를 보고 "전부 다 하기")

- 머리선: 이마 가운데를 조금 낮추고(7.94) 두피 칠 경계를 넓게 풀어 잔머리처럼(make_princess.py scalp)
- 화장(looks `makeup`, 0이면 끔): 피부 톤 조금 화사하게, 볼 홍조, 눈두덩 옅은 색, 속눈썹 진하고 굵게(`p_lashes.png`). 모두 그림만 바꿈(모양 그대로)
- 눈썹 `brow` 0.4 → 0.5
- 티아라: 옆으로 갈수록 머리에 붙이고 조금 더 내려오게
- 귀: `EAR=0.55 python3 face_oval.py …`(윤곽 밖으로 나온 귀를 머리 쪽으로 붙임, 몸 조각만). make_all.sh에 반영
- 옆머리 흰 얼룩: 사진 렌더러(enh.js)가 머리카락을 반짝이게(roughness 0.38) 해서 생긴 빛 반사였음 → 조각의 `mat.roughness`가 있으면 그 값을 쓰게 함(gallery.js·enh.js 한 줄씩, 값이 없는 기존 모델은 그대로). 공주 머리는 0.8
- 남은 흠: 귀 위 머리카락 가장자리에 가는 밝은 선이 조금 남음 / 귀 앞 머리선이 아직 곧은 편

## 남은 흠 + 게임용 줄이기 첫 단계 + 머리 크기 (2026-12-11 사용자: "2·3·4, 얼굴 크기를 좀 작게". 드레스는 분홍으로 확정)

- 귀 앞 머리선: 귀에 가까울수록 머리선이 더 내려오게(구레나룻 쪽 비스듬한 선). 귀 위 가는 밝은 선은 뒤쪽 조명이 귓바퀴에 닿은 것으로 보여 그대로 둠
- 손: 두 손이 겹치지 않게 왼손을 아래로 포갬(`princess_shots.json`). 목선 금테: 줄을 12번 고르게 해서 매끈하게. 뒤판: 가운데 어두운 띠 + 금 끈 엮음 + 금테
- 게임용 줄이기 첫 단계: `looks/game.json`({"lowpoly":1,"C2":72,"R2":44,"tex":1024}). 드레스 49,824 → 10,672, 목선 금테 3,328 → 192, 티아라 7,196 → 1,816 삼각형. 비교 `docs/mockups/princess_game_lowpoly.jpg`(1·3번째 = 원래, 2·4번째 = 줄인 것). 줄인 쪽은 어깨에서 소매 조각이 조금 삐져나옴(고쳐야 함)
  - 아직 안 줄인 것: 몸 21,064·치아 7,120·머리카락 4,432(Room1009용 고해상도 몸을 빌린 것). 게임에 넣으려면 게임용 몸(chars/kay/hero_game.json 방식)으로 옮겨야 하고, 이건 엔진 쪽 일이라 따로 정해야 함
- 머리 크기: looks `head`(1 = 그대로). 머리뼈에 묶인 만큼만 목 위 기준점에서 줄임(표정 데이터도 같이). 시안 `docs/mockups/princess_head_3.jpg`: NOW / 1 = 0.95 / 2 = 0.91 / 3 = 0.87. 선택을 기다림
- **머리 크기 확정: 0.95**(사용자가 고른 보기 2번 = 후보 1). `looks/v1_nobun.json`에 `"head":0.95`
- 눈·코·입 크기(사용자: "눈코입크기도 살짝만줄이기", 예전 "건드리지 않음" 결정을 사용자가 바꿈): looks `feat`(1 = 그대로). 얼굴 앞면 가운데 둘레만 가운데로 모으고 윤곽은 그대로. 시안 `docs/mockups/princess_feat_3.jpg`: NOW / 1 = 0.97 / 2 = 0.95 / 3 = 0.93. 눈코입이 작아질수록 얼굴 여백이 늘어 얼굴이 도로 커 보이는 점을 사용자에게 알림. 선택을 기다림
- **눈·코·입 크기 확정: 0.95**(사용자가 고른 보기 2번). `looks/v1_nobun.json` = 머리 0.95 + 눈코입 0.95, `looks/game.json`에도 같은 값. 전신사진 3장과 가까이 사진을 이 값으로 다시 찍음

## 지금 확정된 모습 한눈에 (2026-12-11 끝)

- `bash make_all.sh <작업>` 한 번이면 됨: 얼굴 2번 + 입술 4번 + 머리 2477 → `EAR=0.55 face_oval.py … 0.10 1.7 0.07 0.09` → `bust_adj.py … 0.2 0.12`(가슴 한 단계 줄이고 모으기, 2026-12-11 사용자 선택 B) → `make_princess.py … looks/v1_nobun.json`(분홍 드레스 확정, 머리 0.95, 눈코입 0.95, 화장)
- 사진: `docs/mockups/princess_full_{front,side,back}.jpg`, `princess_face_close.jpg`
- 다음 일: 게임 연결(운전석은 seat_skirt.py B 모델, 차 안 뚫림 확인 포함), 대사 (게임용 모델·이름·운전석 치마는 아래 절에서 끝남)

## 다양한 각도·포즈 10장 (2026-12-11, 공주3 세션, 사용자 요청)

- 사진 `docs/mockups/princess_pose10_01~10.jpg`(1080×1620), 한 장 모음 `princess_pose10_sheet.jpg`. 자세 값 `princess_pose10.json`
- 1 정면 손 흔들기 / 2 비스듬히 두 손 허리 / 3 옆모습 / 4 뒤에서 뒤돌아보기(노을) / 5 아래에서 올려다봄, 두 팔 벌림 / 6 위에서 내려다봄 / 7 무릎 굽혀 인사(노을) / 8 가슴 앞 두 손 모음 / 9 상반신 가까이(밤) / 10 한 팔 뻗어 가리키기(밤)
- 찍기: `bash make_all.sh <작업>` → `VW=1080 VH=1620 MHDIR=<작업>/out MODEL=princess.json python3 ../gallery/run.py princess_pose10.json <접두어>`
- 흠: 치마가 다리를 따라 움직이지 않아 7번 무릎 굽힘이 안 보임, 8번 손이 가슴 앞에서 살짝 가려짐, 손가락 모양(5·10번)이 조금 딱딱함

## 가슴 줄이기·모으기 (2026-12-11 공주3, 사용자 선택 B)

- `bust_adj.py <몸 폴더> <출력> <s 줄이기> <m 모으기>`: 가슴 꼭짓점(x ±0.9, y 4.25) 둘레를 가슴벽 쪽으로 s만큼 당기고 가운데로 m만큼 옮김. 드레스 윗판은 몸을 따라 저절로 맞음
- 후보 A 0.2/0.06, **B 0.2/0.12(확정, make_all.sh에 넣음)**, C 0.2/0.18. 시안 `docs/mockups/princess_bust_4_dress.jpg`(드레스 줄만, 마네킹 줄은 공개 저장소라 올리지 않음)
- 몸만 보기: `KEEPBODY=1 python3 make_princess.py …`(드레스에 가려진 몸 면을 지우지 않음) + 사진의 o.pre로 몸 외 메쉬 숨김·회색 칠
- 전신사진 3장·포즈 10장을 B로 다시 찍음

## 이름 + 게임용 가벼운 모델 (2026-12-11 공주3)

- **이름: 엘리자베스, 부르는 이름(별명) 베스**(사용자 결정). 대사는 아직 안 정함
- 게임용 모델: `princess/game/hero_game.json` + 그림 9장(모델 1.0MB, gzip 약 0.25MB, 그림 253KB). 삼각형 약 9만 5천 → 15,610(몸 5,600 / 드레스 6,000 / 티아라 1,200 / 머리카락 1,238 / 구두 500 / 눈 320 등). 표정·치아·혀는 뺌(케이 게임용과 같은 규칙, 얼굴은 무표정)
- 만들기: `bash make_all.sh <작업>` → `bash make_game.sh <작업>`(looks/game.json로 드레스를 성기게 → ../decimate.py → ../textures_game.py). game.json에 v1_nobun 값(올림머리·두피·티아라 자리·머리 0.95·눈코입 0.95)을 합쳐 넣음(전에는 빠져 있었음)
- **어깨 흠 고침**: 소매 조각이 아니라 피부가 성긴 드레스 윗판을 뚫고 나온 것이었음. make_princess.py에서 lowpoly일 때 어깨 둘레(높이 4.6 위, |x| > 0.75) 피부 점을 가장 가까운 드레스 면 안쪽 4mm로 넣음(211점)
- 비교 `docs/mockups/princess_game_lowpoly.jpg`(위 원본, 아래 게임용). 게임 카메라 거리에서는 거의 같고, 가까이 보면 얼굴이 조금 각지고 웃음이 없음
- 게임 파일(index.html, chars/)은 아직 건드리지 않음. 게임에 넣을 때 이 game 폴더를 chars/<이름>/으로 옮기면 됨

## 운전석 치마 (2026-12-11 공주3, **B 다듬은 것 확정**)

- 운전석 다리는 움직이지 않으므로 앉은 모양으로 미리 접은 치마를 따로 만든다(골반에만 묶음): `python3 seat_skirt.py game/hero_game.json <출력.json> A|B|C`
- 후보 시안 `docs/mockups/princess_seat_skirt_4.jpg`(지금 / A 넓게 / B 좁게 / C 무릎까지). 사용자 선택: B를 다듬기
- B 다듬음: 무릎 위 폭을 2.1로 묶고, 움직인 점을 라플라스로 12번 다듬어 무릎 모서리·옆 날개를 없앰(`SMOOTH`). 시안 `docs/mockups/princess_seat_skirt_B2.jpg`
- 아직 실제 차 안에서 문·계기판을 뚫는지는 보지 않음. 게임에 넣을 때 운전석 베스만 이 모델을 쓰면 됨

## 케이 옷 입혀 보기 (2026-12-11 공주4, 사용자 "비키니, 바니걸 1장씩")

- 비키니·바니걸 시안은 사용자가 취소(파일 지움). **72번 블랙 정장(suit_01)** 시안 `docs/mockups/princess_outfit_suit72.jpg`(앞 크게 + 비스듬히·뒤, 780×1755, 검정 하이힐). 승인 전
- 공주 몸(`<작업>/n/base.json`)은 Room1009 케이 몸과 점 번호가 같다(5,171점) → 옷 점마다 가까운 케이 몸 점 6개의 (공주 − 케이) 이동량을 더해 옮김
- 만들기: `bash make_all.sh <작업>` → `KEEPBODY=1 python3 make_princess.py <작업>/n <작업>/out looks/v1_nobun.json`(드레스 밑 몸을 남김) → `HEELS=kal_heels_black.jpg python3 kay_outfit_fit.py <작업> suit_01 p_suit.json`(옷 id는 room1009 list.json, HEELS면 바니걸 하이힐·footMorph를 빌림)(드레스·구두를 빼고 옷의 hide로 몸을 가리고 footMorph로 발을 구두 속에 넣음)
- 사진: gallery 폴더를 복사해 run.py의 REPO를 저장소로, gallery.js setPose에 `P.heel`(발 40도·발끝 -40도) 한 줄 넣고 찍음. 긴 흰 장갑·티아라는 공주 몸 그림·조각 그대로
- 회색 마네킹(몸매 확인용, 저장소에 올리지 않음): KEEPBODY=1로 만든 princess.json에서 gown·piping·shoes·teeth·tongue을 빼고 body tex를 회색 한 장(165,165,170)으로 바꿔 gallery로 yaw 0·35·90·180 네 장 → 2×2로 합침
- 몸선 20자세(공주4, 사진은 저장소에 안 올림): 장갑 없는 몸 = looks에 `glove: 1.5` 넣고 KEEPBODY=1로 make_princess → gown·piping·shoes·teeth·tongue 뺀 json. 자세 `python3 pose20.py`(gallery 폴더에서 실행 → p20.json) → `VW=720 VH=1080 EXTRA=yoga.js MHDIR=… MODEL=… python3 run.py p20.json 접두어`. 서기 7·걷기 2·달리기 5·의자 3(o.chair면 나무 상자를 골반 밑에 놓음)·바닥 3
- 100장(공주4): `pose100.py`(pose20.py와 gallery의 yoga_poses.py 결과 y/yoga.json 필요) = 요가 35(다리 벌리는 5개 뺌)·기본 20·가까이 15(얼굴·어깨만, 가슴·골반만 자른 구도는 넣지 않음)·멀리 10·점프 8(yoga pad로 띄움)·스트레칭 12

## 게임 연결 (2026-12-11 공주5)

- 드레스: `game/` 그대로 `chars/bess/`에 복사 → `python3 seat_skirt.py chars/bess/hero_game.json <임시.json> B` → `python3 add_seat_mesh.py chars/bess/hero_game.json <임시.json>`(gown_seat 조각 추가. 게임은 걷는 베스는 _seat 조각을 빼고, 운전석 베스는 gown 대신 gown_seat)
- 정장: `KEEPBODY=1 python3 make_princess.py <작업>/n <작업>/gs looks/game.json` → `<작업2>/n`·`<작업2>/out`을 n·gs로 연결 → `HEELS=kal_heels_black.jpg python3 kay_outfit_fit.py <작업2> suit_01 p_suit.json` → gs에서 `TARGET='{"body":5600,"hair":1200,"eyes":320,"tiara":1200,"jacket":2600,"sshirt":700,"skirt":1000,"heels":500}' COVERS=jacket,sshirt,skirt,heels NORMAL_MESHES=body,jacket python3 ../decimate.py p_suit.json suit_tmp.json` → `LIPS=0 BROW=1 python3 ../textures_game.py suit_tmp.json <출력>` → `python3 ../outfits/game_skirt_sit.py <출력>/hero_game.json <출력>/hero_game.json skirt` → json에 `"heel":{"foot":40,"toe":40,"lift":0.0545}` 넣어 `chars/bess/suit_game.json`, 그림 jacket·sshirt·skirt·heels.jpg 복사(몸·머리·눈·티아라 그림은 드레스와 같은 파일). 삼각형 13,716
- 카드 사진 `img/chars/bess.webp` = `node tools/characters/card_photo.js bess <png>`(드레스)

## 주름 펴기 (2026-12-14 배스얼굴개선1, 사용자 선택 C)

- `make_princess.py` 끝에서 저절로 `../nasolabial.py`(모양 1.0 16 75, 텍스처 tex 1 90 3 26 86)를 돌린다. 감독판 콘크리트 방 조명에서 팔자·입가 골이 주름처럼 보이던 것
- 게임 베스(chars/bess/)는 0.409에서 게임 모델에 따로 폈으므로, 게임용으로 다시 만들 때는 `NOWRINKLE=1`로 끈다(두 번 펴지 않게)
- 안어색 다듬기 3회(같은 날): `../bess_face.py`의 smooth(입꼬리 아래 그늘·아랫입술 밑 골·턱선 윤곽, 0.9 0.9 0.8 14) · tex2(그 띠 명암) · lowlash(아래 속눈썹 0.45배로 짧게) · undereye(다크서클 0.9). 모두 make_princess.py 끝에서 저절로, NOWRINKLE=1이면 같이 꺼짐
