# 롱폼(유튜브 가로 영상) — 세션 "롱폼1"(2026-12-12)

- 내용: 케이·세리나·베스 세 명이 함께 나와 각자 자기소개(사용자: "3명 같이 나오는 것")
- 장소: 맨해튼 브라이언트 파크 **B 잔디밭 앞 길**(사용자 선택), 여름 15시(`?city=manhattan&hour=15&date=2026-07-01`)
- 화면: 무릎 위까지, 세 사람이 붙어 섬(세리나 반 걸음 뒤). 케이 손 허리·한 다리에 무게, 세리나 반대 다리에 무게, 베스 두 손 모음
- 찍기: `POSE=tools/longform/pose_trio.json FOV=42 node tools/longform/trio_shot.js <폴더> '[["B",[244.2,1.55,816.3],[244.1,1.27,814.0],[[243.45,814.2,22],[244.05,813.8,0],[244.8,814.2,-22]]]]'`
- 대본 초안: `docs/longform_script.md`(72줄, 예능식 끼어들기·놀리기·칭찬, 승인 전)
- 1화 영상 완성(2026-12-12, 3분 24초, 1920×1080 30fps, 영어 목소리+한글·영어 자막, 예능 자막). 배경음악 없음
- 만드는 순서: ① `tools/longform/ep1.json`(대본) ② `venv/bin/python tools/longform/voices.py tools/longform/ep1.json <kokoro모델> <wav폴더>`(목소리는 게임과 같음: 케이 af_bella 1.05, 세리나 af_sarah 1.0, 베스 isabella5:nicole5 0.88) ③ `timeline.py ep1.json <wav폴더> <폴더>` → timeline.json·voice.wav ④ `node tools/longform/render.js timeline.json <한글글꼴 NotoSansKR> 부분.mp4 시작초 끝초 30`(두 부분 동시, 장당 약 0.3초) ⑤ ffmpeg concat + voice.wav(loudnorm -16)
- 연출: 1.6초 넘는 한 사람 줄은 그 사람 가까이, 짧은 줄·행동은 셋 다. 듣는 사람은 말하는 사람 쪽으로 고개, 가위바위보 팔·글자, 세리나 손바닥 불꽃, 예능 자막은 render.js CAP
- 고친 판(2026-12-12 사용자 요청): ① 말할 때 입이 열림(목소리 크기에 맞춤. 입술 선 y≈6.98에서 위·아래 점을 이웃 높이로 갈라 아랫입술·턱만 내림, 윗니·입 속 덩어리는 머리뼈에 붙임. 입만 크게 보는 시험은 `MT=1 node tools/longform/render.js … <접두어>` → 18장) ② 얼굴이 잘리지 않게 말하는 사람 쪽으로 다가가되 세 얼굴이 다 들어올 때까지 물러섬 ③ 예능 자막은 얼굴을 피해 놓음 ④ 베스 엉덩이 흔들기(줄 6·40·55·65·68·71)
- 세션 "롱폼b팀1"(session_01CejgdB6WxBSKs7LbmmbK4n)·"롱폼c팀1"(session_01CejgdDFYy92XQrwJFbyF58)을 이 브랜치에서 만듦(사용자 요청, 할 일은 사용자가 직접 줌)
- 세 번째 판(2026-12-12 사용자 요청, 3분 40초, 대사 76줄): ① 자막은 한 번에 한 줄(앞 줄 잔상 없앰) ② 베스 엉덩이 흔들기는 말하면서가 아니라 "제대로 보여 준다" 한 뒤 뒤돌아서(줄 59~63, 화면 H = 베스 뒷모습만) ③ 한 사람 줄(1.3초 넘음)은 U 상체 → G 셋 → F 얼굴을 번갈아. U·F·H는 옆 사람을 숨겨 잘린 얼굴이 안 나오게 함(render.js FORCE로 줄마다 화면 지정)
- 대본을 고치면: `python3 tools/longform/parse.py docs/longform_script.md tools/longform/ep1.json` → voices.py → timeline.py → render.js(세 부분 동시 약 15분). 줄 번호가 바뀌면 render.js의 CAP·FORCE·특수 줄 번호(8 가위바위보, 12 불꽃, 54, 60·63 엉덩이, 72 고민, 77 끝)를 함께 고친다
- 네 번째 판(2026-12-12 사용자 요청, 대사 71줄): 세리나 손바닥 불꽃 삭제("어색함", 대사 "There is now."도 뺌), 베스 엉덩이 흔들기 장면 삭제("나중에 개선"). render.js 특수 줄 번호는 8 가위바위보, 53 동시 반응, 66 고민, 71 끝
- 남은 것(사용자 선택 전): 배경음악, 섬네일, 세리나 자세 후보, 2화 대본, 베스 엉덩이 흔들기 개선

## 2화 — 잭·오크·픽시 자기소개 (2026-12-12, 사용자: "잭 오크 픽시 동일하게 롱폼")

- 장소·화면·형식은 1화와 같음(브라이언트 파크 B, 여름 15시). 왼쪽부터 잭(suit_01)·오크·픽시. 대본 `tools/longform/ep2.json`(74줄, 읽기용 `docs/longform_script2.md`), 3분 32초
- 목소리는 게임과 같음: 잭 am_onyx 1.0, 오크 bm_george .86, 픽시 af_jessica 1.1(`voices.py`에 j·o·p 추가)
- 만드는 순서는 1화와 같고 ④만 `node tools/longform/render2.js timeline.json <한글글꼴> 부분.mp4 시작초 끝초 30`(1화 render.js를 복사해 인물·연출만 바꿈, 자세 `pose_trio2.json`). 세 부분(0~83.65, ~165.63, ~끝)을 동시에 돌림
- 화면은 1화 세 번째 판과 같은 방식(W·G·U·F, U·F는 옆 사람 숨김). 줄마다 화면 지정은 render2.js FORCE, 예능 자막은 CAP. 특수 줄 번호: 8 동전, 22 다람쥐, 29 잭 딴 데 봄, 40 낙엽, 54 동시 반응, 56~60 요정 가루, 69 고민, 74 끝
- render2.js에서 달라진 것: 입술 높이·머리 크기를 인물마다 찾아 입 벌리기(오크는 얼굴이 그림이라 웃는 선 아래에 어두운 입을 그림, 잭은 윗니 안 그림), 키가 달라 듣는 사람이 올려다보거나 내려다봄, 세 머리(오크 가지 끝까지)가 다 들어오게 카메라가 물러섬, 동전·낙엽·요정 가루(2D 별), 픽시 통통 뛰기
- 주의: 게임이 다 켜지기 전에 찍으면 밤으로 찍힌다 → render2.js는 낮밤이 적용될 때까지 기다림(render.js·trio_shot.js에는 아직 없음)
- 시험: `MT=1`(입 모양 18장), `SHOTS=초,초`(그 시각 그림만), `FACE=j|o|p`
- 촬영 도구 `trio_shot.js`는 `CH=jack,oak,pixie FIT=suit_01,,`로 인물을 바꿀 수 있음

## 3화 "수상한 셋 자기소개" — 세션 "롱폼c팀1"(2026-12-12)

- 나오는 사람: 블랙레이(게임 안 이름은 아직 blackred, 사용자가 2026-12-12 "블랙레이(블랙레드에서 변경)"이라고 함. 영상 표기 BLACKRAY)·네이비스·딥다크. 장소·화면·형식은 1화와 같음. 서는 순서 왼쪽부터 네이비스·블랙레이(키가 커서 가운데, 반 걸음 뒤)·딥다크
- 대본: `docs/longform_script_ep3.md`(70줄), 원본 `tools/longform/ep3_build.py` → `ep3.json`
- 만드는 순서(1화 도구의 c팀 판): ① `python3 tools/longform/ep3_build.py` ② `venv/bin/python tools/longform/voices_c.py tools/longform/ep3.json <kokoro모델> <wav폴더>`(목소리는 게임과 같음: 블랙레이 am_puck 5:am_fenrir 5 속도 1.08, 네이비스 af_kore 0.92, 딥다크 af_nicole 0.9) ③ `timeline_c.py ep3.json <wav폴더> <폴더>`(행동 줄 길이는 대본의 dur) ④ `node tools/longform/render_c.js timeline.json <NotoSansKR.ttf> 부분.mp4 시작초 끝초 30`(세 부분 동시) ⑤ ffmpeg concat + voice.wav(loudnorm -16)
- render_c.js가 render.js와 다른 점: 인물·자세(`pose_c.json`), 네이비스 손바닥 레이저(줄 19~20), 딥다크 저주로 블랙레이 음소거(줄 53~54, 화면 보라빛·손 위 보라 구슬), 블랙레이 자막 가리키기(줄 45). 입 자리는 케이 머리 기준 값이라 인물 파일의 머리뼈 자리 차이만큼 옮겨서 찾음(안 옮기면 네이비스·딥다크 입이 안 열림). 블랙레이는 가면이라 입을 열지 않음
- 시험: `STILLS=초,초 node render_c.js … <접두어>`(그 시각 장면 jpg), `MT=1 …`(입 시험 18장), `DBG=1 …`(입 찾기 수치)

## 4화 "아홉 명 자기소개" (2026-12-12, 사용자: "9명 다 나오게, 롱폼1 참고, 케이가 한 명 한 명 소개하는데 이놈저놈이 딴소리로 방해")

- 케이 옷은 기본 흰 티+분홍 요가 반바지(fit=tee, 2026-12-12 사용자 요청)
- 1~3화 아홉 명이 한 줄(살짝 굽은 줄)로 섬. 왼쪽부터 오크·잭·세리나·베스·케이·픽시·네이비스·블랙레이·딥다크. 장소는 1화와 같음
- 대본: `tools/longform/ep4_build.py` → `ep4.json`(109줄, 읽기용 `docs/longform_script_ep4.md`), 3분 54초. 2판(사용자 "다른 영상에 나온 얘기 자제"): 1~3화 얘기(핫도그·가위바위보·궁·차 문·다람쥐·도토리·동전·반짝이·레이저·말수 세기·녹스 나이·옛 이름·darling 등)를 빼고 새 얘기. 4화 대본을 다시 쓸 때도 1~3화 대본과 겹치지 않게 확인
- 만드는 순서: ① `python3 tools/longform/ep4_build.py` ② `python tools/longform/voices.py tools/longform/ep4.json <kokoro모델> <wav폴더>`(voices.py에 r·n·d 추가, 아홉 목소리 모두 게임과 같음) ③ `python tools/longform/timeline_c.py ep4.json <wav폴더> <폴더>`(동시에 말하는 줄은 소리를 반으로) ④ `node tools/longform/render4.js timeline.json <NotoSansKR.ttf> 부분.mp4 시작초 끝초 30`(네 부분 동시, 조각 앞 1.5초를 미리 돌려 이음매가 튀지 않음) ⑤ ffmpeg concat + voice.wav(loudnorm -16)
- render4.js: 입은 공용 입 모듈 `tools/characters/mouth.js`(브랜치 claude/ecstatic-darwin-hvocsj에서 가져옴, 스킬 talk-mouth). timeline_c.py가 줄마다 다섯 띠 소리 세기(F)를 넣고 Mouth.track(peak .8)으로 벌림·오므림. 화면 W 아홉 다 / G 말하는 사람과 양옆 / U 상체 / F 얼굴. 사람을 숨기지 않음(사용자 "사람이 있다가 사라지는 오류", 화면 가장자리에 옆 사람이 걸쳐도 둠). 고개는 사람마다 반응 시간(0.15~1.1초)·속도가 다르고 일부는 반만 돌리거나 딴 데를 봄(사용자 "고개 다 같이 움직이는 거 어색"), 딴소리 때 보는 곳은 LOOK 표. 세리나 옷은 fit=coat(빨간 코트, 지금 사이트는 코트·군복 무작위). 특수: 54 블랙레이 손 흔듦, 64 정적(W), 89~90 케이 고개 숙임(F), 94 뒤로 다 같이 오른쪽(아이스크림 트럭) 봄
- 3판(2026-12-13 사용자 "롱폼d2에서 픽시·블랙레이 패치 받아서 다시, 자막은 영어 아래 한국어"): main 합침(픽시 고친 모델·블랙레이 바이저·입 모듈), 주소 cityarcade21.com, 자막 영어 위(흰 54)·한국어 아래(노랑 42)
- 시험: `STILLS=초,초`, `MT=1`(입 열고 닫은 얼굴), `DBG=1`
- **인수인계 롱폼d팀1 → 롱폼d2(2026-12-13)**: 브랜치 `claude/longform-ep4-nine`. 3판 영상 완성·전송함(3분 54초). 다시 만들 때 준비: ① 스크래치에 venv(`python3 -m venv venv && venv/bin/pip install kokoro-onnx soundfile numpy`), kokoro 모델(github.com/thewh1teagle/kokoro-onnx 릴리스 model-files-v1.0의 kokoro-v1.0.onnx·voices-v1.0.bin), 글꼴(raw.githubusercontent.com/google/fonts/main/ofl/notosanskr/NotoSansKR%5Bwght%5D.ttf) ② `python3 tools/longform/ep4_build.py` → `venv/bin/python tools/longform/voices.py tools/longform/ep4.json <모델> <wav>` → `venv/bin/python tools/longform/timeline_c.py tools/longform/ep4.json <wav> <폴더>` ③ render4.js 네 조각 동시(약 15분, 0~58.55~117.1~175.65~234.2) → concat + voice.wav loudnorm, 보낼 판은 crf 26
- 사용자에게 물은 것(아직 안 고름 = 안 함): 1 예능 자막(분홍)이 몸 위에 얹히는 자리 고치기, 2 대본 고치기, 3 섬네일, 4 전부

## 예능 꽁트 '하루 분식집' (2026-12-26, 사용자: "런닝맨·무한도전 같은 예능, 무한도전 꽁트처럼")

- 사용자가 정한 것(모든 판 공통):
  - 한국 분식집(떡볶이·김밥)을 차려 하루 장사하는 꽁트. **재미가 없으면 만들 필요가 없음**. 4화의 분홍 예능 자막 같은 재미를 살림. 실패·놀림만 하는 부정적인 웃음도, 너무 착하기만 한 것도 아님(정신없지만 굴러가는 가게)
  - 나오는 인물은 **여섯 명**: 케이·블랙레이·세리나·베스·픽시·딥다크. 오크·잭·네이비스는 뺌
  - 배경은 **전부 3D**(간판 글자까지. 2D 그림·사진 배경 금지). 인물은 최신 게임 모델(실제 사이트에서 불러옴)
  - 한 화면에 다 세우지 않고 몇 명씩 나왔다 바뀜. 직원이 **일렬로 서 있으면 안 됨**(앞뒤 깊이·몸 방향·일하는 자세를 다르게). 사람들을 멀리 흩지 말고 모아서 풀샷이 커지지 않게
  - 카메라: 정면·옆·가까이(한 명)·둘·뒤에서 등 여러 대. 너무 자주 바뀌면 정신없으니 5~7초마다, 웃음 줄에서만 짧게
  - 글자는 **한글이 기준**: 자막은 한국어 크게 위(흰 58)·영어 작게 아래(노랑 34), 제목·장 이름·이름표·분홍 자막·무대 간판도 한글. 목소리는 게임과 같은 영어 목소리(voices.py)
- 도구: 대본 `tools/longform/ep_bunsik.json`(n·who·en·ko·cam·on·cap. cam은 render5.js의 CAMS 이름, on은 그 줄부터 보이는 사람, cap은 분홍 자막), 렌더 `tools/longform/render5.js`(4화 render4.js와 같은 방식: 실제 사이트를 열어 인물을 불러온 뒤 도시를 숨기고 원점에 3D 분식집을 세움. 무대는 0.1m 단위 상자·원기둥, 글자는 vt()가 작은 상자로 쌓음. POS 자리, ARM 일하는 팔 자세, CAMS 구도)
- 순서: voices.py → timeline_c.py → `STILLS=초,초 node render5.js <timeline.json> <글꼴> <저장>`로 몇 장 확인 → 네 조각 동시 렌더(40초에 약 8분) → ffmpeg concat + voice.wav(loudnorm -16)
- 1분 시험판 A(케이·잭·블랙레이 직원, 52초)를 보냄 → 사용자 지적으로 위 규칙이 생김. 그 뒤 10분짜리를 세션 다섯 개(Fable 높음)에 나눠 맡김
- **10분 3편 "떡볶이 대결"**(2026-12-26, 세션 "분식집 10분 3", 브랜치 `claude/bunsik10-3`, 9분 44초·256줄·여섯 장): 분홍팀(케이·픽시·베스) 대 검정팀(블랙레이·세리나·딥다크), 장마다 '심사 국자'를 다른 사람이 들고 편파 판정. 대본 원본 `tools/longform/ep_bunsik10_3_build.py`(→ `ep_bunsik10_3.json`, 읽기용 `docs/longform_script_bunsik10_3.md`), 시간표 `timeline_bunsik10_3.py`, 렌더 `render5_3.js`(무대 여섯 곳, 구도 '사람들@방위,높이각,거리배수' 자동 계산, 컷 규칙, 분홍 자막 자리 찾기. 시험 `CHECK=1` 자동 검사 약 30초·`STILLS=shots` 컷마다 한 장). 목소리는 build에 json 경로를 줘 만든 소리용 대본으로 voices.py를 돌림(tteokbokki·kimbap·onigiri는 소리 나는 대로). 밝기는 D판에서 사용자가 고른 A(LUM 0.8·STG 0.85, 바닥·탁자 색은 더 낮춤). 2판(2026-12-27 사용자 "배경음악이랑 효과음, 컷수 두배"): render5_3.js가 컷을 자동으로 두 배쯤 나누고(SHOTS), `sound_bunsik10_3.py`가 장마다 다른 배경음악과 효과음을 직접 합성해 mix.wav로 섞음(말할 때 음악이 작아짐)
