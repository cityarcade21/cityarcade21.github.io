# 대화하기 인수인계

대화하기(Talk with Midori, `talk/index.html`)만의 인수인계 문서다. 이 게임을 고치기 전에 끝까지 읽고, 새 인수인계도 여기에 적는다. 공통 규칙은 `CLAUDE.md`, 배포 방법·다른 게임은 `docs/HANDOFF.md`.
2026-12-29에 `docs/HANDOFF.md`에서 나눴다(사용자 요청). 배포 상태는 적을 때 기준이니 `docs/CHANGELOG.md` 맨 아래와 실제 주소로 다시 확인한다.

- 주소: https://cityarcade21.com/talk/
- 대답·알아듣기: 토크5(토크4에서 이어받음, 2026-12-30), 브랜치 `claude/talk3-opus` · 화면 모양·옷: 토크디자인3, 브랜치 `claude/talk-bare`

## 대답·알아듣기 (토크5)

- **대화 페이지(talk/) 대답·알아듣기는 토크4 세션**이 맡음(화면 모양은 토크디자인1). 상황·대답 수와 정확도는 `node tools/talk_lines/eval.cjs <작업 폴더>`로 잰다. 만드는 순서: restore.cjs → A~I.jsonl 고치기(I: 실용 질문 p_*, 묻는 말의 짝 q_*. pair·both는 lines.js asking 주석) → rec.py → acc.cjs → build.cjs → eval.cjs → ask.cjs(묻는 말) → phone.cjs(각 파일 첫 줄에 쓰는 법). test.jsonl의 문장은 q에 옮기지 않는다. 시험은 둘: test.jsonl(틀린 문장을 보고 표현을 더했으니 점수가 후하게 나옴), test2.jsonl(2026-12-30에 따로 쓴 400개, 틀린 문장을 보고 고치지 않는다. 실제 실력은 이쪽으로 봄). 말끝 높낮이는 tone.js(컴퓨터만), 앱 설치는 manifest.json·sw.js. 컴퓨터용 tone.js의 문턱은 그대로 둔다(올리면 묻는 말도 함께 놓침, KSS 녹음으로 잼). 대신 `lines.js` asking이 '~다·~네·~군·~구나·~라' 같은 말끝은 소리가 올라가도 자기 얘기로 본다(토크5, 2026-12-30). 아직 정하지 않은 것: 실제 휴대폰 기록으로 고치기
- **미도리의 귀(`talk/ear.js`, 워커·GPL 부분은 `talk/ear/`)**: 2026-12-29 사용자가 시험판을 휴대폰에서 써 보고 "잘 된다"며 실제 페이지에 넣으라고 함. 듣기 방식 "자동"에서 씀. 준비 전·실패·기기가 느릴 때(부담 110% 넘게 두 번)와 아이폰은 브라우저 인식. 부담은 설정의 "소리 기록 복사"에 남음. 시험: `tools/talk_lines/ear.cjs`(첫 줄에 쓰는 법). GPL 코드는 `talk/ear/` 밖으로 옮기지 않고 메시지로만 주고받는다, `talk/ear/README.md`의 소스 주소와 설정의 출처 표시는 지우지 않는다
- **녹음은 Opus 24kbps**(2026-12-29 사용자가 A~D 가운데 "C 절반 음질"을 고름). Kokoro 원래 소리에서 바로 만든다(`rec.py`, 작업 폴더의 `ogg/`). 다시 mp3에서 줄이지 않는다. Opus를 못 트는 브라우저는 `talk/voice.js`가 `talk/opus/`(MIT)로 풀어 튼다. 묶음 크기는 `du -cb talk/lines/pack*.bin`
- **받는 양 줄이기(토크4, 2026-12-30)**: 서버가 gzip으로 보내므로 `gzip -6c 파일 | wc -c`로 잰다. ① 문장 숫자·분류기를 성기게(`head.py`) = 적용함 ② 뜻 모델 숫자까지 성기게 = 정확도 89.9%라 안 함 ③ 뜻 모델을 6층으로 = `half.py`, 두 바퀴에 89.2%(파이썬 어림), 여섯 바퀴에 90.8%(eval.cjs, 같은 방식으로 잰 12층은 91.6%). 기준에 못 미쳐 넣지 않음(토크5, 2026-12-30). 사용자가 지금 모델을 그대로 두고 용량 줄이기를 마치기로 함. 3.5MB 줄인 것(①)은 배포 요청 보냄(커밋 42d8438). 사용자에게 말한 기준: 페이지 방식(eval.cjs)으로 91% 이상일 때만 넣음 ④ 귀 모델은 이미 4비트라 그대로 둠
- 파이썬 onnxruntime과 페이지(wasm)는 뜻 숫자가 조금 달라 점수가 1%포인트쯤 다르다. 마지막 판단은 build.cjs → eval.cjs로
- 베스 대화 페이지(`princess/`, princess.recordish.com)는 프린세스토크1 세션(브랜치 `claude/princess-talk1`)이 맡음
- 아직 고르지 않은 것: 실제 휴대폰의 소리 기록으로 고치기(사용자가 기록을 붙여 주면)
- 대답 고르기는 `talk/lines.js`(첫머리 주석에 파일 설명), 목소리는 `talk/voice.js`, 대답 자료는 `talk/lines/`, 만드는 도구는 `tools/talk_lines/`

## 화면·옷 (토크디자인3, CHANGELOG에서 옮겨 적음)

- 기본 옷은 화이트 칵테일 드레스(사용자 결정, `talk/index.html` `S.v4`), 다른 옷은 설정에서 고름. 낮은 윗선 드레스는 이 페이지에서만 쓰고 `tools/talk_dress_low.py`로 만든다(`chars/midori/outfits/cocktail_low.json`)
- 구도는 "지금 구도 그대로"(사용자 시안 A), 아이라인은 조금 진하게(사용자 시안 B, `talk/face.js` `LASH`), 자막은 기본 숨김 + 버튼, 파비콘은 사용자가 보낸 미도리 얼굴 사진(`talk/icon/`)
- 처음 누를 때 전체 화면, 한 번 허용한 뒤에는 열면 바로 듣기
- 미도리 성격: 카지노 블랙잭 딜러, 플라자 호텔 거주, 스폰서는 누구인지 비밀. 다른 인물의 비밀은 빼고, 아홉 명과의 관계는 보류라 지어내지 않는다

## 더 볼 문서

- `docs/WORLD.md` "미도리", `docs/MIDORI_LINES.md`
- 지난 기록: `grep -nE 'talk/|대화 페이지' docs/CHANGELOG.md | cut -c1-300`
