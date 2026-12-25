# 미진 (새 인물, 2026-12-25 미진1 시작, 게임에는 아직 넣지 않음)

- 사용자 정함: 유진의 동생, 20살, 160cm 날씬, 영어 이름 `mijin`(파일·코드·주소). 얼굴 = face18.json 40번 '순한 눈 동양 믹스'(사용자가 사진으로 확인). 세계관(docs/WORLD.md)에는 아직 안 적음
- 머리: 사용자 "헤어는 다시 선택" → 후보 A 긴 생머리+시스루뱅(sys long01) / B 굵은 웨이브 롱(자료실 176) / C 하이 포니테일(sys ponytail01) / D 똑단발+풀뱅(자료실 1681)을 갈색(92,62,45)으로 찍어 보냄. **답 기다림**
  - 머리 후보 사진: `hair_lib/hair_on_face.py <mpfb/data> 40 <40번 얼굴 모델> <머리 폴더> <저장.json> <저장.png> 92,62,45` → `HAIR=… TEXDIR=… Z=6.5 YAW=0|40 node face_shot_game.js`(스킬 face-new 5번). gallery/run.py로 찍으면 얼굴이 하얗게 떠서 사진과 달라 보임
- 파일: `body.json`(유진 몸매 값 + 얼굴 40번 값 + asian .7 caucasian .3, cm 160), `looks.json`(머리 후보·머리색·맨몸 N·몸 B), `tex/`(40번 피부·눈·눈썹·속눈썹 그림 + face_nfA.json = 40번 얼굴 점), `make_mijin.py`(make_eugene.py와 같은 순서, eugene/ 도구를 그대로 씀 → `<출력>/mijin.json`)
- 얼굴 만든 법: `FACE18=1 python3 -I tools/midori_newface.py <mpfb/data> 40 chars/midori/turtleneck_game.json 40.json` + `python3 -I face18_tex.py 40 <폴더>` → tex/로 옮김
- 재료 받는 법·그 뒤 순서(눈썹·목·옷·게임 모델)는 eugene/README.md. 아직 안 한 것: 키·치수 확인(body_size), 목·어깨선, bone_check·body_density_check·케이와 맨몸 자세 비교, 옷, 게임 넣기
