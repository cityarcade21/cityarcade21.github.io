# 맨해튼 드라이브 (Manhattan Drive)

실제 맨해튼 미드타운 거리를 뉴욕 현지 시간과 날씨 그대로 달리고 걷는 오픈월드 배달·추격 게임 프로토타입입니다. 설치 없이 브라우저에서 실행됩니다.

- 실행: https://trimarrai.github.io/nightdrive/
- 조작: W/S 가속·브레이크(후진), A/D 핸들, SPACE 드리프트, SHIFT 부스트, F 내리기·타기. 휴대폰은 화면의 터치 버튼.

## 구성

- `index.html`: 게임 전체 (화면, 도시, 차량, 미션)
- `crew/`: 인물 모델과 동작, 그림 파일
- `lib/`: three.js r128과 GLTFLoader
- `docs/HANDOFF.md`: 현재 상태와 남은 할 일
- `tools/`: 영상, 인물, 시험용 스크립트 (게임 실행에는 쓰이지 않음)

## 라이선스 표시

- 인물 모델과 동작: Microsoft Rocketbox Avatar Library, MIT License, © 2020 Microsoft (`crew/ROCKETBOX-LICENSE.md`). 얼굴과 옷 그림은 수정했습니다.
- three.js: MIT License (`lib/THREE-LICENSE`)
