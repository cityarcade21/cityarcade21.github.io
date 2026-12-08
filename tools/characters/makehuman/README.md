# MakeHuman 여주인공 시험 (게임에는 아직 넣지 않음)

Rocketbox 대신 MakeHuman 재료로 여주인공을 만들어 본 기록입니다. 게임(`index.html`)과 `crew/`는 바꾸지 않았습니다.

## 결과 보기

- 1차 3D 모델(`preview/model.json`, `rigged.json`)과 그 그림, 보기 페이지 `view.html`은 저장소를 가볍게 하려고 지웠다(2026-12-03). 필요하면 이 브랜치의 git 기록(커밋 004a915)에서 꺼낸다
- `preview/compare_rocketbox.jpg`: 지금 게임의 Rocketbox 여주인공과 나란히 찍은 사진
- `preview/top_own_views.jpg`, `preview/walk_strut.jpg`: 탑 모습, 걷는 모습

## 정한 모습 (`hero.json`)

- 20대 백인 여성, 조금 마른 체형, 키 조금 크게
- 가슴 조금 크게(자연스러운 모양), 허리 날씬하게, 엉덩이 조금 크게
- 얼굴: 조금 성숙하게, 갸름한 턱선, 광대 살짝, 눈꺼풀 살짝 내림, 눈썹 아치. 볼살은 빼지 않음(너무 날카로워 보여서 되돌림)
- 파란 눈, 금발
- 머리: 사용자 자료실의 "Curled Under Bob"(작가 MargaretToigo, CC0, 자료 번호 1677). 끝이 안으로 말린 턱선 단발
- 옷: 분홍 밴드형(반도) 비키니 탑 + 흰 반바지(기본 `female_casualsuit02`에서 셔츠 부분을 떼어 내고 흰색으로 칠함)
  - 비키니 탑은 직접 만들었다(`band.py`, 그림 `preview/top_own.jpg`). 몸통 둘레를 따라 띠를 짜고, 천처럼 매끈하게 펴서 몸에서 0.4cm 띄운다. 남의 옷 파일을 쓰지 않아 라이선스 걱정이 없다
  - 처음에 쓴 자료실의 "Bikini A1 Bra"(2709)는 목록은 CC0인데 파일 머리글에 AGPL3 문구가 있어 뺐다
  - 반바지 밑의 몸은 지우지 않고(`no_delete`) 반바지를 몸에서 살짝 띄운다(`inflate`). 몸을 지우면 허리에 구멍이 났다
- 신발: 기본 `shoes05` 흰 운동화. 양말은 발목 위를 잘라 낮은 양말로

## 만드는 방법

Blender 실행이 작업 환경의 자동 안전 검사에 막혀서, MakeHuman 재료 파일을 직접 읽는 스크립트를 짰다.

1. 재료 받기
   - MPFB2: https://files.makehumancommunity.org/plugins/mpfb2-latest.zip (안의 `mpfb/data`에 기본 몸 `3dobjs/base.obj`와 체형 조절값 `targets/`가 있다)
   - 기본 재료(CC0): https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip
   - 사용자 자료 목록: https://www.makehumancommunity.org/sites/default/files/assets.json (`nid`로 찾고 `files`의 주소에서 받는다). 받은 머리는 기본 재료 폴더 아래 `comm/h1677/`에 둔다
2. `python3 tex.py <기본재료> <출력>`: 피부, 옷(분홍·흰색), 눈, 눈썹, 신발 그림
3. `python3 hairtex_any.py <머리 그림> <출력> c1677`: 금발로 칠하고 결 그림을 만든다
4. `python3 build.py <mpfb/data> <기본재료> <출력> hero.json`: 체형을 적용하고 옷과 머리를 몸에 맞춰 `model.json`을 만든다
5. `python3 band.py <mpfb/data> <출력> <출력>/model.json <결과>.json`: 직접 만든 비키니 탑을 더한다
6. `python3 hairao.py <출력>/model.json <결과>.json c1677`: 머리 안쪽 그림자. 그 뒤 머리의 `nrm`을 자료에 딸린 `BakedHairNORMAL.png`로 바꿨다
7. `python3 rig.py <mpfb/data> <출력> <모델>.json rigged.json`: MakeHuman 게임용 뼈대(`game_engine`, 53개)를 몸, 옷, 머리에 붙인다. 옷과 머리는 맞춤 정보(mhclo)의 기준점 세 개의 무게를 섞어 쓴다
8. `node walk.js <저장소> <출력폴더> <사진이름> rigged.json strut '<장면 목록>'`: 게임을 열어 Rocketbox 여주인공에게 `crew/anim_f.json` 동작을 재생하고, 관절마다 방향을 맞춰 MakeHuman 뼈대로 옮긴다(몸통, 팔, 다리, 손가락). 결과: `preview/walk_strut.jpg`, `preview/walk_compare.jpg`
9. `node shot.js <출력폴더> <사진이름> '<카메라 목록>' <모델>`: 사진 찍기. `cmp.js`는 게임을 열어 Rocketbox 여주인공과 나란히 찍는다

## Rocketbox와 비교해 본 판단 (2026-12)

- MakeHuman이 나은 점: 피부 혈색, 몸 비율, 체형을 숫자로 바꾸기 쉬움, CC0
- Rocketbox가 나은 점: 칼라 셔츠 같은 옷의 입체감, 이미 맞춰 둔 도도한 표정, 시선, 운전과 걷기 동작
- 뼈대와 걷기 동작 옮기기는 시험에서 동작했다(찌그러짐 없음)
- 게임에 넣으려면 남은 일: 게임 코드(`Crew`, `walkAnim`, 운전 자세)가 Rocketbox 관절 이름을 직접 쓰므로 이름 대응 층 만들기, 표정(얼굴 관절이 없음), 휴대폰에서의 무게 확인

## 라이선스

- MakeHuman 기본 몸, 체형 조절값, 기본 재료: CC0
- Curled Under Bob 머리: CC0 (자료 파일 안에 `license CC0`, 작가 MRT/MargaretToigo)
- 비키니 탑: 직접 만듦(CC0 기본 몸 모양을 바탕으로 한 띠)
- 뼈대와 무게(MPFB `rigs/standard/*.game_engine.json`): MPFB 자료, CC0

## 2차: 운동복 + 모자 버전 (2026-12-03, 게임에는 넣지 않음)

사용자와 하나씩 고르며 다시 만든 최종본입니다. 1차(비키니 탑)는 위 기록과 `preview/`의 사진만 남깁니다.

### 결과 보기

- `preview_v2/hero_v2.json`: 최종 모델(뼈대, 무게, 표정 34개 포함). 그림 파일은 같은 폴더에 있다
- `preview_v2/full_views.jpg`: 전신 정면, 3/4, 옆 (위: 챙 줄이기 전 / 아래: 최종)
- `preview_v2/cap_views.jpg`: 모자 가까이, `preview_v2/dance_frames.jpg`: 6초 춤 영상의 0.5초 간격 장면
- 춤 영상 파일(mp4)은 저장하지 않았다(사용자 선택). `dance.js`로 다시 만들 수 있다

### 사용자가 고른 모습 (`hero_v2.json` + 아래 옵션)

- 얼굴: 이마 좁게, 광대 들어가게, 눈매 부드럽게(눈꼬리 살짝 내림, 눈썹 각도 낮춤), 입을 뒤로 넣고 입술 도톰함 줄임(셋 중 r18을 고름)
- 화장: 연한 갈색 속눈썹(`lash_soft.py`), 눈두덩 그림자 옅게(`LID=0.2`), 입술과 볼은 `makeup.py`
- 몸: 키 약 165cm(전체 0.913배), 다리 길게, 가슴은 처음보다 10%만 줄임, 골반 살짝 줄임, 어깨 좁게
- 머리: Curled Under Bob(1677)을 짧게(`hairlen.py 8.3 0.72`), 옆을 얇게(`hairslim.py 0.65 8.9`)
- 옷: 흰 티(`tex_tee.py`, 크롭보다 길게) + 핑크 요가 반바지(`tex_sport.py`, 옆 줄무늬는 지운 `sport_ns.jpg`), 흰 운동화
- 이와 혀: 입을 벌릴 때를 위해 넣음
- 모자(`cap.py`, 직접 만듦): 네이비 야구모자, 앞판 각지게, 챙 휘게·짧게, 필기체 흰 글씨 두 줄 "City / Arcade"(얇게)
  - 양키스 로고는 상표라 쓰지 않았다
  - 글꼴: Yellowtail(Google Fonts, Apache 2.0). 저장소에는 없으므로 fonts.googleapis.com에서 받는다

### 만드는 순서

1. 1차와 같이 재료를 받고 그림을 만든다(`tex.py`, `hairtex_any.py`, `tex_sport.py`, `tex_tee.py`, `tint.py`, `lash_soft.py`)
2. 조립: `LID=0.2 MK=1 HS="8.3 0.72" HT="0.65 8.9" SC=0.913 bash pipe7.sh <작업폴더> <작업폴더>/hero_v2.json r18`
   - 작업폴더 아래에 `scripts/`(이 폴더의 스크립트), `sys/`(기본 재료), `out/`(결과)가 있어야 한다. `pipe7.sh` 안의 `M=`은 mpfb/data 경로
   - 순서: 몸과 옷 조립(`build.py`) → 화장(`makeup.py`) → 머리 길이·폭 → 머리 그림자 → 뼈대(`rig.py`) → 표정(`expr.py`) → 크기(`scale.py`)
3. 모자: `CAPBRIM=0.62 CAPBOLD=-3 CAPTY=0.45 CAPFONT=Yellowtail.ttf CAPSQ=0.6 CAPTALL=0.12 CAPNAR=0.9 CAPCURL=0.32 python3 cap.py out/r18.json out/r18j.json out "City/Arcade"`
   - 그 뒤 반바지 그림을 `sport_ns.jpg`로 바꿨다(운동복 그림 아래쪽 절반에 중간값 필터 17)
4. 사진: `walk.js <저장소> <out> <이름> <모델> idle '<장면>'`(EXPR=표정 JSON, HIDE_RB=1, NIGHT=1)
5. 춤: `dance.js <저장소> <out> <프레임이름> <모델> '<shot(t,...) 목록>'`. 120BPM 12박자 안무를 직접 짰다(실제 곡 안무 아님). 음악은 numpy로 만든 비트, 합치기는 ffmpeg

### 알려진 한계

- 웃을 때 아랫니만 보이고 윗니는 거의 안 보인다(입 안쪽 몸 면에 가려짐, 입 모양 바꾸기 전부터 있던 문제)
- 머리 옆 가장자리가 살짝 들쭉날쭉하다. 밤 네온 조명에서 머리가 주황빛으로 보인다
- 춤은 관절 각도를 손으로 계산해 딱딱하고, 손가락은 움직이지 않는다
- 키를 줄였으므로 게임에 넣으면 차·문 위치와 크기를 다시 맞춰야 한다

## 3차: 다양한 모습 20컷 (2026-12-03, 게임에는 넣지 않음)

- 결과: `preview_v3/kay_v3_01-04.jpg` ~ `kay_v3_17-20.jpg`(한 장에 4컷), `compare_1.jpg`·`compare_2.jpg`(고치기 전후)
- 컷 이름: `gallery/names.json`(1 정면 기본 ~ 20 로우앵글). 컷마다 포즈·표정·손·배경·카메라는 `gallery/shots.json`
- 찍기: 저장소 아무 곳에서 `python3 tools/characters/makehuman/gallery/run.py tools/characters/makehuman/gallery/shots.json 출력/접두어` → `접두어_0001.png`부터 720×1080 PNG(_0000은 준비용). node의 playwright가 필요하다
- `gallery/gallery.js`: `dance.js`를 바탕으로 한 장면 그리기(`setPose`). `gallery/helpers.js`: 배경 `mood('day'|'sunset'|'night')`, 찍기 `snap(포즈, 옵션)`
- `gallery/enh.js`: 그림자(PCF), 발밑 그림자, 뒤쪽 윤곽 빛, 피부·천 재질, 머리 색(채도 0.78), 윗니 4mm 앞으로 옮기기(찍을 때만, 모델 파일은 그대로), 톤 매핑 끔
  - 손 모양 `HANDS`: relax, fist, v, thumb, point, open, soft. 옵션 `hl`·`hr`로 고른다
  - 표정 묶음 `FACES`: neutral, smile, grin, smug, wink, surprise, angry, sad, focus, cheer. 포즈의 `face`에 이름을 쓴다
  - 다리를 움직이는 걷기·달리기는 옵션 `post`에 관절 회전을 직접 적는다
- 알려진 한계: 천 결 무늬는 무작위라 찍을 때마다 아주 조금 다르다. 화난 얼굴은 이를 드러내는 쪽이라 세게 보일 수 있다. 손가락은 각 손가락을 같은 비율로 굽히는 단순한 방식이다

## 게임 적용 시안 (2026-12-03, 게임 파일은 그대로)

- `gallery/ingame.js`: 게임을 열어 차에서 내린 뒤, 상자 모양 Kay를 숨기고 `hero_v2.json`을 그 자리에 세워 찍는다. index.html은 읽어 들일 때만 두 군데 고친다(`window.__G` 노출, 그리기 직전 훅)
  - 예: `node tools/characters/makehuman/gallery/ingame.js . 출력/접두어 '[{"hour":14,"mh":true,"view":"close","at":"tsq","heading":3.14}]'`. `view`는 game(실제 게임 카메라) 또는 close(가까이), `at`은 'tsq'(타임스스퀘어) 또는 [x,z]
- 결과: `preview_v3/ingame_street.jpg`(길가, 낮: 상자 Kay / MakeHuman 가까이 / 게임 카메라), `preview_v3/ingame_tsq.jpg`(타임스스퀘어 낮·밤 같은 순서)
- 본 것: 상자 Kay가 MakeHuman보다 커 보인다(게임 인물 크기에 맞추려면 키를 키워야 함). 밤에는 MakeHuman이 어둡다(게임 인물은 스스로 빛나는 재질이라 밝음). 움직임은 없다(서 있는 자세만)

## 게임용 가벼운 모델 (2026-12-03)

- `game/hero_game.json`과 그림 9장: 삼각형 40,474개 → 9,601개, 모델 3.9MB → 0.77MB(gzip 0.23MB), 그림 3.9MB → 0.29MB. 게임에 넣을 때는 이 폴더만 쓰면 된다
- 사용자 요청: 1만 개 이하, 표정 없음(무표정, 입 다묾). 그래서 이·혀와 표정 자료 34개를 모두 뺐다
- 만들기(makehuman 폴더에서): `python3 decimate.py preview_v2/hero_v2.json preview_v2/tmp_game.json` → `python3 textures_game.py preview_v2/tmp_game.json game/` → `preview_v2/tmp_game.json` 지우기. 두 번째는 그림을 줄인다(피부 1024, 옷·머리 512, 눈·눈썹·속눈썹 256, 투명 그림은 256색 PNG, 머리 노멀맵은 뺌). 그림은 입력 json과 같은 폴더에서 읽는다
  - 옷·신발·모자 속에 가려진 몸 면 지우기(몸 점에서 바깥으로 쏜 선이 4cm 안에서 옷에 닿으면 가려진 것)
  - 메시마다 목표 개수(`TARGET`)까지 QEM 반쪽 모서리 합치기. 원래 점만 남기므로 뼈대 무게·그림 좌표가 그대로다. 그림 이음매와 열린 가장자리는 잠근다
  - 목 위(`HEADY`)는 합치는 비용을 40배(`FACEW`)로 봐서 얼굴 모양을 지킨다(처음엔 볼에 줄이 생겼음)
  - 표정을 남기려면 `KEEP_MORPH=1`
- 찍기: `MHDIR=game MODEL=hero_game.json python3 gallery/run.py ...`. 비교 사진 `preview_v3/game_lowpoly.jpg`(위 원본, 아래 게임용), `preview_v3/game_textures.jpg`(그림 줄이기 전후)
- 한계: 가까이 보면 얼굴이 조금 각지다. 게임 카메라 거리에서는 원본과 거의 같다

