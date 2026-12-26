# 분식집 10분 세션 지시문 (2026-12-26)

세션 이름의 번호가 @N@, 주제는 세션 첫 메시지에 적혀 있습니다. 롱폼d2 세션(브랜치 claude/longform-ep4-nine, 커밋 e997965d)에서 넘겨받아, 예능 꽁트 '하루 분식집'의 10분짜리 영상 한 편을 혼자 끝까지 만듭니다. 같은 일을 다른 주제로 하는 세션이 네 개 더 동시에 돌고 있습니다(서로 파일이 겹치지 않게 아래 이름을 지키세요).

먼저 읽기: CLAUDE.md, docs/longform.md 맨 아래 "예능 꽁트 '하루 분식집'" 절(사용자가 정한 규칙 전부), docs/WORLD.md(스킬 world), tools/longform/ep_bunsik.json·render5.js(1분 시험판 대본·렌더러).

이 세션의 주제: 세션 첫 메시지에 적힌 것.

만들 것: 약 10분(9분 30초~10분 30초) 영상 한 편, 소리 포함. 사용자에게 파일로 보냄.
- 인물은 여섯 명만: 케이·블랙레이·세리나·베스·픽시·딥다크(오크·잭·네이비스 없음).
- 10분을 4~6개 장(#1, #2 …)으로 나누고 장마다 상황·웃음 종류를 다르게. 장이 바뀔 때 직원·손님 배역이나 자리, 무대 소품을 바꿔 화면이 지루하지 않게. 필요하면 3D 무대에 소품·구역(주방 안쪽, 손님 탁자, 문 앞 등)을 더 만드세요. 배경은 전부 3D.
- 재미가 가장 중요합니다. 예능 편집 느낌(분홍 자막, 반복되는 농담의 회수, 말 끊기, 엉뚱한 대답)을 살리고, 1분 시험판 대사는 다시 쓰지 말고 새로 쓰세요. 1~4화 대본(docs/longform_script_ep*.md) 얘기와도 겹치지 않게.
- 한 화면에 3~5명. 직원이 일렬로 서지 않게(깊이·몸 방향·일하는 자세 다르게), 사람들을 모아서. 카메라는 여러 구도를 5~7초마다, 웃음 줄에서만 짧게.
- 글자는 한글 기준: 자막 한국어 크게 위·영어 작게 아래, 제목·장 이름·이름표·분홍 자막·간판 모두 한글. 목소리는 영어(voices.py).
- 사용자에게 인물에 대한 판단·걱정은 말하지 않습니다.

방법: 새 브랜치 claude/bunsik10-@N@. 대본은 tools/longform/ep_bunsik10_@N@.json, 렌더러는 render5.js를 복사한 tools/longform/render5_@N@.js(대본 파일 이름·POS·CAMS·무대를 고쳐 씀. 장마다 자리·보이는 사람이 바뀌게 넓히세요). 읽기용 대본 docs/longform_script_bunsik10_@N@.md.
준비(스크래치): python3 -m venv venv && venv/bin/pip install kokoro-onnx soundfile numpy, kokoro 모델(github.com/thewh1teagle/kokoro-onnx 릴리스 model-files-v1.0의 kokoro-v1.0.onnx·voices-v1.0.bin), 글꼴 raw.githubusercontent.com/google/fonts/main/ofl/notosanskr/NotoSansKR%5Bwght%5D.ttf.
순서: mkdir wav·tl 폴더 → venv/bin/python tools/longform/voices.py <대본> <모델폴더> <wav폴더> → venv/bin/python tools/longform/timeline_c.py <대본> <wav폴더> <tl폴더> → STILLS=초,초 node render5_@N@.js <tl>/timeline.json <글꼴> <저장> 0 <끝초> 30 으로 장마다 몇 장씩 확인(확인용은 줄여서 한 장에 붙여 보기) → 조각으로 나눠 동시 렌더(1분 영상에 네 조각 동시로 약 10분 걸렸으니 10분은 8조각쯤으로, 백그라운드로 돌리고 끝나면 바로 끔) → ffmpeg concat + voice.wav(loudnorm -16), 보낼 판 crf 26.
보내기 전: 스킬 pre-video-check(영상 만들기 전 점검)와 voice-check(발음)를 쓰고, 완성본에서 장마다 한 장씩 뽑아 자막이 얼굴·몸을 가리지 않는지 봅니다. 파일 이름에 KST 년월일시분초.
끝나면: 영상을 사용자에게 SendUserFile로 보내고, 커밋·푸시, docs/longform.md 그 절에 한 줄 기록, 백그라운드 작업 끄기. 롱폼d2에 완료 메시지는 보내지 않습니다(CLAUDE.md 규칙). 중간에 사용자에게 묻지 말고 끝까지 만드세요.
