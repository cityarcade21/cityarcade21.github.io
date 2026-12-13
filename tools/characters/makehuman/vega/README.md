# 베가 (VEGA, 분홍 피부 사이보그 여성 캐릭터, 2026-12-11 시작, 게임에는 아직 넣지 않음)

- 사용자 요청 "새인물 네뷸라" → 실제 캐릭터 그대로는 만들지 않고 그 분위기의 새 인물로(블랙레드와 같은 방식). 시안 `docs/mockups/cyborg_char.png` A안(분홍 피부·흰 줄 머리·금속 팔), 이름 VEGA(임시)
- 이번 범위: 3D 모델 시안까지. 대사·목소리·게임 연결은 모습 확정 뒤
- 만들기: `bash make_vega.sh <재료폴더> <출력폴더>`(재료는 `../README.md` 1번. 재료폴더 안에 `mpfb/mpfb/data`와 `sys/`가 있어야 함, 약 1분). 모양 값은 `VG_LOOK=looks/v2.json`. 사진: `MHDIR=<출력> MODEL=vega.json python3 ../gallery/run.py stand_shots.json <접두어>`(정면·비스듬히·뒤·얼굴 2)
- 몸(`vega.json`): 여자 몸, 근육 40%, 키 172cm, 광대·눈꼬리 올림. 눈썹·머리카락 없음, 속눈썹만. 옷 없이 맨몸을 슈트처럼 칠함
- `paint_vega.py`: 분홍 피부(기본 여자 피부 그림의 밝기를 빌림, 입술은 자주), 어두운 보라 슈트 + 호박색 V 목선·옆구리·다리 바깥 띠·벨트 버클, 왼팔(+x)은 어깨부터 손끝까지 은색 금속 + 강철 마디, 머리 오른쪽(-x) 은판, 오른눈 둘레 고리, 볼 이음선
- `gear_vega.py`: 머리 가운데 줄(crest, 살갗을 부풀린 껍질), 은판(plate, 얇은 껍질), 왼어깨 덮개(gear, 공 + 점). 그림 `vg_gear.png`
- 눈: 기본 갈색 눈 그림을 흰자 어두운 보라·홍채 호박색으로 바꿈. 신발: shoes03을 어둡게

## 시안 4개 (`docs/mockups/vega_v1_4.jpg`, looks/v1~v4.json)

- 1 흰 줄 + 오른쪽 은판 + 눈 고리 / 2 높은 흰 줄, 은판 없음 / 3 양쪽 은판 + 호박색 줄, 눈 고리 없음 / 4 진한 자홍 피부 + 청록 띠
- 값: skin·suit·trim(색), crest(줄 반폭), crestH(줄 높이), crestcol(w 흰·a 띠 색), plate(0 없음·1 오른쪽·2 양쪽), ring, seams
- 알려진 흠: 머리 줄 앞 끝이 각짐(머리 점이 성김), 높은 줄(2번)은 옆에서 휘어 보임, 밝은 슈트 색은 빌린 천 결의 격자가 드러나 못 씀, 피부 명암이 밋밋함

## 온몸 기계 시안 4개 (2026-12-11 사용자: "피부는 보라색에 온몸 사이보그", `docs/mockups/vega_cyborg_4.jpg`, looks/n1~n4.json)

- 1 은색 온몸 / 2 검은 강철 + 호박색 빛 줄 + 양쪽 은판 + 턱 금속 / 3 흰 장갑판 + 청록 / 4 은색 팔다리 + 보라 몸통 + 턱 금속. 피부는 모두 보라(140,94,204), 얼굴만 살갗
- 값 추가: body('suit' 옷, 그 밖은 온몸 기계), armor(팔다리·목 아래 판 색), armor2(몸통 색), line(판 이음선 색), jaw(턱 금속), lip. 온몸 기계면 어깨 덮개가 양쪽(gear·gear2), 목은 강철 고리
- 묶기: `python3 sheet.py <사진폴더/> <저장.jpg> n1 n2 n3 n4`
- 흠: 신발이 아직 보라 부츠(금속 발 아님), 몸 굴곡은 사람 몸 그대로(판 두께 없음, 칠만)

## 장갑판 시안 3개 (2026-12-11 사용자: "3 + 옷은 어두운계열로" → "옷이 아니고 사이보그로", `docs/mockups/vega_plates_3.jpg`, looks/p1~p3.json)

- 칠만으로는 옷처럼 보여서(`docs/mockups/vega_dark_3.jpg`, looks/d1~d3) 두께 있는 판을 올림: `gear_vega.py`의 `plates`(가슴·골반·위팔·아래팔·허벅지·정강이, 이름 armor_*, 그림 `vg_plate.png` = 판 색|빛 색). 관절·배·목은 판 없이 속 뼈대(어두운 칠 + 갈비 줄)
- 1 검정 판 / 2 짙은 회색 판 / 3 짙은 보라 판. 빛 줄은 청록(가슴 V·벨트·허벅지 바깥·어깨 점·눈 고리)
- 값: plates, platecol, plateH(판 두께 0.1). 찍을 때 판에 금속 느낌을 주는 줄을 `../gallery/enh.js`에 한 줄 넣음(이름이 armor·gear로 시작하면 metalness .55)
- 흠: 가슴 V 빛 줄이 계단처럼 각짐(점마다 색을 줘서), 신발은 회색 부츠(금속 발 모양 아님), 판이 사람 몸 굴곡 그대로

## 확정 (2026-12-11 사용자 선택: 장갑판 1번 검정 판)

- looks/final.json(make_vega.sh 기본값), 그림 `docs/mockups/vega_final.jpg`
- 다듬은 것: 머리 줄을 가운데 선을 따라 따로 짠 매끈한 띠로(crest), 가슴 V 빛 줄을 판 위에 얹은 따로 된 띠로(armor_glow), 부츠를 판 색에 맞춰 어둡게
- 남은 것(사용자가 고르면): 게임용 가벼운 모델(decimate.py), 고르기 카드 시안, 이름·소개 문구·대사·목소리, 게임 연결(PO 세션). 발은 부츠 모양 그대로

## 체형 10종 (2026-12-11 사용자: "가슴 엉덩이 크게 다르게 10종", `docs/mockups/vega_body_10.jpg`)

- `bodies/b01~b10.json`(조절값 덮어쓰기), `VG_BODY=bodies/b05.json bash make_vega.sh ...`. 조합은 `bodies/combos.json`(가슴 단계 B1~4, 엉덩이 단계 H1~4). 확정 전 기본(vega.json)은 B1보다 작음
- B: 가슴 maxcup 평균·단단함 값 0.45·0.25 × (0.7 / 1.0 / 1.3 / 1.6). H: 엉덩이 부피·골반 둘레·골반 앞뒤 (.4,.2,.1) / (.7,.4,.25) / (1.0,.6,.4) / (1.3,.8,.5)
- 찍기 `body_shots.json`(비스듬히·옆·뒤), 묶기 `python3 body_sheet.py <사진폴더/> <저장.jpg>`
- 흠: 엉덩이를 키우면 허벅지 바깥 빛 줄이 끊겨 보임, B4는 가슴판 아래 끝이 들뜸
- 4×3 12종(사용자 요청 "4x3 12개", `docs/mockups/vega_body_4x3.jpg`): `bodies/g01~g12.json`, 조합 `bodies/grid.json`(가로 가슴 B1~4, 세로 엉덩이 H1~3 = 부피·둘레·앞뒤 (.4,.2,.1)/(.85,.5,.32)/(1.3,.8,.5)), 묶기 `grid_sheet.py`
- 체형 확정 후보(2026-12-11 사용자: "3인데 가슴 안 처지게"): `bodies/final.json`(make_vega.sh 기본값) = g03(가슴 3·엉덩이 1)에서 단단함 값을 최대 쪽으로(평균 .13·최대 .78), breast-trans-up .5, breast-volume-vert-up .5. 전후 비교 `docs/mockups/vega_body_lift.jpg`(A 전, B 후)

## 게임용 가벼운 모델 + 고르기 카드 시안 (2026-12-11, 사용자 선택: 체형 B 확정 후 다음 단계)

- make_vega.sh 마지막에 decimate.py + textures_game.py → `chars/vega/vega_game.json` + 그림 6장(합계 약 970KB). **게임에는 아직 연결 안 함**
- 부품은 두 덩어리로 합침: armor(판 + 가슴 빛 줄, armor.jpg), gear(머리 줄·은판·어깨 덮개, gear.jpg). 삼각형 41,706 → 9,860(몸 5,200·눈 320·속눈썹 160·부츠 1,080·판 1,700·부품 1,400). 판·부츠 속 몸 면은 지움(COVERS=shoes,armor)
- 처음 배분(몸 4,300·눈 200·부품 520)은 눈·입·머리 줄이 뭉개져서 늘림
- 비교 `docs/mockups/vega_game_cmp.jpg`(1 고해상도, 2 게임용). 흠: 가까이서 입 모양이 조금 달라짐(아랫입술), 부츠 윗단에 흰 틈
- 카드 시안 `docs/mockups/vega_card.jpg`(평소·허리 돌리기): `tools/tests/vega_card_shot.js <접두어>`(서버 8802, index.html·idle.js를 읽을 때만 고침. WHO는 케이 값 복사). 카드 4장이 390px에 들어가지만 소개 문구가 3줄이 됨 → 연결할 때 짧게("Half machine" 등) 정할 것. 대체 사진 img/chars/vega.webp는 아직 없음(`tools/characters/card_photo.js vega`)
- 연결할 때 바꿀 곳(블랙레드와 같음): index.html CHARS·heroChar·kayModel(dir·파일)·KA·옷 변경 화면 FC·heroLines/kaySay/kaySub, chars/idle.js WHO. 금속 느낌(armor·gear metalness)은 게임 재질에 따로 넣어야 함

## 이름 NAVIS + 3×2 카드 시안 (2026-12-11 사용자: "4번째는 요정이고 5번째가 네뷸라(이름은 네이비스) 3x2 배열로", "전부 다 하기")

- 게임 안 이름 NAVIS(네이비스, 영어 철자는 이 세션의 판단), id `navis`, 파일 `chars/navis/navis_game.json`. 도구 폴더 이름만 vega로 남음. 4번째 인물은 요정(PIXIE, 0.356 배포), NAVIS는 5번째
- 흠 고침: 부츠 밝기 폭을 줄여 윗단 흰 틈 없앰, 판 색을 조금 밝게(44,47,62: 카드에서 몸 윤곽), 얼굴 지키는 값 FACEW 2000·몸 5,600(삼각형 합 10,260). 아랫입술은 고친 뒤 가까이서 다시 확인 안 함
- 3×2 시안 `docs/mockups/navis_card_3x2.jpg`(왼쪽 a: 여섯째 칸에 "곧 추가" 카드, 오른쪽 b: 여섯째 칸 비우고 아래 띠 그대로). 도구 `node tools/tests/navis_card_shot.js <접두어> a|b`(서버 8802). 바뀌는 스타일: `#chList{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}`, `.chF` 높이 168px, 이름 17px(긴 이름 13px). a는 NEXT 단추와 붙어 여백 필요
- 소개 문구는 임시 "Half machine"
- 사용자 결정(2026-12-11): 3×2 배열 a안, 소개 문구 "Half machine". 게임 연결은 PO 세션에 요청함

## 대사·목소리·금속 발 후보 (2026-12-11, 세션 "네이비스2", 사용자 선택 기다리는 중)

- 목소리 후보 `docs/mockups/navis_voice_ABCD.mp3`(Kokoro, 잭과 같은 준비 `tools/voice/jack_lines.py`). 금속 울림 M = ffmpeg `aecho=0.8:0.75:11|17:0.35|0.25,highpass=f=140`
  - A af_kore 속도 .92, 효과 없음 / B bf_emma .95 + M / C af_nicole 1.0 + M + `flanger=delay=3:depth=2:speed=0.3:width=40` / D af_sarah .95, 음높이 0.9배 + 55Hz 사인 곱(0.7 섞음) + M
- 대사 말투 후보: A 기계 보고형 / B 건조한 비꼼 / C 반은 사람(기억이 스침). 고르면 잭과 같은 상황 19가지로 `docs/NAVIS_LINES.md`를 만들 것
- 금속 발 후보 `docs/mockups/navis_foot_4.png`(그림 원본 navis_foot_4.html): A 매끈한 장갑 발 / B 두 갈래 발끝 / C 굽 있는 칼날 발 / D 드러난 뼈대 발. 고르면 `gear_vega.py`에 발 부품을 만들고 shoes03을 뺄 것

## 사용자 선택 "1 1 1" (2026-12-11): 목소리 A, 말투 A(기계 보고형), 금속 발 A

- 대사 초안 `docs/NAVIS_LINES.md`(일반 상황 19가지 182줄, 승인 기다리는 중). 승인되면 Kokoro af_kore 속도 .92로 `sfx/navis/상황_번호.mp3`를 만들고 PO 세션에 연결을 넘길 것
- 금속 발 A 적용: `gear_vega.py`의 shoes 부분(LOOK foot 기본 'A'). 부츠(shoes03) 그림만 다시 칠하면 끈·밑창 턱 때문에 구두로 보여서, 부츠의 겉 크기만 재서 각진 판으로 새로 짬(발목 팔각 덮개 + 발등판 + 한 단 낮은 발끝판 + 밑창 + 발목 강철 마디 + 발등 빛 줄). 뼈 무게는 가까운 부츠 점에서 빌림. 부품 이름 shoes·그림 shoes.jpg 그대로라 게임 연결은 바뀌지 않음
- 그림 `docs/mockups/navis_foot_A.jpg`(옆·앞·뒤·전신). `chars/navis/`를 새 발로 바꿈(shoes 1,020삼각형, 합 약 10,200). 걷는 모습·게임 안 모습은 아직 확인 안 함

## 가슴 다시 정함 (2026-12-11, 세션 "네이비스3", 사용자: "가슴 크기·모양 조절, 벗겨서 조정")

- 판 뺀 몸: `gear_vega.py`의 LOOK `nochest`(1이면 가슴판 armor_chest·V 빛 줄 armor_glow만 뺌). 맨몸은 `STAGE1=1 bash make_vega.sh ...` 뒤의 `r.json`(칠 전 몸). 맨몸 사진은 저장소에 넣지 않음
- 찍기: 비스듬·정면·옆 가까이 `{"at":"spine_03","d":2.0,"cy0":0.05,"yaw":0|35|90}`, 조명 mood sunset(옆 빛이라 굴곡이 읽힘). 꼭지 색은 기본 피부 그림에 거의 없어서, model.json 몸의 src로 `targets/breast/nipple-point-incr` 점을 찾아 그 둘레를 피부 그림에 칠해 봄(미리보기 전용)
- 후보 1차(크기): A 3단계 / B 2단계 / C 1단계 / D 4단계, 모두 `breast-dist-decr` 1(가운데로 모음) + `breast-point-decr`(덜 뾰족). 크기 값(maxcup 평균·최대 단단함): 1단계 .07·.42, 2단계 .10·.60, 3단계 .13·.78, 4단계 .16·.96
- 후보 2차(작게): 작고 둥글게 (.04,.36 point-decr .5) / 더 작고 넓게 (.02,.22 point-decr .8 vert-up .3) / 위로 봉긋 (0,.40 point-decr .3 trans-up .8 vert-up .8) / 물방울 (.05,.48 vert-up 0)
- 후보 3차(작은 봉우리, "봉긋하게 꼭지로 이어지는 곡선"): (0,.40)에 point-decr 0, point-incr 0~.35, trans-up .8~1, vert-up .6~1, nipple-point-incr 0~.5
- **확정(사용자 선택 "1 2")**: 1차 A = 3단계 그대로 + `breast-dist-decr` 1 + `breast-point-decr` .5 → `bodies/final.json`, `chars/navis/` 다시 만듦(삼각형 10,200). 판 씌워 확인: 가슴판 아래 끝 자리는 예전과 같고 새로 들뜬 곳 없음
- **부피 줄이기(2026-12-11 사용자: "모양은 맞는데 크기를 줄여야 함. 크기는 전체 부피, 면적이 좁아지는 게 아님")**: `vega/bust_volume.py` — 가슴 밑면(꼭대기 둘레 반지름 0.85) 안쪽을 둘레 값으로 매끈하게 채운 '가슴 없는 벽'을 구하고, 벽에서 앞으로 솟은 양(z)만 s배. make_vega.sh의 `VG_BUSTZ`(기본 0.65, 끄려면 `VG_BUSTZ=""`). 후보 80/65/50/35% 중 **65%(B) 확정**. 처음 시도(가슴 단계 0 몸을 기준으로 줄이기)는 기본 몸에 남은 가슴 때문에 거의 줄지 않아 버림. 많이 줄이면(50% 이하) 옆에서 가슴 아랫선이 각져 보임
