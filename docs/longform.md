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
- render2.js에서 달라진 것: 입은 공용 입 모듈 `tools/characters/mouth.js`(스킬 talk-mouth, 브랜치 ecstatic-darwin에서 가져옴. 롱폼1 알림: 예전 방식은 입 속이 시커멓게 나옴)로 벌리고 목소리 wav의 다섯 띠로 음절마다 여닫음(wav 폴더는 timeline.json 옆 `wav/`, `WAV=`로 바꿈), 키가 달라 듣는 사람이 올려다보거나 내려다봄, 세 머리(오크 가지 끝까지)가 다 들어오게 카메라가 물러섬, 동전·낙엽·요정 가루(2D 별), 픽시 통통 뛰기
- 입꼬리 흰 자국(2026-12-12 사용자: 픽시 왼쪽 윗입술 옆): 입꼬리 바로 바깥 살 그림이 밝아 비스듬히 보면 흰 쐐기로 보임 → render2.js가 이 인물 몸 그림을 복사해 양쪽 입꼬리 둘레(입 모듈이 찾은 입술 선 끝 ±hw, yL 근처 점들의 그림 자리)를 그늘색으로 곱해 씀(오크 빼고). 확인 `TEXDBG=1`(그 자리 파랑 표시). 게임·입 모듈에는 반영 안 함
- 2026-12-13 픽시 게임 모델·그림 고침(main 26cc1a2c 법선·74fafb42 입꼬리 그림, 키 154cm)을 실제 사이트에서 그대로 받아 씀 → 위 입꼬리 덧칠은 기본 끔(`CORNER=1`로 켬). 실제 주소가 cityarcade21.com으로 바뀌어 render2.js도 그 주소를 씀
- 주의: 게임이 다 켜지기 전에 찍으면 밤으로 찍힌다 → render2.js는 낮밤이 적용될 때까지 기다림(render.js·trio_shot.js에는 아직 없음)
- 시험: `MT=1`(입 모양 18장), `SHOTS=초,초`(그 시각 그림만), `FACE=j|o|p`
- 촬영 도구 `trio_shot.js`는 `CH=jack,oak,pixie FIT=suit_01,,`로 인물을 바꿀 수 있음

## 3화 "수상한 셋 자기소개" — 세션 "롱폼c팀1"(2026-12-12)

- 나오는 사람: 블랙레이(게임 안 이름은 아직 blackred, 사용자가 2026-12-12 "블랙레이(블랙레드에서 변경)"이라고 함. 영상 표기 BLACKRAY)·네이비스·딥다크. 장소·화면·형식은 1화와 같음. 서는 순서 왼쪽부터 네이비스·블랙레이(키가 커서 가운데, 반 걸음 뒤)·딥다크
- 대본: `docs/longform_script_ep3.md`(70줄), 원본 `tools/longform/ep3_build.py` → `ep3.json`
- 만드는 순서(1화 도구의 c팀 판): ① `python3 tools/longform/ep3_build.py` ② `venv/bin/python tools/longform/voices_c.py tools/longform/ep3.json <kokoro모델> <wav폴더>`(목소리는 게임과 같음: 블랙레이 am_puck 5:am_fenrir 5 속도 1.08, 네이비스 af_kore 0.92, 딥다크 af_nicole 0.9) ③ `timeline_c.py ep3.json <wav폴더> <폴더>`(행동 줄 길이는 대본의 dur) ④ `node tools/longform/render_c.js timeline.json <NotoSansKR.ttf> 부분.mp4 시작초 끝초 30`(세 부분 동시) ⑤ ffmpeg concat + voice.wav(loudnorm -16)
- render_c.js가 render.js와 다른 점: 인물·자세(`pose_c.json`), 네이비스 손바닥 레이저(줄 19~20), 딥다크 저주로 블랙레이 음소거(줄 53~54, 화면 보라빛·손 위 보라 구슬), 블랙레이 자막 가리키기(줄 45). 입 자리는 케이 머리 기준 값이라 인물 파일의 머리뼈 자리 차이만큼 옮겨서 찾음(안 옮기면 네이비스·딥다크 입이 안 열림). 블랙레이는 가면이라 입을 열지 않음
- 시험: `STILLS=초,초 node render_c.js … <접두어>`(그 시각 장면 jpg), `MT=1 …`(입 시험 18장), `DBG=1 …`(입 찾기 수치)
- 3화 영상 첫 판 완성(2026-12-12, 3분 26초, 1920×1080 30fps). 긴 자막은 화면 너비에 맞춰 글자가 줄어듦(줄 62). 배경음악 없음


## 1화 인수인계 — "롱폼1" → "롱폼2" (2026-12-12 22시 50분 KST, 대화가 길어져 넘김)

- 지금 상태: 1화 네 번째 판 완성(3분 22초, 대사 71줄, 사용자에게 보냄). 불꽃·엉덩이 흔들기는 사용자 요청으로 삭제함
- 사용자가 고른 다음 일 "5 = 전부 다 하기":
  1. 배경음악: 가벼운 예능풍, 대사 아래 작게(저작권 걱정 없게 직접 만들기). 소리 합칠 때 voice.wav와 섞는다
  2. 유튜브 섬네일 1280×720: 시안 A~D를 한 장에 그려 번호로 고르게 함(CLAUDE.md: 디자인은 시안 먼저)
  3. 베스 엉덩이 흔들기 개선: 후보 A~D(뒤돌아서 흔드는 동작의 세기·속도·자세 차이)를 한 장에 나란히 → 고르면 대본 줄 59~63 장면을 되살려 넣음(지운 대사는 git 기록 커밋 "롱폼: 자막 한 줄씩…"의 docs/longform_script.md에 있음)
  4. 세리나 자세 후보 A~D(지금은 팔이 곧게 내려감) → 고르면 tools/longform/pose_trio.json의 ember 값 바꿈
  5. 위가 다 정해지면 다시 렌더링해서 보냄
- 스크래치에 있던 것(저장소에 없음, 새 세션에서 다시 받기):
  - Kokoro: `python3 -m venv venv && venv/bin/pip install kokoro-onnx soundfile`, 모델 두 파일 `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{kokoro-v1.0.onnx,voices-v1.0.bin}`
  - 한글 글꼴: `curl -sSL -o kr.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/notosanskr/NotoSansKR%5Bwght%5D.ttf"`
- 다시 만들기: parse.py → voices.py → timeline.py → render.js 세 부분 동시(각 약 70초씩, 합쳐 약 15분) → ffmpeg concat + voice.wav(loudnorm -16)
- 3화 둘째 판(2026-12-12 사용자 요청): ① 블랙레이도 입을 열고 말함(입 속은 검게) ② 예전 이름(블랙레드)은 대사·자막에서 말하지 않음(줄 47·48 바꿈) ③ 딥다크 시선: 말할 때 고개를 카메라 쪽으로(DTY 14, 시험은 `DYO= DTY=` 환경값) ④ 딥다크 손 위 보라 구슬 뺌(화면 보랏빛과 손 들기는 남김)
- 3화 입(2026-12-12 롱폼1 알림): 공용 입 모듈 `tools/characters/mouth.js`(스킬 talk-mouth, claude/ecstatic-darwin-hvocsj d8d86312에서 가져옴)로 바꿈. render_c.js는 `Mouth.setup`/`set`, timeline_c.py가 대사마다 소리 다섯 띠(F, 60fps)를 적고 `Mouth.track(F,60,.8)`로 벌림·오므림을 만든다. 예전 방식(입술 선 높이로 가르기, 어두운 덩어리)은 뺌

## 롱폼2 (2026-12-12 23시 KST~)

- 입: 다른 세션이 먼저 공용 mouth.js로 바꿔 올림(커밋 02c8ae2). 롱폼2도 같은 일을 했으나 합칠 때 그쪽 것을 씀. MT=1 시험·짧은 장면으로 입 속(붉은 통·윗니)을 확인함
- 후보 시안 도구 `tools/longform/cand.js`(후보 JSON: 자세·매 장 동작 식), 배경음악 `tools/longform/bgm.py <저장.wav> <길이초>`(직접 만든 소리만)
- 시안 보냄(답 기다림): 베스 뒤돌아 흔들기 A 좌우·B 빠르게+무릎·C 허리손 8자·D 허리손 통통+돌아봄 / 세리나 A 한손 허리·B 두손 허리·C 팔짱·D 한손 허리+한손 들기 / 섬네일 A 아래 제목+이름표·B 낚시 문구·C 얼굴 원·D 말풍선
- 사용자 선택(2026-12-12): 베스 C(허리에 손 얹고 크게 천천히 8자) → 대본 줄 58~62 되살림(대사 76줄, render.js 특수 줄 8 가위바위보·53 동시 반응·59 흔들기·62 돌아옴·71 고민·76 끝) / 세리나 A(왼손 허리, pose_trio.json) / 섬네일 A(아래 큰 제목+이름표)
- 세리나 옷: 사이트가 세리나 옷을 코트·군복 반반 무작위로 바꿈(emberFile) → render.js·cand.js는 `fit=coat`로 고정. trio_shot.js는 `FIT=cocktail_01,coat,dress`
- 배경음악: `bgm.py <저장> <길이>` 뒤 ffmpeg sidechaincompress로 대사 나올 때 줄이고 voice와 섞음
- 3화 둘째 판 영상 완성(2026-12-12, 3분 25초, 새 입 방식 포함)

### 3화 → 세션 "롱폼c2"에 넘김 (2026-12-13 사용자: "롱폼c2세션에 이어서, 블랙레이 패치받아서 다시영상")

- 할 일: 블랙레이 패치(흰 한 줄 바이저 0.390 `6c18359c`, main의 새 `tools/characters/mouth.js`, 새 주소 cityarcade21.com)를 받아 3화 영상을 다시 만들어 보낸다. 대본·연출은 둘째 판 그대로(사용자가 더 고치라고 한 것 없음)
- 받는 법: 이 브랜치에 최신 main을 합친다(mouth.js는 main 판). 렌더 도구 `tools/longform/render_c.js`는 실제 사이트에서 모델을 받으므로 바이저는 저절로 들어오지만, 주소가 `cityarcade21.github.io`로 적혀 있다(goto와 route 정규식 두 곳). 새 주소로 넘어가는지 확인하고 2화(`3e41cfa1`)·4화(`f4d5f958`)가 고친 방식대로 맞춘다
- 준비물(새 세션에는 없음): kokoro 모델 2개·venv(`tools/voice/kay_lines.py` 머리말), 한글 글꼴 NotoSansKR(`https://cdn.jsdelivr.net/gh/google/fonts@main/ofl/notosanskr/NotoSansKR%5Bwght%5D.ttf`)
- 순서: 위 "만드는 순서" ①~⑤. 세 부분(0~69, 69~138, 138~끝)을 동시에 돌리면 약 12분. 셋째 부분의 끝초는 비워 둔다(크게 주면 끝난 뒤까지 찍음)
- 보내기 전 확인: `STILLS=114,123,148.5` 장면(블랙레이 얼굴·바이저·입), `MT=1` 입 시험, 완성본에서 17초 간격 장면
- 사용자가 지금까지 정한 것: 블랙레이도 입 열고 말함, 예전 이름(블랙레드) 말하지 않음, 딥다크는 말할 때 카메라 쪽(DTY 14), 보라 구슬 없음(보랏빛 화면·손 들기는 남김)
- 완료(2026-12-13 16시 47분, 롱폼c2): 블랙레이 패치 판 렌더해 보냄(3분 25초). render_c.js는 cityarcade21.com 주소·낮밤 기다림으로 고침

### 1화 → 세션 "롱폼a2"에 넘김 (2026-12-13 사용자: "롱폼a2에 이어서, 패치받을거 다 받고, 기본언어는 영어 자막은 영어 아래 한글")

- 지금 상태: 1화 v5(3분 39초)를 보냄. 공용 mouth.js 입, 세리나 빨간 코트(`fit=coat`), 롱폼2의 베스 허리손 8자 흔들기, 세리나 한 손 허리가 들어가 있음. 대본 86줄(`tools/longform/ep1.json`), 끝 219초
- 할 일 ① 패치 다 받기: 최신 main을 이 브랜치에 합침(새 `tools/characters/mouth.js`, 새 주소 cityarcade21.com, 사이트 새 판의 인물 변경). 1화 render.js의 사이트 주소도 3화 `render_c.js`처럼 바꾸고 낮밤 기다림을 넣는다(롱폼c2가 한 방법)
- 할 일 ② 자막: 기본 언어 영어 → 영어 자막을 위에 크게, 한글을 아래에 작게. 2화가 이미 바꿈(커밋 46734350 "자막 영어 위(크게)·한글 아래(작게)")이니 그 방식을 render.js에 옮긴다. 예능 자막(CAP)·코너 이름표(#1 오프닝 등)도 영어로 바꾸고 한글을 아래 작게 붙인다
- 그다음 다시 렌더해 보낸다(소리 포함). 준비물·순서는 위 "만드는 순서" ①~⑤와 3화 인수인계의 준비물 줄
- 사용자가 답하지 않은 것(하지 않음): 세리나 대사 "Fire in my hands"(불꽃 효과는 이미 지웠음) 바꾸기
- 완료(2026-12-13 17시 47분, 롱폼a2): 1화 v6 보냄(3분 39초). main 패치 합침, render.js는 cityarcade21.com·낮밤 기다림, 자막 영어 위(58)·한글 아래(40), 예능 자막·코너 이름표·제목·가위바위보 글자도 영어 위·한글 아래 작게, 화면 너비보다 긴 자막은 글자 줄임
