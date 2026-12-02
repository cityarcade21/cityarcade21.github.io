# MakeHuman 여주인공 시험 (게임에는 아직 넣지 않음)

Rocketbox 대신 MakeHuman 재료로 여주인공을 만들어 본 기록입니다. 게임(`index.html`)과 `crew/`는 바꾸지 않았습니다.

## 결과 보기

- `preview/compare_rocketbox.jpg`: 지금 게임의 Rocketbox 여주인공과 나란히 찍은 사진
- `preview/view.html`: 완성 모델을 three.js로 보는 페이지. 저장소 맨 위에서 간단한 웹 서버를 띄우고 `tools/characters/makehuman/preview/view.html`을 연다. 콘솔에서 `shot(각도, 높이, 거리, 시야각)`으로 카메라를 옮긴다(단위는 MakeHuman의 0.1m)
- `preview/rigged.json`: 뼈대와 무게를 붙인 최종 모델(직접 만든 비키니 탑)
- `preview/top_own_views.jpg`, `preview/walk_strut.jpg`: 탑 모습, 걷는 모습
- `preview/model.json`: 앞 단계(분홍 셔츠) 메시 묶음(몸, 눈, 눈썹, 속눈썹, 옷, 신발, 머리). 뼈대와 동작은 아직 없다. 팔을 벌린 기본 자세다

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
