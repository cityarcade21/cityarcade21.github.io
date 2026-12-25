# 미진 (새 인물, 2026-12-25 미진1 시작, 게임에는 아직 넣지 않음)

- 사용자 정함: 유진의 동생, 20살, 160cm 날씬, 영어 이름 `mijin`(파일·코드·주소). 얼굴 = face18.json 40번 '순한 눈 동양 믹스'(사용자가 사진으로 확인). 세계관(docs/WORLD.md)에는 아직 안 적음
- 머리: 사용자 "헤어는 다시 선택" → 후보 A 긴 생머리+시스루뱅(sys long01) / B 굵은 웨이브 롱(자료실 176) / C 하이 포니테일(sys ponytail01) / D 똑단발+풀뱅(자료실 1681)을 갈색(92,62,45)으로 찍어 보냄. **답 기다림**
  - 머리 후보 사진: `hair_lib/hair_on_face.py <mpfb/data> 40 <40번 얼굴 모델> <머리 폴더> <저장.json> <저장.png> 92,62,45` → `HAIR=… TEXDIR=… Z=6.5 YAW=0|40 node face_shot_game.js`(스킬 face-new 5번). gallery/run.py로 찍으면 얼굴이 하얗게 떠서 사진과 달라 보임
- 파일: `body.json`(유진 몸매 값 + 얼굴 40번 값 + asian .7 caucasian .3, cm 160), `looks.json`(머리 후보·머리색·맨몸 N·몸 B), `tex/`(40번 피부·눈·눈썹·속눈썹 그림 + face_nfA.json = 40번 얼굴 점), `make_mijin.py`(make_eugene.py와 같은 순서, eugene/ 도구를 그대로 씀 → `<출력>/mijin.json`)
- 얼굴 만든 법: `FACE18=1 python3 -I tools/midori_newface.py <mpfb/data> 40 chars/midori/turtleneck_game.json 40.json` + `python3 -I face18_tex.py 40 <폴더>` → tex/로 옮김
- 재료 받는 법·그 뒤 순서(눈썹·목·옷·게임 모델)는 eugene/README.md. 아직 안 한 것: 키·치수 확인(body_size), 목·어깨선, bone_check·body_density_check·케이와 맨몸 자세 비교, 옷, 게임 넣기
- **얼굴 바로잡음(2026-12-25, 사용자 "얼굴이 다른데")**: 사용자가 고른 사진은 리아 세션이 **유진 몸·유진 피부·눈·눈썹 그림 위에** 40번 모양만 얹은 것(인종 asian .7 caucasian .3, 미도리 hB 머리를 유진 머리색으로). 스킬 face-new 기본 방식(미도리 바탕 + face18_tex.py 화장 그림)으로 만들면 다른 얼굴로 보임 → 쓰지 않음. tex/의 그림은 유진 것(chars/eugene skin.jpg·*_nfA.png)으로 바꿈. tex/face_nfA.json은 아직 옛 방식 점이라 아래 방법으로 다시 만들어야 함
  - 같은 사진 만드는 법(스크래치 W에서): `python3 -I eugene/hair_from.py chars/midori/midori_hB_game.json chars/midori chars/eugene/cocktail_game.json h/hB.json tex/hB` → `python3 mijin/face/col.py tex/hB/hair.png` → `python3 mijin/face/unbake.py h/hB.json hn/hB.json`(굳힌 표정 빼기) → `python3 mijin/face/make_nf.py nf.py` → `FACE18=1 python3 -I nf.py <mpfb/data> 40 hn/hB.json n/40.json` → `teeth.py hn/hB.json n/40.json .23` → `close.py n/40.json n/40.json .06 0` → `push.py n/40.json .035` → face_shot_game.js(그림 목록에 hair.png 더하고 390×468 2배)로 `ID=eugene FILE=eugene_game.json TEXDIR=<tex12> Z=6.1 CY=.2`
- **머리 후보(2026-12-25, 답 기다림)**: 위 얼굴 그대로 두 장 보냄. 1~12 = 미도리 머리(chars/midori/midori_<hA~hJ·up1·up2>_game.json, 순서대로 1~12, 위 '같은 사진 만드는 법'에서 hB 대신). 13~24 = 자료실: 13 2816 · 14 sys long01 · 15 2893 · 16 1861 · 17 1859 · 18 1862 · 19 1812 · 20 1811 · 21 477 · 22 1710 · 23 1677 · 24 2667 (2816·1861·1859·1862·1812·1811·1710은 CC-BY Elvaerwyn, 477은 CC-BY punkduck — 쓰면 만든 사람 표기)
  - 자료실 머리 씌우기: hair_lib/hair_on_face.py를 유진 몸용으로 바꾼 복사본(midori_targets.json → eugene/body.json, `hm=GP[:,1]>5.6` → `>4.91`)에 `<mpfb/data> 40 n/40.json <머리 폴더> <저장.json> <hair.png>` → push.py .035 → col.py. 찍기는 Z=6.8 CY=0
  - 깨져서 뺀 것: 482(정수리 틈) 492·bob01(얼굴 가림) 574 1474 2043 2445 2634
  - 맨 위 '머리: A~D' 후보는 다른 얼굴로 찍은 것이라 쓰지 않음
- **머리 좁힘(2026-12-25, 사용자 "14 15 24")**: 세 가지를 네 방향(YAW 0·40·90·180, Z=8.5 CY=-.5)으로 찍어 보냄, 하나로 정할지 셋 다 쓸지 답 기다림. 고칠 흠: 14 뒤 가운데 어두운 세로 띠, 15 머리결 사이로 뒤 배경이 비침, 24 귀 옆 틈·굵은 잔머리 조각
- **머리 정함(2026-12-25, 사용자 "3")**: 24번 잔머리 묶음(자료실 2667, CC0). 다듬기 = `python3 hair_fine.py <n/L2667.json> <저장.json>`(가닥 끝 뾰족·면 잘게·잔머리 가늘게)
- **몸 160cm(2026-12-25)**: 유진 게임 모델(뼈·몸 그대로)에 위 얼굴·머리를 얹고 `../scale.py`로 키 160cm까지 키움(배율 = 160 ÷ 지금 키). bone_check 문제 없음, body_density_check 충분. 결과 = `model/mijin_dress.json`·`model/hair.png`(옷은 임시로 유진 칵테일 드레스, 나머지 그림은 chars/eugene 것). 맨몸 모델이 필요하면 같은 순서를 chars/eugene/eugene_game.json으로
  - 유진과 나란히 전신 4방향 사진을 보냄. 다음: 체형 조정 여부·옷 고르기 답 기다림. make_mijin.py·body.json·looks.json·tex/face_nfA.json(옛 방식)은 쓰지 않음
