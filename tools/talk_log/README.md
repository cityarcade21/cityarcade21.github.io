# 미도리 알아듣기 기록과 매일 학습

2026-12-30 사용자: "기록을 네가 저장해서 다음부터 네가 알아서 학습을 해", "매일매일 정해진 시간에 스스로 학습을 해". 범위는 "내 기기에서 한 대화만", 시각은 매일 04시 13분(KST).

## 기록

- 받는 곳: Cloudflare Worker `midori-log`(https://midori-log.avecvalse.workers.dev, 코드는 `worker.js`), D1 `midori-log`의 `said` 표
- 보내는 기기: 주소 `talk/?log=<기기 열쇠>`를 한 번 연 기기만(`talk/index.html`의 `LOGK`·`keep`). `?log=off`나 설정의 "보내기 끄기"로 끈다
- 보내는 것: 들은 글자(t), 다른 인식 후보(alts), 고른 상황(pick. `_again`은 못 알아들음, near는 가장 가까웠던 상황), 점수, 묻는 말 판단(ask), 듣기 방식(eng), 기기 종류. 목소리는 보내지 않는다
- 자동 시험 브라우저가 보낸 줄은 test=1이다. 학습에 쓰지 않는다
- 열쇠 두 개(기기 열쇠, 읽기 열쇠)는 저장소에 적지 않는다. Worker에는 sha256만 있다(변수 DEV_HASH, READ_HASH). 읽기 열쇠는 매일 학습 예약 작업의 지시문에 있다. 열쇠를 바꾸려면 새 열쇠의 sha256으로 Worker 변수를 바꾼다
- 읽기: `curl -s -H "authorization: Bearer <읽기 열쇠>" "https://midori-log.avecvalse.workers.dev/read?after=<마지막으로 본 id>"` → JSON 줄들(한 번에 5,000줄까지)
- 어디까지 봤는지는 `state.json`의 `last`

## 매일 학습 순서

1. 작업 브랜치 `claude/talk3-opus`를 받고 최신 main을 합친다. `docs/TalkHandoff.md`를 읽는다
2. `state.json`의 `last` 뒤 줄을 읽는다. test=1을 뺀 새 줄이 없으면 아무것도 바꾸지 않고 끝낸다
3. 작업 폴더 준비: `bash tools/talk_lines/setup.sh <작업 폴더>`(스크래치 폴더에)
4. 줄마다 본다. 같은 sid는 한 대화이고 id 순서가 말한 순서다. 고른 상황(pick)의 대답이 그 말에 맞는지는 `talk/lines/lines.json`에서 그 id의 q·a를 보고 판단한다
   - 맞게 골랐으면 그대로 둔다
   - 틀리게 골랐거나 못 알아들었는데(`_again`) 맞는 상황이 있으면, 그 말을 그 상황의 q에 더한다(`tools/talk_lines/A~I.jsonl`). 들린 그대로 넣고, 인식이 틀린 글자여도 같은 말로 자주 들리면 그대로 넣는다. 말을 지어내 더하지 않는다(더해도 정확도가 안 오름, TalkHandoff)
   - 맞는 상황이 없으면 q에 넣지 않고 `wish.md`에 주제와 횟수만 적는다(새 상황은 녹음이 필요해 사용자가 고를 때 만든다)
   - 넣지 않는 말: 사람 이름·전화번호·주소·회사 이름 같은 개인 정보가 든 말(q는 공개되는 `lines.json`에 들어간다), `test.jsonl`·`test2.jsonl`에 있는 문장, 뜻을 알 수 없는 말, 위험한 말(죽고 싶다 등. `lines.js`의 SOS·c_crisis가 맡고 109 안내를 유지한다)
   - 미도리의 스폰서가 누구인지, 아홉 명과의 관계는 지어내지 않는다. 대답(a)은 고치지 않는다
5. 다시 만들고 잰다: `for i in 0 1 2 3; do node tools/talk_lines/emb4.cjs <W> $PWD $i & done; wait; node tools/talk_lines/emb4.cjs <W> $PWD join` → `node tools/talk_lines/build.cjs <W>` → `node tools/talk_lines/eval.cjs <W>`, `node tools/talk_lines/eval.cjs <W> test2.jsonl`, `W=<W> node tools/talk_lines/ask.cjs`, `OUT=<W> SAY='더한 말 두세 개|죽고 싶어' node tools/talk_lines/phone.cjs`
6. 넣는 기준: 더한 말이 이제 맞게 골라지고, 두 시험 점수가 고치기 전(같은 날 같은 방법으로 잰 값)보다 0.3%포인트 넘게 떨어지지 않고, 묻는 말 시험이 전부 맞고, "죽고 싶어"가 c_crisis로 가고, 오류가 0일 때만. 아니면 `git checkout -- talk tools/talk_lines`로 되돌리고 무엇이 걸렸는지 `learn.md`에 적는다
7. `state.json`의 `last`를 올리고, `learn.md` 맨 아래에 한 줄(날짜, 본 줄 수, 더한 말 수, 두 시험 점수), `docs/CHANGELOG.md` 맨 아래에 한 줄(번호 없이)을 적고 커밋해 `claude/talk3-opus`에 올린다
8. 배포 요청은 보내지 않는다(사용자가 하라고 할 때만). 다른 세션에 메시지를 보내지 않는다. 문제가 생겼을 때만 사용자에게 말한다

같은 말을 세 번 넘게 틀리거나 같은 상황끼리 자꾸 헷갈리면 `learn.md`에 적어 둔다. 뜻 모델을 다시 가르칠지는 대답·알아듣기 세션이 사용자에게 묻는다.
