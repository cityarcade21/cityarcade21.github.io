# 카지노 (City Arcade Casino)

- 주소: https://cityarcade21.github.io/casino/ (파일 `casino/index.html` 하나, three.js는 `../lib/three.min.js`를 같이 씀)
- 2026-12-04 사용자 선택: 같은 사이트에 따로 만들기(시티 아케이드와 돈 따로), 블랙잭부터, 3D 카지노 안을 걸어 다니기. 시안 `docs/mockups/casino.html`(casino_1~3.png)을 그대로 승인. 칩을 다 잃으면 하루 한 번 $1,000. 이름 CITY ARCADE CASINO
- 걷기: Kay 뒷모습, 조이스틱(왼쪽 아래 영역)·WASD/화살표. 카메라는 늘 뒷벽 쪽을 봄. 블랙잭 테이블 앞 4.3m 안이면 SIT(Enter). 바카라·홀덤 테이블은 자리만 있고 SOON
- 블랙잭 규칙: 6벌 섞음(52장 남으면 새로), 딜러 17 이상 멈춤(소프트 17 포함), 블랙잭 3:2, 처음 두 장에만 DOUBLE, 스플릿·보험 없음. 최소 $10, 칩 10/25/50/100. 판 중에 창을 닫으면 건 돈은 잃음
- 저장: localStorage `ca-casino` = {chips, refill(마지막으로 공짜 칩 받은 날짜)}. 처음 $1,000
- Kay 대사: 글자 말풍선만(목소리 없음), 코드 안 `LN`
- 키: H 히트, S 스탠드, D 더블, Enter 딜/다음 판, Esc 나가기
- 남은 것(사용자가 아직 고르지 않음): 바카라, 홀덤, 시티 아케이드 첫 화면에서 들어가는 길, 소리, 시티 아케이드 돈과 연결
