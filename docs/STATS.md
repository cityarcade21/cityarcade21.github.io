# 플레이어 데이터와 관리자 페이지

2026-12-03 사용자 요청으로 시작했다. 일단 구글 시트에 쌓고, 데이터가 많아지면 파이어베이스로 옮긴다.

## 정한 것 (사용자 승인)

- 처음 시작할 때 한 번 Driver ID 창에서 닉네임(실명 아님), 국가, 연령대를 받는다. 닉네임만 필수, 국가·연령대는 선택(Optional, 2026-12-03 사용자 요청). 국가는 휴대폰 언어의 지역으로 미리 골라 두고, 연령대는 한 번 더 누르면 풀린다. 고르지 않으면 빈칸으로 저장되고 관리자 페이지에는 "미입력"으로 보인다
- 연령대: Under 14 / 14–19 / 20s / 30s / 40s / 50+ (보내는 값 u14, 14-19, 20s, 30s, 40s, 50+)
- 같이 모으는 것: 접속 시각, 도시, 플레이 시간, 번 돈, 기기 종류(휴대폰/태블릿/PC · OS)
- 입력한 값은 이 기기 브라우저(localStorage `ca-player`)에도 저장해서 다음부터는 묻지 않는다
- 관리자 페이지: https://cityarcade21.github.io/admin/ (검색엔진 제외, 시작 화면에 링크 없음). 관리자 키를 넣어야 데이터를 읽는다

## 구조

- `stats-config.js`: 보낼 주소 `window.STATS_URL`. 비어 있으면 아무것도 보내지 않는다(입력 창은 그대로 나오고, 주소가 생긴 뒤 다시 들어오면 그때 보낸다)
- `index.html`의 `STATS`: 입력 창, 보내기, 플레이 시간 재기(달리는 중이고 일시정지가 아니고 화면이 보일 때만 1초씩). 출발할 때 판(세션)을 만들고 2분마다, 화면을 떠날 때(sendBeacon) 고쳐 보낸다
- `tools/stats/Code.gs`: 구글 시트에 붙이는 Apps Script. 시트 두 장을 만든다
  - players: pid, name, country, age, device, lang, firstSeen, lastSeen, sessions, playSec, bestCash
  - sessions: sid, pid, city, device, version, startedAt, updatedAt, playSec, cashStart, cashEnd, earned
  - 장난 막기: 값 검사, 길이 제한, 수식 문자(= + - @) 제거, 같은 플레이어 1분 40번 넘으면 무시. 공개 주소라 완벽하지는 않다
  - doGet은 ADMIN_KEY가 맞을 때만 데이터를 준다(최근 2만 줄)
- `admin/index.html`: 도시 이름·국기·BETA는 admin의 `CITIES`(게임 도시 목록 ALL과 맞춤, 새 도시는 여기도 한 줄). 요약(전체·오늘 새로 온 사람, 국가 수, 평균 플레이 시간, 오늘 플레이한 사람, 판 수, 국가 상위 5, 연령대, 도시별 판 수·평균 플레이·평균 번 돈, 기기, 최근 가입), 플레이어 목록(검색, 누르면 자세히 보기: 요약·최근 14일·도시별·판마다 접속 기록, 주소 #p=<pid>), CSV 내보내기
- 데이터 시트: 사용자 구글 드라이브 "City Arcade 플레이어 데이터" (id 1wb5hgB2p_jTvyFTY9aSqOOE-VL2_zHNDjnE4EK3QzYM)
- 웹 앱 주소(2026-12-04 연결): stats-config.js에 있음. Code.gs를 고치면 배포 관리 > 수정 > 새 버전으로 올려야 주소가 그대로다

## 연결하는 법 (사용자가 한 번만)

1. 시트를 열고 확장 프로그램 > Apps Script
2. 원래 있는 코드를 지우고 `tools/stats/Code.gs`를 붙여 넣는다. `ADMIN_KEY`를 긴 비밀 글자로 바꾼다(저장소에는 넣지 않는다)
3. 배포 > 새 배포 > 유형 웹 앱, 실행: 나, 액세스 권한: 모든 사용자 > 배포 > 권한 허용
4. 나온 웹 앱 주소(https://script.google.com/macros/s/…/exec)를 `stats-config.js`에 넣고 배포
5. Code.gs를 고치면 배포 관리 > 수정 > 새 버전으로 해야 주소가 그대로 유지된다

## 파이어베이스로 옮길 때

- players/{pid}, sessions/{sid} 문서로 그대로 옮긴다(열 이름 = 필드 이름)
- 게임은 `STATS` 안의 send만 바꾸면 된다(보내는 내용은 같음). 관리자 페이지는 load만 바꾼다
- 옮길 때 기준(Claude 제안): 판 수가 수만 줄을 넘거나, 관리자 페이지 열기가 5초 이상 걸릴 때. 구글 시트는 한 파일 1천만 칸, Apps Script는 동시에 30개까지 처리한다
