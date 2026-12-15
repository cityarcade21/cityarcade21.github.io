---
name: char-look
description: 캐릭터외모. 시티 아케이드 인물(케이·잭·베스·픽시·세리나·네이비스·블랙레이(blackred)·딥다크·오크·올드킹(odin))이나 새 인물의 겉모습을 만들거나 고칠 때 쓴다. "얼굴", "얼굴형", "갸름하게", "눈", "눈 크기", "눈 색", "눈썹", "속눈썹", "입술", "코", "광대", "턱", "점", "팔자주름", "화장", "피부색", "앳되게", "머리 모양", "헤어스타일", "머리 길이", "체형", "키", "근육", "엉덩이", "어깨", "옷 입히기", "표정", "웃음", "눈 감기", "손", "주먹", "이", "동작", "자세", "포즈", "걷기", "춤", "대기 동작", "외모 시안", "새 인물 모습" 같은 요청에 쓴다. 인물마다 만드는 폴더·확정값·다시 만드는 명령이 어디 있는지 알려 주는 길잡이다.
---

# 캐릭터외모 길잡이 (2026-12-15 사용자 요청 "캐릭터외모 스킬 제작", 범위: 얼굴·표정·몸·신체 부위·동작)

외모의 확정값·이력 원문은 **인물별 README 한 곳**에만 있다. 이 스킬에는 값을 옮겨 적지 않는다(두 곳에 적으면 어긋남). 새로 정해진 값은 그 인물의 README에 적는다.

## 지킬 것 (CLAUDE.md 사용자 정책 요약)

- 인물의 이름·모습·소개 문구에 좋다·나쁘다·위험하다 같은 판단을 하지 않고, 사용자가 고른 대로 만든다. 권장 보기에도 걱정·경고를 붙이지 않는다.
- 디자인 변경은 시안부터. 후보 3~4개(세기·각도 차이)를 **한 장에 나란히**, 이름표는 A·B·C·D, 고르는 보기는 1·2·3·4(보기 1 = A). 고른 뒤 미세 조정은 1번만, 그래도 안 맞으면 다시 3~4개.
- 시안 사진은 사용자에게 보낼 때 배율 2, 확인용은 배율 1. 보내는 파일 이름에 한국 시간(`<이름>_20261215_143005.jpg`).
- 실제 작품 캐릭터를 그대로 닮게 만들지 않는다. 지금까지처럼 분위기만 가져와 이름·머리·옷을 새로 지은 인물로 만든다(블랙레이·세리나·네이비스·오크 README 첫 줄 참고).
- 실제 장소처럼 실제 인물·사진 참조가 필요하면 사진을 찾아 참조하고, 못 찾으면 시안과 함께 말한다.
- 맨몸이 보이는 사진(몸 확인·묶음 사진)은 저장소에 커밋하지 않고 스크래치에서 파일로만 보낸다. "알몸 보기" 방법은 CLAUDE.md 그대로. 어린 인물(픽시)은 마네킹(`pixie/mannequin.py`)으로만.
- 여자 인물 가슴은 **bust-shape** 스킬을 따른다(벌어지지 않게, 모으면서도 아름다운 모양).

## 하는 순서

1. 고칠 인물의 README를 연다(아래 표 대신 목록). `grep -n "^## " <README>`로 절을 찾고 **"지금 확정된 모습"·마지막 인수인계 절**만 읽는다.
2. 그 인물의 `make_*.sh` / looks json이 지금 모습을 만드는 원본이다. 값을 바꿀 때는 looks json에 넣고 make 스크립트로 다시 만든다(손으로 게임 json을 고치지 않는다).
3. 바꿀 부위에 맞는 도구를 아래 "부위별 도구"에서 고른다. 처음 보는 도구는 파일 첫 줄 설명만 본다(`head -3`).
4. 후보 3~4개를 만들어 한 장 시안으로 찍는다: `MHDIR=<출력> MODEL=<모델>.json python3 tools/characters/makehuman/gallery/run.py <shots.json> <접두어>`(장면 json은 각 인물 폴더의 `stand_shots.json`·`face_shots.json` 등). 첫 장(`_0000`)은 준비용이라 버리고 `_0001`부터가 장면 순서다.
5. 사용자가 고르면 looks json·make 스크립트에 반영 → 게임용 가벼운 모델(`chars/<id>/`)을 다시 만든다 → README에 확정값 한 줄, 이 스킬의 "지금 확정된 모습"·"버린 후보" 줄도 고친다.
6. 재료(MakeHuman 자산)는 컨테이너에 없을 수 있다. 받는 법은 `tools/characters/makehuman/README.md` "만드는 방법" 1번. 자료실은 빨리 받으면 429 → `morph_lib/dl2.py`처럼 천천히.

## 인물별 폴더 (모두 `tools/characters/makehuman/` 아래)

- 케이(K) — 폴더 자체(`README.md`, `hero_v2.json`), 게임 `chars/kay/`, Room1009 옷·피부·표정은 `docs/room1009_outfits.md`. 케이 인수인계 `docs/HANDOFF_KAY.md`
- 잭 — `jack/` (`make_jack.sh`, `jack.json`), 게임 `chars/jack/`
- 베스(엘리자베스) — `princess/` (`make_all.sh`, `looks/`, 얼굴 `faces/`·입술 `faces/lips/`), 게임 `chars/bess/`. 옷 뺀 몸(자세 사진용): `claude/eloquent-mendel-rekkd3`의 princess/make_all.sh 뒤 looks에 glove 1.5(장갑 없음)·KEEPBODY=1로 make_princess → gown·piping·shoes 뺌
- 픽시 — `pixie/` (`cfg_*.json`, 어린 인물), 게임 `chars/pixie/`
- 세리나 — `ember/` (`make_ember.sh`), 게임 `chars/ember/`
- 네이비스 — `vega/` (`make_vega.sh`), 게임 `chars/navis/`
- 블랙레이 — `blackred/` (`make_br.sh`), 게임 `chars/blackred/`
- 딥다크 — `witch/` (`make_witch.sh`, `looks*/`), 게임 `chars/deepdark/`
- 오크 — `oak/` (`make_oak.sh`, `bodies/`), 게임 `chars/oak/`
- 올드킹(파일 이름 odin) — `king/` (`figures.json`의 `O_odin`, `LOOKS=king/figures.json bash king/make_king.sh …`, 자세한 명령은 HANDOFF.md "오딘" 줄(옛 이름)), 게임 `chars/odin/`
- 새 인물 — 가장 비슷한 인물 폴더를 복사해 시작한다(여자 = princess·ember, 남자 = jack·king, 사람 아닌 몸 = oak·vega). 콘셉트 시안(`docs/mockups/`) → 3D 시안 → 확정 → 게임 모델 순서는 위 README들과 같다.

## 지금 확정된 모습 (2026-12-15 각 README에서 모음. 바뀌면 README가 원본, 여기는 한 줄만 고침)

- 케이: 20대 백인 여성, 이마 좁게·광대 들어감·눈꼬리 살짝 내림, 에메랄드 눈(눈꺼풀 20% 내림), 연한 갈색 속눈썹, 짧은 금발 단발(1677, 모자 없음), 가슴·엉덩이 깊이 90%. 기본 옷 흰 티+분홍 반바지+흰 운동화 — `hero_v2.json`
- 잭: 이탈리아인 남성, 올리브빛 피부, 콧대 조금 높음, 검은 짧은 머리(short02), 갈색 눈·진한 눈썹, 안경 없음, 어깨·상체 근육 보통, 기본 표정 눈썹 올린 밝은 얼굴(b2). 흰 셔츠+검은 슬랙스+검은 구두·벨트 — `jack.json`
- 베스: 얼굴 2번(갸름·올라간 눈꼬리·높은 광대)+입술 4번(윗입술 도톰)+달걀형 윤곽(`face_oval.py 0.10 1.7 0.07 0.09`), 갈색 올림머리(2477), 머리·눈코입 0.95배, 가슴 줄이고 모음(B). 분홍 드레스+흰 장갑+티아라 — `princess/looks/v1_nobun.json`
- 픽시(어린 인물): 은회색 작고 가는 눈(눈꼬리 올라감), 창백한 피부, 통통한 입 N, 파스텔 민트 단발(HLEN 1.7), 끝만 벌어진 얇고 긴 뾰족 귀+크리스탈 귀걸이, 날씬·어깨 좁게. 주름 있는 흰 꽃잎 원피스, 별 요술봉 — `pixie/cfg_v33.json`
- 세리나: 서양인 얼굴 1번(`looks/face_a.json`), 피부 톤 3번, 눈두덩이 덮인 짙은 갈색 눈, 갈색 단발(1677)+목걸이, 가슴 모으기 3번+크기 a. 빨간 긴 트렌치 코트(깊은 V)+허리끈+검은 부츠, 견장 c, 어깨 2번 — `ember/make_ember.sh`
- 네이비스: 여성 사이보그, 보라 피부, 눈썹·머리카락 없음(속눈썹만), 어두운 보라 눈자위+호박색 홍채, 머리 가운데 줄+은판, 검정 장갑판+청록 빛 줄, 체형 B — `vega/looks/final.json`·`bodies/final.json`
- 블랙레이: 남성, 근육 45%, 검은 슈트+빨간 띠, 뾰족 후드+눈 렌즈 가면(5번)+코 아래 빨간 두건, 배 앞판 빨강, 등에 칼 두 자루, 금색 버클 — `blackred/looks/final.json`
- 딥다크: 갸름한 달걀형 얼굴 A, 창백한 피부, 붉은 눈·진한 눈썹, 은발 올림머리 Q(2667)+초승달 장식, 큰 가슴 몸(bustE, 올리기 없음). 검은 롱코트+진홍 코르셋+검은 바지·부츠, 어깨 위 검은 고양이 녹스 — `witch/looks4/bustE.json`
- 오크: 갈색 참나무 껍질 몸, 몸 B 굵은 줄기+근육 B, 얼굴 D(작은 세로 눈+잔가지 눈썹+볼터치, 코 없음), 머리 1.15·1.2배, 머리 위 여섯 모 가지+새잎, 발 뿌리. 옷·머리카락 없음 — `oak/looks/final.json`
- 올드킹: 흰 긴 머리·긴 수염 노인(나이 0.9, 백인), 안대·모자 없음, 회색 긴 옷+털 단 푸른 망토, 오른손 끝이 갈라진 지팡이(C). 카드 표기 OLD KING — `king/figures.json` `O_odin`

## 키·머리 크기 비교 (README 값, 단체 사진에 줄 세울 때)

- 오크 193cm(가지·잎까지 약 210cm, 머리 1.15·1.2배) > 올드킹 190 > 블랙레이 183 > 잭 180 > 딥다크 174 > 네이비스 172 > 케이 165 = 베스·세리나(케이와 같은 뼈대, 베스 머리 0.95배) > 픽시 154
- 게임 모델 머리뼈 높이(chars/*_game.json `head` 뼈 y): 올드킹 9.37, 오크 9.31, 블랙레이 9.19, 잭 9.04, 딥다크 8.17, 네이비스 7.84, 케이·베스·세리나 7.29, 픽시 6.89

## 옷장 (원본은 각 목록 파일. 여기는 무리만)

- 케이 `chars/kay/outfits/list.json` 41벌: 흰 티+분홍 반바지(기본), 후드티 2, 칵테일 드레스 10색, 목폴라 크롭 니트+스키니진 4, 장교 군복 2, 목폴라 반팔 롱드레스 9색, 바니걸 2, 승무원 유니폼 3, 열린 재킷+브라+슬랙스 3, 흰 비키니 탑+와이드 팬츠, 빈티지 드레스, 우주선 제복, 플러그수트. Room1009 옷은 `room1009/outfits/list.json`, 자료실 옷 366벌은 `?outfit=mh<번호>`
- 잭 `chars/jack/outfits/list.json` 8벌: 흰 셔츠+검은 슬랙스(기본), 하늘색 셔츠+베이지 면바지, 검은 셔츠, 웃통 벗음, 테니스(흰 폴로+반바지), 선비(도포+갓), 미 해병대 완전군장, 해병대 근무복
- 베스: 분홍 드레스(기본, `hero_game.json`), 롱 티 원피스(`longtee_game.json`), 정장(`suit_game.json`), 댄스 옷 17벌(`outfits/dance_list.json`)
- 세리나: 빨간 코트(기본), 비키니(`bikini_game.json`), 장교복(`officer_game.json`), 옷장 2벌(빈티지 드레스·우주선 제복, `outfits/list.json`), 댄스 옷 17벌
- 나머지(픽시·네이비스·블랙레이·딥다크·오크·올드킹): 게임 모델 한 벌뿐(픽시는 마법 모습 `pixie_magic_game.json` 따로)
- 케이 옷을 베스·세리나에게 옮기기: `tools/fit_other.py <bess|ember> <번호…>`

## 버린 후보 (같은 시안을 다시 내지 않는다)

- 케이: 볼살 빼기(되돌림), "City / Arcade" 모자, reshape.py 몸, 반바지 끝단 hem.py, 손가락 펴기, 티셔츠 Cake 글씨
- 잭: 미국·한국 혼혈 1차 얼굴, 안경, 머리 short04·h2445·h2809
- 베스: 케이 얼굴 그대로(얼굴 1·3·4번), 입술 1~3·5~10번, slim s1~s4(눈코입까지 좁아짐), 광대 B(c 0.12), 가슴 A·C, 머리 1471·126
- 픽시: 큰 눈·눈 사이 먼 눈, 두툼한 입, 어린 입 20종(세모 입 Q 포함), 귀 전체 벌림, 근육 없는 몸, 직각 어깨, 바꾼 가슴(v49 B)·mound·dressfit, 주름 없는 원피스 5종, 뒷머리 2.4·2.0·1.4·1.1, 가슴 모으기 B·C, 8cm 올림, 금발·초록 잎·방울 신발 조합
- 세리나: 날씬한 몸 5종, 긴 머리 10종, 어깨 패드·적갈색 코트·V 좁히기(요청 안 한 옷 모양 변경 금지), 피부 4번 톤, 견장 a·b·d
- 네이비스: 분홍 피부·금속 팔 1차, 온몸 기계 칠 4종(옷처럼 보임), 흰/청록·회색·보라 판, 가슴 1·2·4단계·작은 봉우리
- 블랙레이: 시안 1~4번, 배 빨강 네모·역삼각, 꼭대기 뾰족 0.8, 두건 위 코·입술 모양
- 딥다크: 얼굴 B~T 전부("원래 얼굴"), 머리 Q 말고 전부, 가슴 올리기 3·5cm·lift.py, mound.py, 코르셋 윗선 테두리 B·C, 가슴 D
- 오크: 큰 둥근 눈 얼굴 A~E, 작은 눈 A·B·C, 근육 A·C·D, 몸 A·C·D
- 올드킹: 모자·안대, 창(spear), 벼락 A 말고 후보
- 모든 인물: 가슴 모으기 세기만 올린 후보(bust-shape), 라이선스가 AGPL3인 자료실 재료

## 부위별 도구 (`tools/characters/makehuman/`)

- 얼굴 윤곽·광대·턱: `princess/face_oval.py`(달걀형, 광대 좌우·앞뒤), `princess/face_narrow.py`(옆선만), `princess/face_morph.py`
- 앳된 얼굴: `youth.py` / 팔자주름: `nasolabial.py` / 점: `mole.py`
- 눈 색·눈꺼풀: `eyes.py` / 눈 크기: `eyesize.py`
- 눈썹 연하게: `brows.py`(픽시는 `pixie/browthin.py`) / 속눈썹: `lash_soft.py`
- 화장(피부 그림에 칠함): `makeup.py` / 피부색: `tex.py`·`tint.py`
- 머리 모양 고르기: `hair_lib/`(자료실 37개, 이름표 `hairlab.txt`), 바꾸기 `princess/hair_swap.py`
- 머리 다듬기: 길이 `hairlen.py`, 부피 `hairslim.py`, 옆머리 끝 `hairend.py`, 안쪽 그림자 `hairao.py`, 색 `hairtex_any.py`
- 체형: `reshape.py`(어깨·가슴), `size.py`(가슴·엉덩이 비율), `scale.py`(전체 크기), `glute_game.py`, 자료실 조절값 323개 `morph_lib/`(이름표 `kay_morph_labels_ko.txt`)
- 가슴: **bust-shape** 스킬
- 옷·신발·모자: 자료실 옷 `cloth_lib/`(이름표 `clothlab_ko.txt`·`acclab_ko.txt`), Room1009 옷 `docs/room1009_outfits.md`, 다른 인물에 케이 옷 옮기기 `tools/fit_other.py`
- 표정: 게임 표정 43개 `room1009/face_mh.js`(`?face=A01`, 목록 `R9.FACE.MH`), 자료실 표정 옮기기 `expressions/mh2units.py`, 웃음 입꼬리 접힘 `smile_fold.py`, 눈 감을 때 눈꺼풀 줄 `lidfill.py`, 게임 모델 표정 `expr_game.py`
- 이·혀: `expressions/newteeth.py`·`teeth_soften.py`
- 손: 주먹 손 `bakefist.py`(릴스용), 주먹 손바닥 채움 `palmfill.py`
- 그림 전체 다듬기(피부·얼굴·옷): `tools/characters/beauty.py`
- 게임용 가볍게: `decimate.py` → `textures_game.py`(README "게임용 가벼운 모델")

## 동작·자세

- 몸 전체 자세(`pose_lib.js` 100가지, 자료실 포즈 `pose_mh.js`): **group-photo** 스킬을 따른다
- 팔을 머리 둘레에 놓는 자세: **arm-ik** 스킬(값을 손으로 맞추지 않음)
- 걷기: `makehuman/walk.js` / 춤: `makehuman/dance.js`, 댄스 게임은 HANDOFF.md "댄스게임" 절 / 고르기 카드 대기 동작: `chars/idle.js`
- 격투 동작 기준: `makehuman/ACTION_PATTERNS.md`
- 동작 시안도 후보 3~4개를 한 장에(세기·각도 차이). 영상으로 보여 줄 때는 소리를 넣는다(CLAUDE.md)

## 함께 쓰는 스킬

- 말할 때 입 → **talk-mouth** / 치마 깨짐 → **skirt-fix** / 팔 자세 → **arm-ik** / 여러 인물 한 장 → **group-photo** / 나이·설정·소개 문구 → **world**
