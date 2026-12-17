# 로포텐


원래 docs/HANDOFF.md에 있던 내용을 2026-12-04에 그대로 옮겼다. 이 주제를 고칠 때만 읽는다.

## 다른 도시 탐색: 로포텐 레이네·함뇌위 (2026-12-03, 시험판, 작업 브랜치 claude/lofoten-mockup)

- "자연의 도시" 후보(엘 찰텐·비크와 함께). 시안 `docs/mockups/lofoten.html`(극야 한낮·오로라 밤·백야 자정) 뒤 사용자가 "전부 다 하기"를 두 번 고름(1차: 시험판·다리터널 방법·시간 연동, 2차: 다리·터널·시골다움·배포 준비·비교)
- 주소 `?city=lofoten`, index.html CITY-LOAD `ALL`에 `flag:'NO',test:1,extras:1`(엔진 FLAGS에 노르웨이 국기 추가). 카드 사진 img/cities/lofoten.jpg(위키미디어 퍼블릭 도메인). 저장 키 `ca-trip-lofoten`
- 자세한 것(자료, 바다·지형 만드는 법, 하늘·오로라·터널·다리·덕장·보트, 다리·터널 방법 비교, 엘 찰텐·비크와 비교, 남은 문제): `docs/LOFOTEN.md`
- main 0.80을 합치며 하늘 연결을 main 이름으로 맞춤(`CX.skyHour(h)`, `CX.env(k)`, 해 자리 `CX.skyTweak`). 브랜치에만 있던 `CX.isNight`는 뺌. 작은 마을 설정은 엘 찰텐·비크와 같은 style 키(`peds`,`cars`,`crowd`+`crowdOnly`,`lights:'none'`,`racers:false`,`stalls:false`,`skyline:false`). 집 높이 짐작은 공통 도구 `--max-levels 2`
- 이 브랜치에만 있는 엔진 변경(공통 기능 9번 "섬 있는 바다" 후보): 칸 없는 도시에서 구멍(섬) 있는 물을 바닥·미니맵에 그리기. 공통 담당은 PO 세션(2026-12-07부터 Dev아키텍트 역할 겸함, docs/NATURE_PLAN.md). 앞으로 엔진 연결은 직접 만들지 않고 그 세션에 요청
