# Talk with Princess 인수인계

베스와 대화하기(`princess/index.html`)만의 인수인계 문서다. 이 페이지를 고치기 전에 끝까지 읽고, 새 인수인계도 여기에 적는다. 미도리 페이지는 `docs/TalkHandoff.md`. 배포 상태는 `docs/CHANGELOG.md` 맨 아래와 실제 주소로 확인한다.

- 주소: https://princess.recordish.com/ (맨 위 주소 그대로 열림. /princess/… 로 오면 맨 위로 보냄, 2026-12-30 사용자), https://cityarcade21.com/princess/
- 만든 세션: 프린세스토크1, 브랜치 `claude/princess-talk1` (2026-12-30 사용자 "베스와 대화하는것으로 1개더 만듬 /princess/ 폴더로하고 princess.recordish.com 으로 나오게")

## 사용자 결정 (2026-12-30)

- 옷: 분홍 공주 드레스 + 티아라가 기본(`chars/bess/hero_game.json`). 설정에서 검정 정장·아이보리 롱 드레스
- 배경: A 로열 블루 / 이름: Talk with Princess / 대답 수: 미도리와 같은 약 3,200개 / 말투: 게임 속 베스(docs/BESS_LINES.md 머리말, plug 농담은 뺌)
- 목소리: bf_isabella 5 : af_nicole 5, 속도 0.88(docs/BESS_LINES.md "목소리")

## 구조

- 미도리 페이지에서 녹음된 대답으로 말하는 부분만 가져왔다(Claude가 지어내기·앱 설치 없음). `princess/lines.js`(대답 고르기, 저장 이름 bess-lines), `voice.js`(녹음 재생), `face.js`(얼굴·입), `lines/`(대답 자료)
- 함께 쓰는 것: `talk/ear.js`·`talk/ear/`(GPL-3.0, 옮기지 않는다. 설정의 출처 표시도 지우지 않는다), `talk/tone.js`, `talk/opus/`, 뜻 모델(`talk/lines/model.bin`과 같은 파일을 `princess/lines/`에 복사), 한국어 질문(미도리만의 질문은 베스 것으로 바꿈)
- 만드는 도구 `tools/princess_lines/`: A~I.jsonl(질문 q + 베스 대답 a) → `check.py`(글자·길이·겹침) → `rec.py`(녹음, 발음 바꿔 읽기 SAY) → `acc.cjs`(정확도) → `build.cjs`(묶기) → `eval.cjs`. 작업 폴더 준비는 `tools/talk_lines/restore.cjs`·`build.cjs` 머리말과 같다. `merge.py`는 처음 한 번 쓴 것
- 재 본 것(2026-12-30): 시험 문장 1,257개 1등 91.6%(`acc.cjs test`), 녹음 전체 CPU 4개로 약 80분
- princess.recordish.com: Cloudflare Worker `princess-site`(`tools/princess_site/worker.js`). 맨 위 주소(/)를 cityarcade21.com/princess/ 로 비추고, 폴더 밖 파일은 /chars/bess/, /lib/three.min.js, /dance의 네 파일, /tools/characters/mouth.js, /talk의 귀·tone·opus만 비춘다. 페이지가 폴더 밖 파일을 더 쓰게 되면 OUT에 더하고 다시 올린다

## 아직 안 한 것

- 실제 휴대폰 확인(마이크·베스의 귀), 드레스 말고 다른 옷 목록(`chars/bess/outfits/dance_list.json`) 넣기, 앱으로 설치
