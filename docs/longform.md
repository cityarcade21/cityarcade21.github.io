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
