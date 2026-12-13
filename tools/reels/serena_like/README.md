# 세리나 몰래 라이크 릴스 (15초, 2026-12-13~14)

세리나가 K 인스타 뒷모습 사진(칵테일 핑크)을 보고 "So it's "I show my butt, you hit like"?" 하고 몰래 라이크를 누르는 릴스.

- scene15.js: 세리나 전신(chars/ember) + 손에 든 휴대폰(화면에 K 게시물 그림) 3D 장면. 서버 8811(저장소 뿌리)
  - 환경값: PERSON(인물 덧붙일 값: hand, ik), HOLD(휴대폰 잡기: mode back = 휴대폰 자리 먼저 정하고 팔 IK로 손목 w·가운뎃손가락 뿌리 p를 휴대폰 축 기준[x,y,z]에 맞춤), PSTYLE(휴대폰 색·케이스), KIMG(K 사진)
  - 가까운 장면(pov·palm·ots)은 휴대폰을 depthTest 끄고 맨 앞에 그림(손가락이 화면을 뚫는 것 가림)
- plan15.py: 시간표 → 프레임 목록, reel15.py: 합치기(얼굴 클로즈업은 serena_frames.js 초록 배경 → 옥상 배경판 plate 합성, 자막, 소리)
- 사용자 선택: 휴대폰 D(검은 폰 + 분홍 케이스 PSTYLE {"frame":2763306,"back":1579036,"case":16748722}), 손 후보 B 계열, 얼굴 클로즈업 배경 옥상
- 지금 손 값(마지막 후보 B): PERSON {"hand":{"r":"grip"}} HOLD {"mode":"back","f":-0.4,"up":0.2,"w":[0.25,-0.55,-0.22],"p":[0.05,0.0,-0.18]}

## 세리나댓글1 → 세리나댓글2 인수인계 (2026-12-14)

정해진 것(사용자 선택)
- 대사: "So it's "I show my butt, you hit like"?" / 자막 "엉덩이 보여 줄 테니 라이크 눌러라, 이거야?" (목소리 line.mp3 = Kokoro af_sarah 속도 1.0)
- K 게시물: 칵테일 핑크(cocktail_07) 뒷모습 사진 k235.png (room1009 hipdance2_video.js 녹화 235번째 프레임), 아이디 kay.dumbo / brooklyn night walk
- 끝 장면: 몰래 라이크 → 세리나 살짝 웃음(smile_inj.js, SMILE=.6, 0.6초에 걸쳐 번짐)
- 휴대폰 D(검은 폰 + 분홍 케이스), 얼굴 클로즈업 배경은 옥상(초록 배경으로 찍어 plate.png 위에 합성)
- 카메라(15초, plan15.py): 0 POV 근접 → 1.6 앞 풀샷 → 2.8 뒤 풀샷 → 4.0 앞 상체샷 → 5.2 어깨 너머 → 6.4 얼굴 클로즈업(대사) → 9.4 손바닥 근접 → 10.4 POV 하트 톡(11.2초) → 12.4 앞 상체샷 → 13.4 얼굴 클로즈업 웃음 → 15
- 10초판은 이미 전달함(세리나 얼굴 + 2D 폰 화면판, reel.py 쓰던 것)

남은 일
1. 손 자세: '어려운 일 22 (Fable)'(session_01CejgdDb2VzY8kSfxSU86id)에 넘김. 결과는 이 브랜치에 올라오고 이 README에 손 값이 적힘(완료 메시지 없음 → git fetch로 확인)
2. 손이 고쳐지면 15초 장면 미리보기(스샷 18장 한 장) → 사용자 확인 → 영상(소리 포함)

다시 만드는 순서(서버: 저장소 뿌리 python3 -m http.server 8811 --bind 127.0.0.1, 끝나면 끄기)
- 얼굴 프레임: BG=0x00ff00 ZOOM=.55 NOD=3 node serena_frames.js line.mp3 <sfA> 3.0 0.3 / BG=0x00ff00 SMILE=.6 INJ=smile_inj.js ZOOM=.55 NOD=2 TURN=22 TILT=-3 node serena_frames.js line.mp3 <sfB> 1.8 99
- 옥상 배경판: plate.json [{"name":"plate","cam":"upper","hide":1,"zoom":1.3}] 로 scene15.js 실행 → <plate>/plate.png (reel15.py는 PLATE 환경값으로 경로 받음)
- 3D 프레임: python3 plan15.py preview|video <out.json> → PSTYLE·PERSON·HOLD 넣고 W=540 H=960 DSF=2 scene15.js <out.json> <폴더>
- 합치기: PLATE=<plate.png> python3 reel15.py <3D폴더> <sfA> <sfB> line.mp3 <저장.mp4 또는 preview.jpg>

## 한 손 쥐기(어려운 일 22, 2026-12-14)
- 어색했던 까닭: 팔 IK(`solveArm`)에는 손목 관절이 없고(팔 4각도뿐), 손 모양(`hand`)은 네 손가락을 한 축으로만 굽히며 엄지는 움직이지 않음 → 손바닥이 휴대폰 뒷면과 나란해질 수 없고 감싸 쥘 수 없었음
- 고친 것: `grasp.js`(scene15.js가 페이지에 넣음) + HOLD `mode:"grasp"`. 휴대폰 자리를 먼저 정함 → 휴대폰 기준으로 손 자리·방향을 정해 팔 IK → 손뼈를 직접 돌려 손바닥이 뒷면을 정확히 보게 함 → 남은 손목 오차만큼 휴대폰을 손 쪽으로 옮김 → 네 손가락은 마디 각도를 찾아 왼쪽 긴 옆면을 감쌈(못 닿는 집게는 뒷면 받침) → 엄지는 다섯 각도를 찾아 오른쪽 옆면에 댐(모두 휴대폰 상자를 뚫지 않게 벌점)
- 손가락이 진짜로 감싸므로 grasp 모드에서는 가까운 장면(pov·palm·ots)도 휴대폰 depthTest를 켬. 확인용 카메라 `rear`(휴대폰 뒷면)·`edge`(옆면) 추가
- 지금 값: `PERSON='{"hand":{"r":"grip"}}' HOLD='{"mode":"grasp","at":[-0.4,-3.3,2.4],"roll":-8}'` (나머지는 grasp.js 기본값: ang 28, m [-0.27,-0.3,0.14], tx 0.07, ty 0.4, tzz 0.02). 그림 `hand_grasp_22.jpg`(palm·upper·pov·front·back·ots)
  - `at` 눈에서 본 휴대폰 자리(x를 0 쪽으로 옮기면 팔꿈치가 옆으로 들리고 손목 꺾임이 40도로 늘어남, -0.4~-0.5가 21~25도) · `roll` 휴대폰 기울임 · `ang` 손 방향(20이면 집게까지 옆면을 감싸고 새끼가 받침, 28~35면 집게가 뒷면 받침) · `m` 가운뎃손가락 뿌리 자리(x를 -0.3보다 왼쪽으로 하면 손바닥이 휴대폰 뒤에 다 숨음) · `tx -0.1, tzz 0.13`이면 엄지 끝이 앞면 테두리 쪽
  - 로그 `grasp {...}`: armErr 0.2쯤, wristBend 30 아래, 손가락 마지막 숫자(목표까지 거리) 0.15 아래면 감싼 것
- 남은 것: 엄지 각도가 범위 끝(65·70)에 닿아 있음(엄지 끝~목표 0.22). 손 모델이 작고 각져서 아주 가까이서는 손끝이 뾰족해 보임. 움직이는 장면(누르기)은 엄지 목표 `th`를 화면 위 자리로 주면 됨(아직 시험 안 함)
