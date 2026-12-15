---
name: char-look
description: 캐릭터외모. 시티 아케이드 인물(케이·잭·베스·픽시·세리나·네이비스·블랙레이(blackred)·딥다크·오크·오딘)이나 새 인물의 겉모습을 만들거나 고칠 때 쓴다. "얼굴", "얼굴형", "갸름하게", "눈", "눈 크기", "눈 색", "눈썹", "속눈썹", "입술", "코", "광대", "턱", "점", "팔자주름", "화장", "피부색", "앳되게", "머리 모양", "헤어스타일", "머리 길이", "체형", "키", "근육", "엉덩이", "어깨", "옷 입히기", "표정", "웃음", "눈 감기", "손", "주먹", "이", "동작", "자세", "포즈", "걷기", "춤", "대기 동작", "외모 시안", "새 인물 모습" 같은 요청에 쓴다. 인물마다 만드는 폴더·확정값·다시 만드는 명령이 어디 있는지 알려 주는 길잡이다.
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
4. 후보 3~4개를 만들어 한 장 시안으로 찍는다: `MHDIR=<출력> MODEL=<모델>.json python3 tools/characters/makehuman/gallery/run.py <shots.json> <접두어>`(장면 json은 각 인물 폴더의 `stand_shots.json`·`face_shots.json` 등).
5. 사용자가 고르면 looks json·make 스크립트에 반영 → 게임용 가벼운 모델(`chars/<id>/`)을 다시 만든다 → README에 확정값 한 줄.
6. 재료(MakeHuman 자산)는 컨테이너에 없을 수 있다. 받는 법은 `tools/characters/makehuman/README.md` "만드는 방법" 1번. 자료실은 빨리 받으면 429 → `morph_lib/dl2.py`처럼 천천히.

## 인물별 폴더 (모두 `tools/characters/makehuman/` 아래)

- 케이(K) — 폴더 자체(`README.md`, `hero_v2.json`), 게임 `chars/kay/`, Room1009 옷·피부·표정은 `docs/room1009_outfits.md`. 케이 인수인계 `docs/HANDOFF_KAY.md`
- 잭 — `jack/` (`make_jack.sh`, `jack.json`), 게임 `chars/jack/`
- 베스(엘리자베스) — `princess/` (`make_all.sh`, `looks/`, 얼굴 `faces/`·입술 `faces/lips/`), 게임 `chars/bess/`
- 픽시 — `pixie/` (`cfg_*.json`, 어린 인물), 게임 `chars/pixie/`
- 세리나 — `ember/` (`make_ember.sh`), 게임 `chars/ember/`
- 네이비스 — `vega/` (`make_vega.sh`), 게임 `chars/navis/`
- 블랙레이 — `blackred/` (`make_br.sh`), 게임 `chars/blackred/`
- 딥다크 — `witch/` (`make_witch.sh`, `looks*/`), 게임 `chars/deepdark/`
- 오크 — `oak/` (`make_oak.sh`, `bodies/`), 게임 `chars/oak/`
- 오딘 — `king/` (`figures.json`의 `O_odin`, `LOOKS=king/figures.json bash king/make_king.sh …`, 자세한 명령은 HANDOFF.md "오딘" 줄), 게임 `chars/odin/`
- 새 인물 — 가장 비슷한 인물 폴더를 복사해 시작한다(여자 = princess·ember, 남자 = jack·king, 사람 아닌 몸 = oak·vega). 콘셉트 시안(`docs/mockups/`) → 3D 시안 → 확정 → 게임 모델 순서는 위 README들과 같다.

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

- 몸 전체 자세 100가지: `tools/characters/pose_lib.js`(고르는 법은 **group-photo** 스킬), 자료실 포즈를 뼈대 값으로 옮긴 것 `tools/characters/pose_mh.js`(손으로 고치지 않음, 만드는 곳 `makehuman/poses/`)
- 팔을 머리 둘레에 놓는 자세: **arm-ik** 스킬(값을 손으로 맞추지 않음)
- 걷기: `makehuman/walk.js` / 춤: `makehuman/dance.js`, 댄스 게임은 HANDOFF.md "댄스게임" 절 / 고르기 카드 대기 동작: `chars/idle.js`
- 격투 동작 기준: `makehuman/ACTION_PATTERNS.md`
- 동작 시안도 후보 3~4개를 한 장에(세기·각도 차이). 영상으로 보여 줄 때는 소리를 넣는다(CLAUDE.md)

## 함께 쓰는 스킬

- 말할 때 입 → **talk-mouth** / 치마 깨짐 → **skirt-fix** / 팔 자세 → **arm-ik** / 여러 인물 한 장 → **group-photo** / 나이·설정·소개 문구 → **world**
