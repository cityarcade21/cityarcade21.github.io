# 카지노 (City Arcade Casino)

- 주소: https://cityarcade21.github.io/casino/ (파일 `casino/index.html` 하나, three.js는 `../lib/three.min.js`를 같이 씀)
- 2026-12-04 사용자 선택: 같은 사이트에 따로 만들기(시티 아케이드와 돈 따로), 블랙잭부터, 3D 카지노 안을 걸어 다니기. 시안 `docs/mockups/casino.html`(casino_1~3.png)을 그대로 승인. 칩을 다 잃으면 하루 한 번 $1,000. 이름 CITY ARCADE CASINO
- 걷기: Kay 뒷모습, 조이스틱(왼쪽 아래 영역)·WASD/화살표. 카메라는 늘 뒷벽 쪽을 봄. 블랙잭 테이블 앞 4.3m 안이면 SIT(Enter). 바카라·홀덤 테이블은 자리만 있고 SOON
- 블랙잭 규칙: 6벌 섞음(52장 남으면 새로), 딜러 17 이상 멈춤(소프트 17 포함), 블랙잭 3:2, 처음 두 장에만 DOUBLE, 스플릿·보험 없음. 최소 $10, 칩 10/25/50/100. 판 중에 창을 닫으면 건 돈은 잃음
- 저장: localStorage `ca-casino` = {chips, refill(마지막으로 공짜 칩 받은 날짜)}. 처음 $1,000
- Kay 대사: 글자 말풍선만(목소리 없음), 코드 안 `LN`
- 키: H 히트, S 스탠드, D 더블, Enter 딜/다음 판, Esc 나가기
- AI 손님(2026-12-04 사용자 선택: 실제 사람 대신 AI 손님, 시안 docs/mockups/casino_multi.html 그대로, 테이블 3자리): 손님 8명(GUESTS, 이름·옷색·조심형/모험형). 로비에서 걷거나 슬롯 앞에 서고, Kay가 3.2m 안이면 가끔 말풍선(LOBBY_LINES). 블랙잭 자리는 왼쪽 손님·Kay·오른쪽 손님, 처음 1~2명(2026-12-04 사용자 요청, 빈 테이블로 시작하지 않음), 판이 끝날 때마다 15% 떠나고 빈 자리는 30% 채워짐. 순서 왼쪽 → 오른쪽 → Kay → 딜러(손님 한 명당 약 1초). 조심형은 12 미만 또는 딜러 7 이상일 때 17 미만에서 HIT, 모험형은 17 미만과 소프트 17에서 HIT. 손님 돈은 Kay 칩과 상관없음(분위기용). 빠르게 넘기기 버튼은 없음(사용자 선택)
- 인물(2026-12-04 사용자 승인, 시안 docs/mockups/casino_rocketbox.html): Microsoft Rocketbox(MIT, casino/models/LICENSE.txt). Kay=Female_Adult_01, 딜러=Male_Adult_08, 손님 MARCO=Male_Adult_06, ROSE=Female_Party_02, YUKI=Female_Adult_08, OMAR=Male_Adult_12, LENA=Female_Party_01, DEV=Male_Adult_13, NINA=Female_Adult_03, OTTO=Male_Adult_09. 동작 anim_f.glb·anim_m.glb(idle·walk·sit, 걷기는 제자리로 고침). 불러오는 화면 없이 불러와진 인물부터 나타남(사용자 선택). 블랙잭 의자 각도 ±0.5(세로 화면에 다 보이게), 높이 0.55. Kay 걷는 최고 속도 2.3m/s(동작과 맞춤). 색: renderer sRGB 출력, 방 재질 색은 시작 때 sRGB→linear 변환(예전과 같게 보임), 인물 색 1.15배, Kay만 머리카락 재질 (2.5,2.35,1.75)·머리 재질 (1.4,1.4,1.33)로 더 밝게(0.134의 1.6배는 금발이 붉은 갈색으로 보여 바꿈, 사용자 요청)
  - 만드는 법: Rocketbox 원본 FBX(공개 저장소를 희소 체크아웃) → 색 그림만 512px PNG → three.js r128 FBXLoader로 읽어 GLTFExporter로 GLB(꼭짓점 색 지움, 재질별 꼭짓점 번호 묶음, 없는 뼈 트랙 지움, 앉기는 4초로 자름) → gltf-transform meshopt. 압축 해제는 casino/meshopt_decoder.js. 모두 약 8.6MB
- 테이블 화면(2026-12-04 사용자 선택 B안, 시안 docs/mockups/casino_table_A~C.png): 앉아 있는 동안에도 3D를 계속 그림. Kay는 가운데 의자에 앉고, 카메라는 Kay 뒤 위(테이블 z+7.2, 높이 5.4)에서 테이블 전체를 내려다봄(세로 화면 fov 62). 카드·버튼 판은 어두운 반투명(#table 배경), 딜러 카드는 19% 위치. 가로 화면은 판을 가운데 520px 폭으로 모음. 걷는 손님은 테이블 앞 4.2m 밖으로 다녀 의자 앞을 가리지 않음. 앉아 있는 동안 걷는 손님은 자기 쪽 옆벽(x ±6)으로만 다님(pickWP). 딜러 카드 24%, Kay 카드 60%, 결과는 Kay 카드 아래, Kay 말풍선은 버튼 위. 손님 이름표(.seat)는 매 프레임 의자 위치를 화면에 투영해 의자 밑에 붙이고 말풍선은 머리 위(stepTable). 가로 화면은 카메라를 0.72배 가까이
- 남은 것(사용자가 아직 고르지 않음): 실제 사람끼리 온라인(서버 필요), 바카라, 홀덤, 시티 아케이드 첫 화면에서 들어가는 길, 소리, 시티 아케이드 돈과 연결
