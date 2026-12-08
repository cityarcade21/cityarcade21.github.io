# tools 폴더 주의 사항


원래 docs/HANDOFF.md에 있던 내용을 2026-12-04에 그대로 옮겼다. 이 주제를 고칠 때만 읽는다.

## tools 폴더 주의 사항

이 스크립트들은 사라지는 임시 작업 폴더에서 쓰던 것을 그대로 옮긴 것이라, 그대로는 돌아가지 않는다. 다시 쓰려면 아래를 고쳐야 한다.

- 경로: 스크립트 안의 `game/index.html`, `dep/node_modules/...`, `trailer/...`, `rb/web/...`, `http://127.0.0.1:8766/...` 같은 경로를 새 작업 폴더에 맞게 바꾼다
- `tools/video/trailer30.js`
  - 게임 파일을 읽어 몇 군데를 글자 바꾸기로 고친 뒤 한 장씩 찍는 방식이다. 예전 버전의 게임 파일을 기준으로 만들었다
  - 지금의 `index.html`에는 바꾸기 대상이던 줄(`try{window.claude?.hot?.snapshot`)이 없다. 내부 값을 꺼내는 줄을 다른 위치에 넣도록 고쳐야 한다
  - 영상 속 화면 글자를 가리는 CSS와 자막 문구가 이 파일 안에 있다. 자막 글꼴은 `@fontsource/gowun-batang`, `@fontsource/cormorant-garamond`를 npm으로 받아 쓴다
  - `SHORT=1`이면 15초(450장), 없으면 30초(900장). `STAT=이름`은 관절이 한 장 사이에 도는 각도를, `GAZE=이름`은 눈과 카메라의 어긋남을 잰다. `COVER=top|bottom`은 커버용 제목을 얹는다
- `tools/video/post30.py`: 찍은 장면에 빛 번짐을 입힌다. `music15.py`, `music30.py`: 음악을 만든다(numpy 필요). 합치기는 ffmpeg
- tools/shots/loading_shots.js: 로딩 화면 배경 사진(img/cities/<id>_ld.jpg)을 찍는다. 로컬 서버(8772)를 띄우고 node tools/shots/loading_shots.js [도시,...]. 도시 모습이 바뀌면 다시 찍는다. 도시마다 시각·카메라는 파일 안 SHOT. 새 도시를 넣으면 SHOT에 한 줄 넣고 찍어야 로딩 화면에 사진이 나온다(없으면 예전 노을 그림)
- `tools/reels/`: 도시 공용 릴스 도구(2026-12-04, 엘 찰텐 도구를 옮겨 나눔). `capture.js <도시>`로 실제 주행을 30fps로 찍고 `compose.py <도시>`로 글자 효과·소리를 넣는다. 도시별 설정은 `tools/reels/cities/<도시>.js`(장면)·`.py`(글자·소리). 차 방향·속도를 직접 정하려면 `window.__player`가 엔진에 있어야 하는데 아직 없어서, 엘 찰텐만 `CITY_X.me`로 된다. 자세한 것은 `tools/reels/README.md`
