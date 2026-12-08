# 릴스 작업 인수인계 (릴스 → 릴스2 → 릴스3, 2026-12-08)

작업 브랜치 `claude/reels`. 도구 설명은 `tools/reels/README.md`. 규칙: 한국어로 답하고, 영상 속 글자와 자막은 영어로 쓴다. 장면 미리보기를 먼저 보여 주고 승인을 받은 뒤 영상을 만든다. main과 버전 번호는 건드리지 않는다(영상은 저장소에만 둔다).

## 도구 (tools/reels/)
- `capture.js <설정> [장면]`: 실제 게임 장면 찍기. 로컬 서버 `python3 -m http.server 8802 --bind 127.0.0.1`(저장소 맨 위), 출력 `rv/<설정>/<장면>/0000.jpg`(1080×1920, 30fps, 게임 시계를 직접 넘김)
  - 장면 키: `city`, `q`(주소 조건: `char=kay|jack`, `hour`, `wx=clear|rain|snow|fog|cloudy|storm`, `at=경도,위도`, `aurora=1`, `kp`, `date`, `wind`), `sec`, `warm`, `keys`, `drive{v,aim,snap,h,until,stop}`, `orbit{c,r,v,a0,yaw}`, `place{x,z,h}`, `face{i,aim}`, `events[{i,down|up}]`(F 내리기, ShiftLeft+W 뛰기), `title`+`titleCam`(첫 화면 하늘 카메라), `speed`(빨리 감기), `cam{k,dy,yaw,fov,ly,me}`(카메라 효과: 찍을 때만 렌더러 window.__R을 감싸서 옮기고 되돌림. [처음,끝]이면 장면 동안 바뀜), `hideDust`, `setup`·`each`(브라우저 안 함수, 내 차는 `__me()`)
  - 끝에 차가 실제로 움직인 거리와 1초마다 이동 거리를 출력한다(차가 걸려 멈추는지 확인)
- `compose.py <설정>[:판] [출력] [--preview]`: 글자 효과와 소리 합성. 설정 `cities/<이름>.py`(SCENES·AMBIENT·OUT 또는 VARIANTS). 장면 키: `dir`(rv/<설정> 기준, ../로 다른 폴더), `frames`, `draw`, `vox`(키 또는 [(키,초)…], /가 있으면 저장소 경로), `shake`, `still`+`kb`(스샷 방식), `cut`(밀기 없이 넘김), `pv`(미리보기 시점)
- `fx.py`: 글자 효과(letters·punch·typew·counter·underline·warn_sign·kay·kay_local·end_card·local), 글꼴 `sh tools/reels/fonts.sh`(rv/fonts: Bungee, Chakra Petch, IBM Plex Sans Italic, Black Han Sans 한국어)
- `vox/`: 현지어 목소리(edge-tts, make_local_vox.py). 상업 사용 약관이 분명하지 않다고 사용자에게 알림
- `covers_aerial.py`, `covers_scenic.py`: 커버 그림

## 만든 영상 (docs/reels/)
- `patagonia/elchalten_reel.mp4`: 파타고니아 단독(14.7초). 사용자가 손대지 말라고 함
- `citynights/`: 도시 편 15·20초(맨해튼·파리 낮, 서울 밤). 사용자가 "실제 영상 엉망"이라 평가
- `city3/city3_20s.mp4`: 뉴욕 내려서 공원, 파리 개선문 한 바퀴, 서울(21초). 같은 평가
- `manhattan/manhattan_reel.mp4`: 맨해튼 스샷 방식(18.7초)
- `aerial/aerial_reel.mp4`(14초), `aerial/aerial_reel_30s.mp4`(29초, 맨해튼·파리·서울·로포텐·비크 첫 화면 하늘 카메라 + 타임스스퀘어 달리기. 서울·로포텐·비크는 케이 대사 자리에 현지어 + 영어 해석, 목소리 현지어. 서울 "진짜 아름다워요" Emma, 로포텐 "Kaldt, men vakkert" Pernille, 비크 "Þetta reddast" Gudrun)
- 커버: `aerial/covers/cover_1~5`(글자 큰 것), `cover_6~15`(풍경 위주, 글자 작게 아래), 캡션 `aerial/captions_en.md`

## 지금 하던 일
- 장면 시안 20(직접 그린 그림 `docs/mockups/reels_storyboard.html`, 사용자 요청 "게임에서 찍지 말고 직접 그려")을 실제 게임으로 찍음. 케이 10(홀수)·잭 10(짝수). 설정 `tools/reels/cities/show20.js`, 미리보기 `docs/reels/show20/show20_1.jpg`·`_2.jpg`
- 사용자에게 물어본 것(답 전): 1) 20장으로 약 30초 릴스 만들기 2) 약한 장면(04 망원 느낌 약함, 11 비크 어두운 들판, 12 비크 오로라 안 나옴, 13 양 떼 없음) 다시 찍기 3) 뺄 장면 고르기 4) 전부(2→1)
- 알아낸 것: 비크는 `aurora=1`·`kp=7`·오래 미리 돌려도 오로라가 안 보였다(로포텐은 extras 자체 오로라라 잘 나옴). 밸리 밤의 큰 빛 기둥은 은하수. 밸리 낮엔 먼지 회오리(hideDust로 숨김). 07 케이 얼굴 근접은 게임 인물에 얼굴이 없어 차 앞모습으로 대신

## 사용자 취향(이번 대화에서)
- 실제 주행 영상은 차가 걸리거나 행인이 빨라 보여 싫어함 → 스샷·하늘 카메라·멈춘 순간 위주가 반응 좋음
- 밤은 잘 안 보인다고 함(노을·해 질 녘 선호). 파타고니아는 마을 말고 자연
- 글자는 줄이고 영상 위주. 케이 대사 자리에 현지어 + 아래 영어 해석
- 답이 영어로 나가면 "한글로"라고 다시 요청함(반드시 한국어)

## 릴스2에서 한 일(2026-12-08) → 릴스3이 이어서
- 사용자 요청: "도시 유명한 건물, 시간대는 낮으로 20장 더 추가, 릴스로 만들 것까지 감안". show20(위 20장)은 그대로 두고 새 설정 `tools/reels/cities/land20.js`(홀수 케이, 짝수 잭, 맑음)
- capture.js에 더함: `cam:{rlon,rlat,ra:[처음,끝],rR,rH,rY,fov}` 드론 카메라(건물 둘레를 돌며 건물을 봄), `place:{ring:[경도,위도,반지름,각도]}` 차를 건물 앞에 건물을 보게 세움. 각도는 동쪽 0·북쪽 90(카메라가 있는 쪽)
- 중요: 맨해튼·서울(잠실도)은 시작 후 몇 초가 지나야 낮 하늘이 들어온다. warm을 150 이상으로(land20은 150). 짧으면 낮 시간이어도 밤으로 찍힘
- 미리보기 `SEC=0.1 node tools/reels/capture.js land20 [장면]`(장면당 약 40초, 서버를 먼저 띄우고 끝나면 끈다), 3차 결과 `docs/reels/land20/land20_round3.jpg`
- 쓸 만한 14: 01 타임스스퀘어, 03 성 패트릭, 04 콜럼버스 서클(위에서), 05 에펠탑, 06 개선문, 08 노트르담, 09 오페라, 12 스카이니들, 13 캐슬아일랜드, 15 카스타만다프, 16 탈레주(최고), 18 비크 교회, 19 레이네, 20 앵발리드
- 약한 6: 02 록펠러, 07 루브르, 10 강남역, 11 물결타워(하늘이 검게 나옴), 14 방콕 티크하우스, 17 와이키키(바다만). 빽빽한 고층가는 낮게 보면 가리고, 위에서 보면 지붕만 보임. 05·12는 안개로 흐림
- 사용자에게 물어본 것(답 전): 1) 약한 6을 잘 나오는 다른 명소로 바꾸기(판테온, 그랑 팔레, 카테심부 스투파, 레이니스 교회, 함뇌위, 삼전도비 등, 추천) 2) 같은 건물 낮은 각도로 다시 3) 괜찮은 14장으로 릴스(약 21초, 미리보기 먼저) 4) 전부(1 → 릴스 미리보기)
- 릴스로 만들 때: 장면마다 SEC=1.6으로 다시 찍고 1.5초씩 씀. 아래 1/4은 자막 자리. compose.py 설정은 아직 없음(cities/land20.py를 새로 만든다)

## 릴스3에서 한 일(2026-12-08)
- 약한 6개 교체(4차 미리보기 `docs/reels/land20/land20_round4.jpg`): 02 그랑 팔레, 07 콩코르드 오벨리스크(판테온은 원통 건물로만 나와 뺌), 10 삼전도비, 11 다이아몬드 헤드(앞쪽이 비어 약함. 카테심부 스투파는 높은 건물 마당 안에 작게 있어 어느 각도로도 안 보여 뺌), 14 레이니스 교회, 17 함뇌위
- 아쉬운 점: 14 레이니스 교회 ↔ 18 비크 교회, 17 함뇌위 ↔ 19 레이네가 서로 비슷함. 20장 원본 프레임은 rv/land20(저장소 밖)
- 구성안 5개 중 사용자가 5번 "모퉁이를 돌면 다른 나라"를 고름 → `docs/reels/turn8/turn8_reel.mp4`(16.5초, 소리 있음). 찍기 `tools/reels/cities/turn8.js`, 합성 `turn8.py`(초록 도로 표지판이 다음 도시를 가리키고 옆으로 밀며 넘김). 아쉬운 점: 끝 밸리 장면에 바위산이 안 잡힘, 차가 작음
- 사용자 피드백(풍경 위주·장면 너무 많아 피로·케이 잭 출연·20초 괜찮음·의미 있는 이야기) 뒤 시나리오 5개를 다시 냄 → 1·2·5 미리보기: `docs/reels/story3/s1_same_sky_preview.jpg`(파리 09:24 잭 = 서울 17:24 케이, 메시지 말풍선, 위아래 나눈 화면), `s2_aurora_preview.jpg`(케이 로포텐, 기다림 → 오로라, 노르웨이어 "Der er det!"), `s5_postcards_preview.jpg`(잭 엽서 3장 → 쪽지 → 케이 출발). 찍기 `tools/reels/cities/story3.js`, 이어 붙인 장면 `tools/reels/story3_make.py`, 합성 `cities/story3.py`(story3:s1|s2|s5, REEL_FRAMES=rv/story3)
- 알아낸 것: 걷기는 place 뒤 events F(4)·W(14), 멈춤은 W up(halt). 12월 8일 파리 09:24(해 뜬 뒤) = 서울 17:24(노을)

## 릴스3 → 릴스5로 넘김(2026-12-08)
- 사용자 원칙(새로 받음): 한 편에 차에 탄 장면은 1개쯤, 나머지는 인물이 내려서 서 있기. 줌인도 1개쯤. 서 있어도 카메라는 천천히 돌거나 뒤로 빠지게
- 할 일: 시나리오 1·2·5를 이 원칙으로 다시 찍고 미리보기 → 승인 후 소리 넣은 영상
  - 2 오로라: 거의 맞음. s2b 함뇌위를 걷기 → 멈춰 서서 바라보기(halt)로
  - 1 같은 하늘: 차·줌인은 s1a만. s1b 서울 케이를 차 밖에 서서 노을 타워 보는 뒷모습 + 뒤로 빠지기로. s1c·s1d(위아래 나눈 화면)는 서서 하늘을 올려다보게, 하늘이 보이게(지금은 땅만 보임). 바꾼 뒤 `python3 tools/reels/story3_make.py`로 s1cd 다시 만듦
  - 5 엽서: 차 = s5d 케이 출발, 줌인 = s5c 카트만두. s5a 파리·s5b 비크는 잭이 건물 앞에 서서 카메라 쪽을 보게(사진 안에 잭이 있어야 함). 방법 생각: 차를 건물 반대쪽으로 돌려 세우고(setup에서 P.h+=Math.PI) F로 내림 → 사람은 차 방향을 봄, cam yaw:180으로 사람 앞에서 찍으면 건물이 사람 뒤에 옴(시험 전)
- 합성: `REEL_FRAMES=rv/story3 python3 tools/reels/compose.py story3:s1|s2|s5 [--preview]`. rv/는 저장소 밖이라 새 세션에서는 `capture.js story3 <장면>`으로 다시 찍어야 함(서버 8802, 끝나면 끄기). 글꼴 `sh tools/reels/fonts.sh`
- 2 오로라의 노르웨이어 목소리 "Der er det!"는 아직 안 만듦(vox/make_local_vox.py, edge-tts)

## 릴스5에서 한 일(2026-12-08)
- 새 원칙(차·줌인 1개씩, 나머지는 내려 서 있기)으로 시나리오 1·2 다시 찍음. s2b 멈춰 서서 바라봄, s2c 줌인 대신 천천히 돌기, 노르웨이어 목소리 `tools/reels/vox/no_derer.mp3`(edge-tts)
- 사용자 요청: 1+2를 이어 30초로, 파리 → 뉴욕(타임스스퀘어 03:24 = 서울 17:24, "Can't sleep. It's 3 AM here.")
- 음악 후보 3개를 코드로 직접 만듦(`tools/reels/music/story12_3.py`: m1 로파이, m2 신스 팝, m3 시네마틱) → 사용자가 3 시네마틱을 고름
- 확정본: `docs/reels/story3/s12_sky_aurora.mp4`(30.0초). 다시 만들기: `REEL_FRAMES=rv/story3 python3 tools/reels/compose.py story3:s12`(MUSIC=m1_lofi 등으로 음악 바꿈). 위아래 화면은 `python3 tools/reels/story3_make.py`(가운데가 아니라 860~1820줄을 잘라 씀)
- 남은 아쉬운 점: 케이 옷이 장면마다 바뀜(s2b 파랑, s2c 빨강), 오로라 장면에 케이가 안 보임, 뉴욕은 하늘이 좁음
- 다음: 시나리오 5(잭의 엽서)를 새 원칙으로
- (이어서) 시나리오 1 15초판: 사용자가 뉴욕 → 센트럴파크 아침 → **타임스스퀘어 밤(03:24 = 서울 17:24)**으로 결정. 서울 s1b·s1d는 17:24로 다시 찍어 rv/story3에 있음(저장소 밖이라 새 세션에선 다시 찍어야 함)
- 장면 넘김 소리는 없애기로 결정(story3.py WHOOSH=False). 효과음 후보 tr_*, tr2_*는 안 씀
- 음악은 시네마틱(m3_cine)이 기본

## 릴스5 → 릴스6로 넘김(2026-12-08)
- 할 일: '맨해튼5' 세션(session_01CejgdCzMRJP2bK3MwqpG8q)이 타임스스퀘어 패치를 끝내면(main에 들어갔는지 `git fetch origin main`, 아니면 그 세션의 작업 브랜치) claude/reels에 합치고, 시나리오 1(s1a·s1b·s1c·s1d, 설정은 이미 타임스스퀘어 밤)을 찍어 `python3 tools/reels/story3_make.py` → `REEL_FRAMES=rv/story3 python3 tools/reels/compose.py story3:s1 --preview`로 **스크린샷만** 보여 주기(영상 X)
- 찍기: 서버 `python3 -m http.server 8802 --bind 127.0.0.1` → `REEL_OUT=rv node tools/reels/capture.js story3 <장면>`(2개씩 동시에 돌려도 됨) → 끝나면 서버 끄기. 글꼴 `sh tools/reels/fonts.sh`
- 그 뒤: 시나리오 5(잭의 엽서)를 새 원칙으로
