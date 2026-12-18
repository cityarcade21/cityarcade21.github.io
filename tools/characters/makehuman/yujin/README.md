# 유진 (새 인물, 2026-12-18 유진1 시작, 게임에는 아직 넣지 않음)

- 사용자 요청: 미도리 새 얼굴 후보 'A 청순 내추럴(동양형)'을 이름 '유진'으로. 155cm, 22살, 한국인 영화배우(여주인공). 세계관(docs/WORLD.md)에는 아직 안 적음
- 재료(스크래치, 새 세션은 다시 받기): `<재료>/mpfb`(mpfb2-latest.zip), `<재료>/sys`(makehuman_system_assets_cc0.zip), `<재료>/sys/comm/h<번호>`·`c<번호>`(자료실 머리·옷, assets.json `files`를 받음. 429면 쉬며 다시)
- 만들기: `python3 yujin/make_yujin.py <재료> <출력> <옷 키> <머리 키>`(makehuman 폴더에서). 순서: 그림 → build.py → rig.py(유진 몸 값으로 뼈 계산) → expr.py(표정) → scale.py(155cm) → face_from.py(시안 A 얼굴) → headscale.py(looks headk 있을 때만, 지금 없음) → scalp.py(두피 머리색) → halfup.py(머리 halfup:1일 때)
  - 사진: `MHDIR=<출력> MODEL=yujin.json VW=600 VH=900 python3 gallery/run.py yujin/shots.json <접두어>`(_0001 전신, _0002 얼굴). `bash yujin/shoot.sh <재료> <출력부모> <옷> <머리>`
  - 치수: `python3 tools/body_size.py --file <출력>/yujin.json`
- 파일: `body.json`(미도리 몸매 값 + 얼굴 A 값), `looks.json`(hair A~L·S1~S6·I2, outfit A~L·N(맨몸), body A~D, default_body B), `faces_pure.json`(청순 표정 A~D), `tex/`(시안 A 피부·눈·눈썹·속눈썹 그림 + face_nfA.json = 시안 A 얼굴 점)
- **정한 것**: 얼굴 = 미도리15 시안 A(face_from.py로 그대로 옮김, 사용자 "1") · 몸 B를 보통 비율로(다리 늘림·머리 축소 뺌, 사용자 "155가 왜이리 커보여" "보통 비율로 수정") · 살은 "아까(33.6kg)와 지금(41.1kg)의 중간" = 36.9kg, 30.2-20.9-20.2-34.2인치 · 가슴 모음(dist-decr .7, trans-up .6, volume-vert-up .4) · 머리 I 반묶음(자료실 2667) · 옷 G 핑크 트위드 · 표정 "청순하게"
- **사용자 답 기다림**: 청순 표정 A~D(faces_pure.json, 추천 A) / 눈썹을 둥근 일자 눈썹으로 바꾼 후보 볼지(추천 1)
- **사용자 마지막 요청(유진1에서 멈춤)**: "다른 헤어스타일 추천" → 아직 안 써 본 머리로 후보를 3D로 찍어 보여 주기. 후보로 생각한 것: 자료실 2810 일자 앞머리, 1689 앞머리 안말이 단발, 1685, 3694, 3542 헝클 똥머리, sys bob01·bob02·braid01 (트위드 G · 표정 A로 얼굴 정면 바둑판)
- 알려진 흠: 옷 C·F 재킷 밑 바지 허리 비침, E 가운이 커서 칸 밖으로, 한복 J는 비슷하게만, 2667 머리는 올림머리처럼 보임(I2 = 긴 생머리 + halfup.py 묶음은 묶음이 작은 분홍 구슬처럼 보여 덜 됨)
- 맨몸 사진은 스크래치에서만(CLAUDE.md). 게임 넣기(어디에: 댄스·Room1009·카지노)는 아직 묻지 않음
- **유진2(2026-12-18)**: 얼굴 후보 B 동안 귀요미·C 시크 고양이상·D 이국적 혼혈 미인 추가(미도리15 시안, `FACE=B python3 yujin/make_yujin.py ...`, 그림·점은 tex/*_nf<B|C|D>, 만든 법: tools/midori_newface.py <후보> chars/midori/turtleneck_game.json → 몸 점·uv만 / midori_newface_tex.py <후보> _nf<후보> → tex로 옮김). 헤어 후보 R1~R14(looks.json, 자료실 2810·1689·1685·3694·3542·2445·2479·2892·1669·2477·182·1335, sys bob01·braid01) 사진을 보냄. 사용자 답 기다림: 얼굴 A~D, 헤어 A~O(사진 이름표: A=I 지금, B=R1 … O=R14)
- 유진2 2차(사용자 "완전히 다른 얼굴"): B~D가 A와 비슷해 값을 크게 준 E 시원한 서구 미인·F 아기 얼굴·G 갸름한 우아상·H 순한 강아지상 추가(midori_newface.py·_tex.py에 E~H). 사용자 답 기다림: A·E·F·G·H 중
- 유진2 3차(사용자 "헤어스타일도 다르게 10개더"): R15~R24(482·1551·1474·2001·2177·1863·2174·574·2895·3619, 대부분 CC-BY라 쓰면 만든 사람 표기 — looks.json 이름에 적음). 2001·2177·1863·2174 그림은 PIL이 못 열어 convert로 다시 저장, 2895는 그림이 없어 482 그림을 빌림(깨져 보임). 사진 이름표 A=R15 … J=R24
- 유진2 4차: 출처 표기 없는(CC0) 헤어 R26~R35(174·200·207·253·1334·1404·2808·2811, sys bob02·afro01. 126은 옛 형식이라 build.py가 못 읽어 뺌) · 얼굴 I~R 10개(midori_newface.py·_tex.py). O는 눈 위가 번져 보임(eye-push1-in·eyebrows-trans-forward 탓으로 보임). 사용자 답 기다림
- 유진2 5차: 사용자가 미도리 터틀넥 사진을 보내며 "왼쪽거"(맨처음 미도리 머리) → 게임 미도리 머리를 그대로 옮겨 붙이는 `yujin/hair_from.py <chars/midori/turtleneck_game.json> chars/midori <유진.json> <저장> <출력폴더>`(make_yujin.py 뒤에 따로 돌림, 머리 그림은 hair.png로 덮어씀). 맨몸 전신 정면을 스크래치로 보냄
- 유진2 6차: 사용자 "표정 덜 사납게" → 표정 후보 A~E(E 가장 부드럽게: mouth-corner-puller .5, mouth-elevation .1, eyebrows-inner-up 1, eyebrows-up .5, eye-slit .1) + 눈썹 모양 `yujin/brow_shape.py <in> <out> <아치> <꼬리>`(A 둥근 일자 .012 0 / B 완전 일자 0 0 / C 순한 처진 꼬리 .01 -.02 / D 낮은 둥근 아치 .025 -.01). 얼굴 면 높이를 점 평균으로 어림하면 눈썹이 살에 묻혀 깨짐 → 삼각형 위 정확한 높이로. 사용자 답 기다림
- 옷 입히면 가슴이 커 보임: 맨몸 30.2인치인데 트위드 재킷(c2953)이 가슴 앞에서 몸보다 가운데값 2.3cm·최대 3.8cm 떠 있음(옷이 기본 체형 큰 가슴에 맞춰 만들어짐). `yujin/tight.py`(법선 방향으로 몸에 붙임)를 만들었으나 덜 됨(살 비침), 사용자가 "그냥 다른 얼굴 가져오세요"로 멈춤 → 기본 꺼짐(`TIGHT=1`일 때만)
