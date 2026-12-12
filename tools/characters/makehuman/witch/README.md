# 마녀 (새 인물, 2026-12-11 시작, 게임에는 아직 넣지 않음)

- 사용자 선택: 시안 `docs/mockups/witch_char.png` 4번 고스 마녀(모자 없음, 긴 은발, 검은 롱코트, 어깨 위 검은 고양이). 느낌은 "소름끼치지만 섹시하고 매력 있는 차가운 미녀"(사용자 말)
- 이번 범위: 3D 모델 시안까지. 이름·대사·목소리·게임 연결은 모습 확정 뒤
- 만들기: `bash make_witch.sh <재료폴더> <출력폴더>`(재료 받는 곳은 `../README.md` 1번, 약 30초). 사진: `COLS=2 bash shoot.sh <출력폴더> witch.json <저장.jpg> 540 810`(앞·옆·뒤·얼굴)
- 몸(`witch.json`): 케이 값에서 출발해 얼굴을 바꿈(광대·눈꼬리 올림, 눈꺼풀 내림, 눈썹 각도, 입술 두껍게, 웃는 입꼬리 없앰), 가슴 70%, 키 174cm
- `tex_witch.py`: 창백한 피부(채도 60%), 은발(기본 재료 long01, CC0), 붉은 눈, 진한 눈썹·속눈썹, 검은 부츠(shoes03)
- `paint_witch.py`: 피부 그림 위에 3D 위치로 칠함. 검은 바지, 진홍 코르셋(세로 뼈대 선·앞 끈), 벨트·금 버클, 코트 속 검정, 초커+붉은 보석, 와인색 입술, 눈화장
- `gear_witch.py`: 롱코트(coat: 몸통·팔 살갗을 부풀린 껍질 + 허리~종아리 자락(골반·허벅지 뼈에 섞어 붙임, 안감 진홍) + 옆만 선 깃), 고양이(cat, 왼쪽 빗장뼈에 붙음), 초승달 머리 장식(moon), 허리 뒤 마법책(book). 그림은 `w_gear.png` 한 장(색 8칸)
- 1차 시안: `docs/mockups/witch_v1.jpg`
- 알려진 흠: 코트 자락은 천처럼 흔들리지 않음(뼈 따라 굽기만), 걷기·운전 자세에서 다리가 자락을 뚫는지는 아직 안 봄, 게임용 가벼운 모델(decimate) 아직 안 만듦

## 얼굴 후보 4개 (2026-12-11 사용자: "얼굴 왜 넙적하지, 갸름하게, 미녀라니까")

- 값은 `looks/face1~4.json`(`CFG=witch/looks/face2.json bash make_witch.sh ...`), 그림 `docs/mockups/witch_faces.jpg`. 공통으로 얼굴 폭·볼살·턱 폭을 줄이고 광대를 낮춤. A 갸름한 달걀형(face1) / B V라인·고양이 눈(face2) / C 긴 얼굴·반쯤 감은 눈(face3) / D 작은 얼굴·큰 눈(face4)
- 얼굴 사진은 멀리서 좁은 화각(d 2.6, fov 16)으로 찍어야 실제 비율이 보임. 1차 시안의 가까운 사진(d 1.1)은 얼굴이 넓게 찍혔음

## 얼굴 A 확정 + 머리 모양 10종 (2026-12-11 사용자 선택·요청)

- 얼굴: A 갸름한 달걀형(`looks/face1.json`)
- 머리 10종 그림 `docs/mockups/witch_hairs.jpg`(얼굴 A, 은발). 설정은 face1.json의 hair `dir`만 바꾸고 `HAIRSRC=<머리 그림 경로(sys 아래), 없으면 none>`을 준다
- A long01 / B braid01 / C ponytail01 / D bob01 / E bob02(이상 기본 재료 CC0) / F comm/h1681 Blunt Bob with Bangs / G comm/h1685 Inverted Bob with Bangs / H comm/h2895 twintails(그림 없음) / I comm/h3542 Messy Bun / J comm/h2810 Straight Bangs(이상 커뮤니티 CC0, `../README.md`의 assets.json에서 nid로 받아 `sys/comm/h<번호>/`에 둔다)
- 쓰지 않은 것(파일 머리글이 CC0가 아님): 1336·2893·126·176(AGPL3), 1471·1337(CC BY)
- 초승달 장식은 머리 앞면에 맞춰 놓이므로 머리 모양에 따라 높이가 달라짐. 깃은 짧은 머리에서 뒤까지 다 보임

## 머리 모양 10종 더, K~T (2026-12-11 사용자: "포니테일 그나마 괜찮고 10종류 더")

- 그림 `docs/mockups/witch_hairs2.jpg`. 포니테일 변형은 `hairmix.py`(make_witch.sh가 부름): 설정에 둘째 머리 부품 `hair2`(tex hair2.png, `HAIRSRC2`)를 넣고 `MIX=bangs`(앞머리만 남김)·`MIX=sides`(얼굴 옆 가닥만), `TAIL=1.7`(꼬리 길이 배수)
- K 포니테일+일자 앞머리(hair2 comm/h2810, MIX=bangs) / L 긴 포니테일(TAIL=1.7) / M 포니테일+옆머리(hair2 long01, MIX=sides) / N 긴 포니테일+앞머리 / O comm/h2479 / P comm/h1404(가시처럼 깨져 보임) / Q comm/h2667 / R comm/h2811 / S comm/h1689 / T comm/h2808
- 이용 조건 때문에 쓰지 않은 것(AGPL3): 182·200·207·174·253·936·1334·1335·2477·2892

## 머리 Q 확정 + 다듬기 (2026-12-11 사용자: "Q가 좋네 조금 다듬기")

- 머리: Q = 커뮤니티 CC0 "hair1"(작가 Faydaen, 자료 번호 2667, `sys/comm/h2667/`). 올림머리에 얼굴 옆 가닥. `witch.json`과 make_witch.sh 기본값이 이 머리(얼굴 A 포함)
- `hairfix.py`(HAIRFIX=1, 기본 켬): 면을 두 번 나누고 매끈하게 폄(꼭짓점 647 → 약 1만), 타일 UV를 0~1로 맞춤(그림을 이어 붙임), 볼을 파고드는 옆 가닥을 얼굴 폭 밖으로 밀어냄
- 은발을 더 밝게, 초승달은 작게 줄여 머리선 위로 올림
- 그림 `docs/mockups/witch_v2.jpg`(전신 앞·옆·뒤·얼굴 + 머리 가까이 3장)
- 남은 흠: 머리 그림에 투명한 곳이 없어 가닥 끝이 뭉툭함, 게임용으로 줄일 때 머리 면 수를 다시 줄여야 함

## 얼굴 10종, A~J (2026-12-11 사용자: "마녀2에서 다 괜찮아 보이는데 얼굴만 조금씩 다르게 10종류")

- 값 `looks2/faceA~J.json`(머리 Q·옷은 2차 시안 그대로), 그림 `docs/mockups/witch_faces2.jpg`
- A 지금 얼굴 / B 눈썹만 눕힘 / C 눈썹 눕힘+반쯤 감은 눈 / D 눈썹 눕힘+올라간 눈꼬리 / E 도톰하고 작은 입술 / F 가늘고 긴 코 / G 뾰족한 턱 / H 어려 보이는 큰 눈 / I 도드라진 광대·홀쭉한 볼 / J 큰 눈+올라간 눈꼬리+도톰한 입술
- 눈썹 각도 값(eyebrows-angle-up)을 낮춰도 눈썹 그림(eyebrow010) 자체가 치켜 올라간 모양이라 인상 차이가 작음. 더 바꾸려면 눈썹 그림을 다른 것(eyebrow001~012)으로 바꿔야 함

## "새인물 마녀" → "마녀2" 인수인계 (2026-12-11)

- 브랜치 `claude/modest-bardeen-nyugcb`. 게임(index.html·chars/)은 아직 건드리지 않음. 여기까지 모두 시안 단계
- 정해진 것: 모습 = 고스 마녀(시안 4번), 느낌 = "소름끼치지만 섹시하고 매력 있는 차가운 미녀", 머리 = Q(hair1, 다듬음), 옷 = 2차 시안(`docs/mockups/witch_v2.jpg`)을 사용자가 "다 괜찮아 보인다"고 함
- **사용자 답을 기다리는 것**: 얼굴 10종 중 고르기. 그림 `docs/mockups/witch_faces2_grid.jpg`(바둑판, 사용자가 이 배열을 요청함) / `witch_faces2.jpg`. 값 `looks2/faceA~J.json`. 권장은 J. 10종이 서로 비슷하다는 점을 알렸고 "차이를 더 크게 벌린 10종(눈썹 그림도 바꿔서)" 보기도 냄
- 사용자 취향: 후보는 A·B·C… 글자로 부르고(보기 번호와 겹치지 않게), 여러 후보는 바둑판 배열로 한 장에 보여 줌. 얼굴은 갸름해야 함("넙적하다"는 지적 있었음)
- 다시 만들기: 재료는 세션이 바뀌면 사라지므로 `../README.md` 1번대로 MPFB2·기본 재료를 받고, 머리 Q는 assets.json에서 nid 2667의 파일을 받아 `<재료>/sys/comm/h2667/`에 둠. 그 뒤 `CFG=witch/looks2/faceJ.json bash witch/make_witch.sh <재료> <출력>`
- 얼굴 사진: 장면 목록은 `witch/shots.json` 넷째(얼굴, d 2.3·fov 16)를 바탕으로 yaw 40을 하나 더 만들어 `VW=720 VH=880`으로 찍고 얼굴만 잘라 씀. 한글 글씨는 PIL에 글꼴이 없어 HTML로 짜서 Playwright로 찍음
- 얼굴이 정해진 뒤 남은 일(사용자가 아직 고르지 않음): 머리 가닥 끝 가늘게·이마 좁히기, 옷 후보(코트 허리선·길이·트임), 걷기·운전 자세에서 코트 자락 확인, 게임용 가벼운 모델(decimate.py + textures_game.py, 블랙레드 make_br.sh 마지막 줄 참고), 고르기 카드, 이름·대사·목소리, 게임 연결(블랙레드 때는 PO 세션에 요청)

## 얼굴 10종 더, K~T (2026-12-11 사용자: A~J는 "너무 차이가 없어서 고를 수 없음")

- 값은 `looks3/gen.py`가 witch.json(얼굴 A)을 바탕으로 크게 바꿔 `looks3/faceK~T.json`을 만든다. 눈썹 그림도 다르게(설정의 `brow` 값을 `BROW=<eyebrow0xx>`로 make_witch.sh에 넘김, tex_witch.py가 읽음)
- K 날카로운 여왕(006) / L 동양풍 차가운 미녀(아시아 50%, 005) / M 큰 눈 인형(001) / N 고양이 눈·도톰 입술(003) / O 나른한 눈꺼풀(008) / P 높은 광대 모델형(002) / Q 긴 얼굴 우아형(007) / R 매부리코 마녀(006) / S 앳된 얼굴·처진 눈(001) / T 멀리 떨어진 눈·무표정(011)
- paint_witch.py: 눈화장·입술 위치를 고정 높이 대신 눈 부품 중심에서 계산하게 바꿈(얼굴 모양이 크게 바뀌면 화장이 이마로 올라가던 문제). 얼굴 A는 결과가 같음
- 그림 `docs/mockups/witch_faces3_grid.jpg`. 만들기: `BROW=eyebrow006 CFG=witch/looks3/faceK.json bash witch/make_witch.sh <재료> <출력>`
- 결과(2026-12-11): 사용자 "다 별로, 원래 얼굴" → **얼굴 A 확정**(witch.json 그대로). K~T는 쓰지 않음
- 전신 10장(얼굴 A 확정 모습): `docs/mockups/witch_body10.jpg` (2026-12-11 사용자 요청)

## 모아 올린 가슴골 5종, A~E (2026-12-11 사용자: "가슴 큰 마녀로 5종", "중세 드레스에 많이 나오는 모인 가슴골", "인물 중에 가슴이 가장 큰 설정")

- `looks4/gen.py` → `looks4/bustA~E.json`(얼굴 A·머리 Q 그대로). 큰 컵 비율 0.55~1.0, 단단함 0.7~0.9, 가운데로 모으기(breast-dist-decr) 0.5~1.0, 올리기(breast-trans-up) 0.6~1.0, 윗가슴 부피(breast-volume-vert-up) 0.4~1.0
- 코르셋 윗선을 가슴 꼭대기 바로 위로 내림: `CTOP=5.0`(paint_witch.py, 기본 5.2). 만들기 `CTOP=5.0 CFG=witch/looks4/bustE.json bash witch/make_witch.sh <재료> <출력>`
- 그림 `docs/mockups/witch_bust5.jpg`(앞·35°·옆, 맨 위는 지금 모습)
- 앞으로 나온 정도(가슴 앞면 − 허리 앞면, 키 대비): 케이 게임 모델(티셔츠 포함) 2.3%, 블랙레드 1.1%, 마녀 지금 3.5%, A 4.2 / B 4.9 / C 5.3 / D 5.6 / E 5.8%. 이미 지금 마녀가 가장 크고, E가 모든 인물 중 최대
- 가슴 올리기(2026-12-11 사용자: "가슴 위치가 너무 아래, 3·5·10cm"): `lift.py`(make_witch.sh가 `LIFT=<cm>`일 때 코르셋 칠한 뒤·코트 만들기 전에 부름). 가슴골까지 함께 올리고 꼭대기에서 멀수록 덜 옮김. 올린 만큼 윗살이 눌려 코르셋이 덮으므로 칠할 때 `CTOP = 5.0 − 0.8 × (cm × 15.035/174)`로 내림. 예: `LIFT=5 CTOP=4.654 CFG=witch/looks4/bustE.json bash witch/make_witch.sh <재료> <출력>`. 그림 `docs/mockups/witch_bustlift.jpg`

## 가슴 확정: E + 5cm 올림 (2026-12-11 사용자 선택)

- `witch.json` = `looks4/bustE.json`(얼굴 A·머리 Q), make_witch.sh 기본값 `LIFT=5 CTOP=4.654`. 전신 3장 `docs/mockups/witch_v3.jpg`(앞·35°·옆)
- 한 단계 낮춘 D+5cm와 비교 `docs/mockups/witch_bust_DE.jpg` (D: `CFG=witch/looks4/bustD.json`, 기본 LIFT·CTOP 그대로)
- 코트 떨어짐(DRAPE, gear_witch.py): 가슴 꼭대기 아래 코트 앞을 천처럼 떨어뜨림. 값=몸 쪽으로 들어가는 기울기. A 0.6 / B 0.35 / C 0.15, 그림 `docs/mockups/witch_drape.jpg`. 사용자 선택 전(기본 0=끔)
- 자세 후보 4종(사진용): `witch/poses.json`(장면 1~3, 5: A 허리 손·짝다리 / B 팔짱 / C 마법 손짓 / D 옆으로 서서 돌아봄, 4는 버린 시도), 그림 `docs/mockups/witch_poses.jpg`. 찍기 `VW=500 VH=900 MHDIR=<출력> MODEL=witch.json python3 gallery/run.py witch/poses.json <폴더>/s`

## "마녀3" → "마녀4" 인수인계 (2026-12-11)

- 확정: 얼굴 A, 머리 Q, 옷 2차 시안, 가슴 E + 5cm 올림(`witch.json`, make_witch.sh 기본값 LIFT=5·CTOP=4.654). 전신 `docs/mockups/witch_v3.jpg`
- **사용자 답을 기다리는 것 2개**: ① 코트 떨어짐 A/B/C/지금(`docs/mockups/witch_drape.jpg`, 권장 B=DRAPE 0.35, 고르면 make_witch.sh 기본값에 `DRAPE` 넣기) ② 자세 A~D(`docs/mockups/witch_poses.jpg`, 권장 A). 자세는 사진·고르기 카드용
- 재료 다시 받기: 위 "마녀2 인수인계" 방법 그대로(약 1분)
- 남은 일: 걷기·운전 자세에서 코트 자락 확인, 머리 가닥 끝·이마, 게임용 가벼운 모델, 고르기 카드, 이름·대사·목소리, 게임 연결

## 코트 B·자세 A 확정 + 팔짱 고침 (2026-12-11 마녀4, 사용자 선택 "1, 1 / 팔짱 오류 개선")

- 코트 떨어짐 B: make_witch.sh 기본값 `DRAPE=0.35`
- 자세 A(허리에 손·짝다리) 확정. 사진·고르기 카드에 씀
- 팔짱(B, poses.json 셋째 장면) 고침: 예전 값은 팔뚝이 몸 뒤로 들어가 손이 안 보였음. 이 팔 설정에서 twist가 양수로 크면(85) 팔뚝이 뒤로, 음수면 위로 감. 새 값 l raise −15·fwd 40·elbow 105·twist 25 / r raise −13·fwd 47·elbow 108·twist 25(오른팔이 살짝 앞에 겹침), 가슴 아래에서 교차
- 그림 `docs/mockups/witch_poses.jpg`를 다시 찍음(코트 B 반영)

## 이름 딥다크 + 대사·목소리 임시안 (2026-12-11 사용자: "이름은 딥다크, 대사 목소리는 일단 임의로")

- 이름: 딥다크(영문 표기 DEEPDARK, 엔진 대사 머리 `Deepdark:`)
- 대사: `docs/DEEPDARK_LINES.md`(일반 19상황 182줄). 성격은 차갑고 느긋하며 비웃듯 말함, 고양이 이름은 녹스(Nyx)
- 목소리: Kokoro `bf_emma` 속도 0.9로 임시로 정함. 후보 4개 들어 보기 `docs/mockups/deepdark_voice.mp3`(1 bf_emma / 2 af_nicole / 3 bf_isabella / 4 af_bella, 번호는 남자 목소리 am_onyx가 읽음)
- 전체 목소리 파일(`sfx/deepdark/`)은 게임에 연결할 때 `tools/voice/jack_lines.py` 방식으로 만든다(Kokoro 모델은 kokoro-onnx model-files-v1.0 릴리스)

## "마녀4" → "마녀5" 인수인계 (2026-12-11)

- 확정: 얼굴 A, 머리 Q, 옷 2차 시안, 가슴 E + 5cm 올림, 코트 떨어짐 B(DRAPE 0.35), 자세 A, 이름 딥다크. 전신 `docs/mockups/witch_v3.jpg`, 자세 `docs/mockups/witch_poses.jpg`
- 대사 182줄 `docs/DEEPDARK_LINES.md`(임시안, 사용자가 "임의로" 정하라고 함)
- **사용자 답을 기다리는 것 2개**: ① 목소리 1 bf_emma(권장, 지금 임시값) / 2 af_nicole / 3 bf_isabella / 4 af_bella, 들어 보기 `docs/mockups/deepdark_voice.mp3` ② 다음 할 일: 1 걷기·운전 자세에서 코트 자락 확인(권장) / 2 머리 가닥 끝·이마 / 3 게임용 가벼운 모델 / 4 고르기 카드 시안 / 5 전부 다 하기
- 재료 다시 받기: "마녀2 인수인계" 방법 그대로(약 1분, 만들기 약 15초). 목소리는 Kokoro(`python3 -m venv venv && ./venv/bin/pip install kokoro-onnx soundfile`, 모델은 github.com/thewh1teagle/kokoro-onnx 릴리스 model-files-v1.0)
- 게임(index.html, chars/)은 아직 건드리지 않음

## 목소리 af_nicole 확정 + 게임용 가벼운 모델 (2026-12-11 마녀5, 사용자 선택 "2 3")

- 목소리: Kokoro `af_nicole`(속삭이는 미국 여성), 속도 0.9. `docs/DEEPDARK_LINES.md`도 고침
- 게임용 모델: make_witch.sh 끝에서 함께 만든다 → `<출력>/game/witch_game.json` + 그림(body.jpg 1024, hair.png 512, w_gear.png 그대로 등). 모델 866KB + 그림 209KB(케이 884KB·잭 949KB와 비슷)
- 삼각형 57,250 → 12,816: body 5200, eyes 320, brows 192, lashes 368, shoes 1052, hair 2236, coat 2200, cat 1128(줄이면 귀가 사라져 그대로), moon 60, book 60. 이·혀 뺌. 신발·머리는 그림 이음매가 묶여 목표(480·1600)까지 안 줄어듦
- 코트·부츠 속 몸 면 지움(`COVERS=coat,shoes`). 입술·얼굴 선명하게는 끔(`LIPS=0 SHARP=0`, 이미 칠해 둠)
- `textures_game.py`에 `KEEPTEX` 추가: 여러 메시가 함께 쓰는 작은 색 칸 그림은 줄이지 않고 한 번만 복사(줄이면 칸 색이 번짐). 다른 인물은 결과가 같음
- 비교 그림 `docs/mockups/witch_game.jpg`(위 원본, 아래 게임용: 앞·옆·뒤·얼굴)
- 아직 안 본 것: 걷기·운전 자세에서 코트 밑에 지운 몸 면이 드러나는지(다리가 자락 밖으로 나올 때). 게임 연결 전에 확인
- 남은 일: 걷기·운전 자세 코트 확인, 머리 가닥 끝·이마, 고르기 카드, 게임 연결

## 운전게임 연결 (2026-12-11 마녀5, 사용자: "네이비스가 5번 딥다크는 6번"으로 배포)

- 요정 방식 그대로: `chars/deepdark/deepdark_game.json`(+그림), index.html heroChar(`?char=deepdark`)·kayModel(한 벌 모델, 옷 갈아입기 없음, 팔 자세는 케이 값)·CHARS 카드(DEEPDARK, 소개 'Nyx is watching' 임시)·heroLines(케이 대사에 이름만 Deepdark, 목소리·자막 없음), chars/idle.js WHO.deepdark(케이 값), 대체 사진 `img/chars/deepdark.webp`(`node tools/characters/card_photo.js deepdark <저장.png>`)
- 순서: 사용자가 딥다크를 6번째로 정함(네이비스 5번째, 0.358에 먼저 들어옴). 고르기 2쪽 마지막
- 카드 글씨 줄임은 main의 고르기 넘기기(3명씩)와 합치며 되돌림
- 시험 `node tools/tests/deepdark_game_shot.js <접두어>`(서버 8802): 고르기 카드·운전석·걷기 6장, 오류 0. 달릴 때 코트 자락은 뻣뻣하지만 지운 몸 면이 보이지는 않음
- 대사·목소리 연결(같은 날, 사용자 선택 1): index.html `DLINES`(원문 `docs/DEEPDARK_LINES.md` 182줄, 앞에 `Deepdark:`), 목소리 `sfx/deepdark/<상황>_<번호>.mp3` 182개(af_nicole 0.9, `tools/voice/deepdark_lines.py`, 2.4MB), 자막 켬. 도시 전용 상황(city_*·pg_*·vr_*)은 대사가 없어 말하지 않음. 들어 보기 `docs/mockups/deepdark_lines_sample.mp3`(8줄)
- 남은 일: 머리 가닥 끝·이마, 소개 문구('Nyx is watching' 임시), 도시 전용 대사

## "마녀5" → "마녀6" 인수인계 (2026-12-11)

- 브랜치 `claude/modest-bardeen-nyugcb`. 게임 연결 끝(딥다크 고르기 6번째, 대사 DLINES 182줄, 목소리 sfx/deepdark/ af_nicole). 배포 세션에 커밋 3142e70 배포 요청함(0.358 main 포함). **실제 주소 반영은 아직 확인 안 함**: `git fetch origin main` 후 CHANGELOG에 딥다크 배포 줄이 있는지, 실제 주소 VERSION이 0.359 이상인지 본 뒤 `node tools/tests/deepdark_game_shot.js` 방식으로 https://cityarcade21.github.io/ 를 열어 확인(주소만 바꿔서)
- 사용자에게 낸 질문(답 기다림): 1 배포 뒤 실제 주소 확인(권장) / 2 도시 전용 대사(city_*·pg_*·vr_*, 잭처럼 도시마다 몇 줄) / 3 머리 가닥 끝·이마 / 4 전부 다 하기
- 재료 다시 받기(세션이 바뀌면 사라짐): 위 "마녀2 인수인계" 방법(MPFB2·기본 재료·머리 h2667, 약 1분). 만들기 `bash witch/make_witch.sh <재료> <출력>`이 게임용 `<출력>/game/witch_game.json`까지 만든다(게임 폴더 이름은 deepdark_game.json). 목소리는 Kokoro venv + model-files-v1.0, `tools/voice/deepdark_lines.py`
- 들어 보기 `docs/mockups/deepdark_lines_sample.mp3`(8줄), 게임용 비교 `docs/mockups/witch_game.jpg`

## 가슴 둥글게 + 몸 사진 (2026-12-11 마녀6)

- 사용자 규칙(CLAUDE.md에 저장): 성인 여성 캐릭터 몸 사진은 지시대로, 꼭지·아랫도리 포함 아무것도 지우거나 가리지 않음. 맨몸 사진은 커밋하지 않고 스크래치에서 파일로만 보냄
- 맨몸 만들기: `witch.json`에서 shoes 항목에 `"no_delete": true`를 넣은 설정을 CFG로 주면 부츠 속 발이 남는다(맨발용). 그 뒤 witch.json에서 coat·cat·moon·book·shoes 메시를 빼고 body 그림을 `skin_base.jpg`(코르셋 없는 피부)로 바꿔 bare.json
- 사진: `shots_bust.json`(전신·정면·비스듬히·옆, 빛 낮추고 옆 빛), `shots_body20.json`(서기 20장), `shots_yoga20.json`(앉기·스트레칭·점프 20장, `EXTRA=yoga.js`). `VW=360 VH=540 MHDIR=<폴더> MODEL=bare.json python3 gallery/run.py witch/shots_bust.json <접두어>`
- 사용자: "가슴 모양이 원형이어야 함". 알아낸 것: `lift.py`(5cm 올림)가 가슴 아래를 칼로 자른 듯 납작하게 만든다. 올리기 없이(`LIFT=` 빈 값) 만든 몸이 가장 둥글다
- 새 도구 `softlift.py <입력> <출력> <cm> [σ 0.9]`: 가슴 꼭대기 둘레를 가우스 무게로 부드럽게 올림(만들기 끝난 모델에 씀). 3·5cm는 lift.py보다 덜 각지지만 밑선 접힘이 조금 남음
- 실패: mound.py로 새로 빚기(물방울·접힌 자국), 밑선만 이웃 평균(가슴 아래쪽이 무너짐)
- 후보 A 올리기 없음 / B soft 3cm / C soft 5cm / D 지금. 사용자 답: **"1cm만 올려서 다시 보기"** → 마녀7에서 할 일
- 남은 흠: 왼쪽 가슴 안쪽 멍 같은 얼룩(몸 그림), 등 가운데 이음선, 왼쪽 엉덩이 옆 얼룩, 고개 기울이면 정수리 빈 곳, 자세에 따라 가슴이 움직이지 않음(K처럼 출렁임 뼈 bust_jiggle_rig.py 고려), 팔짱 낄 때 팔이 가슴에 파고듦

## "마녀6" → "마녀7" 인수인계 (2026-12-11)

- 할 일: 올리기 없는 몸에 1cm만 올려서(`LIFT=1`과 `softlift.py ... 1` 둘 다) 정면·비스듬히·옆을 A(0cm)와 나란히 보여 주기. 고른 뒤 make_witch.sh의 기본 LIFT를 바꾸고 코트·게임 모델 다시 만들기(디자인 변경이므로 사용자 승인 뒤)
- 재료: 위 "마녀2 인수인계"대로(MPFB2·기본 재료·h2667, 약 1분). 만들기 `LIFT=1 CFG=<shoes no_delete 설정> bash witch/make_witch.sh <재료> <출력>` 약 25초

## 마녀7: 가슴 올리기 없음으로 확정 (2026-12-11)

- softlift 0·1·2·3cm 전신 비교 뒤 사용자 선택 **A(올리기 없음)**. make_witch.sh 기본값을 `LIFT=`(없음)·`CTOP=5.0`으로 바꿈
- 맨몸 20장(앉기·스트레칭·점프 12 + 각도·줌인 8): yoga 장면은 `EXTRA=yoga.js`, 서 있는 장면은 EXTRA 없이 따로 찍어야 화면이 맞음(섞으면 yoga의 바닥 맞춤이 남아 틀어짐)
- 게임 모델(`chars/deepdark/`)은 아직 바꾸지 않음. 사용자 승인 기다림(옷 입은 비교: 가슴골이 조금 더 드러나고, 옆에서 코르셋 밑단에 작은 접힘)
- make_witch.sh에 `SOFT=<cm>` 추가(softlift.py를 코트 만들기 전에 부름). 2cm 시안: `SOFT=2 CTOP=4.862`, 코르셋 윗선이 번져 보임(고칠 일)
- 사용자 "옷을 입어서 올라가는 걸로": 맨몸 사진은 `SOFT=` (0cm), 옷 입은 모델은 기본 `SOFT=2`(CTOP 5.0 그대로, softlift는 그림과 함께 움직여 윗선을 내릴 필요 없음). 게임 반영은 승인 대기
- 코르셋 윗선 테두리 시안: paint_witch.py에 `CBW`(굵기, 기본 0.07)·`CBC`(black·dred·none) 추가. A 지금 / B 0.14 black / C 0.12 dred / D none. 사용자 선택 대기
- 사용자 선택 D(테두리 없음): make_witch.sh 기본 `CBC=none`. 게임 모델 chars/deepdark/(body.jpg·deepdark_game.json)와 카드 사진 img/chars/deepdark.webp 반영
- 출렁임: make_witch.sh 기본 `JIG=1`이 코트 만든 뒤 `outfits/bust_jiggle_rig.py`(MIDX=0.35, 가운데 끈 덜 움직이게 — K는 MIDX 0 그대로)와 `witch/jig_gear.py`(코트 점에 가까운 몸 점의 가슴 뼈 가중치를 옮김)를 부름. 게임에서 breast 뼈가 움직이는 것 확인(걷기 중 최대 약 0.08). 3cm 위아래로 밀어 봐도 코트를 뚫지 않음
- 케이 옷 입히기 시안(2026-12-11 사용자 "칵테일드레스 1개"): `witch/kay_outfit.py <몸> <케이 옷 도구> <출력> [그림]` — 딥다크 몸 높이를 케이 높이(발·골반·가슴 꼭대기·어깨·머리)로 구간별로 옮겨 케이 도구를 돌리고 되돌림. 칵테일: 몸은 bare softlift 2cm + 부츠, `POST="python3 ../../room1009/cocktail_uv.py {o};SIDEFIX=1 FLAT=2 WRAP=0 DEPTH=0.65 python3 ../../room1009/cocktail_neck.py {k} {o} {o}"`, 그림 cocktail_04(버건디 벨벳). 케이 값 DEPTH 0.76은 딥다크에서 유두가 드러남 → 사용자 "6.5" DEPTH=0.65 + SIDEFIX=1(안 하면 윗선 위로 틈이 비침). 남은 흠: 부츠 위끝 들쭉날쭉·발가락 비침, 화장 없는 피부 그림, 가슴이 통처럼 한 덩어리. 게임 옷 갈아입기는 아직 없음
- 팔 IK `gallery/armik.js`(2026-12-11 마녀7): `EXTRA=armik.js`, 장면 o.post에서 `armIK(P,{l:"back",r:"back"})`(back·top·neck·wide 또는 머리 기준 [[손목],[손바닥]]). 손목·손바닥 두 점을 목표에 맞추고 팔이 머리를 뚫거나 얼굴 앞을 지나면 벌점, 거친 격자 출발 → 좌표 하강. `{debug:0.12}`면 목표(빨강 손목·파랑 손바닥·초록 머리 중심)와 실제 뼈(노랑)를 공으로 그림. 처음엔 머리 크기를 head 뼈 길이로 재서 목표가 머리 속에 들어가 실패 → 몸 점으로 잼

## "마녀7" → "딥다크8" 인수인계 (2026-12-11)

- 브랜치 `claude/modest-bardeen-nyugcb`. 게임 반영·배포 요청 끝난 것: 가슴 맨몸 0cm + 옷 입은 모델 SOFT 2cm, 코르셋 윗선 테두리 없음(CBC=none), 출렁임 뼈(JIG=1). 배포 세션에 커밋 9e978af로 요청함 → 실제 주소(https://cityarcade21.github.io/ VERSION·CHANGELOG)에서 `?char=deepdark`로 직접 확인해야 완료
- 재료(세션마다 다시 받음): mpfb2 zip → `<재료>/mpfb/`, 기본 재료 zip → `<재료>/sys/`, 머리 Q(nid 2667) → `<재료>/sys/comm/h2667/`(hair.png = diffuse). 약 1분. scipy 필요(`pip install scipy`)
- 칵테일 드레스 시안(게임 미반영): 위 "케이 옷 입히기 시안" 항목. 앞단 6.5cm(DEPTH 0.65 + SIDEFIX=1) — 사용자가 6.5를 말함, 고른 것인지 확정 질문은 아직. 남은 흠: 부츠 위끝 들쭉날쭉·발가락 비침(케이 하이힐로 바꿀 것), 화장 없는 피부 그림(bare 몸이 skin_base라서. 드레스 몸은 paint_witch 화장만 칠한 그림 필요). 가슴 둘로 나누기는 하지 않음(케이 칵테일 때 사용자가 "한 덩어리처럼"을 원함). 게임 옷 갈아입기는 딥다크에 없음
- 팔 IK `gallery/armik.js`(위 항목). 사용자: "개선되면 스킬로 저장해야 될 듯" → 후보 A~D(뒤통수·정수리·목 뒤·넓게) 보냈고 어느 것을 쓸지·100장 다시 만들지 답 없음
- 맨몸 100장 장면: 스크래치 `p_y60.json`(shots_yoga20 × yaw 0·120·−120, EXTRA=yoga.js) + `p_b40.json`(shots_body20 + yaw ±60·줌 바꾼 20). 따로 찍어야 화면이 맞음. 흠: body20 4번 장면(팔 머리 뒤)이 팔이 얼굴 앞을 가로지름 → armIK로 바꿀 것, 줌인 몇 장 머리·발 잘림
- 남은 흠(예전부터): 왼쪽 가슴 안쪽 멍 얼룩(피부 그림), 등 가운데 이음선, 왼쪽 엉덩이 옆 얼룩, 고개 기울이면 정수리 빈 곳, 팔짱 낄 때 팔이 가슴에 파고듦
- 다른 인물 사진(이 세션에서 요청받아 찍음, 저장소 변화 없음): 세리나 `ember/make_ember.sh`(재료폴더에 mpfb·sysx 이름, 머리 1677), 네이비스는 `claude/sweet-cray-pnoyua` 브랜치의 `tools/characters/makehuman/vega/`(STAGE1=1 + paint_vega, 몸이 금속판 무늬라 "맨몸"은 기계 몸 — 보라 피부 몸으로 다시 찍을지 사용자 답 없음). 픽시는 어린 캐릭터라 알몸 대신 톱·마네킹만(답 없음)

## 딥다크8: 팔 IK A 확정 + 스킬 + 100장 다시 (2026-12-11)

- 사용자 선택 **A 뒤통수 깍지**(`back`). 스킬 `.claude/skills/arm-ik/SKILL.md`로 저장
- 100장 장면을 저장소에 둠: `witch/shots_b40.json`(body20의 3·4번 armIK back + yaw ±60·줌 바꾼 20, 잘림 고침) / `witch/shots_y60.json`(yoga20 × yaw 0·120·−120, 0·17·18·19번 zoom 1.5). 맨몸 모델은 SOFT=·JIG= + shoes no_delete로 만든 뒤 coat·cat·moon·book·shoes 빼고 body 그림 skin_base.jpg
- 남은 흠: 점프(18번) 손끝이 화면 위에 닿음

## 딥다크8: 몸 흠 고침 (2026-12-11)

- 등 가운데 선: 그림 색 차이보다 UV 이음선 양쪽 법선이 달라서였음(단색 그림으로 확인). `witch/weldn.py`로 같은 자리 점 법선을 합쳐 body `n`에 넣음(make_witch.sh 끝). 게임용은 decimate.py가 원래 맞추고 있어 게임에는 없던 흠
- 그림: `witch/skinfix.py`(make_witch.sh가 skin_base.png에 적용) — 이음선 양쪽 색 차이 반씩 맞춤(SEAML 90px), 가슴 꼭지 아래 검은 점 지움(SPOTS), 꼭지 위 회색 그늘(멍처럼 보임) 걷어 냄(LIGHTEN)
- 엉덩이 옆 얼룩: 그림에는 없음. 옆 빛에 손 그림자가 허벅지에 진 것(팔 든 자세로 찍으면 없음). 그림의 어두운 초승달 두 개는 엉덩이 골
- 정수리 빈 곳: 고개 앞뒤·옆 25도에서 위에서 찍어도 보이지 않음(다시 나오면 자세·각도 기록 필요)
- 팔짱(poses.json 셋째): 옆에서 보면 팔뚝이 가슴 밑에 파묻힘. 후보 A 지금 / B raise −8 / C raise −8·elbow −10(가슴 아래로 내려 안 파묻힘) / D raise −5·fwd −8. 사용자 선택 **C** → poses.json 반영
- 게임: chars/deepdark/body.jpg만 바뀜(모델 json·다른 그림은 같음). 사용자 선택 "모아서 배포" — 배포 요청은 다른 작업과 함께 보낼 것(아직 안 보냄)
- 가슴 아랫선 각짐: `witch/subdiv_bust.py`(꼭지 둘레 R 2.3 안 Loop 나누기 2번, 삼각형 2.7만→5.3만, 크기 차이 1mm 안팎). 사용자 선택 적용 → make_witch.sh 끝(게임용 모델을 만든 뒤라 게임 파일은 그대로, BUSTSD= 빈 값이면 끔)
- 초승달 머리 장식(moon) 뺌: gear_witch.py(MOON=1이면 넣음), chars/deepdark/deepdark_game.json에서 moon 메시 지움, 카드 사진 img/chars/deepdark.webp 다시 찍음(사용자 선택, 배포 대기)
- 기본 서 있기 손(카드 대기 동작, chars/idle.js): 손가락별 굽힘 fins 추가(없으면 예전대로), 딥다크 B 우아한 손 fin 30·fins [12,42,34,18](사용자 선택), 카드 사진 다시 찍음. 배포 때 index.html의 idle.js?v= 올려야 함

## "딥다크8" → "딥다크9" 인수인계 (2026-12-11)

- 브랜치 `claude/modest-bardeen-nyugcb`. 이 세션에서 한 것: 팔 IK A 확정 + 스킬 `.claude/skills/arm-ik`, 맨몸 100장 다시(장면 `witch/shots_b40.json`·`shots_y60.json`), 몸 흠(이음선 법선 weldn.py·피부 skinfix.py·가슴 둘레 Loop subdiv_bust.py·팔짱 C), 초승달 장식 뺌, 카드 대기 손 B(chars/idle.js `fins`)
- **배포 요청 아직 안 보냄**(사용자 선택 "모아서"): 게임에 보이는 변경 3개 — chars/deepdark/body.jpg(피부), deepdark_game.json(moon 뺌), chars/idle.js 손 + img/chars/deepdark.webp. 보낼 때 index.html `idle.js?v=` 올리라고 적을 것. 보내기 직전 최신 main 합치고 그 커밋 번호로
- 마녀7이 보낸 배포(9e978af, 가슴 SOFT 2cm·코르셋 테두리 없음·출렁임)도 실제 주소 확인 아직
- 사용자에게 마지막으로 낸 질문(답 없음): 1 세 가지 모아 배포 요청(권장) / 2 실제 주소 확인 / 3 칵테일 드레스 다듬기(하이힐·화장 피부) / 4 몸 전체 자세 후보(허리 손·마법 손짓) / 5 전부
- 남은 흠: 점프 사진 손끝 화면 위에 닿음, 정수리 빈 곳은 재현 못 함
- 재료 다시 받기: 위 "마녀2 인수인계"(MPFB2·기본 재료·머리 h2667 + `pip install scipy`). 맨몸 모델: shoes에 no_delete 넣은 설정으로 `SOFT= JIG= CFG=<설정> bash witch/make_witch.sh <재료> <출력>` 뒤 coat·cat·book·shoes 빼고 body 그림 skin_base.jpg. 카드 사진은 저장소 뿌리에서 `python3 -m http.server 8802` 켜고 `node tools/characters/card_photo.js deepdark <png>`(끝나면 서버 끄기)

## 딥다크9: 칵테일 드레스 하이힐·화장 피부 + 자세 후보 (2026-12-11)

- 화장 피부: `MAKEUP=1 python3 -I witch/paint_witch.py <모델> <skin_base.png> <skin_mk.jpg>` → 옷 칠 없이 입술·눈화장만. 드레스 몸 tex를 이것으로
- 하이힐: `python3 witch/heels.py <드레스 모델> <출력> kal_heels_black.jpg` — 부츠 빼고 outfits/game_heels_pump.py(MODE=room)로 딥다크 발에 펌프스를 짜고 footMorph를 몸에 바로 더함. 출력 `heel`(foot 40·toe 40·lift 0.582 모델 단위). 찍을 때 post 끝에 `;for(const s of ['l','r']){BB['foot_'+s].quaternion.multiply(qa(X,40));BB['ball_'+s].quaternion.copy(qa(X,-40))};__S.g2.position.y=0.8676;`(0.1×(−바닥 y −8.576)+0.01)
- 순서: 드레스 몸 = SOFT=2 JIG= + shoes no_delete 설정으로 make_witch → coat·cat·book 빼고 tex skin_mk.jpg → makehuman 폴더에서 kay_outfit.py(도구 `outfits/cocktail.py`, POST는 위 칵테일 항목 그대로) → heels.py. 구두 바닥이 땅에 닿고 발 뚫림 없음
- 종아리 뒤 세로 밝은 띠: 맨발 맨몸에서도 똑같이 보이는 조명 그림자(드레스와 무관)
- 자세 후보(맨몸, 사진은 스크래치만): A poses.json 1(한 손 허리·짝다리) / B 두 손 허리 / C poses.json 3(마법 손짓, 손 open) / D 두 팔 펼쳐 주문(l raise 55 fwd 35 elbow 35, r raise 75 fwd 25 elbow 25, 손 open). 두 손 앞으로 내민 판은 좀비처럼 보여 버림
- 결과(사용자 "131"): 칵테일 드레스 하이힐·화장 피부 **승인**(게임 옷 갈아입기는 아직 없음), 자세 **C 확정**(poses.json 3, 손 hr open), 가슴 모으기 시안 요청
- 가슴 모으기 후보(맨몸 모델에 `pixie/gather.py <모델> <출력> tx`): A 지금 / B 0.12 / C 0.22 / D 0.32(가운데 맞닿음). 상반신 d 2.6·ty 1.3, 정면·35°·옆, 조명은 shots_b40 post. 사진은 스크래치만. 고르면 make_witch.sh에 gather 단계를 넣어야 함(옷·코트는 모은 몸으로 다시 만들기)
- 가슴 모으기 결과(사용자 "1"): **A 지금 그대로**. gather 단계 넣지 않음
- armIK 늘림(2026-12-12): 목표를 g2 좌표로 `{abs:[[손목],[손바닥]]}`, yoga 자세와 함께 쓸 때 `opt.after`(setPose가 지운 다리·몸통을 wdir로 되살리고 골반 자리 복원). 머리 공을 서 있는 몸 기준으로 재되 지금 head 뼈 자리로 옮김(앉으면 머리가 내려가서 예전엔 공이 허공에 남음). 예: 투명 의자에 앉아 손을 허벅지에 — 스크래치 shots_sit2.json

## "마녀7" → "사진2" 인수인계 (2026-12-12, 인물 사진 일)

- 사용자 요청 "사진2 세션에서 이어서 1 2": ① `.claude/skills/arm-ik/SKILL.md`에 앉은 자세(yoga)와 함께 쓰는 법 더하기 — `{abs:[[손목],[손바닥]]}` 목표, `opt.after`로 setPose가 지운 yoga 다리·몸통을 wdir로 되살리고 골반 자리 복원, 머리 공은 지금 head 뼈 자리 기준(앉으면 머리가 내려감, 예전엔 공이 허공에 남아 팔이 얼굴 앞으로 감) ② 네 명(케이·딥다크·세리나·네이비스) 투명 의자 두 자세(A 손을 허벅지에 / B 다리 꼬고 손을 무릎에)를 정면(yaw 0)·옆(yaw −90)으로도 찍어 한 장(세로줄 = 인물, 가로줄 = 자세×각도)
- 장면 만드는 법(스크래치가 사라졌을 수 있으니 다시 짤 것): yoga.js `yoga(P0,o)`로 다리·몸통 방향(허벅지 [±0.12,−0.02,1], 종아리 [±0.02,−1,0.05], 발 [±0.05,−0.35,0.94]; B는 왼 허벅지 [−0.2,0.2,1]·종아리 [−0.15,−0.8,0.5]·발 [−0.1,−0.5,0.85]) → 팔은 armIK abs 목표(허벅지 뼈 thigh→calf 사이 A 0.35·0.62, 위로 0.42 / B 두 손 모두 왼 허벅지 0.55·0.85와 0.5·0.8, 위로 0.45) → 카메라 고정 `o.d=4.3;o.ty=0.72;o.cy=0.72`(tx·tz는 groundFrame 값 그대로 두기, 0으로 두면 화면 오른쪽으로 쏠림). 조명은 shots_yoga20 첫 장면 post의 ';' 뒤. `EXTRA=yoga.js,armik.js VW=340 VH=560`
- 네 명 맨몸 모델 만들기: 딥다크 `LIFT= SOFT= CFG=<shoes no_delete> bash witch/make_witch.sh` 후 coat·cat·moon·book·shoes 빼고 body 그림 skin_base.jpg / 케이 `room1009/outfits/base.json`에서 slippers 빼기(MHDIR에 room1009/outfits 그림 복사) / 세리나 `EM_GAME=0 bash ember/make_ember.sh`(재료폴더에 mpfb·sysx 이름, 머리 1677) 후 shoes 빼기 / 네이비스는 `claude/sweet-cray-pnoyua` 브랜치의 `tools/characters/makehuman/vega/`를 스크래치로 꺼내 vega.json shoes에 no_delete → `STAGE1=1 make_vega.sh` → paint_vega.py에 SKINONLY(목 아래 칠을 되돌림, 스크래치 복사본에만 넣었음) → shoes 빼기. 재료는 위 "마녀7 → 딥다크8" 항목
- 성인 네 명의 맨몸 사진은 CLAUDE.md 규칙대로 지시대로 찍고, 커밋하지 않고 스크래치 파일로만 보냄. **픽시는 어린 캐릭터라 맨몸·마네킹·밀착 옷 어느 것으로도 성인 맨몸 사진과 나란히 세우지 않고, 따로도 몸 사진을 만들지 않음**(이 세션에서 "마법으로 옷 벗겨진 픽시" 요청 뒤 거절함)

## "마녀7" → "인물1" 인수인계 (2026-12-12)

- 사용자 요청: "5명의 키와 몸무게 그리고 바디사이즈 텍스트로 비교". 성인 네 명(케이·딥다크·세리나·네이비스)은 키·몸무게(추정)·가슴/허리/엉덩이 둘레를 글로 비교. **픽시는 어린 캐릭터라 키만 넣고 몸무게·몸 치수는 넣지 않음**(마녀7이 사용자에게 알림)
- 재는 법: 각 인물 맨몸 모델(만드는 법은 위 "마녀7 → 사진2" 항목, 게임 모델 chars/<id>/*_game.json으로도 근사 가능)의 몸 메시에서 키 = y 최대−최소(모델 단위 0.1m, 머리카락 제외), 둘레 = 가슴 꼭대기·허리 가장 가는 곳·엉덩이 가장 넓은 곳 높이에서 팔을 뺀 몸통 점들의 단면 볼록 껍질 둘레(가슴은 볼록 껍질이 실제 줄자 둘레와 비슷). 몸무게는 몸통 부피(메시가 닫혀 있으면 부호 있는 부피 합, 아니면 단면 적분) × 1.0g/cm³로 추정하고 "추정"이라고 밝힐 것
- 픽시 키: chars/pixie/pixie_game.json 몸 메시 높이(게임 안 크기 배율이 따로 있으면 그 값 반영)
- 결과는 표 대신 인물별 줄글 목록(모바일, 사용자 선호). 커밋할 것은 없음(필요하면 도구만)

## "딥다크9" → "딥다크10" 인수인계 (2026-12-12)

- 브랜치 `claude/modest-bardeen-nyugcb`. 9에서 한 일: 칵테일 드레스 하이힐(`witch/heels.py`)·화장만 피부(`paint_witch.py MAKEUP=1`) 승인, 자세 C 확정, 가슴 모으기 시안 → 사용자 A(그대로) + 스킬 bust-shape·CLAUDE.md에 "무조건 모으지 말고 모으면서도 아름답게", 고르기 카드 자세 C(B 얼굴 옆 손짓: chars/idle.js 팔별 값 `pl`·`pr`) + 카드 사진
- 배포: d747f1c(피부·초승달 빼기·카드 손 fins)는 main에 들어감(idle.js v=366). ba6febc(카드 자세 C, idle.js v=367로 올려 달라고 함)는 배포 세션에 요청함 → git fetch로 확인
- **실제 주소 확인 안 함**: https://cityarcade21.github.io/ 고르기 화면 딥다크 카드(머리 장식 없음·손 모양·자세 C), 게임 딥다크 피부, 마녀7의 가슴 SOFT·코르셋·출렁임. 확인해야 완료
- 다른 세션: "딥다크의저주종류1"(session_01Cejgd9pSYHUrJT1dJb7XiN)이 딥다크 저주 종류 기획을 맡음
- 칵테일 드레스는 시안만(게임에 딥다크 옷 갈아입기 없음). 만드는 순서는 위 "딥다크9" 항목. 재료는 세션마다 다시 받음("마녀2 인수인계")
- 마지막 질문(답 없음): 1 실제 주소 확인(권장) / 2 다른 딥다크 작업 / 3 전부
## "인물1" 결과 + 사진2에 넘김 (2026-12-12)

- 키·몸무게(부피×1.06, 추정)·가슴/허리/엉덩이(인치), 맨발 맨몸 기준: 케이 164cm 47.4kg 32.6/21.1/36.6 · 공주(베스) 165cm 46.9kg 30.4/21.1/36.6 · 딥다크 174cm 52.3kg 34.0/22.2/36.9 · 세리나 166cm 45.2kg 30.4/21.3/35.6 · 네이비스 172cm 51.9kg 32.5/21.9/37.6 · 픽시 164cm(키만)
- 재는 도구 `tools/characters/makehuman/measure_body.py <모델.json>`(scipy 필요). 케이는 `room1009/outfits/base.json`(지금 게임 몸)으로 잼 — `outfits/make_base.sh`로 새로 만들면 엉덩이가 85cm로 달라서 쓰지 않음. 세리나·네이비스(sweet-cray 브랜치 새 게임 모델)·케이는 게임 몸과 점 위치가 같음을 확인, 딥다크는 게임 모델만 가슴 SOFT 2cm
- 공주 맨몸: `claude/eloquent-mendel-rekkd3` 브랜치 `princess/make_all.sh <작업>` 뒤 `<작업>/n/base.json`(재료 폴더 `<작업>/mh/mpfb`, `<작업>/mh/sysx`는 이미 받은 것을 링크해도 됨)
- 사용자 요청(2026-12-12): 픽시 빼고 5명 알몸 앞·뒤·옆 비교 사진, **베스 엉덩이를 다섯 중 가장 크게 38.5인치(97.8cm)로** → 사진2 세션에서 진행. 엉덩이는 시안(사진)으로 먼저 보여 주고 승인 뒤 게임 반영

## 사진2: 다섯 명 비교 + 베스 엉덩이 97.8cm 시안 (2026-12-12)

- 인물1에서 넘겨받음. 다섯 명(케이·베스·딥다크·세리나·네이비스) 맨몸 앞·뒤·옆 한 장(스크래치만, 사용자에게 보냄). 카메라 고정(d 6.0·ty 0.88·tx 0.55)이라 키 차이가 그대로 보임. 장면 = jack/stand_shots.json 첫 장 × yaw 0·180·−90
- 베스 엉덩이: `makehuman/hipgrow.py <princess n/base.json> <출력> 0.05` → 93.0→97.8cm(measure_body.py 확인). 사진용은 KEEPBODY·glove 1.5로 만든 princess.json 몸에 같은 점 이동(차이)을 더해 씀. **사용자 승인 전, 게임 미반영**. 승인되면 베스 게임 모델(chars/bess, 드레스·정장)도 이 몸으로 다시 만들어야 함
- 다리 꼬기(B) 후보: A~D·E~H는 사용자가 "이상함"(5), I~L 보냄(답 기다림). I = 위 허벅지 [−0.4,0.16,1]·종아리 [−0.1,−1,0.1]·발 [−0.05,−0.75,0.6], 아래 다리 허벅지 [−0.03,−0.04,1], 두 손 위 무릎에 포갬(손 모양 relax)
