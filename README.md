# 시티 아케이드 (City Arcade)

실제 도시 거리를 현지 시간과 날씨 그대로 달리는 게임입니다. 첫 도시는 맨해튼이고, 다른 도시로 넓혀 갈 예정입니다.

실제 맨해튼 미드타운 거리를 뉴욕 현지 시간과 날씨 그대로 달리고 걷는 오픈월드 배달·추격 게임 프로토타입입니다. 설치 없이 브라우저에서 실행됩니다.

- 실행: https://cityarcade21.com/
- 조작: W/S 가속·브레이크(후진), A/D 핸들, SPACE 드리프트, SHIFT 부스트, F 내리기·타기. 휴대폰은 화면의 터치 버튼.

## 구성

- `index.html`: 게임 전체 (화면, 도시, 차량, 미션)
- `lib/`: three.js r128과 GLTFLoader
- `docs/HANDOFF.md`: 현재 상태와 남은 할 일(먼저 읽기). 주제별 문서는 `docs/decisions.md`, `docs/game.md`, `docs/engine.md`, `docs/cities/`, 코드 목차는 `docs/CODEMAP.md`
- `tools/`: 영상, 인물, 시험용 스크립트 (게임 실행에는 쓰이지 않음)

## 라이선스 표시

- three.js: MIT License (`lib/THREE-LICENSE`)
- 미도리 머리카락(`chars/midori/`): MakeHuman 커뮤니티 "Hairstyle Curly 2 (alpha 7 adaptation)", MH1.1 adaptation by punkduck, CC-BY
- 케이 캐미솔·바지(`room1009/outfits/brasuit.json`): MakeHuman 커뮤니티 "spaghetti strap tank top" by punkduck, CC-BY / "F Trousers 01" by Mindfront, CC-BY (모양을 고쳐 씀)
