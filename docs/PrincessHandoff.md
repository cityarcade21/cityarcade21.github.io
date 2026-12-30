# Talk with Princess 인수인계

베스와 대화하기(`princess/index.html`)만의 인수인계 문서다. 이 페이지를 고치기 전에 끝까지 읽고, 새 인수인계도 여기에 적는다. 미도리 페이지는 `docs/TalkHandoff.md`. 배포 상태는 `docs/CHANGELOG.md` 맨 아래와 실제 주소로 확인한다.

- 주소: https://princess.recordish.com/ (맨 위 주소 그대로 열림. /princess/… 로 오면 맨 위로 보냄, 2026-12-30 사용자), https://cityarcade21.com/princess/
- 만든 세션: 프린세스토크1, 브랜치 `claude/princess-talk1` (2026-12-30 사용자 "베스와 대화하는것으로 1개더 만듬 /princess/ 폴더로하고 princess.recordish.com 으로 나오게")

## 사용자 결정 (2026-12-30)

- 옷: 분홍 공주 드레스 + 티아라만(`chars/bess/hero_game.json`). 설정의 옷 고르기는 뺌(2026-12-30 사용자 "설정에서 옷바꾸는부분삭제")
- 배경: A 로열 블루 / 이름: Talk with Princess / 대답 수: 미도리와 같은 약 3,200개 / 말투: 게임 속 베스(docs/BESS_LINES.md 머리말, plug 농담은 뺌)
- 목소리: bf_isabella 5 : af_nicole 5, 속도 0.88(docs/BESS_LINES.md "목소리")

## 구조

- 미도리 페이지에서 녹음된 대답으로 말하는 부분만 가져왔다(Claude가 지어내기·앱 설치 없음). `princess/lines.js`(대답 고르기, 저장 이름 bess-lines), `voice.js`(녹음 재생), `face.js`(얼굴·입), `lines/`(대답 자료)
- 함께 쓰는 것: `talk/ear.js`·`talk/ear/`(GPL-3.0, 옮기지 않는다. 설정의 출처 표시도 지우지 않는다), `talk/tone.js`, `talk/opus/`, 뜻 모델(`talk/lines/model.bin`과 같은 파일을 `princess/lines/`에 복사), 한국어 질문(미도리만의 질문은 베스 것으로 바꿈)
- 만드는 도구 `tools/princess_lines/`: A~I.jsonl(질문 q + 베스 대답 a) → `check.py`(글자·길이·겹침) → `rec.py`(녹음, 발음 바꿔 읽기 SAY) → `acc.cjs`(정확도) → `build.cjs`(묶기) → `eval.cjs`. 작업 폴더 준비는 `tools/talk_lines/restore.cjs`·`build.cjs` 머리말과 같다. `merge.py`는 처음 한 번 쓴 것
- 재 본 것(2026-12-30): 시험 문장 1,257개 1등 91.6%(`acc.cjs test`), 녹음 전체 CPU 4개로 약 80분
- princess.recordish.com: Cloudflare Worker `princess-site`(`tools/princess_site/worker.js`). 맨 위 주소(/)를 cityarcade21.com/princess/ 로 비추고, 폴더 밖 파일은 /chars/bess/, /lib/three.min.js, /dance의 네 파일, /tools/characters/mouth.js, /talk의 귀·tone·opus만 비춘다. 페이지가 폴더 밖 파일을 더 쓰게 되면 OUT에 더하고 다시 올린다

## 프린세스토크1 → 프린세스토크2 (2026-12-30, 대화가 길어져 넘김)

- 배포된 것: 0.735에 페이지 전체(실제 주소에서 글로 넣어 대화·소리·입 확인함). 그 뒤 값은 CHANGELOG 맨 아래와 실제 주소로 확인
- **배포 안 된 것(브랜치에만)**: 얼굴 피부 그림 키우기(사용자 "입주변 피부개선", "그림 속 얼굴을 크게 수정"). `tools/princess_face.py`가 `chars/bess/body.jpg`의 얼굴 칸만 4배로 키워 다듬은 `princess/face_skin.jpg`를 만들고, `princess/face.js`가 얼굴 면에만 입힌다(FACE 칸, `?skin=0` 끔, 재질의 map과 emissiveMap 둘 다 바꿔야 함). 게임 그림은 그대로
- **베스 몸을 촘촘한 몸으로 바꿈(프린세스토크2, 2026-12-30, 사용자가 번호 2로 고름). 배포 전(브랜치에만)**
  - 도구 `tools/bess_fit/hi_body.py`(머리말에 만드는 순서): 줄이기 전 원본 베스 몸(make_all.sh → KEEPBODY, 28,752면)을 바탕으로 게임 몸의 손질(가슴·어깨·허리·치수 맞춤)만 고르게 옮김. 표정·뼈 무게는 원본 것. 옷에 가려 지워 둔 면은 그대로 지움
  - 바뀐 파일: 한 벌 모델 4개(`hero`·`suit`·`longtee`·`croptee_game.json`)의 body, 옷 목록 `outfits/*.json`과 `longtee_under`·`suit_under`의 hide(`tools/midori_fit/remap_hide.py`. 이미 옮긴 파일에 다시 돌리면 망가지니 `git checkout`으로 되돌린 뒤 돌릴 것). 면 수는 `python3 tools/body_density_check.py`로 확인(아래팔은 뼈 무게 탓에 적게 세지만 자리로 세면 미도리와 같음)
  - 확인한 것: 이 페이지 턱선·입 벌림(3배), 맨몸을 케이와 나란히(두 팔 위·허리 손), 댄스 옷 12벌 앞뒤를 옛 몸과 비교, `node tools/dance_check.js` 문제 없음, 본게임 카드·운전석·걷기(`tools/tests/bess_game_shot.js` 드레스·정장), Room1009 `?char=bess`, 카지노 홀덤 딜러로 읽힘(오류 없음, 가까이서는 안 봄)
  - 안 한 것: 실제 휴대폰 성능 확인(베스 몸 면이 5,600 → 약 2만), 카지노 베스 가까이 보기
  - 재료 서버(files.makehumancommunity.org)가 자주 끊김 → `curl -C -`로 이어받고 머리 재료는 하나씩 재시도
- 확인 도구는 저장소에 없다(스크래치에 있었음): 입 주변 크게 찍기는 Playwright로 `princess/`를 390×844, 배율 3으로 열고 `TalkFace.track({open:Array(99).fill(1),round:Array(99).fill(0),at:0,now:()=>1})`(60번째 칸을 읽으므로 길게)로 입을 벌린 뒤 얼굴 아래쪽을 잘라 찍으면 된다

## 아직 안 한 것

- 실제 휴대폰 확인(마이크·베스의 귀. 주소는 사용자에게 알림), 사용자가 고르지 않은 것: 어색한 대답 고치기, 드레스 말고 다른 옷 목록(`chars/bess/outfits/dance_list.json`) 넣기, 앱으로 설치
