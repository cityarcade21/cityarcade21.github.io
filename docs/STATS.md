# 플레이어 데이터와 관리자 페이지

2026-12-03 사용자 요청으로 시작했다. 일단 구글 시트에 쌓고, 데이터가 많아지면 파이어베이스로 옮긴다.

## 정한 것 (사용자 승인)

- 처음 시작할 때 한 번 Driver ID 창에서 닉네임(실명 아님), 국가, 연령대를 받는다. 닉네임만 필수, 국가·연령대는 선택(Optional, 2026-12-03 사용자 요청). 국가는 휴대폰 언어의 지역으로 미리 골라 두고, 연령대는 한 번 더 누르면 풀린다. 고르지 않으면 빈칸으로 저장되고 관리자 페이지에는 "미입력"으로 보인다
- 연령대: Under 14 / 14–19 / 20s / 30s / 40s / 50+ (보내는 값 u14, 14-19, 20s, 30s, 40s, 50+)
- 같이 모으는 것: 접속 시각, 도시, 플레이 시간, 번 돈, 기기 종류(휴대폰/태블릿/PC · OS)
- 입력한 값은 이 기기 브라우저(localStorage `ca-player`)에도 저장해서 다음부터는 묻지 않는다
- 관리자 페이지: https://cityarcade21.com/admin/ (검색엔진 제외, 시작 화면에 링크 없음). 관리자 키를 넣어야 데이터를 읽는다

## 더 모으는 값 (2026-12-04 사용자 선택 "전부 다 하기")

- 접속 환경: 브라우저(카카오톡·인스타 앱 안 브라우저 포함), 화면 크기, 가로/세로, 현지 시간대, 판을 시작한 현지 시각
- 들어온 경로: 주소의 utm_source나 ref, 앱 안 브라우저, 이전 페이지 주소의 사이트 이름. 처음 들어온 경로를 기기에 남김(localStorage `ca-ref`), 없으면 direct
- 플레이 내용(판마다): 미션 종류별 완료 수(delivery·walk·race·escape·기타), 경찰에 잡힌 횟수, 최고 수배 별, 주행 거리(km, 1초에 120m 넘는 이동은 순간이동으로 빼기), 목표 달성 여부
- 방문(visits 시트): 페이지를 열 때마다 한 줄. 방문자 id(`ca-visitor`, 입력 전에도 있음. 새 플레이어는 이 id를 플레이어 id로 씀), 단계 title(출발 안 함) → signup(입력만) → started(출발), 머문 시간
- IP와 정확한 위치는 모으지 않는다(구글 시트 방식으로 받을 수 없고 개인정보 부담)

## 클로드 테스트 정책 (2026-12-04 사용자 요청)

- Claude 세션이 실제 사이트를 시험한 기록은 "ClaudeTest"로 표시하고 기록(통계·목록)에서 뺀다
- 자동 시험 브라우저(Playwright 등, `navigator.webdriver`)이거나 주소에 `?claudetest=1`, 또는 닉네임이 ClaudeTest로 시작하면 이름을 ClaudeTest로 바꾸고 test=1을 붙여 보낸다
- 관리자 페이지는 test=1이거나 이름이 ClaudeTest인 플레이어·판·방문을 모두 빼고, 위에 "클로드 테스트 N건 제외"로만 알린다
- 손으로 시험할 때도 닉네임을 ClaudeTest로 쓴다. 예전 "Tester" 3줄(다른 세션 시험)은 지웠다

## 구조

- `stats-config.js`: 보낼 주소 `window.STATS_URL`. 비어 있으면 아무것도 보내지 않는다(입력 창은 그대로 나오고, 주소가 생긴 뒤 다시 들어오면 그때 보낸다)
- `index.html`의 `STATS`: 입력 창, 보내기, 플레이 시간 재기(달리는 중이고 일시정지가 아니고 화면이 보일 때만 1초씩). 출발할 때 판(세션)을 만들고 2분마다, 화면을 떠날 때(sendBeacon) 고쳐 보낸다
- `tools/stats/Code.gs`: 구글 시트에 붙이는 Apps Script. 시트 세 장(players, sessions, visits)을 만든다
  - players: pid, name, country, age, device, lang, firstSeen, lastSeen, sessions, playSec, bestCash, browser, screen, tz, ref, test
  - sessions: sid, pid, city, device, version, startedAt, updatedAt, playSec, cashStart, cashEnd, earned, browser, screen, orient, tz, localHour, ref, jobs, jobsDelivery, jobsWalk, jobsRace, jobsEscape, jobsOther, busted, maxStars, distKm, goal, test
  - visits: visId, vid, pid, city, version, at, updatedAt, stage, staySec, device, browser, screen, orient, tz, lang, ref, test
  - 열은 뒤에만 더한다. 새 열 제목은 Code.gs가 알아서 붙인다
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

## 인수인계 (2026-12-10, 관리자 → 관리자2 세션)
- 작업 브랜치: ccr-9aa251ac-pnj1im (main 합친 상태). 관리자 페이지는 `admin/index.html`, 받는 쪽은 `tools/stats/Code.gs`, 게임 쪽은 `index.html`의 `const STATS=` 모듈.
- 관리자 키·웹 앱 주소: 키는 저장소에 없다(공개 저장소). 사용자만 알고 있으니 필요하면 사용자에게 받는다. 관리자 페이지에 키를 넣으면 브라우저(localStorage `ca-admin-key`)에 저장된다.
- 시트: "City Arcade 플레이어 데이터"(구글 시트 연결 도구로 읽고 고칠 수 있음). players·sessions·visits 세 장.
- 끝난 일(실제 주소 확인함): 요약에서 최근 가입을 숫자 카드 바로 아래로, "국가·연령대 모두 입력한 비율"을 맨 아래로 / 도시 이름 El Chaltén → Patagonia / 최근 가입 줄 끝(가입 시각 앞)에 총 플레이 시간(예: 7분 9초).
- 시험 기록: 클로드 테스트 기록은 관리자 통계에서 자동으로 빠지지만 시트에는 쌓인다. 2026-12-04에 한 번 지움(실제 플레이어 기록은 남김).
- 사용자 답을 기다리는 질문 2개(답이 없으면 하지 않음):
  1. 클로드 테스트 기록 처리: (1) Apps Script에서 아예 저장 안 하기(사용자가 새 버전 다시 올려야 함) (2) 지금처럼 두고 가끔 지우기 (3) 하지 않음
  2. 실수로 커밋에 들어갔던 관리자 화면 캡처 rec.png(닉네임 2명·국가·연령대·플레이 시간, 키 없음): main에서는 빠졌고 실제 주소 404. 커밋 기록에는 남아 있음. (1) 그대로 두기 (2) 기록에서 지우는 방법 알아보기
- 확인용 캡처·스크립트는 저장소 밖(스크래치패드)에만 저장한다. 저장소 안에 두면 `git add -A`로 딸려 들어간다.

## 관리자 플레이어와 옷 변경 (2026-12-10 사용자 요청)
- 관리자 페이지 플레이어 상세 맨 위 버튼으로 지정·해제(Code.gs `act=setAdmin`, 키 필요). players 시트 `admin` 열(1이면 관리자). **Code.gs를 고쳤으니 Apps Script를 새 버전으로 다시 올려야 한다**
- 게임은 접속할 때 `?act=me&pid=`로 참/거짓만 묻는다. 관리자면 설정(Paused) 메뉴에 "Change outfit"이 보인다
- 옷 변경 화면(시안 B 카드 그리드, docs/mockups/admin_wardrobe.png): 캐릭터 탭 + `chars/<캐릭터>/outfits/list.json` 카드. 카드 사진은 `img/outfits/<캐릭터>_<옷id>.webp`(없으면 이름만). Apply하면 localStorage `ca-fit`={c,id}과 캐릭터를 저장하고 새로 시작한다. 옷 고르기는 `kayFit`이 `?fit=`이 없을 때 `ca-fit`을 읽는다. 블랙레드는 옷 목록이 없음
- 관리자 여부는 브라우저에서 속일 수 있으나 바뀌는 건 자기 화면 옷뿐이다
- 2026-12-11 관리자 키 유지(사용자 요청 "한번 넣은 다음엔 키 바뀌어도 그냥 로그인"): Code.gs는 키를 처음 한 번 넣으면 스크립트 속성 ADMIN_KEY에 저장하고, 그 뒤 저장소 코드를 그대로 붙여 넣어도(PUT_ADMIN_KEY_HERE) 저장된 키로 통과한다. 관리자 페이지는 키가 한 번 거절돼도 브라우저에 저장된 키를 지우지 않는다(서버가 고쳐지면 새로 고침만으로 다시 들어감).
- 2026-12-13 시트 정리: 클로드 테스트 기록이 시트의 약 95%(플레이어 424줄·판 391줄·방문 6,142줄)라 지움. 남은 실제 기록 플레이어 8·판 109·방문 342. Code.gs는 test 표시가 붙은 기록을 아예 저장하지 않게 바꿈(사용자가 Apps Script를 새로 올려야 적용). 파이어베이스 이전은 사용자 선택으로 보류.
