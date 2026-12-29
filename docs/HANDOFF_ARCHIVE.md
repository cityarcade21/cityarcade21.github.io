# 인수인계 보관 문서 (2026-12-26에 docs/HANDOFF.md에서 옮김)

**통째로 읽지 않는다.** `grep -n "^## .*낱말" docs/HANDOFF_ARCHIVE.md`로 제목을 찾아 그 줄 범위만 읽는다. 아래는 옮길 때의 원문 그대로라, 배포 세션·버전·상태가 낡았을 수 있다. 지금 상태는 `docs/HANDOFF.md`·CHANGELOG·코드로 확인한다.

---

# 인수인계 문서 (시티 아케이드)

새 대화에서 먼저 읽는 문서입니다. 작업 규칙은 `CLAUDE.md`에 있습니다.
2026-12-04에 사용량을 줄이려고 짧게 나눴습니다. **이 문서만 읽고 시작하고, 아래 "주제별 문서"는 그 주제를 고칠 때만 읽습니다.**


## 시티배포4 → 시티배포5 인수인계 (2026-12-26 00:01, 사용자 선택, 카지노18이 만듦)
- 배포 세션은 이제 **시티배포5**(session_01CejgdEHogYsoD6TWgKfXHQ). 시티배포4(session_01CejgdBh4LgEJNptZorG3B8)는 시험 중 안전 필터에 걸려 멈춤 — 배포 요청을 더 보내지 않음
- 마지막 배포 0.668(f5fa673 카지노 로비 손님 순간이동 고침, 실제 주소 확인 끝). 시티배포4가 받은 bb69edf 요청이 이것이라 다시 배포하지 않음
- 배포 순서·승인받는 방법은 아래 '시티배포2 → 시티배포3' 줄과 같음
## 시티배포3 → 시티배포4 인수인계 (2026-12-25 20:30, 사용자 "시티배포4 세션만들고 이어서")
- 이때 배포 세션은 시티배포4(session_01CejgdBh4LgEJNptZorG3B8). 시티배포3(session_01CejgdApot9APGz7SZoSigN)은 멈춤 — 배포 요청을 더 보내지 않음
- 마지막 배포 0.666(cbba1fd4 미진 옷·카지노 대사와 목소리, 실제 주소 확인 끝). 넘길 때 대기 중인 요청 없음
- 배포 순서·승인받는 방법은 아래 '시티배포2 → 시티배포3' 줄과 같음(배포마다 사용자에게 번호로 물음)
- 카지노에서 특정 손님 보기: `?cast=guest:<id>`로 열고 ENTER → `GUESTS`에서 그 손님을 찾아 `seatBar(자리,g)`로 바에 앉힘. 화면 그리는 변수는 `R`(renderer 아님). 댄스 `?t=`는 시각을 멈춤
- 미진: 사용자가 0.666 뒤 "당분간 카지노에서 미진은 옷없이"라고 했으나 시티배포3이 하지 않음, 바뀐 것 없음(지금 옷 그대로). 다른 옷·손님에서 빼기는 사용자가 고르지 않음

## 시티배포2 → 시티배포3 인수인계 (2026-12-25 19:35, 사용자 "시티배포3에 이어서")
- 배포 세션은 이제 **시티배포3**(session_01CejgdApot9APGz7SZoSigN). 시티배포2(session_01CejgdCCfKRfLMg5twmEDjC)는 대화가 길어져 멈춤 — 배포 요청을 더 보내지 않음
- 마지막 배포 0.665(6c69769f, 실제 주소 확인 끝). 넘길 때 대기 중인 요청 없음
- 배포 순서: 요청 브랜치 fetch → main 대비 바뀐 것·겹침 표시 확인 → `git merge --no-ff --no-commit` → 시험 서버로 바뀐 게임을 열어 봄(댄스·옷이면 `node tools/dance_check.js`) → index.html `VERSION` 올림 + CHANGELOG '배포' 줄 → 커밋·푸시 → 실제 주소 VERSION이 바뀐 뒤(3분쯤) 다시 열어 확인
- 2026-12-25 자동 모드 검사가 main 푸시를 한 번 막음 → 그 뒤로 배포마다 사용자에게 번호로 물어 승인받고 올림(승인은 그 배포에만 해당)
- 푸시 직전에 main이 움직였는지 다시 볼 것: 0.663 직후 다른 세션이 0.664를 main에 바로 올려 0.663의 Pages 배포가 취소됨(내용은 0.664에 들어감)
- 옷 입지 않은 미진(c2b2f309)은 시티배포2가 올리지 않음. 0.664로 미진2 세션이 main에 바로 올림. 미진3이 옷을 만드는 중
- 카지노 대사 시험: 딜러 글씨는 `dsay(kind,'deal',1)`을 직접 부름, 목소리까지 보려면 `vForce=1`·`curV=null` 먼저. Room1009는 `#visit` 누른 뒤 `#doorL`을 세 번 눌러야 인물이 나옴

## 미진2 → 미진4 (2026-12-25, 사용자 "끝나면 미진4세션만들고 이어서")
- 브랜치 `claude/mijin-1`. **카지노의 미진은 당분간 옷 없이**(사용자 결정, 바꾸지 않기): casino/kay.js 49줄이 `mijin_game.json`(맨몸)을 받음. 옷 입히려면 그 줄 주석대로 `ch==='mijin'?'tee':ch`. 댄스의 미진 옷(크롭티·요가팬츠)은 그대로
- 배포: 사용자 "직접배포" → 미진2가 main에 바로 올림(버전·실제 주소 확인 결과는 CHANGELOG 맨 아래 '미진' 배포 줄). 이 일감에서 사용자가 배포하라고 하면 같은 방식(main 합침 → index.html VERSION 올림 → CHANGELOG 한 줄 → push origin main → 실제 주소 확인)
- 미진4 할 일: 사용자가 옮겨 오면 다음 할 일을 번호로 물음(아직 없는 것: 표정 목록, Room1009, 세계관 보류 항목 — 아래 '미진3')

## 미진3 (2026-12-25 19:30, 브랜치 `claude/mijin-1`)
- 아래 두 할 일(옷·대사와 목소리) 끝: 파란 크롭티+짧은 요가팬츠를 댄스·카지노에, 카지노 자기 대사·목소리. 자세한 값은 mijin/README.md 맨 아래. 배포 여부는 CHANGELOG·실제 주소 VERSION으로 확인
- 아직 없는 것: 표정 목록, Room1009, 직업·사는 곳 같은 세계관 보류 항목

## 미진2 → 미진3 (2026-12-25 16:05, 대화가 길어져 넘김)
- 브랜치 `claude/mijin-1`. 미진3이 할 일(사용자 선택 "2. 옷 후보 보기", "3. 미진 자기 대사·목소리 만들기"):
  - **옷 후보**: 미진 맨몸(`chars/mijin/mijin_game.json`, 160cm·33-24-24-39)에 입힐 옷 후보 3~4개를 한 장에 나란히(HTML 목업이 아니라 3D로 입혀 찍은 사진, 유진4 때처럼 케이 옷 도구 `tools/characters/makehuman/outfits/*.py`를 미진 맨몸에 돌림). 몸 점 수가 가슴 면 나눔 때문에 15,498개라 점 14,517개 몸만 받는 도구(kmorph 등)는 나눔 전 몸으로 돌려야 함 — README '미진2 팔·가슴 면' 줄. 옷 입히기 전 확인(bone_check·body_density_check·케이 자세 비교)은 미진2가 마침
  - **대사·목소리**: 스킬 world(docs/WORLD.md 먼저 — 미진은 아직 안 적혀 있음: 유진의 동생, 20살) → 카지노 SPECIAL의 MIJIN `L:{}`에 lobby·bar·bj·bac·hold 대사를 유진 것과 같은 틀로 채우고 `sv`에 목소리 폴더(casino/voice/mijin). 목소리 후보는 A~D를 한 파일에 짧은 대사 한 줄씩 이어 보내 고르게 함(CLAUDE.md), 만들기 전 스킬 voice-check·voice-fragment. 성격·말투는 사용자에게 번호로 물을 것
- **배포·실제 주소 확인 끝(0.664, 2026-12-25 16:30)**: 배포 세션이 사용자 답을 기다리며 멈춰 있어 사용자 "직접배포"로 미진2가 main에 바로 올림(45607ca). 실제 주소에서 댄스 `?t=0.1&c=mijin`(MIJIN·BODY로 춤, 오류 0)과 카지노 손님 MIJIN(모델 뜸, 오류 0)을 직접 열어 봄. 이 일감에서 사용자가 배포하라고 하면 같은 방식
- 배포 요청·영상은 사용자가 하라고 할 때만

## 미진2 (2026-12-25 15:50, 브랜치 `claude/mijin-1`, 배포 0.664)
- 새 인물 미진(유진 동생, 20살, 160cm, `mijin`). 몸 정해짐: 33-24-24-39인치, 어깨 둥글게+올림, 가슴 쪽 면 한 번 나눔. 만드는 순서·조절값은 `tools/characters/makehuman/mijin/README.md`(아래쪽 '미진2' 줄들)
- **게임에 넣음(배포 0.664)**: 게임 모델 `chars/mijin/mijin_game.json`(맨몸, 그림은 유진 것 복사 + 미진 hair.png). 댄스 = 로라 자리(dance/index.html `ORDER`·`GIRLS.mijin`·버튼, 로라 값은 남김). 카지노 = 손님으로만(casino/index.html `CAST_IDS`·`GUEST_ONLY`·`SPECIAL`의 MIJIN은 `L:{}`·`sv:null` → 보통 손님 대사·목소리, kay.js `ONE.mijin`)
- 확인한 것: `node tools/dance_check.js` 문제 없음(mijin/bare 통과), 댄스 `?t=0.1&c=mijin` 화면, 카지노 손님 목록에 MIJIN·모델 뜸(오류 0). 실제 주소 확인은 배포 뒤
- 아직 없는 것: 옷, 표정 목록, 자기 대사·목소리, Room1009, docs/WORLD.md·CASTING.md 기록. 유진 파일(chars/eugene, tools/…/eugene)은 리아❤️ 세션 것이라 고치지 않음

## 카지노17 → 카지노18 (2026-12-25 05:55, 사용자 "카지노18 세션 열고 이어서")
- 브랜치 `claude/sweet-shannon-x2s4oj`. 카지노17이 한 일은 CHANGELOG "카지노17" 줄들
- **배포·실제 주소 확인 끝(0.656)**: 딜러 카드 4장부터 겹침, 딜러 목소리에 맞춘 입 모양(kay.js `mouthPrep`·`mouthTick`·`g.say`, index `voiceTrack`·`dsay`, 공용 `tools/characters/mouth.js`), 세리나·미도리 딜러 표정 DCALM
- **배포됨(0.657), 소스만 확인**: 516fc375(딜러 대사를 앉은 딜러 머리 바로 위, 상자 없이 흰 글씨 — index `dealerBub`, 사용자 "그냥 흰글씨만"·"잘나온거같음"). 2026-12-25 06:03 실제 주소 소스에 "그냥 흰글씨만" 있음. 브라우저로 열어 보는 확인(휴대폰 크기 1인칭, 대사가 위쪽 단추와 안 겹치는지)은 안 함 → 카지노18이 직접
- **다른 세션이 올린 것**: main의 0.658(609391c9, 대기 중 딜러 춤 반반)은 카지노17이 만든 것이 아님. 내용은 CHANGELOG 0.658 줄. 이 브랜치에는 main을 합쳐 둠
- 묻고 답 못 받은 것: 손님·바텐더·케이도 말할 때 입 움직이게 할지, 케이 대사도 흰 글씨로 할지
- 시험 방법(스크래치, 다시 만들어야 함): `python3 -m http.server 8811 --bind 127.0.0.1` 뒤 playwright로 `#ttlGo` 클릭 → 9초 → `openTable()`/`openBac()`/`openHold()`, 딜러 대사는 `lastV=-1e9;dsay('bj','deal',1)`. 딜러 고르기 `?cast=bj:midori`, 1인칭은 localStorage `ca-casino-view`=`fp`
## 카지노딜러춤 → 미도리몸다듬기 (2026-12-25 10:10, 대화가 길어져 넘김)
- 브랜치 `claude/jolly-tesla-vtiz6i`(main과 같음). **배포·실제 주소 확인 끝**: 0.658~0.660 — 사용자 "직접배포"로 배포 세션을 거치지 않고 main에 바로 올림(이 일감에서는 사용자가 배포하라고 하면 같은 방식)
- **딜러 춤(사용자 결정, 바꾸지 않기)**: 대기 중 춤은 어깨 털기 반·뒤돌아서 골반춤 반(index `dealerDance`의 `d.iH`, 돌기는 `bjTurn`이 모든 테이블), 딜러는 1인칭에서만 앉고 3인칭에서는 서 있음(`dealerSit`의 `!FP`), 일어서 있는 동안 의자 숨김(`d.rise<.5`), 딜러 춤 무릎 굽힘은 `DDROP`배(사용자가 "알아서 잘 골라줬네" — 값은 코드에서 확인, 시험 `?ddrop=`), 춤 시작 때 팔은 천천히 넘어감(kay.js `ARMB`·`ARM_IN`). 6가지 값은 kay.js `g.dance`가 춤마다 무작위
- 묻고 답 못 받은 것: 일어설 때·앉을 때 발이 한 프레임에 10cm쯤 튀는 것(sit의 rise 자세와 선 자세 차이) 고칠지
- **새 일(사용자 선택 3번, 아직 아무것도 안 함)**: 미도리 몸선·피부 10% 다듬기 — ① 몸선: 치수(가슴·허리·엉덩이 등)는 그대로 두고 각진 곳만 10% 부드럽게 ② 피부: 결·윤기를 10% 더 살림. 사용자 말: "1번(굴곡 더)은 지금이랑 너무 달라질 것 같아서, 지금 너무 이쁘니까", "내가 생각한 건 3번"
  - 사용자와 정한 방식: 맨몸 사진·맨몸 시안은 찍지 않고 바로 적용, 사용자가 게임에서 직접 확인. 세션 쪽 확인은 `python3 tools/body_size.py midori`(전후 치수가 같아야 함)와 옷 입힌 화면(킥복싱복 kbx)으로만
  - **바뀜(사용자 "1번도 같이 해서 다 비교해서 보면 좋겠다")**: 1번(굴곡 10% 더 — 허리 조금 더 잘록, 골반 선 조금 더 둥글게)과 3번(치수 그대로·각진 곳만 10% 부드럽게) 둘 다 만들어 지금 몸과 비교. 피부 10%는 두 쪽 모두
  - **다시 바뀜(사용자 "1번 3단계, 3번 3단계에서 6개를 볼 수 있는 거지?")**: 1번·3번을 각각 3단계(5%·10%·15%)로, 모두 6개
  - 사용자에게 알려 준 시험 주소 값(이 이름 그대로 만들 것): `?mbody=0` 지금 몸 / 굴곡 `?mbody=11`(5%) `12`(10%) `13`(15%) / 매끄럽게 `?mbody=31`(5%) `32`(10%) `33`(15%). 예: `https://cityarcade21.com/casino/?cast=bj:midori&mbody=32`. 값이 없으면 지금 몸. 피부 결·윤기 10%는 0 말고 모두에 넣음. 사용자가 고르면 그것만 정식 반영하고 나머지는 지움. 미도리가 나오는 게임(카지노·Room1009·댄스) 모두에서 같은 값이 통하게. 사용자가 실제 주소에서 보려면 배포가 필요하니, 다 만들면 배포할지 번호로 물을 것
  - **미도리몸다듬기 세션이 시험판 6개 만듦(2026-12-25, 배포 0.661 — 사용자 선택 '카지노에만 넣어 직접배포': Room1009·댄스 html에는 스크립트를 안 넣음, 하나를 고르면 그것만 세 게임에 정식 반영)**: `chars/midori/mbody.js`가 `?mbody=`를 읽어 chars/midori/*.json(몸·옷·옷 밑 몸)을 받을 때 쉬는 자세 점을 고침(카지노 html에만 스크립트 한 줄). 피부는 몸 메시에 `m.mskin` 표시 → kay.js·dance.js 재질 만드는 줄에서 `MBody.skin(mat)`(윤기: 거칠기 10% 낮춤, 카지노·댄스는 옅은 반짝임 재질 / 결: 피부 그림 잔무늬 10% 또렷). 치수 확인 `node tools/mbody_file.js <값> <저장.json>` 뒤 `python3 tools/body_size.py --file <저장.json>`. 사용자가 고르면: 그 값을 모델 파일들에 구워 넣고 mbody.js·mskin 줄·tools/mbody_file.js를 지움
  - **일곱 명 비교(`?mbody=all`, 카지노만, 배포 전 — 번호로 물음)**: 사용자 말(카지노딜러춤 세션이 전달) "음료바랑 블랙잭 사이 그 큰 공간에" 일곱 명(0·11·12·13·31·32·33)을 한 줄로 세우고 머리 위에 값 글씨. casino/index.html `MBody.all` 줄, kay.js `model(ch,want,mb)`·makeKay `o.mb`, mbody.js `apply(d,값)`
  - **끝(2026-12-25 10:45, 사용자 선택 '시험판을 지우되 배포는 하지 않음')**: 사용자 말 "그냥 아무것도 안 해도 될 것 같아. 빛나게 하니까 기름 바른 것 같아", 매끄럽게는 차이를 모르겠다고 함 → 미도리 몸·피부는 지금 그대로. 브랜치에서 mbody.js·tools/mbody_file.js·mskin·mb·`?mbody=all` 줄을 모두 지움(위 두 줄의 시험판 설명은 지난 일). **실제 주소(0.661)에는 값 하나씩 붙이는 시험판이 아직 남아 있고, 다음 배포 때 함께 지워짐**(값을 안 붙이면 지금 몸 그대로)
  - 배포는 사용자가 하라고 할 때만
- 시험 방법(스크래치, 다시 만들어야 함): `python3 -m http.server 8811 --bind 127.0.0.1` 뒤 playwright로 `#ttlGo` 클릭 → 딜러 `K` 생길 때까지 기다림 → `openTable()`. 딜러 고르기 `?cast=bj:midori`, 1인칭은 localStorage `ca-casino-view`=`fp`. 춤 시키기 `d=tables.find(t=>t.name==='BLACKJACK').g.dealer; d.rd=true; d.dance('hips',4.5)`, 높이는 `d.K.B.pelvis.getWorldPosition`

## 카지노16 → 카지노17 (2026-12-25 05:15, 대화가 길어져 넘김)
- 브랜치 `claude/funny-pascal-6egd2z`. 카지노16이 한 일은 CHANGELOG "카지노16" 줄들. **배포·실제 주소 소스 확인 끝**: 0.652~0.655(VIP 대화 멈춤 erPop, 딜러·바텐더 통과, VIP룸 슬롯 SIT, 휴대폰 바카라·홀덤 카메라, 딜러 앉히기, 시선 계산). **배포 요청 보냄·확인 안 함**: a5ac9c94(세리나 딜러 무표정 DCALM, kay.js?v=29) → `git fetch origin main` 뒤 실제 주소 소스에 `DCALM` 확인. **배포 요청 안 보냄**: 그 뒤 커밋(미도리 딜러 덜 화난 얼굴)
- **딜러(사용자 결정, 바꾸지 않기)**: 블랙잭·바카라·홀덤 딜러는 조금 높은 의자(index `DSIT` .78)에 앉고 춤출 때만 일어섬(`dealerSit`, `DRISE`, kay.js sit의 `g.rise`·`g.sitP`). 휴대폰 1인칭 카메라는 케이 눈높이(`FPC`), 바카라 3인칭은 블랙잭과 같게(`BJC`). 앉은 딜러 고개는 1인칭 카메라 쪽으로 계산(`DSITP`·`DGAZE`) — 고정 각도로 숙이면 사용자가 "억지로 눈 깐다/아래를 본다"고 함. 안내 글씨는 머리 위(`fpDealer`·`fpText0`). 표정은 카지노 안에서만 `DCALM`(ember 시안 B, midori 조금)
- **딜러 입 모양(카지노17이 만듦, 0.656 배포·실제 주소 확인 끝, 브랜치 `claude/sweet-shannon-x2s4oj`)**: 딜러 목소리가 나올 때 소리에 맞춰 입을 여닫음. kay.js `mouthPrep`·`mouthTick`·`g.say`(표정 faceTick 다음에 돌고, 표정 점 값 `X.x`를 Mouth 바탕 `o0`으로 넘김), index `voiceTrack`(소리→입 모양)·`dsay`. 손님·바텐더·케이·VIP는 아직 입을 안 움직임. **딜러 대사 머리 위 흰 글씨(dealerBub)는 배포 요청 안 보냄**
- 시험 방법(스크래치, 다시 만들어야 함): `python3 -m http.server 8811 --bind 127.0.0.1` 뒤 playwright로 `#ttlGo` 클릭 → 8초 → `openTable()`/`openBac()`/`openHold()`. 딜러 고르기 `?cast=bj:midori,bac:ember,hold:navis`, 1인칭은 localStorage `ca-casino-view`=`fp`. 시험 값: `?fpc= ?bfc= ?b3c= ?hfc= ?dsit= ?dsitp= ?dgaze= ?fptop=`
- 묻고 답 못 받은 것: 세리나가 손님일 때도 무표정으로 할지, 3인칭에서도 안내 글씨를 앉은 딜러 머리 위로 옮길지

## 카지노15 → 카지노16 (2026-12-25 01:30, 사용자 "카지노16"으로 넘김)
- 브랜치 `claude/funny-pascal-6egd2z`. 카지노15가 한 일은 CHANGELOG "카지노15" 줄들. **배포·실제 주소 확인 끝**: 0.649(카지노14 것), 0.650(슬롯머신·블랙잭 카드·결과 글씨), 0.651(휴대폰 1인칭 블랙잭 카메라 — 사용자 "배포까지 직접"으로 main에 바로 올림)
- **슬롯머신(사용자 선택 1111)**: 시안 A 클래식 3릴 LUCKY 7, $5·$25·$100, 약 95%, SIT→SPIN. casino/index.html `#slot`·`openSlot`·`slotSpin`·`SL_W`·`SL_PAY`·`slotWall`(벽 기계 화면). 비율 확인 `node tools/casino_slot_rtp.js`. 시안 docs/mockups/casino_slot_screens.html(B 네온 3×3·C 빠칭코 숫자·D 5릴은 안 만듦). 소리는 index.html 안 `slBeep`(sound.js는 페이블 담당이라 안 건드림)
- **블랙잭**: 다른 플레이어 카드 1.35배(`#table .mini`), 휴대폰 1인칭 손님 카드 top 47%, 결과·WAITING 글씨는 케이 카드와 버튼 사이 한 줄(`#result`), 1인칭 케이 대사는 케이 카드 위, 휴대폰 1인칭 카메라 `FPC`(시험 `?fpc=눈높이,뒤로,보는높이`, 사용자 선택 A). 키 큰 딜러는 정수리가 화면 맨 위에 닿음 — 더 빼 달라고 하면 A와 B(1.3,3.55,.68) 사이
- **묻고 답 못 받은 것**: 블랙잭 테이블에 앉으면 딜러·손님 일부가 옷 없이 나옴(실제 주소도 같음, 로비에서는 입고 있음). 의도인지 기록에서 못 찾았고 건드리지 않음. 사용자에게 번호로 물었으나 고르지 않음 → 다시 묻지 말고 사용자가 말하면 함
- 시험 방법(스크래치에 있던 것, 다시 만들어야 함): `python3 -m http.server 8811 --bind 127.0.0.1` 뒤 playwright로 `kay.position.set(BJ_TABLE.x,0,BJ_TABLE.z+3.3)`→Enter→`seatGuest(i,freeGuests()[0])`→칩·DEAL. 1인칭은 localStorage `ca-casino-view`=`fp`. 슬롯은 `kay.position.set(8.3,0,-3.2)`→Enter
- 배포 요청은 사용자가 하라고 할 때만. main에 합칠 때 CHANGELOG는 늘 겹치니 표시 줄을 지우고 `git grep -nE '^(<{7}|={7}|>{7})( |$)'`가 빈 것을 본 뒤에 커밋할 것(카지노15가 한 번 표시를 남긴 채 올렸다가 바로 고침)

## 카지노14 → 카지노15 (2026-12-24 13:50, 대화가 길어져 넘김)
- 브랜치 `claude/funny-pascal-6egd2z`. 카지노14가 한 일은 CHANGELOG "카지노14" 줄들. 배포·실제 주소 확인 끝난 것: 0.634~0.646(딜·클리어 배치, 딜러 춤, 사람 1.2배, 1점 차 대사·목소리, 조이스틱 구역 등)
- **배포 요청 보냄, 실제 주소 확인 안 함**: a6c113dc(딜러 옆·바 카운터 뒤로 걸어가기 moveKay·NOTCH_IN, PC 블랙잭 3인칭·1인칭 카드 배치, PC 음료 바 넓은 화면, 손님 카드 초록 테이블 위) → `git fetch origin main` 뒤 https://cityarcade21.com/casino/ 에서 `NOTCH_IN`, `body.fp #table #dLbl` 확인
- **배경음악(페이블37이 맡음, casino/sound.js는 고치지 않기)**: 휴대폰에서 20곡이 지지직거리다 꺼짐 → 페이블37이 마디마다 버퍼로 틀게 고침(0.646), 사용자 답 "나오긴 하는데 잡음이 섞임". 급한 대로 0번 곡만 고정(casino/index.html `pinMusic`, 사용자 선택) — 20곡이 고쳐지면 pinMusic 줄을 지움. 잡음 종류(딱딱 끊김/계속 지직/가끔 튐/찌그러짐)는 사용자에게 물었고 답 없음
- **새 일(사용자 "양옆의 빠칭코 화면 개선 및 실제로 할 수 있게")**: 카지노 양옆 슬롯머신(casino/index.html `slots`, 지금은 색만 바뀌는 장식·손님이 서 있는 자리 g.mode==='slot') 화면을 고치고 케이가 실제로 돌릴 수 있게. 디자인 변경이라 시안(3~4개 한 장)부터, 걸 돈·당첨 규칙·조작은 번호로 물어 정함. 아직 아무것도 안 함
- 사용자 결정 모음(바꾸지 않기): 판 사이 딜러 춤 3%(가슴춤·뒤돌아 엉덩이춤 반반), 음성 절반(VOICE_P, 1점 차 대사만 늘), 케이 바니걸 뺌(FIT_SHAPES), 블랙잭·바카라·홀덤 테이블에서 사람 1.2배(PEOPLE_BJ, 앉는 높이는 kay.js sit의 gS), 케이 대사는 엉덩이 높이·딜러 대사는 머리 위, 휴대폰 홀덤 공용 카드 허벅지 높이·70%, 휴대폰 블랙잭 버튼은 원래 자리(올렸다가 되돌림), 조이스틱 구역 45%×35%
- 안 한 것: 바카라·홀덤 PC 1인칭 딜러 머리 잘림(사용자 "블랙잭만"), 작은 화면 바카라 CLEAR 글씨가 READY와 겹침(사용자 답 없음), PC 3인칭 바카라 손님 카드 위치(블랙잭만 고침)
- 목소리 만들기 준비(이 세션 스크래치에만 있었음, 다시 받아야 함): `pip install kokoro-onnx soundfile faster-whisper`, 모델은 kokoro-onnx model-files-v1.0 릴리스, 1점 차 대사는 `tools/voice/casino_close.py`

## 페이블37 → 페이블38 (2026-12-24 08:05, 대화가 길어져 넘김)
- 브랜치 `claude/dance-poke-fable36`(최신 main 합침). 값·상태는 CHANGELOG 맨 아래 "페이블37" 두 줄과 실제 주소로 다시 확인할 것
- **① 카지노 배경음악 잡음(진행 중, 카지노14 session_01CejgdCu9so2RfKSXzzAQMD가 넘김)**: 휴대폰(안드로이드 크롬)에서 20곡으로 바꾼 뒤 "지지직거리다 꺼짐" → casino/sound.js 음악을 마디마다 OfflineAudioContext(32kHz 한 줄)로 미리 만들어 버퍼로 틀게 고침(barNotes·musicBar1, `opt.live`면 예전 실시간) + 카지노14의 pinMusic(0번 곡 고정, casino/index.html). 배포 0.646에서 사용자 답: **"나오긴 하는데 잡음이 섞임"**(꺼지지는 않음). 잡음 종류는 아직 안 물음
  - 다음: 사용자에게 번호로 잡음 종류를 묻기(마디 이을 때 딱·툭 / 계속 지직 / 음이 거칠게 갈라짐 / 말소리 나올 때만). 아직 안 해 본 후보: 버퍼를 32kHz가 아니라 `ac.sampleRate`로 만들기(휴대폰에서 다시 맞추는 과정의 거친 소리), 리버브(2.6초 스테레오 컨볼버)·군중 소리(voices 3·room 잡음)를 꺼 보고 비교, 마디 버퍼 겹침 구간 크기, 음악 말고 말소리 mp3와 AudioContext가 같이 돌 때. PC에서는 재현 안 됨(확인 도구: 스크래치에 있던 snd.js 방식 — 20곡 한 곡씩 S.play(i)로 틀어 분석기로 RMS·끊김 재기, 카지노 화면은 CDP CPU 6배 감속)
  - 잡음이 없어지면 casino/index.html의 `pinMusic()` 호출과 함수를 지워 20곡 무작위를 다시 켬(사용자 결정). 고친 뒤 배포 요청은 사용자에게 번호로 묻기
- **② 댄스 승무원 치마 앞 밑단(배포 요청 보냄, 0.64x에 반영 — CHANGELOG로 확인)**: dance.js `tube()` + 뼈 skirt_tube_l·r(앞뒤 굽힘은 돌리고 옆 기울기는 밀기만), kal 네 인물 tube 셋째 값 0.2. **남은 모습**: 앞에서 한쪽이 낮아 보이는 기울기(케이 HIP 앞이 가장 뚜렷, 앞 밑단은 무릎 따라 올라가고 뒤는 낮게 남아서). 사용자가 알고 이 상태로 올림. 더 하려면 앞뒤 높이 차이를 줄이는 후보 3~4개를 한 장에(`?tbr=` 돌리는 몫은 올리면 앞 허벅지 살 구멍, `?tbk=` 뒤 골반 몫 0이면 케이 뒤 살 비침). 다른 춤 동작(shimmy·step)은 사진 확인 안 함. 실제 주소 확인 남음
- CLAUDE.md의 "어려운 일은 페이블37에 넘긴다" 줄은 아직 그대로 — 새 세션 번호로 바꿀지 사용자에게 번호로 물을 것

## Room1009 휴대폰 푸시 알림 (2026-12-22 05:30, 알림 세션)
- 사용자 선택: 안드로이드, 1시간 쉼 끝나면(2026-12-22 2시간→1시간) 그 사람에게만, 서버 Cloudflare Worker, 버튼 시안 A(금테), 알림 글은 다음 방문 인물(케이·메이·미도리) 말투 무작위
- 브랜치 `claude/room1009-push` bb71206c: room1009/index.html(#ntf 버튼, r9_nextChar, PUSH_URL 빈 글자라 지금은 버튼 숨김), room1009/sw.js(대사 목록), tools/push/(worker.js·wrangler.toml·README 올리는 법). 시험: 크롬 실제 구독·FCM 201·알림 글 세 인물 확인
- **남은 일: Worker 올리기** — 사용자가 claude.ai 커넥터에 Cloudflare(mcp.cloudflare.com) 연결을 추가하기로 함(선택 2) → 새 세션에서 그 도구로 올림. 개인키는 이 세션 스크래치에만 있어 사라짐 → 새 VAPID 키를 만들어 worker.js PUB·index.html PUSH_PUB를 같이 바꾸고 개인키는 비밀 값 VAPID_JWK로. KV 만들고 id 넣기, cron 5분. 올린 주소를 PUSH_URL에 넣고 main 합침 → 배포 요청 → 실제 주소에서 버튼 확인

## 룸1009호15 가슴·엉덩이 옷 고치기 (2026-12-21 18:40, 사용자 "배포요청")
- 브랜치 claude/great-davinci-okohbx, main(룸1009호18까지) 합침. 들어간 것: 슬립·칵테일·버니 윗단 끌어내리기(DOWN), 케이 롱티 말아 올리기(NOARM), mh1239 스웨터(LIGHT), 엉덩이 내밀기 바지 내리기(PDN: 케이·미도리 목폴라·제복·브라수트), 롱티 뒷자락(케이·베스), 버니 뒤 끊어 내리기(CUT·YT)(mh3239는 main에서 삭제된 옷이라 뺌), 승무원 셔츠 뒷자락
- 재킷 벌리기·셔츠 메우개(cloth_open.js fill)·안 셔츠 벌리기는 합칠 때 뺌: main의 룸1009호18 사용자 결정 "재킷벌리기는삭제"·"재킷은 가슴보여주기에서 제외"를 따름(fill 함수는 cloth_open.js에 남아 있으나 쓰지 않음)
- 세리나는 Room1009에 나오지 않음(2026-12-21 사용자 "세리나는 출연안합니다") → 세리나 제복 엉덩이 작업 없음
- 설정 자리: room1009/index.html COPN(가슴), SKL·SKL1·PDN(엉덩이), cloth_open.js liftPrep(DOWN·YT·CUT·LIGHT·NOARM). 옷 밑 몸 tools/room1009/make_under.py(미도리 brasuit·officer·turtleneck 허벅지까지, 베스 longtee)

## 룸1009호14 → 룸1009호15 (2026-12-19 11:30, 대화가 길어져 넘김)
- 브랜치 claude/great-davinci-okohbx. 배포 요청 보냄(시티배포2): ea30e8c0(케이 하이힐 진짜 발), 3d03e3dc(수건·비키니 가슴·엉덩이 빼기, 케이 목폴라 끌어올리기, 유진 Room1009 대사·목소리 af_aoede, yujin→eugene 이름 전부). **실제 주소 확인 남음**(git fetch origin main 후 CHANGELOG, cityarcade21.com/room1009/?dbg&char=eugene&kind=word, /dance/ EUGENE)
- 하이힐 발 남은 흠: 옆에서 뒤꿈치 쪽 톱니(tools/heel_feet_cover.js TOP=0.15,0.06, 사진 tools/heel_feet_shot.js)
- **할 일(사용자 선택 "1 2 3", 3은 "바지는 내려서 엉덩이 보이도록")** — Room1009 가슴(GEST.boob)·엉덩이 내밀기(GEST.bshow) 전체 사진(38벌)에서 본 것:
  1. 재킷 벌릴 때 안 셔츠가 찢긴 조각처럼 보임: 베스 정장, 세리나 제복, 미도리 승무원(kal)·정장(msuit)·제복(officer), 케이 정장(suit)·KAL
  2. 가슴이 안 보이는 옷 → 벌리거나 끌어올려 보이게: 케이 슬립·칵테일·롱티·버니·mh1239·mh3239(재킷만 벌어지는 케이 정장·제복·브라수트, 미도리 브라수트도 안 셔츠·브라까지)
  3. 엉덩이가 안 보이는 바지·긴 옷 → 바지(치마)를 내려 엉덩이 보이게: 케이 목폴라(청바지)·정장·제복·롱티·버니·브라수트·mh3239, 미도리 브라수트·목폴라·정장·제복, 세리나 제복, 베스 롱티(밑단 찢김도). 미도리 승무원 엉덩이 장면에 하늘색 윗옷이 보임
- 사진 찍기: 서버 `python3 -m http.server 8811 --bind 127.0.0.1` 후 `GW=bshow T=3000 node tools/room1009/boob_shot.js <out.png> "kind=word&g=bshow&outfit=<케이옷id>"`(가슴은 GW 없이 T=3500 g=boob, 다른 인물 char=bess&fit=suit 등). 끌어올리기 설정 room1009/index.html COPN(케이)·COPN1(한 벌 모델 인물), 치마 걷기 SKL·SKL1, 엉덩이 내밀기 GEST.bshow
- 확률(코드 확인): 노크당 가슴 14.6%, 엉덩이 11.0%(유진 포함 5명 같음, 베스 드레스는 엉덩이 대신 가슴)

## 룸1009호20 (2026-12-22, 브랜치 claude/sweet-rubin-ejh84p)
- Room1009 인물 옷(사용자 "미도리도 옷입고 나오기 시작", "케이 미도리 메이 셋다 8퍼센트의 확률로 맨몸"): 미도리 다섯 벌 무작위·메이 간호사복 3+딜러복 4 무작위·케이는 예전대로, 셋 다 8%는 맨몸(room1009/index.html RBARE, 시험 ?bare=1·?bare=0). 유진·카지노·댄스는 그대로(2026-12-19 "당분간 옷 없이"는 Room1009 미도리·메이만 끝남)
- 케이 바지 내리기 손질(제복 소매 ART·몸 보이는 높이 BY), 케이 제복 엉덩이 동작 다시 넣음, 버니는 사용자 "제외", 메이 바지 옷 5벌(nA·nB·dA·dC·dD) 바지 내리기 넣음, 방문 쉼 1시간(VGAP)
- 메이 가슴 동작 흠 고침: 청진기·배지를 말린 천 앞으로 띄움(XP BZ .12), 안 셔츠 소매 안 올림(inner NOARM), 셔츠를 조끼 뒤로(COPN1 메이 XPZ -.08)
- 남은 것: 미도리 옷을 다섯 벌 무작위로 둘지 승무원복만 할지는 사용자가 따로 말하지 않음(지금 다섯 벌 무작위)
- 배포 요청 여부는 CHANGELOG '배포' 줄로 확인

## 룸1009호19 → 룸1009호20 (2026-12-22, 사용자 "룸1009호20에 이어서")
- 배포 0.627(d5ab52b7, 실제 주소 확인 끝): 바지 내리기 깊게 PDN H -.45·H2 -.85 + 손이 허리춤 잡음(SG, 미도리·케이 바지 옷 공통), 미도리 정장·제복 가슴 동작 빼기(NOB), 제복 재킷 XJ NOARM, 미도리 승무원 XPZ -.15·XZW 1(cloth_open.js ZW 옵션: 셔츠가 올리는 만큼만 앞으로)
- 시험 영상 도구(스크래치에만 있던 것): 동작 시작 1초 전부터 잘라 소리 넣기 — record_video.js에 GEST[gw]를 감싸 시작 시각을 적고 ffmpeg -ss로 자름
- 남은 것(사용자 답 기다림): 1 케이 바지 옷 4벌 영상 확인 2 메이 옷 같은 작업 3 둘 다 — 새 세션은 이 질문부터 번호로 물을 것(영상은 사용자가 고를 때만)

## 룸1009호18 → 룸1009호19 (2026-12-21, 사용자 "룸1009호19에서 미도리차례")
- 브랜치 `claude/sweet-rubin-ejh84p`. 호18이 한 일(배포 0.610·0.611, 그 뒤 8494f01·이 커밋 배포 요청함 — 반영은 CHANGELOG·실제 주소로 확인): 목폴라 끌어올리기 흠, 재킷 벌리기 삭제·끌어올리기 없는 재킷 옷은 가슴 보여주기 제외(JX), 미도리 승무원복 끌어올리기(COPN1.midori_kal), 메이 7벌 끌어올리기(메이 옷은 ?mayfit=로만, 기본 맨몸), 메이 dB 치마 걷기, 자막 맨 아래, 맨몸이면 가슴 동작 손동작 없음, 케이 옷별 동작 빼기(NOB·NOH: 버니·잠옷·제복 엉덩이, mh1239 둘 다)
- **다음: 미도리 차례**(사용자 말 그대로). 케이에서 한 것(옷별로 가슴·엉덩이 동작이 되는지 보고 안 되는 옷은 빼기, 끌어올리기 흠 고치기)을 미도리 옷(?char=midori&fit=bare|kal|brasuit|turtleneck|msuit|officer)에 할 차례로 보임 → 무엇을 할지 사용자에게 번호로 먼저 물을 것
- 도구: 사진 `node tools/room1009/boob_shot.js <png> "room=music&char=midori&fit=kal&kind=word&g=boob"`(GW=bshow로 엉덩이), 끌어올리기 시험값 `window.COPENX={...}`(5번째 인자로 넣음), 옷 밑 몸 `python3 tools/room1009/make_under.py`
- 남은 흠: 메이 dB 치마 아래 어두운 톱니 얼룩(뒤집힌 면·무게 펴기 아님, 면 두 겹 겹침 확인 중 멈춤), dB 말린 단 흰 줄

## 의상 점검 및 수정 → 의상점검2가 이어받음 (2026-12-23, 브랜치 claude/hopeful-gauss-yalt2i, 사용자 "전부 다 하기")
- 사용자 요청: "의상 점검 및 수정" → 범위·고칠 것 모두 "전부 다 하기". 10분마다 멈추고 보고(번호 질문). **배포 요청은 아직 안 함**(사용자가 하라고 할 때만)
- 점검 방법: `tools/dance_outfit_shot.js`(머리말에 쓰는 법, 서버 8811) — 댄스 네 인물 옷을 모양마다 하나씩 두 팔 위·허리 손 앞뒤로 찍음. Room1009는 `tools/room1009/boob_shot.js`(T=150이면 서 있는 모습, SCALE=4로 확대)
- **고친 것**: ① Room1009 미도리 brasuit 허리 검은 줄(`tools/hide_uncovered.py … --force 1.95,2.36 --write`: 바지 허리단 밑 숨긴 몸 면 되살림) ② 브라수트 캐미솔 목선 톱니(케이·미도리 Room1009, `tools/neckline_smooth.py <파일> bsbra --write`) ③ 댄스 mh27 흰 긴 치마 뒤 종아리 찢김(네 인물, `tools/skirt_leg_hide.py`: 치마 속 종아리 살 숨김)
- **깨진 것이 아닌 것**: mh3440 줄무늬 원피스 등 쪽 — 원래 등 가운데에 천이 없는 옷(가운데 |x|<.5, 높이 0.5~4.5에 뒤쪽 점 없음). 사용자가 "전부 다 하기"로 등판 시안도 고름 → HTML 목업으로 후보 3~4개를 한 장에 그려 보이고 고른 뒤에만 만들기
- **넘긴 것**: Room1009 케이 잠옷 벌리기 깨짐(사용자 "케이잠옷벌리기도 다깨짐") → 페이블36에 넘김. 원인: 자락을 몸 가운데 축으로 돌리면 가슴 살 속에 잠겨, 살과 만나는 금이 톱니로 보임(COPN.pajama·옷 파일은 12-17 이후 그대로). 이 세션에서 해 본 두 가지(원래 옷 앞면보다 앞에 두기 → 가슴을 다시 덮음 / 가슴 바깥 옆으로 좁혀 밀기 → 가슴 밑 분홍 띠)는 되돌림. tools/room1009/cloth_open.js는 이 브랜치에서 고치지 않음
- **의상점검2가 고친 것(12-23)**: ① 미도리 teeset 뒤 허리 살 구멍(`tools/outfit_hide_uncovered.py`) ② 짧은 치마 앞 밑단(dance.js CMID .7, 사용자 B 고름) ③ longtee 뒤 V 틈·앞 옆선(dance.js longW 폭 5배, 앞쪽 허벅지 중간 위만 원래 무게). 자세한 것은 CHANGELOG 맨 아래. 미도리 teeset 반바지 앞 작은 살 점 2개는 원인 못 찾음(몸 면·그림 아님)
- **남은 흠(순서대로)**: ④ 스타킹 윗단·얼룩: mh26·mh138·mh294 뒤(케이·세리나·메이), 미도리 mh138 앞 허벅지 보라 얼룩 ⑤ 케이 turtleneck 청바지 살 점 ⑥ 케이 mh1239 스웨터 허리단, kal 머리 위 검은 줄(케이·메이) ⑦ 캐미솔 작은 흠: 목선 가운데 양쪽 어두운 점, 미도리 오른쪽 골반 옆 검은 조각, 카지노 화면의 미도리 캐미솔 확인 ⑧ mh3440 등판 시안 ⑨ 아직 안 본 것 점검: 색만 다른 옷(`ALLV=1`), Room1009·카지노 한 벌 모델, 유진(댄스에 없음)
- 알아 둘 것: `tools/fit_check.py`는 옷 폴더의 목록 파일(list.json 등)에서 멈춤(안 고침, scipy 필요). 케이·세리나 댄스 옷은 바탕 몸 hide 목록과 옷 파일의 살 조각(skin)을 둘 다 씀(종아리는 바탕 몸에서 나옴). 옷 파일의 pos는 겹친 목록([[x,y,z],…])인 것도 있음. 허용 목록(.claude/settings.json)에 kill·mkdir·cp·timeout 추가함(사용자 "왜 승인창 뜨는거지?")

## Room1009 보여 주기 영상 → 룸1009호16 (2026-12-20 15:45, 사용자 "룸1009호16에 이어서")
- 브랜치 `claude/sweet-rubin-ejh84p`. 게임은 안 바꿈, 시험용 영상만 만듦. 도구·장면 목록은 `tools/room1009/showvid/`(README에 순서)
- 마지막 결과: 22장면 4분 28초 영상(케이 치마3·바지3·옷없음2, 미도리 치마2·바지3·옷없음2, 메이 치마2·바지3·옷없음2), 소리 포함. 영상 파일은 이전 세션 스크래치에만 있음 → 필요하면 README대로 다시 찍기
- 반영된 사용자 요청: 흔들기 없음, 엉덩이 볼 때 허리 숙임 절반, 옷없이 가슴은 똑바로 서서 쳐다보기, 옷없이 엉덩이는 손동작 없음, 치마 내릴 때 손과 함께 천천히, 대사는 상황에 맞는 야한 영어 대사(새 목소리), 문 열기 등 부수 장면 뺌, 자막 맨 아래
- 미도리 목폴라는 상의+청바지라 치마에서 뺌, 메이 kal·teeset은 Room1009에서 안 불러와져 뺌 → 미도리·메이 치마는 2벌
- 답 없는 질문: 게임에 넣을지(승인 없음 = 넣지 않음)
- 상의 들어 올려 가슴 보이는 옷(답한 목록): 케이 들어 올림 tee_01·turtleneck_01, 열기 robe·pajama·suit·kal·officer·brasuit / 미도리 들어 올림 turtleneck, 열기 kal·msuit·officer·brasuit / 메이 0 / 베스 croptee

## 게임 캐스팅 (2026-12-20 06:25)
- 사용자가 게임별 출연 인물을 정함 → `docs/CASTING.md`(본게임 9명, 댄스 케이·세리나·메이·미도리·유진, 룸1009 케이·메이·미도리, 카지노 케이 뺀 전원)
- 배포 0.591(사용자가 이 세션에서 바로 배포 선택): Room1009 무작위 등장 케이·메이·미도리 각 1/3(베스·세리나·유진은 ?char=로만). 브랜치 claude/casting-room1009는 옛 이름(mayparker)이라 쓰지 않음

## 댄스게임작업2 → 댄스게임작업3 (2026-12-20 05시, 사용자 "댄게작3세션열고 이어서")
- 브랜치 `claude/dance-auto-1797600888`(main 합침 뒤 이 인수인계 커밋). 배포됨: 메뉴 2줄·BODY 버튼·자리 교체·미도리 옷(0.582 등). **배포 요청 안 한 것**: Room1009 미도리 승무원 모델 목 손질(chars/midori/kal_game.json, tools/midori_kal_neck_game.py)·페이블36 미도리 목 C 합침(시티배포2에 0ce06a154로 요청은 보냄 — 반영 여부 `git fetch` 후 CHANGELOG로 확인), 아래 가슴 흔들림
- **가슴 흔들림**: 실제 쓰는 함수는 dance/index.html `danceJig`·`JG`(dance.js pose의 bj는 안 쓰임). 사용자 후보 A 적용: K170·C9·max.3·g1(예전 C7·g.5). 시험 `?jg=K,C,max,g`. 케이 hero_game.json에 breast_l/r 뼈가 두 벌(옷은 앞 것에 묶임)이라 dance.js build에서 같은 이름은 첫 번째를 쓰게 고침 → 그동안 케이 가슴이 안 흔들렸음
- 흔들림 시험 주소: 가슴 ?jg=K,C,max,g, 엉덩이 ?jb=bK,bmax,bg. 기본값: 가슴 크기 .2, 엉덩이 0(끔) — dance/index.html JG
- 흔들림 뼈(2026-12-20 댄스게임작업3): 다섯 인물 모두 가슴·엉덩이. 케이 가슴은 모델 뼈, 나머지는 dance.js SOFT 값 1 = 모델 몸에서 자리 자동(softApex). 점검 `ALL=1 node tools/dance_jig_check.js`(모든 옷, 문제 줄만)
- **사용자 답 기다리는 질문**: 1 미도리·유진에도 가슴(유진은 엉덩이도) 넣고 영상으로 보여 주기(권장) 2 미도리만 3 지금 상태로 배포 요청 4 전부
- 비교 영상 만드는 법: tools/dance_record.js에 Math.random 고정(addInitScript로 시드) 넣은 사본으로 `CH=kay SEC=8 node <사본> out.mp4 "jg=..."` 후보마다 녹화 → ffmpeg crop=300:420:45:130,scale=420:588 + hstack=4
- 미도리 목: 페이블36이 몸 목·어깨 C 적용(claude/midori-neck-fable36). 합친 뒤 맨몸 비교에서 아직 짧아 보임 — 사용자 판단 기다림

## 유진 영어 이름 yujin → eugene (2026-12-19 룸1009호14, 사용자 "전부다 eugene")
- 폴더·파일·코드·주소·화면 글자 모두 바꿈(chars/eugene, sfx/eugene, tools/characters/makehuman/eugene, tools/eugene_*.py, ?char=eugene). 유진 작업 브랜치(예전 yujin 경로)를 합칠 때는 경로를 eugene으로 옮겨 합칠 것
- Room1009 유진 대사·목소리 넣음(말투 D, af_aoede, tools/voice/eugene_lines.py)

## CA배포 → 시티배포2 인수인계 (2026-12-19 06:51, 사용자 "끝나면 시티배포2에 이어서")
- 배포 세션은 이제 **시티배포2**(session_01CejgdCCfKRfLMg5twmEDjC). CA배포(session_01CejgdBMB12DMDaFzW4JBMx)는 대화가 길어져 멈춤 — 배포 요청을 더 보내지 않음
- 마지막 배포 0.574(6de71ddc, 실제 주소 확인 끝). 넘길 때 대기 중인 요청 없음(카지노11 b2b23d2c·유진 밑단 23c19c8f는 요청 전)
- 아래 줄들의 "CA배포에 요청함"은 예전 기록 그대로 둠

## 페이블35 → 페이블36 인수인계 (2026-12-19 06:04, 사용자 "페이블36")
- 페이블 세션(어려운 일 받는 곳)은 이제 **페이블36**(session_01CejgdAkrGZCNfcFTzbVHuR). 페이블35(session_01CejgdA2Ci37ftjD9sYfMBJ)는 대화가 길어져 멈춤 — 더 보내지 않음
- 페이블35가 끝낸 일(남은 일 없음):
  - 유진 목·어깨선: `tools/characters/makehuman/eugene/neck.py` 1.2 .9 .6(사용자 확정), 기록은 eugene/README.md
  - 유진 드레스 밑단 톱니: 원인 = 옷 밑 숨긴 몸 면 경계가 밑단이 들릴 때 드러남. `tools/eugene_game.py` THK=.3. 브랜치 claude/eugene-hem-179760499924601(23c19c8f) — 사용자 선택: 유진 세션이 main 구조(드레스 = chars/eugene/cocktail_game.json)에 맞춰 합쳐 배포. 합쳐졌는지는 확인 안 함
  - 유진·미도리 눈 감는 표정에서 눈이 안 감김: 모델 탓 아님. 표정을 mo.o0에 더하고 Mouth.set을 부르는 쪽(댄스 Face, 표정 시트 도구)은 입 둘레 점만 반영되는데 그 범위가 입 너비에 비례 → `tools/characters/mouth.js` `mo.cover()`. 브랜치 claude/eugene-eye-17976269025144, 081cc203을 CA배포에 요청(배포됐는지는 main의 mouth.js에 cover가 있는지로 확인). 미도리18의 tools/tests/face_grid_game.js는 그 세션이 한 줄 넣기로 알림
- 스크래치 재료(MakeHuman mpfb·sys zip)는 세션마다 다시 받아야 함: 받는 법은 tools/characters/makehuman/README.md 29~31줄, 유진 재료는 eugene/README.md

## 댄스게임 작업 → 댄스게임작업2 (2026-12-19, 사용자 "댄스게임작업2")
- 브랜치 `claude/dance-auto-1797600888`(마지막 0b849961, main 합침). 한 일(모두 배포 요청함, CHANGELOG 2026-12-18~19 '댄스' 줄):
  - RANDOM 모드: 시간 제한 없음(BACK까지), 4초 → TURN → 돌고 4초 → NEXT 자동 반복, NEXT·TURN 사이 HOLD 버튼(dance/index.html AUTO·autoTick·LIM)
  - 큰 가로 화면(700px 이상·가로가 김): 점수판·버튼을 왼쪽 세로 막대로(@media, #meter)
  - 유진(EUGENE) 추가, 베스 뺌(고르기 화면·RANDOM): 유진은 베스 자리(앞줄 왼쪽), 옷 없이 바탕 몸(chars/eugene/eugene_game.json). chars/eugene/outfits/dance_list.json이 생기면 그 옷을 씀(eugeneReady). 베스 되살리려면 ORDER·BESS 버튼·Dance.load('bess')
  - 미도리 LOADING 멈춤 고침(pickFit이 fit:null 항목 처리, 다른 세션이 미도리·메이를 옷 없이로 바꾼 뒤 생김)
  - 재발 방지: `node tools/dance_check.js [주소]`(충돌 표시·인물 버튼마다 춤 시작 점검), CLAUDE.md 규칙
- **남은 확인**: 배포 뒤 실제 주소로 `node tools/dance_check.js https://cityarcade21.com/dance/` 돌려 "문제 없음" 보기(아직 안 함), 큰 화면 점수판·RANDOM 자동 진행 눈으로 확인
- 사용자 답 없는 질문(답 없음 = 하지 않음): 1 실제 주소 점검 2 Room1009·카지노 점검 도구도 만들기 3 전부 / 유진 발이 바닥에 맞는지 가까이 찍기

## 룸1009호13 → 룸1009호14 (2026-12-18 22:55, 사용자 "룸14세션열고 이어서")
- 브랜치 claude/great-davinci-okohbx. 이 세션에서 끝낸 것: Room1009 문 한 번 열고 닫으면 첫 화면·닫힌 때부터 6시간(0.539 배포·실제 주소 확인), 몸채우기1 세션(게임 몸 8개 발 채움 feetIdx, 0.544 배포), 케이 재기·표준 사진이 feetIdx 발을 씀(foot_bare.json·kay_foot_fix.py 삭제, 7cdc801)
- **하던 일: 케이 하이힐 옷에 진짜 발(사용자 시안 C 선택)** — 커밋 0a3256c "작업 중"(배포 금지)
  - `tools/heel_feet.py`: 옷 파일 "bodyFeet"(구두 밖 몸 발 면) + skin의 뭉툭한 발 지움(원래 skin idx는 skinFeet0). 화면 코드 3곳(index.html·dance/dance.js·casino/kay.js)은 bodyFeet를 몸 idx 뒤에 붙임
  - 문제: 지금 heel_feet.py는 기본 자세(발 평평)로 덮임을 계산해서, 하이힐 자세(foot 40°·toe 40°)에서 앞코로 발톱 비침·구두 입구 톱니가 남음(칵테일·KAL·버니만 적용됨)
  - 다음: `tools/heel_feet_cover.js`(하이힐 자세 그대로 브라우저에서 구두를 위·아래(0.1)로 쏘아 덮인 feet 삼각형 번호를 JSON으로 출력, `node tools/heel_feet_cover.js cocktail kal bunny > cov.json`, 서버 8830 먼저) 결과로 heel_feet.py가 bodyFeet를 만들게 바꾸기. 첫 결과: 세 벌 모두 1482면 중 932면이 덮임(아직 사진 확인 안 함). 확인 사진 `tools/heel_feet_shot.js`
  - 대상: heels 있는 케이 옷 20벌(brasuit·bunny·cocktail·kal·longtee·officer·offknit·turtleneck + mh 12벌). 끝나면 20벌 사진 확인 후 사용자에게 보이고 배포 여부를 번호로 묻기

## 룸1009옷끌어올리기2가 이어받을 일 (페이블36 → 2026-12-18 21:05, 사용자 "룸1009옷끌어올리기2에서 이어서")
- 브랜치 `claude/confident-cori-c81ydy`. 아래 '페이블36' 구역이 지금까지 한 일
- **치마 걷어 올리기 끝냄(2026-12-18 21:45)**: 엉덩이 내밀기에서 치마를 걷어 올려 엉덩이가 보임(케이 치마 7종 + 베스 정장 치마, 자세한 것은 docs/room1009.md '치마 걷어 올리기' 줄). CA배포에 배포 요청함 → 실제 주소 확인 남음(cityarcade21.com/room1009/?dbg&room=music&kind=word&g=bshow&outfit=slip_01). 남은 흠: 가운 소매 끝 깨짐(예전 허리 손 자세에서도 같음)
- 22:40 추가: 미도리 승무원·정장 치마, 메이 간호사복 치마(uni_nC)에도 넣고 CA배포에 다시 요청함. 베스 크롭티 가슴 크기는 사용자가 넘김("패스", 시안 A~D만 보냄·적용 안 함)
- **지금 할 일**: 사용자 "티 입었을 때 가슴이 너무 커 보이는데"(베스 크롭티 `?char=bess&fit=croptee`). 시안은 아직 안 냄 → 후보 3~4개(A·B·C·D)를 한 장에 나란히 스크린샷으로 보여 주고 번호로 고르게 한 뒤 적용
- 잰 값: 베스 몸 35.2-21.1-20.7-34.2인치(`tools/body_size.py bess`). 티는 몸에 딱 붙게 만들어져(knitwide LOOSE=0) 앞쪽에서 몸과 간격이 평균 0.10~0.13(약 1.1~1.4cm, 1 단위 ≈ 11cm). 가슴 밑에서도 티가 몸 굴곡을 따라 들어감(티 앞쪽 z: 가슴 꼭대기 y4.33에서 1.826, y3.73에서 1.577, y3.33에서 1.238) → 가슴 윤곽이 그대로 드러남
- 고칠 자리: 티를 입은 동안은 옷 밑 몸 면이 숨겨져 있어 화면의 가슴 모양은 티 점만으로 정해짐 → `tools/bess_croptee_bake.py`에서 옷 점(ct['pos'])만 바꿔 다시 구우면 됨(끌어올리면 `croptee_under.json`의 원래 몸이 보임)
- 사진 찍기: `node tools/room1009/boob_shot.js <저장.png> "room=music&char=bess&fit=croptee&kind=word&g=boob"`(env T=동작 시작 뒤 ms 목록, HOLDS=올림 정도 0~1 목록, SCALE, CAM). 준비물 `pip install scipy`
- 답 없는 질문(고르지 않음 = 하지 않음): 1 베스 무작위 옷에 크롭티 넣고 배포 요청 2 바지 가랑이 주름 자국 고치기 3 크롭티일 때 팔의 흰 장갑을 맨살로 4 전부
- 남은 확인: 미도리 목폴라 끌어올리기 배포(CA배포에 0a8ff6e로 요청함)가 실제 주소에 들어갔는지 — cityarcade21.com/room1009/?dbg&room=music&char=midori&fit=turtleneck&kind=word&g=boob
- 사용자 규칙: 10분 넘으면 멈추고 보고(CLAUDE.md), 결과는 영상 말고 스크린샷으로
## 몸표준화3 → 몸표준화4 인수인계 (2026-12-18 20:30, 사용자 "몸표준화4")
- 브랜치 `claude/body-std-1`. 065b288(main 합침)을 20:25 CA배포에 배포 요청 보냄(사용자 "수정안 전체 배포요청"): 미도리 169cm·머리 원래 크기·목·피부 밝게·새 얼굴 D. 실제 주소 반영은 확인 안 함
- 확인 안 한 것: 미도리 옷 입힌 모습, 게임 화면(댄스·Room1009·카지노). **사용자 답 없는 질문**(답 없음 = 하지 않음, 필요하면 번호로 다시 물을 것): 배포 뒤 실제 주소에서 미도리 옷·게임 화면 확인하기
- 가슴 모양은 가슴 스킬 세션에서 진행(이 브랜치에서 손대지 않음). 자세한 것은 바로 아래
- 5명 정면 한 장(키·몸무게·치수 아래에 적음) 만드는 법: `tools/body_shot/prep.py` 머리말 순서로 찍은 뒤 v_front.png와 sizes.jsonl로 합침(`compose.py`의 정면 줄만 쓰고 글자를 아래에 크게). 합성 스크립트는 스크래치에만 있었음(저장소에 없음)
- 도구: `tools/midori_tall.py`(키 늘린 뒤 머리 되돌림·목 길이·굵기, `--more`로 더 조정)
## 룸1009호12 → 룸1009호13 (2026-12-18, 새 세션은 사용자가 직접 엶 — 룸1009호12는 세션 이어 만들기 한도로 새 세션을 못 만듦)
- 브랜치 claude/great-davinci-okohbx. 룸1009호12가 한 일은 모두 0.538로 배포·실제 주소 확인함(CHANGELOG "룸1009호13"·"룸1009호12" 줄들, docs/room1009.md "어깨털기·가슴 모션")
  - Room1009: 어깨털기·가슴 모션(인물별 대사 무작위, 코트·가운·잠옷 벌리기, 티셔츠 끌어올리기, 재킷만 벌려 셔츠 보이기)·뒤돌아 엉덩이 내밀기(두 손 허리·175°), 케이 춤 6가지 무작위, 미도리·베스 큰 드레스 처리
  - 인물 배율 전부 없앰: 미도리 모델 파일 자체가 169cm, 메이 화면 배율 삭제. 다섯 명 모두 배율 1에서 docs/body_sizes.md 치수. 점검 tools/scale_check.py(배포 전 돌릴 것)
  - Room1009 케이 기본 슬리퍼 삭제, 표준 맨몸 사진 다리 모음(tools/body_shot/shot.js)
- 사용자 답 기다리는 것(답 없음 = 하지 않음): 1 댄스·카지노 실제 주소에서 미도리·메이 크기·모습 찍어 확인 2 Room1009에서 케이·메이 키 차이 재기(메이 배율을 없애 예전 사용자 지시 "케이와 6cm만 차이"와 다를 수 있음) 3 전부
- 주의: 미도리 모델을 다시 만드는 도구(tools/fit_other.py, midori_tall.py 등)가 원본에서 새로 만들면 키우기 전 크기로 돌아갈 수 있음(확인 안 함)

## 페이블36: Room1009 옷 끌어올리기 베스·미도리 (2026-12-18 20:40, 룸1009호13이 넘김)
- 브랜치 `claude/confident-cori-c81ydy`(great-davinci d960c321 + main 0.536 합침). 한 일: 가슴 모션(GEST.boob)의 옷 끌어올리기를 베스 롱티·미도리 목폴라에도 넣음(자세한 것은 docs/room1009.md "옷 끌어올리기 한 벌 모델판" 줄). 영상 2편(소리 포함)을 사용자에게 보냄, CA배포에 배포 요청함 → **실제 주소 확인 남음**(cityarcade21.com/room1009/?dbg&room=music&char=bess&fit=longtee&kind=word&g=boob, char=midori&fit=turtleneck)
- **베스 롱티는 뺌**(2026-12-18 20:45 사용자 "미도리 올리는 것만 배포하고 베스는 원피스 말고 상의만 있는 걸로 다시 시도"): 배포는 미도리 목폴라만. 베스 롱티판(코드·옷 밑 몸 파일)은 커밋 fe0f131에 있음. 베스는 상의가 따로 있는 옷으로 다시 → 사용자 선택 "D 크롭티는 흰색 하의는 베이지색": 흰 크롭티+베이지 스키니진 한 벌 모델을 만들어 `?char=bess&fit=croptee`로만 넣음(만드는 법 tools/bess_croptee_bake.py 머리말, 무작위 세 벌에는 아직 안 넣음·배포 요청 안 함, 스크린샷 보내고 답 기다림. 본 흠: 바지 가랑이에 작은 주름 자국, 팔은 베스 피부 그림의 흰 장갑 그대로). 사용자 말: 결과는 영상 말고 스크린샷으로("스샷으로 가져오면 될걸")

## 페이블34 → 페이블35 (2026-12-18 21:37)
- 페이블 세션은 이제 **페이블35(session_01CejgdA2Ci37ftjD9sYfMBJ)**. 페이블34(session_01CejgdAFmXkR8VEVZMPnvVS)는 대화가 길어져 넘김, 어려운 일은 35로 보낼 것
- 35에 넘긴 일: 유진3(session_01CejgdD49d2ZRZMPUhaHdyo)이 요청한 유진 목·어깨 연결 수정(브랜치 claude/eugene-1797587803, 케이 몸 참고, 후보 A~D 바둑판). 34는 브랜치만 열어 보고 손대지 않음
- 34가 남긴 것(사용자 답 기다림 = 하지 않음): 배포 뒤 실제 주소에서 미도리 댄스·Room1009·카지노 화면과 bikiniwide 삭제 확인(0.542에 미도리 새 몸은 파일 표시 KAYB로 확인함, 삭제는 a8da003 배포 요청만 보냄), mh3453 깃 검은 조각이 반영 전부터인지 비교

## 가슴 스킬 4: 미도리 가슴 '케이 모양 B' 확정 (2026-12-18 21:15)
- 브랜치 claude/practical-brahmagupta-bjxhtl 91fc5895(main 0.535 합침). 사용자 선택 B = `tools/characters/makehuman/midori/settings/bust_kay_B.json`: kmorph.py(몸통 체중 .15·어깨 좁힘 .5·밑가슴 +.3·허리 -.45) → `tools/midori_kay_bust.py <tmp> <출력> 0.9`(케이 가슴 솟은 살 ×0.9). 33.1-23.1-22.0-37.3인치, 꼭지 사이 16.9cm, 169cm
- **게임 반영 끝(페이블34, 2026-12-18)**: `tools/midori_kayB_apply.py`(머리말에 순서) — 기본 모델 하나에서 새 몸을 만들고(옷 입은 모델은 숨긴 면 때문에 midori_kay_bust.py가 깨짐) 점 번호로 9개 몸에 더함, 법선 다시, 옷은 가까운 몸 점 이동량(+골 메움·밀어내기), 뼈는 MakeHuman 관절 상자에 같은 조절값을 넣어 다시 계산. 파일에 KAYB 표시. `body_size.py midori` 33.1-23.1-22.0-37.3, bone_check 문제 없음, body_density_check 충분. CA배포에 배포 요청 보냄(들어갔는지는 git fetch origin main 후 CHANGELOG·실제 주소 chars/midori/midori_game.json의 KAYB 표시로)
  - 본 것: 맨몸·옷 22벌 서 있는 자세 4방향(dance/_bust.html), 두 팔 든 자세 케이와 나란히(어깨 꺼짐 없음), 댄스 2장, Room1009 목폴라 앞·뒤. 카지노는 멀리서만 봄(가까이 못 감), 실제 주소는 배포 뒤 확인 남음
  - **흰 비키니 탑+검정 와이드 팬츠(bikiniwide) 옷은 전체 삭제**(2026-12-18 사용자 "의상 전체에서 삭제", 옆 끈 찢어짐을 고치던 중): 케이·메이·미도리 옷 파일과 그림, Room1009 옷 파일, 목록 4곳(chars/kay/outfits/list.json, mayparker·midori dance_list.json, room1009/outfits/list.json), casino/kay.js FIT_SHAPES에서 뺌. dance.js·dance/index.html에 남은 이름(UNDER·PANTS·NODANCE·MAYNO)은 쓰이지 않는 글자라 그대로 둠. 옆 끈 원인은 못 찾고 끝남(무게를 몸과 같게 해도, 몸 겉으로 띄워도 그대로 — 미도리 것은 쉬는 자세 그물부터 옆 끈이 접혀 있었음)
  - 비키니 톱(bktop)은 몸 이동량 그대로 옮김(골 메움·밀어내기를 쓰면 옆 끈이 더 찢어짐). 옆 끈 찢어짐 자체는 반영 전부터 있던 것(팔 내린 자세에서 생김, 몸에 묻혀서가 아님 — 몸 겉으로 띄워도 그대로) → 고치려면 끈의 뼈 무게를 봐야 함. 반영 전부터 같던 흠: mh3440 등 쪽, 브라수트 깃 검은 조각, 바니걸 어깨 조각, 후드 목 점. 확인 안 한 것: mh3453 깃 검은 조각이 전부터인지. _bust.html에서 mh246은 그림 주소(chars/kay/outfits/mh246.png 404) 때문에 안 찍힘(사진 페이지 문제)

## 몸표준화3 → 몸표준화4 인수인계 (2026-12-18 20:30, 사용자 "몸표준화4")
- 브랜치 `claude/body-std-1`. 065b288(main 합침)을 20:25 CA배포에 배포 요청 보냄(사용자 "수정안 전체 배포요청"): 미도리 169cm·머리 원래 크기·목·피부 밝게·새 얼굴 D. 실제 주소 반영은 확인 안 함
- 확인 안 한 것: 미도리 옷 입힌 모습, 게임 화면(댄스·Room1009·카지노). **사용자 답 없는 질문**(답 없음 = 하지 않음, 필요하면 번호로 다시 물을 것): 배포 뒤 실제 주소에서 미도리 옷·게임 화면 확인하기
- 가슴 모양은 가슴 스킬 세션에서 진행(이 브랜치에서 손대지 않음). 자세한 것은 바로 아래
- 5명 정면 한 장(키·몸무게·치수 아래에 적음) 만드는 법: `tools/body_shot/prep.py` 머리말 순서로 찍은 뒤 v_front.png와 sizes.jsonl로 합침(`compose.py`의 정면 줄만 쓰고 글자를 아래에 크게). 합성 스크립트는 스크래치에만 있었음(저장소에 없음)
- 도구: `tools/midori_tall.py`(키 늘린 뒤 머리 되돌림·목 길이·굵기, `--more`로 더 조정)

## 미도리 169cm·가슴 모양 (몸표준화3, 2026-12-18 20:15)
- 브랜치 `claude/body-std-1` 3ddf5c7: 미도리 키 169.0cm(둘레 32.7-22.3-21.7-36.8 유지, 약 51kg), 머리 원래 크기, 목 +2cm·케이 굵기(`tools/midori_tall.py`, 사용자 확정), 피부 그림 B·C 중간 밝기(사용자 선택), 미도리15 새 얼굴 D 합침. **배포 요청 안 함** — 옷 입힌 모습·게임 화면(댄스·Room1009·카지노) 확인 전
- **가슴 모양은 가슴 스킬 세션에서 진행**(사용자 "여기선 중단"). 사용자 말: 키를 늘린 뒤 "가슴이 이상해졌다, 크기가 아니라 모양". 원인으로 본 것: body_fit이 둘레 32.7을 지키느라 가슴 살을 b 1.044배 더 부풀림(그 전 맞춤 1.112배와 합쳐 약 1.16배), 밑가슴은 0.944배로 조임. 지금 점검값: 위:아래 58:42, 꼭지 사이 16.3cm, 목패임-꼭지 25.1cm, 앞으로 10.8cm
- 여기서 낸 시안(모두 고르지 않음, 파일에는 적용 안 함): ① 크기 5단계(bust_ideal --ratio 45 뒤 Warp b .70~.98) ② 모양 4개 — kmorph로 지금 몸에 `breast-point-decr .6`(B), + `breast-trans-up .35`(C), + `breast-volume-vert-up .35`(D). kmorph는 법선을 지우므로 다시 계산해 넣어야 면이 각져 보이지 않음. 버린 방법: 부풀림을 되돌린 뒤 컵 조절값으로 다시 키우기(크게 처지고 밑선이 각짐)
- 가슴을 고친 뒤 할 일: `body_size.py midori`로 다시 재고 `docs/body_sizes.md` 고침, 옷 파일 43개에 같은 변형, 옷 입힌 모습 확인

## 몸표준화2 → 몸표준화3 인수인계 (2026-12-18 13:05, 사용자 "몸표준화3")
- 브랜치 `claude/body-std-1`(a816736 뒤 이 인수인계 커밋, main 0.524 합침). 게임 반영을 마치고 13:00 CA배포에 배포 요청 보냄(들어갔는지는 `git fetch origin main` 후 CHANGELOG·실제 주소 VERSION으로)
- 한 일 전체는 바로 아래 '몸표준화2'와 `docs/body_sizes.md`. 도구: `tools/body_fit.py`(치수 맞춤), `body_size.py`(재기), `body_overlap_hide.py`(맨몸 얼룩), `kay_foot_fix.py`(케이 맨발), `bust_ideal.py`(가슴 모양, 사용자 선택 A라 적용 안 함), `kay_bust_glow.py`(케이 가슴 밝기 B 적용함 — 다시 돌리지 말 것)
- **사용자 답 없는 질문**(몸표준화2가 마지막에 물음, 답 없음 = 하지 않음. 필요하면 번호로 다시 물을 것): 1 배포가 올라오면 실제 주소에서 댄스·Room1009·카지노 확인(카지노의 미도리 앉은 모습은 아직 눈으로 못 봄, 본게임 걷기도 안 봄) 2 미도리 0.1인치 차이(32.7-22.3-21.7-36.8, 목표 32.6-22.4-21.6-36.8) 더 맞추기 3 전부
- 사진 찍는 법: `tools/body_shot/prep.py` 머리말(표준 맨몸), 준비물 `pip install scipy`. 맨몸 사진은 스크래치에서 파일로만, 커밋 금지
## 어려운 일은 이제 페이블 세션으로 (2026-12-18 18:40, 사용자 요청)
- 사용자 "앞으로 어려운일 요청은 어려운일 아니고 페이블세션으로 요청합니다" → CLAUDE.md "모델 배정" 줄을 고침(사용자 지정 "페이블33" session_01Cejgd9wVh9n7jEbcP1XAXo — 2026-12-18 18:45 기준 보관 상태·저장소 연결 없음으로 나옴, 메시지를 받는지는 확인 안 함). "어려운 일 32"에는 더 보내지 않음. "어려운 일 33"은 열리지 않았음
- 어려운 일 32가 손대지 않고 둔 일: 미도리 뺨 움푹 꺼짐(미도리14 session_01CejgdC5tmbUhai1YQYEYpJ이 넘김, 사용자가 멈춤 "저번에 했는데 사용량만 잡아먹고 못하던데" — 세 번 시도해 안 풀린 일, 원인 모름. 기록은 아래 '페이블33에 넘긴 일: 미도리 볼살')

## 어려운 일 32 → "어려운 일 33" 인수인계 (2026-12-18 00:45)
- 브랜치 `claude/hard-26-handoff`(main 0.518 합침). 32는 사용자 요청("어려운일33")으로 넘김. 말은 짧게, 크게 찍어 직접 본 것만 보고, 질문은 번호로
- **32가 끝낸 것**(자세한 것은 바로 아래 구역의 굵은 줄들): 베스 가슴 36.2인치 게임 반영(실제 주소에 들어감, 파일 BUST36 표시로 확인) · 미도리 목 −2cm·굵기 0.90배(실제 주소에 들어감, NECKFIX 표시로 확인) · 케이 티셔츠 한 덩어리 B · 미도리 머리 길이 C · 미도리 레깅스·스타킹
- **메이 팔 들 때 어깨 꺼짐(사진 도구) 고침 — 사용자 선택 B·메이에게만(2026-12-18 17:55): chars/idle.js WHO.mayparker에 `acl:[10,.3,36]`, group_photo.html poseX가 W.acl을 읽음(없는 인물은 예전 그대로, 케이로 확인). 메이 사진 다시 찍기는 메이 세션이나 사용자가 정함. 아래는 찾은 과정**(어려운 일 32, 2026-12-18 17:45, 메이5 session_01CejgdCFrZDahBdHUD1wvFu가 넘김)**: 사용자 "메이 팔 올렸을 때 (어깨가) 깨진다"
  - 원인: 사진 도구(tools/characters/group_photo.html poseX 90줄쯤)는 팔을 올릴 때 쇄골을 r/110×16도(최대 16도)만 올림. 팔 값 r은 수평 위 각도라 머리 위로 든 팔(r 80쯤)에서도 12도뿐 → 어깨 관절이 안 올라가 목~팔 사이 윗선이 꺼짐. 메이5가 비교한 댄스 화면(t=0.1)은 팔을 옆으로만 벌린 자세라 비교가 안 됨
  - 효과 없던 것(직접 찍어 확인): 어깨 무게 펴기(ClothFix.bessSmooth), 댄스식 쇄골 식((r−60)×.35 — r 80에서는 7도라 지금 값보다 작음), 위팔 비틀기를 팔꿈치로 넘기기
  - 효과 있는 것: 쇄골 올림을 max(지금 값, min(M, A+B×r))로. 시험 스위치 `?cl2=A,B,M`(group_photo.html), scene_photo.js는 `QS="?cl2=10,.3,36"` 환경 변수로 넘김. 시안 A 0,.3,28 / B 10,.3,36 / C 20,.33,46(C는 기지개 팔꿈치가 굽음: 어깨가 올라가 손 목표가 가까워져서)
  - 고르면: 스위치 대신 인물별 값으로(WHO.mayparker에 예: acl:[10,.3,36] → poseX가 W.acl을 읽게. 다른 인물은 그대로, 사용자가 전체 적용을 고르면 기본값으로). 재현: chars/idle.js의 mayparker file을 잠깐 'maybare_game.json'으로 바꿔 서버 8802, 스크래치 mk.js(pose_shot.js person('mayparker','stretchup'|'bigwave'), cam {y:13.8,z:14,ly:13.8,lz:0,fov:34}) → W=1000 H=1000 node tools/characters/scene_photo.js. 끝나면 idle.js 되돌릴 것. 다시 찍어 보내는 것은 메이 세션이나 사용자가 정함
- **댄스 메이 승무원 치마 갈라짐 고침(어려운 일 32, 2026-12-18 17:35, 메이8 session_01CejgdBtr1EBKQqFSnr4tcC이 넘김)**: dance/dance.js `tubeSkirt(M,O)`(skirt() 바로 뒤에 부름, `?notube`로 끔). 옷 파일 메시에 `tube:[높이,앞 z,뒤 골반 몫]`이 있으면 ① 허벅지 몫을 좌우 반반(두 다리 평균을 따라 한 통) ② 치마 높이 절반 아래·앞쪽(z>.3)은 골반 몫을 허벅지로 ③ 뒤쪽 아래는 골반 몫을 적어도 '뒤 골반 몫'만큼
  - 원인: 무게는 이미 좌우로 고르게 섞여 있었음(가운데 ±0.6). 좌우를 자리로 나누는 한 다리마다 치마 반쪽이 따라가 바지처럼 보임(케이 승무원복도 약하게 같음). 그리고 밑단 골반 몫 27%가 앞에서는 허벅지를 못 따라가 uni_dB 앞이 찢어져 보였고, 골반 몫을 다 없애면 뒤 허벅지가 뚫음 → 앞뒤를 달리함
  - 적용: chars/mayparker/outfits/uni_dB·uni_nC skirt에 tube [.5,.3], kal.json skirt에 [.5,.3,.27](직접 적음). tools/may_uniform.py kal_set이 다시 만들 때도 표시를 넣게 함(도구는 다시 돌리지 않음 — 파일에 직접 표시했으므로 결과 같음)
  - 찾는 법: 브라우저에서 치마 skinWeight만 바꿔 가며 같은 순간을 찍음(스크래치 ex.js 방식: cur.K.root에서 점 수로 치마 메시를 찾아 geometry.attributes.skinIndex/skinWeight를 고치고 needsUpdate → rotation.y 바꿔 setCam();R.render(S,cam))
  - 확인: dance/?t=2.5·4.2&c=mayparker&fit=uni_dB|uni_nC|kal_02&move=shimmy, t=3·6.3 move=hips를 뒤·비스듬히·앞으로. 남은 모습: 앞 밑단이 옆보다 조금 들림(앞이 허벅지를 따라가서). 케이·미도리 승무원 치마는 안 건드림(tube 표시 없음). 배포 요청 보냄
- **배포 요청해 둔 것**: CA배포에 커밋 99a78f4c(케이 티, 미도리 머리 길이, mh26·mh138). 들어갔는지는 `git fetch origin main` 후 CHANGELOG, 실제 주소 chars/midori/midori_game.json의 hairLen 표시로 확인
- **안 본 것**: 실제 주소 화면(베스·미도리·케이 전부 파일 표시만 봄), 미도리 목 0.9배의 댄스 두 팔 벌림·허리 손 자세, Room1009·카지노, 케이 티 본게임 걷기, 미도리 레깅스·스타킹 가까이 보기
- **사용자 답 기다리는 질문**(32가 마지막에 물음, 답 없음 = 하지 않음. 사진 보낼 때 번호로 다시 물음): 1 배포 뒤 실제 주소에서 케이 티·미도리 목과 머리·베스 가슴 화면 확인 2 목폴라·셔츠 깃 윗단 들쭉날쭉(전부터 있던 것) 3 미도리 머리카락 틈 살 줄 4 메이 남은 작은 흠(승무원 셔츠 구멍, 후드 흰 줄, 물든 셔츠 매듭 끈, 구두 앞코 발가락) 5 전부 다 하기
- 찍는 법: 뿌리에서 `python3 -m http.server 8830 --bind 127.0.0.1` → `dance/_bust.html?c=<인물>&base=<바탕 모델>&ids=file:<모델>,<옷 id>&d=.62&cy=.72`(옷마다 정면·비스듬히·옆·뒤). 댄스 화면은 `?t=3&c=kay&fit=tee`로 멈춘 뒤 `cur.K.root.rotation.y=0;setCam();R.render(S,cam)`을 불러야 앞모습이 그려짐(멈춤 상태에서는 FRONT 버튼이 안 먹음). 끝나면 서버 끌 것
- 준비물: pip scipy(bess_bust36.py), 그 밖은 아래 29→30 인수인계의 준비물 줄

## 몸표준화2 (2026-12-18 12:30)
- 브랜치 `claude/body-std-1`. 게임 배포는 아직 안 함(사용자 "일단 표준 만들고 그 후 게임에 반영"). 자세한 것은 `docs/body_sizes.md`
- 끝낸 것: ① 세리나 맨몸 얼룩(`tools/body_overlap_hide.py`) ② 몸 만드는 표준 도구 `tools/body_fit.py` ③ 다섯 명 목표 치수 적용(미도리만 0.1인치씩 차이) ⑤ 케이 맨발(`chars/kay/outfits/foot_bare.json`). 표준 사진 다시 찍어 보냄
- 사용자 선택(2026-12-18 12:38 "12"): ④ 가슴 모양은 **A 지금 그대로**(다섯 명 모두, `tools/bust_ideal.py`는 적용 안 함) / 케이 가슴 밝기는 **B 살짝** → `python3 tools/kay_bust_glow.py .18 chars/kay/body.jpg` 적용함(**다시 돌리지 말 것**: 한 번 더 밝아짐. 원본은 git 6ca500f의 body.jpg). Room1009 케이 피부 그림은 다른 파일이라 안 바뀜
- **게임 반영함(2026-12-18 12:55, 사용자 "1, 3 전체게임에 적용")**: 미도리 1.0635배(댄스·Room1009·카지노), Room1009 케이 표준 치수, 케이 가슴 밝기 B를 피부 그림 세 장에. CA배포에 배포 요청 보냄(들어갔는지는 `git fetch origin main` 후 CHANGELOG로). 확인한 것: Room1009 케이 슬립·비키니·미도리, 댄스 미도리·케이. 안 본 것: 카지노 미도리(손님이 뜨는 화면까지 못 감), 본게임 걷기, 실제 주소
- 남은 것: 미도리 0.1인치 차이
- 가슴 모양을 나중에 바꾸게 되면: `bust_ideal.py <id> --ratio … [--gap …] --write` → `body_fit.py <id> --write` → 표준 사진 → body_sizes.md
- 준비물: `pip install scipy`(body_overlap_hide), 사진은 `tools/body_shot/prep.py` 머리말

## 몸표준화1 → 몸표준화2 인수인계 (2026-12-18 11:45)
- 브랜치 `claude/body-std-1`(b65b653 뒤 이 인수인계 커밋). 게임 배포는 아직 안 함(사용자 "일단 표준 만들고 그 후 게임에 반영"). 말은 짧게, 질문은 번호로, 사진은 스크래치에서 파일로만(맨몸은 커밋 금지)
- **사용자가 시킨 일(전부 하기, 2026-12-18)** — 표준(이 브랜치)에서 하고 사진으로 보여 줌:
  1. 세리나 얼룩 고치기: 맨몸에서 몸(bikini_game.json body)과 살 조각(outfits/mh140.json skin)이 가슴·왼쪽 골반 옆에서 겹쳐 얼룩처럼 보임
  2. 몸 만드는 표준 도구 만들기(사용자 "몸 만드는 것까지 표준화"): 목표 키·치수를 넣으면 몸(body)·살(skin, 옷 파일 전부)·옷·뼈를 함께 맞추고 `tools/body_size.py`로 확인. 참고할 옛 방식은 git d271d79의 tools/bess_size_fit.py(높이별 단면을 가로로 키우고 줄임)·bess_bust36.py(옷은 살 높이만 따라가게)
  3. **목표 치수(사용자 지정, 가슴-밑가슴-허리-엉덩이 인치)** — 지금 값 → 목표:
     - 케이 164cm: 32.9-22.8-21.0-36.1 → **34.1-22.8-21.0-36.2**
     - 세리나 166cm: 30.8-22.2-21.4-35.8 → **31.1-22.2-21.4-35.4**
     - 베스 165cm: 36.1-22.1-20.7-34.0 → **35.2-21.1-20.7-34.2**
     - 메이 158cm: 31.0-20.7-19.0-36.0 → **32.2-20.7-19.0-36.0**
     - 미도리 161cm 기준(그때 값): 32.6-23.4-21.6-36.8 → **32.6-22.4-21.6-36.8**
  4. 가슴 모양을 성형외과 기준에 맞추기(가슴 스킬 bust-shape·ideal.md: 꼭지 위:아래 45:55, 꼭지 자리 정삼각형 등. 지금 값은 body_size.py '성형외과 점검' 줄 — 케이 54:46, 세리나 53:47, 베스 49:51, 메이 58:42, 미도리 62:38). 디자인 변경이니 후보 A~D 시안 → 고르면 적용
  5. 케이 맨발 모양 고치기: outfits/bikiniwide.json 등 skin의 발이 단순한 각진 모양(게임 몸은 발목에서 잘림)
- 끝나면: 표준 사진(`tools/body_shot/prep.py` 머리말 순서, `ZOOM=1.3`이면 확대 컷도) 다시 찍어 보내고 `docs/body_sizes.md` 표 고침. 그 뒤 사용자가 말하면 게임 반영(발바닥 바닥에 등, body_sizes.md '알게 된 것') → CA배포에 요청
- 몸을 바꾸면 CLAUDE.md 규칙(가슴 벌어지지 않게, 뼈는 그 몸 값으로, bone_check·body_density_check, 맨몸을 케이와 나란히 본 뒤 옷) 지킬 것

## 몸표준화1 (2026-12-18)
- 브랜치 `claude/body-std-1`(시작점 claude/epic-brown-r1mtf5 d271d79 = main에 없는 0.522·미도리 가슴 B 포함). 도구·문서만 바꿈, 배포 요청 안 함
- 한 일: 몸 치수 표준 도구 `tools/body_size.py`(키·몸무게·가슴-밑가슴-허리-엉덩이 인치·성형외과 점검값) 하나로 통일, 다른 재는 도구 8개 지움(사용자 "나머지 도구는 전체 폐기"). 표준 치수표 `docs/body_sizes.md`, 표준 맨몸 사진 `tools/body_shot/`(prep.py 머리말)
- 지운 bess_bust36.py·bess_size_fit.py는 이미 chars/bess에 적용된 것(다시 돌릴 일 없음). 아래 옛 기록에 이름이 나와도 파일은 없음
- **다음 할 일(사용자 요청, 순서대로)**: ① 사진 보고 미세 조정(사용자 답 기다림) ② "몸 만드는 것까지 표준화" — 몸 만드는 표준 도구(목표 키·치수를 주면 몸·살·옷·뼈를 함께 맞추고 body_size.py로 확인) ③ 그 뒤 게임 반영("일단 표준 만들고 그 후 게임에 반영"). 게임 반영 때 할 일 목록은 docs/body_sizes.md '알게 된 것'(미도리 떠 있음 등)
- 미도리 키: 지금은 모델 파일 자체가 169cm, 배율 없음(2026-12-18 사용자 "배율 다 삭제")

## 베스7: 베스6에서 넘겨받음 (2026-12-18, 베스6 대화가 약 22만 토큰이 되어 넘김)

- 브랜치 `claude/eloquent-mendel-rekkd3`(최신 main 합침). 베스6이 한 일은 모두 배포됨, 실제 주소에서 확인함(2026-12-18, `tools/tests/bess_shake_test.js` 실제 주소로 행인 12명·오류 없음).
- 베스6이 한 일: 베스 기술 엉덩이 흔들기(사용자 선택 B 무릎 짚고 숙여 흔들기, `HIPS`·`kayShake`·`bessShake`·`stepShake`), 30m 안 행인 최대 12명이 앞·양옆 부채꼴로 모여 박수·환호(행인 상태 'fan', 소리 clap·whistle). 버튼은 캐릭터기술3이 정한 하나의 기술 버튼(오른쪽 둥근 SHAKE, PC X·왼쪽 클릭). 흔들기 전용 대사 10줄 `BSLINES.shake`(docs/BESS_LINES.md 맨 아래) + 목소리 `sfx/bess/shake_0~9.mp3`.
- 시안: `docs/mockups/bess_hips_cands.jpg`(동작 A~D), 시험: `tools/tests/hips_sheet.js`·`bess_shake_test.js`.
- 남은 일(사용자에게 번호로 물을 것): ① 고르기 화면에서 베스 순서 앞으로 옮기기 ② 베스 대사 180줄 고치기(사용자가 고를 방식: 전체를 한국어 뜻과 보여 주고 번호로 고르기 / 비슷하거나 긴 줄 후보)
- 그 사이 다른 세션들이 베스 가슴(36.2인치 모은 물방울, 0.510)·몸(0.508) 등을 바꿨음. 확정된 얼굴·몸 값은 사용자가 말하기 전에 바꾸지 않는다.

## 어려운 일 31 → "어려운 일 32" 인수인계 (2026-12-17 23:10)
- 브랜치 `claude/hard-26-handoff`(main 0.509와 같음). 31은 대화가 약 33만 토큰이 되어 정리함. 말은 짧게, 크게 찍어 직접 본 것만 보고, 질문은 번호로
- **31이 끝낸 것**: 미도리 얼굴 옆(0.506)·머리 너비 0.92배(0.509) — 아래 '어려운 일 31' 참고. 둘 다 사용자가 "직접배포"라고 해서 31이 main에 바로 올림(버전 올리고 CHANGELOG 한 줄, `git push origin HEAD:main`, 실제 주소 VERSION 확인)
- **베스 가슴 36.2인치 '모은 물방울' 게임 반영 끝냄(어려운 일 32, 2026-12-17 23:20, 가슴 스킬 3이 넘긴 일)**: `python3 tools/bess_bust36.py chars/bess`(한 번만 — 파일에 BUST36 표시가 있으면 건너뜀. 인자 없이 돌리면 재기만). 게임 모델 3개 + 댄스 옷 13벌. CA배포에 배포 요청 보냄(들어갔는지는 `git fetch origin main` 후 CHANGELOG로)
  - 방법: 가슴 스킬 3의 네 단계(bess_bust_fit TB=36.17 → upper 1.0 .03 → lift .06 → gather .25)를 맨몸 skin(outfits/mh138.json)에서 꼭지 자리·앞 윤곽을 단계마다 한 번 재서 고정하고 하나의 변형으로 묶음. 가슴 스킬 3 순서대로 만든 맨몸과 점마다 0.01mm 안으로 같음(단계마다 소수 4자리 반올림까지 맞춤). 잰 값 36.2-25.9-22-34인치, 꼭지 사이 19.4cm
  - 겪은 것: ① 모으기(gather)를 옷에 그대로 넣으면 무늬·깃이 가운데로 쏠림(공주 드레스 흰 앞판이 가슴에서 점으로 좁아지고 정장 V 깃이 닫힘) → 옷(body·skin이 아닌 메시)은 옆으로 옮기지 않고 살 앞면 높이가 달라진 만큼만 앞으로 밂(최대 1.8cm, 높이판을 넓혀 부드럽게) ② upper의 r 1.2 자름은 살보다 한참 앞의 옷 겹을 한 자리로 누름 → 옷만 간격 지키게 ③ 정장은 면이 큰 재킷과 촘촘한 셔츠가 달리 꺾여 셔츠가 재킷 면 안쪽에서 가는 흰 줄로 비침(꼭짓점만 보면 못 찾음) → 셔츠 세모 안쪽 점까지 보고 재킷보다 3mm 뒤로(layer, suit_game만)
  - 확인: bone_check 3개 문제 없음, `dance/_bust.html?c=bess&base=longtee_game.json&ids=file:hero_game.json,mh3239,…&d=.62&cy=.72`(가슴 둘레 정면·비스듬히·옆·뒤, 16벌 전·뒤 비교), 댄스 화면 정장·롱드레스 팔 든 동작 앞모습. 뒤·옆 다른 곳은 전과 같음
  - 안 한 것: 실제 주소 확인(배포 뒤), Room1009·카지노 화면에서 따로 찍어 보기(같은 chars/bess 파일을 씀)
- **케이 티셔츠 한 덩어리 끝냄(어려운 일 32, 2026-12-18 00:40, 케이 13 session_01CejgdAeUXSLzPXdZDbjUok가 넘김, 사용자 선택 B)**: `python3 tools/kay_tee_onepiece.py <git show b28b09cf^:chars/kay/hero_game.json> chars/kay/hero_game.json chars/kay/hero_game.json smooth 25` = 예전 티 + (지금−예전 이동을 이웃끼리 25번 고르게) → 예전처럼 한 덩어리, 크기는 F(앞 끝 z 1.86→1.67, 예전 1.62). 법선 다시 계산. 안 풀린 방법: 골 메우기(hull)는 20점만 움직여 효과 없음, 둘 다(both)는 옆이 깨짐. 확인: _bust.html 네 방향, 댄스 화면 세 순간 앞·옆에서 뚫림 없음. 안 본 것: 본게임 걷기, 실제 주소
- **미도리 머리 길이 C(머리끝 허리 위)·레깅스·스타킹(미도리11 이어받은 세션이 넘김, 브랜치 claude/sleepy-hopper-m7hfto fc185a7)**: 목 고친 뒤 `python3 tools/midori_hair_len.py`(hairLen 표시) 적용, outfits/mh26·mh138은 그 브랜치 것을 가져와 목 고침(NECKFIX)을 다시 넣음. 머리끝은 목을 2cm 내린 만큼 낮음(약 y 2.38). 레깅스·스타킹은 작은 사진으로만 봄
- **미도리 목 고침(어려운 일 32, 2026-12-18 00:25, 미도리11 이어받은 세션 session_01CejgdDLzQD1RVKVWDuxt4e가 넘김, 사용자 선택 C, 그 뒤 "목굵기 0.9로" → 2026-12-18 00:40 굵기만 0.90으로 다시 적용)**: 목 2cm 짧게(dy −.189)·굵기 0.90배(다시 할 때는 2ce006f의 chars/midori에서 시작). `tools/midori_neck_fix.py -.189 .90 <파일> <파일>`을 chars/midori/*_game.json 9개 + outfits/*.json 29개에 적용(NECKFIX 표시, 다시 돌리면 건너뜀. 미도리 몸·옷을 새로 만들면 그 파일에 돌릴 것 — headneck_apply·head_slim 다음 순서). 머리카락·눈·눈썹·속눈썹은 통째로 내리기만 함. 확인: 목깃 옷(목폴라·승무원·장교·정장·롱드레스·후드) 전·뒤 비교에서 새로 깨진 곳 없음, 댄스 화면 머리 손 자세 앞·옆을 케이와 나란히. bone_check는 엄지 끝 뼈(thumb_03) 차이만 나오는데 적용 전에도 같았음. 전부터 있던 것: 목폴라·셔츠 깃 윗단이 들쭉날쭉(적용 전과 같음, 안 고침). 배포 요청 보냄. 안 한 것: 실제 주소 확인, Room1009·카지노 화면
- **사용자 답 기다리는 질문**(31이 마지막에 물음, 답 없음 = 하지 않음): 1 Room1009·카지노·후드·버니 옷의 미도리를 실제 주소에서 확인 2 미도리 머리카락 틈 살 줄 3 메이 남은 작은 흠(승무원 셔츠 구멍, 후드 흰 줄, 물든 셔츠 매듭 끈, 구두 앞코 발가락) 4 전부 다 하기
- 준비물: 아래 29→30 인수인계의 준비물 줄 그대로(pip scipy, mpfb2·system assets). 머리 찍는 법은 아래 '어려운 일 31'

## 어려운 일 31 (2026-12-17 21:30)
- 세션: 어려운 일 31(session_01CejgdETvt6ANDbj9VtDbwF), 브랜치 `claude/hard-26-handoff`. 30에서 넘겨받음
- **미도리 얼굴 옆 끝냄·직접 배포(0.506, 사용자 "배포요청하지말고 직접배포")**: `tools/midori_head_side.py <mpfb/data>`(다시 돌리지 말 것: HSIDE 표시가 있으면 건너뜀. 기준은 얼굴 손질 전 몸 6a892f6^, 귀 붙이기·head_smooth는 이것으로 갈음, 턱 깎기는 그대로 다시 함)
  - 원인(30이 찾은 것에 더해): 낮은 면 몸에는 옆머리·관자놀이·귀 둘레에 면이 아예 없어(머리카락 밑이라 지움) 촘촘한 몸의 그 자리 점 약 1,900개가 한 줄로 눌려 붙어 있었음 → 옆머리를 귀 뒤로 넘기자 드러남
  - 고침: 그 점들과 귀 자리는 믿지 않고, 이동(게임 몸 − MakeHuman 몸)을 둘레에서 고르게 메움(LAM 150) → 옆머리는 MakeHuman 머리 모양, 귀는 MakeHuman 귀를 바깥으로 50%만. 눈 둘레(반지름 .16)·코 입 가운데는 그대로. 그림 body.jpg는 옆얼굴·관자놀이를 살색으로, 머리카락 밑 두피를 머리색으로(원본은 c958985의 body.jpg)
  - 남은 것(전부터 있던 것): 옆에서 보면 머리카락 가닥 틈으로 관자놀이 살이 가는 줄로 보임(머리카락이 좁은 옛 머리에 맞춰져 있음), `chars/midori/under_game.json`은 다른 낮은 면 몸이라 안 고침(쓰는 곳 없음)
  - 찍는 법: 뿌리에서 `python3 -m http.server 8830 --bind 127.0.0.1` → `dance/_head.html?c=midori&file=midori_game.json&d=.42`(1200×1020 배율 2, `&hide=hair`)
- **미도리 머리 너비 0.92배 직접 배포(0.509, 사용자 선택: 0.8·0.9·0.95 시안을 본 뒤 0.92 "전체적용")**: `python3 tools/midori_head_slim.py .92`(한 번만, HSLIM 표시). 미도리 몸·옷을 새로 만들면 이 도구를 다시 돌려야 머리 너비가 맞음(새 파일에는 HSLIM이 없어 그 파일만 적용됨)
- **사용자 답 기다리는 질문**(사진 보낼 때 다시 물음): 1 메이·미도리 팔·키 실제 주소 확인 2 메이 남은 작은 흠(승무원 셔츠 구멍, 후드 흰 줄, 물든 셔츠 매듭 끈, 구두 앞코 발가락) 3 미도리 머리카락 틈 살 줄 4 전부 다 하기

## 미도리17 → 미도리18 (2026-12-19 00:50)
- 브랜치 `claude/sleepy-hopper-m7hfto`. 미도리17이 한 일: ① 새 머리 10가지 3D 모델(A 포니테일·B 턱선 보브·C 트윈테일·D 웨이브 시스루뱅·E 일자 앞머리·F 두 갈래 땋기·G 옆 땋기·H 레이어드 긴 머리·I 안말이 단발·J 비대칭 숏보브, `tools/midori_hair10.py`·`midori_hair10_scalp.py` → `chars/midori/midori_h<A~J>_game.json`) — 게임 미연결 ② 사용자 "이 머리로 원복" → 댄스 미도리 머리 긴 머리 하나(dance/index.html MIDHAIR) ③ 킥복싱 옷(kbx)은 카지노에서만: 댄스 옷 목록에서 뺌, Room1009 기본을 승무원복 kal로(a61c1d6)
- **배포**: CA배포에 36154c6(머리 원복·새 머리 파일) 요청함 → 실제 주소 확인 남음. a61c1d6(킥복싱 카지노만)은 아직 배포 요청 안 함
- **사용자 답 기다리는 질문: 미도리 목소리 다시 고르기**. 후보 8개(같은 대사 "Midori. Remember the name, darling.", 속도 0.9): A jf_alpha(지금)·B af_heart·C bf_emma·D af_nicole·E af_bella·F af_sky·G bf_isabella·H af_aoede. 고르면 `tools/voice/midori_lines.py`의 voice·lang을 바꾸고 sfx/midori/*.mp3 42개를 지운 뒤 다시 만듦(kokoro: venv에 pip install kokoro-onnx soundfile, 모델 github thewh1teagle/kokoro-onnx releases model-files-v1.0). 카지노 미도리 목소리(tools/voice/casino_special.py)도 같은 목소리로 맞출지 확인
- 사진 도구: 머리 바둑판·얼굴 클로즈업은 미도리17 스크래치에만 있음(dance/index.html?select를 열고 Dance.load+Dance.build+Face.setup으로 직접 렌더)

## 미도리16 → 미도리17 (2026-12-18 21:30)
- 브랜치 `claude/sleepy-hopper-m7hfto`. 새 얼굴 D는 midori 모델 9개 모두 들어 있음 확인. 표정 34개를 expr_game.py로 다시 만들어 보니 값이 같아(차이 0.0001) 바꾸지 않음
- 댄스 미도리 머리 긴 머리·A 쪽머리(up1)·B 헝클(up2) 무작위(dance/index.html `MIDHAIR`, 사용자 선택 1). 고르기 화면은 긴 머리 고정. Room1009·카지노는 긴 머리만
- **배포**: CA배포에 7c9e2d6(53323a8 새 얼굴 D 포함) 요청함 → 실제 주소 확인 남음(chars/midori/midori_game.json에 "newface":"D")
- 알려진 흠(사용자에게 보고만, 답 없음): 올림머리 A·B 귀 위 머리선 톱니, 긴 머리 사이 살색 줄
- **미도리17 할 일(사용자 "3d모델링으로 10개")**: 미도리 새 머리 모양을 실제 3D 모델로 10가지 만들어 바둑판(줄=머리 A~J, 칸=정면·왼45·옆·뒤135·뒤, 기본 표정 C, 2배)으로 보여 주고 번호로 고르게. 그림 시안 4개는 `docs/mockups/midori_hair.html`(A 하이 포니테일·B 턱선 단발 보브·C 양갈래·D 시스루뱅 웨이브) — 이 4개를 포함해 10개. 참고 도구: `tools/midori_may_hair.py`·`midori_updo.py`(메이 머리 옮기기), `tools/may_hair_short.py`(단발), `midori_hair_len.py`. 머리 사진 찍는 법: 스크래치에서 dance/index.html에 Dance.load('midori',파일)+Face.setup(K,M,'midori'), 카메라는 눈 중심 기준(미도리16 스크래치 hr.js와 같은 방식). 고른 것은 댄스 MIDHAIR 목록에 더함

## 미도리15 → 미도리16 (2026-12-18 19:00)
- 브랜치 `claude/sleepy-hopper-m7hfto`. 사용자 "도저히 안되겠어서 얼굴변경" → 볼 손질 대신 **얼굴 통째로 바꿈, 사용자 선택 D(이국적 혼혈 미인)** 적용 끝(53323a8): chars/midori/ _game.json 9개 + body.jpg·body_up.jpg(검은 아이라인·짙은 화장 뺀 맨얼굴 피부)·lashes·brows·eyes.png. 도구 `tools/midori_newface.py`·`midori_newface_tex.py`(**다시 돌리지 말 것**, 머리말에 적음). 볼 꺼짐 일(페이블 세션에 맡기기)은 이것으로 없어짐
- **배포**: CA배포에 53323a8 배포 요청함 → 반영 뒤 실제 주소 확인 남음(chars/midori/midori_game.json에 "newface":"D" 키, dance 미도리·room1009 ?char=midori·casino ?special=midori 눈가 검은 아이라인 없음)
- 남은 작은 흠: 미도리 표정 morph(34개)는 옛 얼굴로 만든 차이값 그대로 → 표정이 어색하면 expr_game.py로 다시 만들 것. 옆에서 볼 때 머리카락 사이로 귀가 조금 보일 수 있음
- **유진(새 인물, A 얼굴, 155cm·22살·한국인 영화배우)**: 유진1 세션(session_01CejgdArkDbWoHakZ3sKyRL)에 넘김. 이 브랜치에서 하지 않음
- **사용자 답 기다리는 질문**: 메이 올림머리 2종을 댄스 미도리에: 1 긴 머리·A·B 무작위(권장) 2 A 고정 3 B 고정 4 넣지 않음 (올림머리 모델은 이미 D 얼굴)

## 미도리14 → 미도리15 (2026-12-18 19:10)
- 브랜치 `claude/sleepy-hopper-m7hfto`(마지막 a93b800 + 이 인수인계 커밋). CA배포에 a93b800 배포 요청함(아래 배포 줄 참고) → **실제 주소 확인 남음**: cityarcade21.com/dance(ENTER → PICK A DANCER 미도리 얼굴 C, MIDORI 고르면 아이돌 B·C·D 무작위), 카지노 `?special=midori`, Room1009 `?char=midori` 얼굴 C
- 미도리14가 한 일: 아이돌 의상 4벌(idol_a~d, `tools/midori_idol_gen.py`·`midori_idol.py`), 기본 옷 B·C·D 무작위, 다듬기(부츠·양말·반바지 Taubin, 반바지 뼈 무게 고르기), 얼굴 C를 고르기 화면(dance/index.html girls 만든 뒤 Face.setup)·Room1009·카지노 한 벌 모델 6개(`tools/midori_face_bake.py`, 파일에 face0 — 두 번 돌리지 말 것)에
- **교훈(사용자 크게 지적)**: 미도리를 고칠 때는 미도리가 나오는 모든 화면(댄스 고르기·춤, Room1009, 카지노)과 그 모델 파일을 코드에서 먼저 다 찾을 것. 확인 사진은 꼭 필요한 한 장만
- **볼 꺼짐(사용자 "계속 뺨이 움푹 들어가있는게 보기싫은데 고치라고 해도 못고치고") — 아직 아무도 맡지 않음**: 어려운 일 32에 보냈다가 새 규칙(어려운 일은 페이블33으로, CLAUDE.md)에 따라 취소함. 그런데 페이블33(session_01Cejgd9wVh9n7jEbcP1XAXo)은 보관(종료)돼 메시지가 안 들어감 → 사용자에게 어느 페이블 세션에 보낼지 번호로 물을 것(페이블35 session_01CejgdApBgAzCC3gx8n4nYd가 예전 볼살 C를 함). 보낼 내용: 해 본 것(midori_cheek.py 2번 차이없음, 볼살 C 0.521 midori_cheek_mh.py+cheek2.py 다시 돌리지 말 것), 의심(광대 밑 y6.25~6.35 앞면 z 급락·body.jpg 화장 그림자·법선), 후보 A~D 바둑판(줄=지금·A~D, 칸=정면·왼30·왼60·왼90·오른30·아래), 고르면 댄스 midori_game.json + 한 벌 모델 6개(face0 구운 것) + 올림머리 모델까지 적용·배포
- 배포: 0.530에 5804ba7까지(아이돌 의상·기본 옷 무작위·고르기 화면 얼굴 C). **a93b800(Room1009·카지노 얼굴 C)은 CA배포에 요청했지만 아직 main에 없음** → 반영 뒤 실제 주소 확인(chars/midori/kbx_game.json에 "face0" 키가 있으면 반영됨)
- **사용자 답 기다리는 질문**: 메이 올림머리 2종(A 쪽머리 up1·B 헝클 up2, 모델 `chars/midori/midori_up1/up2_game.json`, `tools/midori_updo.py`, 게임 미연결)을 댄스 미도리에 어떻게: 1 긴 머리·A·B 무작위(권장) 2 A 고정 3 B 고정 4 넣지 않음. 볼 고친 뒤 올림머리 모델은 midori_updo.py로 다시 만들 것(midori_game.json에서 만듦)

## 미도리14 (2026-12-18 15:50)
- 브랜치 `claude/sleepy-hopper-m7hfto`. 아이돌 의상 4벌 만들어 댄스 미도리 옷 목록에 넣음(dance/index.html, id idol_a~d). 다시 만들기: `python3 -I tools/midori_idol_gen.py <mpfb/data> <cloth>` → `cloth_lib/mh2outfit.py … <cloth> <fit>` → `python3 tools/midori_idol.py <fit>` → 옷마다 `tools/midori_fit/cover_hide.py`
- 사용자 "234 랜덤": 기본 옷 = B·C·D 무작위(dance/index.html MIDORI0). "매끄럽지않은부분 다듬기" 끝냄(CHANGELOG). 배포 요청 안 함
- 남은 작은 흠: 쪼그린 자세에서 A·B 치마 뒤 밑단이 안으로 말림(기존 칵테일 드레스와 같음). D 반바지 가랑이 구김은 고침
- 메이 올림머리 2종(A 쪽머리 up1·B 헝클 up2)을 미도리에게 옮긴 모델만 만듦: `chars/midori/midori_up1_game.json`·`midori_up2_game.json`(`tools/midori_updo.py`). 사진 보내고 게임 적용 방법을 번호로 물음 → **답 기다림**

## 미도리13 → 미도리14 (2026-12-18 15:40)
- 브랜치 `claude/sleepy-hopper-m7hfto`. 0.520(미도리 기본 얼굴 C, 표정 값 midori_game.json·dance FACE0)·0.521(볼살 C, 페이블35) 배포·실제 주소 확인 끝
- **미도리14 할 일(사용자 요청)**: "미도리 기본의상변경" → "아이돌의상제작" → 시안 A~D 중 "4개다"(4벌 전부 만들기). 시안 그림: `docs/mockups/midori_idol.html`
  - A 걸그룹 무대 반짝이: 은빛 반짝이 크롭 탑 + 분홍 크롭 재킷, 분홍 플리츠 미니스커트(금색 허리띠), 흰 롱부츠
  - B 스팽글 원피스: 보라 스팽글 끈 원피스(짧은 A라인), 검정 니삭스, 은빛 앵클부츠
  - C 걸크러시 블랙: 검정 코르셋 탑(빨간 끈) + 검정 짧은 재킷, 가죽 반바지(체인), 망사 스타킹, 검정 롱부츠
  - D 화이트 골드 퀸: 흰 제복풍 크롭 재킷(금 견장·금 줄), 흰 하이웨이스트 쇼츠(금 허리띠), 금빛 롱부츠
  - 만드는 법: 킥복싱 옷과 같은 길(`tools/midori_kbx.py` 머리말: 자료실 CC0 옷 + mh2outfit.py + cover_hide.py, 새로 만들 땐 midori_kbx_shorts.py처럼 기본 몸에서). 4벌을 댄스 미도리 옷 목록에 넣고 팔 든 자세 앞·뒤로 찍어 확인 → 사용자에게 사진 → 그 뒤 기본 옷(MIDORI0, 지금 kbx)을 무엇으로 할지 번호로 묻기
- 댄스 미도리 지금 옷 26벌 사진(A=kbx…Z=mh140)은 미도리13 스크래치에만 있음. 다시 찍기: `tools/midori_fit/shot.js`

## 페이블33에 넘긴 일: 미도리 볼살 (2026-12-18, 미도리13)
- 사용자 "미도리 볼살이 너무 패인 느낌, 조금 채워서" → 미도리13 시안 2번 모두 "차이없음"(①은 귀밑만 커짐). 사용자 "페이블33세션에 요청"
- 브랜치 `claude/sleepy-hopper-m7hfto`. 모델 chars/midori/midori_game.json(촘촘한 몸, 표정 morph 막 넣음 — 몸 pos만 바꾸면 morph 그대로). 해 본 도구 `tools/midori_cheek.py`(가우스로 바깥 밀기, 게임엔 안 넣음)
- 치수: 눈 y6.57~6.79, 코끝 y6.37 z1.57, 입 y6.15~6.2, 턱 y6.0. y6.25~6.35에서 x.35→.55로 앞면 z가 1.15→.64로 급히 떨어짐(광대 밑 꺼짐 추정). 화장 그림자(body.jpg)·법선 탓일 수도
- **끝냄(페이블 세션, 10:40)**: 사용자 선택 C 적용. 원인 = 볼 한쪽 점 31개 + 귀 앞 혹과 그 밑 골(살만 더해서는 음영이 남음) + 예전 도구가 법선을 안 고침. 적용 순서: `tools/midori_cheek_mh.py <mpfb/data> f f fair=1`(메이크휴먼 mpfb2 자료 필요) → `tools/midori_cheek2.py f f .6 0 1 6`. 넣은 파일: chars/midori/의 midori·brasuit·kal·kbx·officer·suit·turtleneck `_game.json`(under_game.json은 사용자 요청으로 삭제함, 이력 4b4d385에 있음). **다시 돌리지 말 것**(두 번 펴짐). 배포 요청함
- 확인: `dance/_head.html?c=midori&file=midori_game.json&d=.3`. 시안은 줄=지금·A~D, 칸=정면·왼30·왼60·왼90·오른30·아래, 2배. 고른 뒤 적용·배포 요청

## 미도리12 → 미도리13 (2026-12-18 00:55)
- 브랜치 `claude/sleepy-hopper-m7hfto`(main 0.519 합침). 0.519까지 배포·실제 주소 확인: 댄스 미도리 옷 18벌 뺌(27벌 남음, dance/index.html MIDORI_OFF), 레깅스·스타킹 허벅지 비침 고침, 머리 길이 C(tools/midori_hair_len.py), 목 0.90배(어려운 일 32)
- 남은 작은 흠: 레깅스 정면 발끝에 구두 조금 비침
- **미도리13 할 일(사용자 요청)**: "표정이 너무 화나 있어서 조금 덜 화나게, 정도별 5단계로" → 후보 A~E 바둑판 시안
- 미도리13 끝냄(사용자 선택 C): midori_game.json에 표정 값이 아예 없어 얼굴이 늘 고정이었음 → 표정 값 넣고(expr_game.py UNITS=all) dance/index.html FACE0.midori로 C 얼굴 고정(바꿔 가는 표정은 전처럼 끔). 배포 요청 아직 안 함

## 미도리11 (2026-12-17 21:10)
- 브랜치 `claude/sleepy-hopper-m7hfto`(bfaca42, main 합침). 한 일: 맨몸 전신 3장(스크래치), 볼 옆 판 일부 매끈하게(13f1d0c `tools/midori_head_smooth.py`), 미도리 옷 살 쪽으로 .05 줄임(사용자 선택 B: 댄스 옷 + Room1009·카지노 한 벌 모델, `tools/midori_snug_all.py` — 다시 돌리지 말 것)
- **얼굴 옆 다시 만들기는 어려운 일 30에 넘김**(사용자 선택 2: 볼 옆 판·관자놀이 두피 비침·계단 턱선·왼눈꼬리 밑 금). 현재본(옷 줄이기·얼굴 손질)은 사용자 요청으로 먼저 배포 요청함. 얼굴 옆은 어려운 일 30이 끝내고 이 브랜치로 다시 배포 요청
- 미도리10의 얼굴 손질(6a892f6)도 아직 배포 안 됨(위와 함께 올라감)

## 미도리10 → 미도리11 (2026-12-17 19:25)
- 브랜치 `claude/sleepy-hopper-m7hfto`(main 0.501 합침, 마지막 커밋 6a892f6)
- 한 일: 킥복싱 의상 kbx(반바지·끈 없는 브라·정강이, 글러브는 뺌, `tools/midori_kbx.py`·`tools/midori_kbx_shorts.py`) = 미도리 기본 옷(댄스·Room1009·카지노, 0.499~0.501 배포됨), 메이 머리 복제(`tools/midori_may_hair.py`), 얼굴 손질(사용자 선택 화장 C 65%·턱 C·귀 C: 눌린 귀 되살림, 사각턱 깎음, 옆머리 귀 뒤로, `tools/midori_face.py` — 한 번만 돌릴 것)
- **얼굴 손질(6a892f6)은 배포 안 함**: 사용자에게 "1 지금 배포 요청 / 2 모아서 나중에" 물었는데 답 없이 다음 요청으로 넘어감
- 못 한 요청: **"옷없는전신샷3장"**(CLAUDE.md "알몸 보기" 규칙대로 스크래치에서만, 정면·비스듬히·옆 3장). 확인 안 한 것: Room1009·카지노 화면의 얼굴, 실제 주소
- 교훈: 시작할 때 최신 main부터 합칠 것(옛 몸으로 작업해 사용자 지적 받음)

## 어려운 일 30 → "어려운 일 31" 인수인계 (2026-12-17 21:35)
- 브랜치 `claude/hard-26-handoff`. 30은 대화가 길어져 정리함. 말은 짧게, 크게 찍어 직접 본 것만 보고, 질문은 번호로
- **30이 끝낸 것**: 메이 흠 4가지(배포됨, caa1b35 main에 있음), 메이 가슴 KFE 게임 반영(db985c3 배포 요청함 → 실제 주소 확인 남음: cityarcade21.com/dance MAY → TIE-DYE·FLIGHT ATTENDANT·OFFICER·HOODIE)
- **하던 일(끝나지 않음) — 미도리 얼굴 옆**(미도리11 session_01CejgdD1FjmSTxoSjRfnk6S가 넘김, 그 브랜치 claude/sleepy-hopper-m7hfto c958985를 이 브랜치에 합쳐 둠. 이 세션은 이 브랜치에만 푸시): 사용자 "미도리 얼굴이 이상해진듯". ① 볼 옆·귀 앞이 판처럼 편평하고 경계가 보임 ② 관자놀이에 주황 두피 칠 비침 ③ 턱선 계단 ④ 왼쪽 눈꼬리 밑 짧은 금. 얼굴 생김(눈·코·입, 턱 C·귀 C·옆머리 귀 뒤로·화장 65%)은 유지. 끝나면 12각도 바둑판 2배 사진을 사용자에게 보내고, 이 브랜치(미도리11의 얼굴 손질+볼+옷 줄이기 포함)로 CA배포에 배포 요청(미도리11이 앞선 요청은 취소해 둠), 결과는 CHANGELOG·HANDOFF
  - 찍는 법(30이 만듦): 뿌리에서 `python3 -m http.server 8830 --bind 127.0.0.1` → `dance/_head.html?c=midori&file=midori_game.json&d=.42`(12각도, `&hide=hair`로 머리카락 끔) 를 1200×1020 배율 2로 찍음. 재료는 준비물 줄(mpfb2)
  - 30이 알아낸 것: 촘촘한 몸 점 자리는 mh2outfit.py가 "낮은 면 게임 몸(d7d4366) 세모 위의 점"으로 잡음(D=gp−base) → 얼굴 옆이 판. **낮은 면 몸에는 귀가 눌려 없어서**, 귀 자리(촘촘한 몸 base |x|>.5, (y−7.10,z−.44) 반지름 .5 안)의 점들이 통째로 옆얼굴 판이 됨. 그 위에 midori_face.py ear()가 |x|>.63 점만 귀 모양으로 바꿔 붙임 → 귀 뿌리(.5~.63)가 판으로 남음
  - 30이 해 본 것(안 넣음, 미도리 파일은 되돌림): `tools/midori_head_curve.py` — 낮은 면 꼭짓점에서만 이동을 재고 세모 안은 이동을 섞어 더함(꼭짓점 자리 그대로, 사이는 촘촘한 몸의 둥근 면), 귀 자리는 둘레 이동으로 메움, 눈 둘레·튄 점 제외, 미도리11의 head_smooth 옮김을 먼저 빼고 넣음(맞춤 확인: 못 맞춘 점 0). 결과: 이마·턱은 조금 둥글어졌지만 **귀 앞 볼에 밝은 판이 더 또렷해짐**(귀 자리 점이 촘촘한 몸 귀 모양대로 솟음). 즉 귀 자리 점은 "귀를 뺀 머리 옆면"이 필요함
  - 다음에 해 볼 것: (가) 귀 자리 점(we<1인 귀 뿌리)을 촘촘한 몸 모양이 아니라 둘레에서 매끈하게 이은 면(자리 자체를 둘레 점으로 메움: 위치 harmonic fill)으로 놓고, 그 위에 ear()를 다시 (나) 판이 밝게 보이는 것은 색일 수도 있음: midori_face.py makeup이 body.jpg의 네모 칸(x>740s, y 220~810s)만 65%로 섞어 칸 밖(귀·옆머리 uv)과 색 경계가 생김 → `&hide=hair`로 찍고 body.jpg에서 그 자리 uv를 확인 (다) 판 자리 법선(n)이 한 방향인지 확인. 같은 자세 전·후 사진을 꼭 나란히
- **사용자 답 기다리는 질문**: 1 배포 뒤 실제 주소 확인(메이·미도리 팔·키) 2 남은 작은 흠(승무원 셔츠 구멍, 후드 흰 줄, 물든 셔츠 매듭 끈, 구두 앞코 발가락) 3 전부 다 하기
- 준비물: 아래 29→30 인수인계의 준비물 줄 그대로(pip scipy, mpfb2·system assets)

## 어려운 일 30 진행 (2026-12-17 12:40)
- 세션: 어려운 일 30(session_01CejgdACCybgqgoXjv2s4br), 브랜치 `claude/hard-26-handoff`
- **메이 남은 흠 4가지 고침**(사용자 선택 1): 승무원 재킷 흰 점(tools/layer_under.py), 후드 모자 뒷머리(tools/under_hair.py), mh338 끈 뜸(tools/snug.py) — 셋 다 `tools/fit_other.py mayparker`에 연결. `chars/mayparker/may_game.json` 촘촘하게 다시 만듦: makehuman 폴더에서 `bash mayparker/make_may.sh <재료> <출력> MAY` → `HEADY=7.9 COVERS=cloth,shoes NORMAL_MESHES=body,cloth KEEP_MORPH=1 TARGET='{"body":9000,"cloth":9000,"eyes":200,"brows":120,"lashes":200,"shoes":674,"hair":2412,"glasses":500,"earrings":260}' python3 decimate.py <출력>/king.json <출력>/tmp_game.json` → `python3 textures_game.py <출력>/tmp_game.json <출력>/game/` → hero_game.json을 may_game.json으로(그림 파일은 그대로)
- 남은 작은 흠: 재킷 배지 위 작은 점 몇 개, 후드 뒷머리 틈 흰 줄 하나, 물든 셔츠 허리 매듭 끈이 떠 보임(전부터), 승무원 옷 구두 앞코에 발가락 비침(전부터, 확인 필요)
- 메이 흠 4가지는 배포 요청함(caa1b35, 사용자 선택 1). **메이 가슴 KFE 게임 반영**(가슴 스킬 3 session_01CejgdBZg5PEEiNazf57Y8J가 넘김, looks MAY·MAY_BARE): 맨몸·옷 19벌·물든 셔츠 다시 만들고 배포 요청함. 새 몸을 넣으면 위 준비물 줄의 순서(맨몸 → fit_other 19벌 → may_game) 그대로. 재킷·장교복 셔츠 뚫림은 fit_other가 layer_under로 처리
- 남은 것: 실제 주소에서 메이(재킷·후드·물든 셔츠·새 가슴)와 미도리 팔·키 확인, 승무원 셔츠 위쪽 작은 구멍

## 어려운 일 29 → "어려운 일 30" 인수인계 (2026-12-17 11:35)
- 브랜치 `claude/hard-26-handoff`(f3df522 뒤 인수인계 커밋까지 푸시). 사용자가 "어려운일30"이라고 해서 옮김. 말은 짧게, 크게 찍어 직접 본 것만 보고, 질문은 번호로
- **29가 끝낸 것**: ① 미도리 키 94%·댄스 짧은 치마 톱니(0.493에 반영됨) ② 미도리 팔 길이 92%(커밋 6cbd627 배포 요청함 → **실제 주소 확인 남음**: `git fetch origin main` 뒤 cityarcade21.com/dance 미도리 두 팔 위 자세, Room1009 `?char=midori`, 카지노 `?special=midori`) ③ 메이파커 팔(촘촘한 몸 + fit_other.py prepose + 옷 19벌, 댄스 DENSE 치마 처리) — 아래 '29 진행' 참고
- **메이는 배포 요청 안 함**: 메이 브랜치(claude/cool-cray-tt6nl8 ac040da)를 이 브랜치에 합쳤고 메이는 아직 main에 없음. 이 브랜치를 배포 요청하면 메이 댄스 연결까지 올라가므로 사용자 답을 받은 뒤에만
- **사용자 답 기다리는 질문**(30이 다시 번호로 물을 것, 마지막에 전부 다 하기): 1 메이 남은 흠 4가지(승무원 재킷 가슴 흰 점, 후드 모자가 뒷머리 뚫음, mh338 팬티 앞 옆 끈 톱니, may_game.json 물든 셔츠 한 벌 모델이 아직 옛 몸) 2 (취소됨) 3 메이 지금 상태로 배포 요청 4 메이 배포 안 하고 메이4가 가져가게만 5 미도리 팔·키 실제 주소 확인
- **취소됨(2026-12-17 12:25, 룸1009호13이 취소: 사용자가 "가슴은 말고 셔츠가 보이게"로 바꿔 셔츠를 벌리지 않게 됨. 하지 않음)** 넘겨받은 새 일(룸1009호13 session_01CejgdCMyuNr7LkPLD6vECY, 브랜치 claude/great-davinci-okohbx)**: Room1009 가슴 모션에서 재킷·셔츠 앞자락을 벌리면(room1009/index.html GEST.boob, COPN.jk·sh, tools/room1009/cloth_open.js) 케이는 K.bodyFull로 옷 밑 몸이 보이는데 베스(chars/bess/suit_game.json)·세리나(chars/ember/officer_game.json)·미도리(chars/midori/suit_game.json·kal·officer·brasuit) 한 벌 모델은 옷 밑 몸 면이 잘려 있어 안쪽이 검게 빔. 바라는 것: 벌어진 만큼 몸이 보이게. 확인: 서버 8811 → /room1009/?dbg&room=music&char=bess&fit=suit&kind=word&g=boob (세리나 char=serena&fit=officer, 미도리 char=midori&fit=msuit), 벌림 시험값 window.JKM. 28 덧붙임: 미도리 한 벌 모델은 tools/midori_onepiece.py가 hide된 몸 면을 빼고 만듦 → 빼지 않은 면을 따로 실으면 됨(만든 뒤 `tools/arm_len.py` 0.92 꼭). 베스·세리나는 만드는 도구부터 확인. 끝나면 배포 요청, 결과는 CHANGELOG·HANDOFF
- 그 밖에 남은 것: Room1009 미도리 머리카락이 가까이서 반투명 판처럼 보임, 승무원 치마 앞 무릎 V(케이도 같음, 안 고침), 미도리 가슴 G(촘촘한 몸 위에, 끝에 arm_len 0.92)·베스 D·세리나 D·K 비키니 컵
- 준비물(스크래치는 새 세션에 없음): pip scipy, fonts-noto-cjk, 재료 `files.makehumancommunity.org/plugins/mpfb2-latest.zip`·`…/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip`(<재료>/mpfb, <재료>/sys로 풂). 메이 촘촘한 몸: makehuman 폴더에서 `bash mayparker/make_may.sh <재료> <출력> MAY_BARE` → `COVERS=none KEEP_MORPH=1 TARGET='{"body":26000,"eyes":200,"brows":120,"lashes":200,"hair":2412,"glasses":500,"earrings":260}' python3 decimate.py <출력>/king.json <출력>/tmp_game.json` → `python3 textures_game.py <출력>/tmp_game.json <출력>/game/` → 몸 tex를 bodybare.jpg로 바꿔 chars/mayparker/maybare_game.json → 저장소 뿌리에서 `python3 tools/fit_other.py mayparker bikiniwide cocktail hoodie kal longtee 1239 138 140 26 27 294 295 338 3440 3453 674 officer turtleneck tee`
- 찍는 법: 저장소 뿌리 `python3 -m http.server 8830 --bind 127.0.0.1`(끝나면 끄기), `dance/index.html?t=0.1&c=<kay|midori|mayparker>&fit=<id>` → `__ready` 뒤 `await dance(c,{speed:1.53,bounce:.55,sway:.82,drop:.92,twist:.78,flow:.26,hands:'up2'|'head'|'hip'},fit객체);stopMusic();#turn 클릭;for 60번{last=0;frame(40)}`. fit객체는 케이 `KAYFITS.find`, 나머지 `GIRLS[c].fits.find`. 옛 파일과 비교는 page.route로 바꿔치기

## 어려운 일 29 진행(2026-12-17 11:00)
- 미도리 키 94%(사용자 선택 C, 그때 값. 지금은 배율 없이 모델 169cm). 댄스 짧은 치마 허벅지 톱니·다리 사이 살 조각 고침(dance.js, 미도리만). 배포 요청 보냄(CA배포) → 실제 주소 확인 남음
- 미도리 팔 길이 92%(사용자 선택 C): `tools/arm_len.py`로 몸·한 벌 모델·옷 36개에 구움(파일에 armK). **새 옷·새 몸을 미도리에 넣으면 arm_len.py 0.92를 한 번 돌릴 것**(뼈 기준은 줄이기 전 몸 = 커밋 b757243의 midori_game.json)
- **메이파커 팔 고침**(메이 브랜치 ac040da를 이 브랜치에 합침): 촘촘한 몸(maybare_game.json 25,542면) + fit_other.py 뼈 기준 자세 맞춤(prepose) + 옷 19벌 다시. 메이는 아직 main에 없음 → **이 브랜치를 배포 요청하면 메이 댄스 연결까지 같이 올라감**(사용자에게 번호로 물을 것). 메이4는 "어려운 일 패치 받아줘"로 가져가면 됨. 남은 흠은 CHANGELOG 마지막 줄
- 안 한 것: 카지노에서 미도리 크기 눈으로 확인, Room1009 미도리 머리카락 반투명 판, 메이파커 팔, 가슴 G·D·D, K 비키니 컵

## 어려운 일 28 → "어려운 일 29" 인수인계 (2026-12-17 10:10)
- 브랜치 `claude/hard-26-handoff`. **미도리 팔·옷 깨짐의 근본 원인을 찾아 고침**: 게임 몸이 온몸 5,600면(위팔 한쪽 146면)이었음 → MakeHuman 원래 촘촘한 몸(26,756면) + 원래 뼈 무게로 바꿈(`tools/midori_fit/hi_body.py`, 머리말에 방법). 사용자 확인: "촘촘한 몸이 해결방법인 듯"
- 바뀐 것: `chars/midori/midori_game.json`(댄스), 한 벌 모델 5개(`midori_onepiece.py` 다시), 옷 hide를 새 면 번호로(`tools/midori_fit/remap_hide.py`). `under_game.json`은 아직 옛 몸(안 바꿈)
- **배포 요청 보냄**(CA배포, 커밋 234cda4, main 0.487 합침). 사용자 "확인하거나 보여주지 않아도 됩니다 바로 배포 요청". **실제 주소 반영은 확인 안 함** → 29가 `git fetch origin main` 뒤 실제 주소에서 미도리 댄스·Room1009(`?char=midori`)·카지노(`?special=midori`)를 직접 볼 것. 케이 옷 27모양을 입힌 화면도 사진으로 확인 안 했음(k1.png 한 장만 찍힘)
- 재발 방지: CLAUDE.md "인물 몸은 촘촘한 면으로…" 규칙, `tools/body_density_check.py`(옛 몸 '부족', 새 몸 '충분'), 맨몸 비교 `tools/midori_fit/bare_cmp.js`
- 자료실 옷: 옷 쪽 원인 두 가지도 고침 — 옷 밑 몸 면 숨김(`tools/midori_fit/cover_hide.py`), 뼈 무게를 mhclo 묶음 + MakeHuman 원래 무게로(`cloth_lib/mh2outfit.py` WREF 기본 켬). 촘촘한 몸에 20벌(151 179 1327 1328 1355 1844 2701 2889 2977 3228 3606 1705 1940 2802 2879 2974 581 675 1640 2884)을 맞춰 두 팔 든 자세로 봄: 소매·어깨 매끈, 선 자세 뚫림 0%대. 흠: 2879·2974 검정 덩어리, 2884 그림 깨짐, 581 옆 조각, 675 옆구리 조각. **게임 목록에는 안 넣음, 바둑판도 안 보냄**(사용자가 "전처럼 케이 옷 전부 입히기"로 바꿈). 만드는 법은 27 인수인계 1~4 + cover_hide
- 사용자가 고른 것 없음(다음에 번호로 물을 것): 촘촘한 몸에 남은 흠(머리 손 자세 팔꿈치 끝 뾰족, 허리 손 옆모습 아래팔 꼬임), 면 수 중간(약 1만 1천) 후보, 자료실 옷 넣기
- **메이파커 팔 깨짐**(27이 전달, 메이4 session_01CejgdDShBwrd9wA4LrGUV2, 브랜치 claude/cool-cray-tt6nl8 ac040da): 같은 원인일 수 있음 → 먼저 `python3 tools/body_density_check.py chars/mayparker/maybare_game.json`과 맨몸 비교 사진. 순서는 사용자에게 번호로
- 남은 넘겨받은 일: 미도리 가슴 G(촘촘한 몸 위에 다시), 베스 가슴 D, 세리나 가슴 D, K 비키니 컵, K 가슴 F 실제 주소 확인
- main에서 mh132·mh133(분홍 팬티)이 지워져 미도리 쪽도 지움

## 어려운 일 27 → "어려운 일 28" 인수인계 (2026-12-17 09:30)
- 브랜치 `claude/hard-26-handoff`. 사용자가 크게 불만("어제부터 엄청난 업무 방해", "확인 안 하고 대충"). **작은 사진으로 넘기지 말고, 크게 찍어 직접 본 뒤 통과한 것만 보여 줄 것. 묻지 말고 진행. 말은 짧게**
- **미도리 팔 원인 = 골격**(확인 끝): make_base_p.sh가 케이 뼈를 붙였고 midori_bones.py(살 무게로 어림)가 어깨·쇄골을 좌우 다르게·낮게 잡음. 살·무게는 MakeHuman 원본과 같음. **고침**: `tools/midori_rig.py`(미도리 몸 값 fix_b162로 다시 계산한 `tools/characters/makehuman/midori/rig_fix_b162.json`, 머리만 목 +0.3) → midori_game.json·under_game.json·한 벌 모델 5개. 계산법 = `tools/midori_fit/midori_targets.json`(hero_v2 + fix_b162 targets, parts 없음)으로 build.py → `tools/midori_fit/rig_from_base.py <mpfb/data> <out> <저장.json>` ×0.913
- **팔 굵기·팔꿈치 손본 것은 전부 되돌림**(사용자: 팔 들면 뭉개짐, 안 들면 조금 굵음). midori_arm_thick.py·midori_elbow.py·midori_arm_cloth.py·hem_join.py는 쓰지 말 것. 지금 몸 = 원래 살 + 새 골격
- 구두 속 발가락 뚫림 고침: `tools/midori_foot_hide.py`(구두 있는 옷 hide에 발 앞쪽 면 추가, outfits 전부 적용)
- **사용자 지시(지금 할 일)**: "옷이 안 맞으면 억지로 입히지 말고 맞는 옷 찾기" → "**팔 든 상태로 20벌씩 입혀서 안 깨지는 옷 찾기**". 케이 옷 옮긴 것 말고 자료실 옷(cloth_lib/README.md, CC0 211벌)을 미도리에 직접 맞춤:
  1. 재료: scipy, fonts-noto-cjk, mpfb(`curl files.makehumancommunity.org/plugins/mpfb2-latest.zip`), assets.json(`www.makehumancommunity.org/sites/default/files/assets.json`)에서 옷 nid의 files(obj·mhclo·mhmat·diffuse)를 `<작업>/cloth/<번호>/`에 받음(한 줄씩 쉬며, 429 주의. 줄 형식은 cloth_lib/dlc.sh)
  2. 맞추기: `cd tools/characters/makehuman/cloth_lib && python3 -I mh2outfit.py <mpfb/data> <저장소>/tools/midori_fit/midori_targets.json <저장소>/chars/midori/midori_game.json <작업>/cloth <작업>/fit <번호…>` → `<번호>.json`, `mh<번호>.jpg`
  3. 입혀 보기(커밋하지 않는 임시): `<번호>.json`을 `chars/midori/outfits/mh<번호>.json`, 그림을 `chars/kay/outfits/mh<번호>.jpg`로 복사, 구두는 cocktail.json의 heels 메시와 noBase·heel·base 키를 옮기고 midori_foot_hide.py
  4. 찍기: 서버 8830, `COLS=4 node tools/midori_fit/shot.js <png> up2,head mh<번호> …`(크게, 앞뒤). 숫자 점검 `python3 tools/fit_check.py chars/midori/midori_game.json <옷.json>`(선 자세 뚫림)
  5. 20벌 한 장 바둑판(칸 위에 번호·이름, 파일 이름에 한국 시간)으로 보내고, 클로드가 먼저 크게 봐서 깨진 것(살 뚫림·구멍·밑단 톱니)을 표시. 통과한 옷만 남김
- 해 본 4벌: 시프트 드레스 1724(팔·어깨 깨끗, 무릎 굽히면 밑단 V로 갈라짐 — dance.js skirt()는 무릎 위 종아리 무게 때문에 건너뜀, 종아리 무게를 허벅지로 옮겨도 그대로 → 버림), 홀터 1853(옆구리 구멍), 미니 141(앞 살 뚫림), 키홀 1613(밑단 갈라짐). **몸에 붙는 무릎 길이 치마는 춤 자세(무릎 굽힘)에서 갈라지니 짧은 치마·바지·상의 종류부터**
- 케이 옷 옮긴 것(새 골격): 승무원복 kal은 팔·소매 괜찮고 뒤 치마 엉덩이에 살 점이 조금 비침. 목폴라·후드는 두 팔 위에서 소매에 뾰족한 조각. 실제 사이트(0.486)는 아직 옛 골격 — **배포 요청 안 함**. 새 골격만이라도 먼저 올릴지는 사용자에게 번호로 물을 것(Room1009·카지노 확인 뒤)
- 재발 방지: CLAUDE.md 새 규칙(새 인물 뼈는 그 몸 값으로), `tools/bone_check.py`
- 남은 넘겨받은 일(미도리 옷이 끝난 뒤, 순서는 번호로): 미도리 가슴 G, 베스 가슴 D, 세리나 가슴 D, K 비키니 컵, K 가슴 F 실제 주소 확인(d9adda30)

## 어려운 일 26 → "어려운 일 27" 인수인계 (2026-12-17)
- 브랜치 `claude/hard-26-handoff`(a6d9b899까지 푸시). 한 일: CLAUDE.md 어려운 일 세션 주소 26, **K 가슴 F 반영**(Room1009 몸·옷 39벌 ?v=hi17, 게임 K hero_game·outfits 33개) → d9adda30 배포 요청함(CA배포). 실제 주소 확인은 아직. 방법·도구는 CHANGELOG "어려운 일 26: K 가슴 F" 줄(bust_subdiv 4번째 인자, bust_outfit_move PUSHVIS·DRAPE·납작 pos, layer_keep.py, bust_game_outfit_move.py)
- 메이파커 셔츠는 25가 끝냄(cf92bd72)
- **미도리 팔**(사용자 "미도리 팔 안 고쳐졌다", 댄스에서 팔 들면 위팔 꺼지고 팔꿈치 뾰족): 25 분석 = 뼈·무게 펴기·UV 무게 옮김은 원인 아님, 위팔·어깨 살이 가늚. 26이 tools/midori_arm_thick.py(위팔 무게 × 축에서 바깥으로 K배, 팔꿈치 쪽 EL배로 줄임)로 후보 A 0·B .25·C .45·D .7 시안 → **사용자 선택 D(K=0.7) + 팔꿈치 뾰족함도 같이 고치기(후보 사진 먼저)**. 할 일: 팔꿈치 둘레 고르게(무게 펴기 또는 모양) 후보 3~4개 사진 → 고르면 midori_game.json 몸 + 소매 있는 옷(chars/midori/outfits/*.json, 한 벌 모델 *_game.json)에 같은 K로 적용 → tools/midori_cloth_smooth.py → tools/midori_onepiece.py 다시 → 댄스·Room1009·카지노 확인
- 찍는 법: 저장소 루트에서 http.server 8830, 스크래치 dshot.js 방식 = dance/index.html?t=0.1&c=midori&fit=cocktail_01 → __ready 뒤 evaluate에서 `await dance('midori',{speed:1.53,bounce:.55,sway:.82,drop:.92,twist:.78,flow:.26,hands:'head'|'up2'},GIRLS.midori.fits.find(o=>o.id==='cocktail_01'));stopMusic();#turn 클릭;for 60번 {last=0;frame(40)}` → clip {x:60,y:40,w:270,h:330}. 후보 파일은 page.route로 chars/midori/midori_game.json 바꿔치기
- 남은 넘겨받은 일(순서는 사용자에게 번호로): ① 미도리 가슴 G(midori/settings/bust_G.json, README '확정 모델 새 순서', bust_mix 65% 빼고, 옷 다시 만든 뒤 midori_cloth_smooth·midori_onepiece 꼭) — 팔과 같이 하면 한 번에 ② 베스 가슴 D(outfits/bess_bust_D.json, kmorph_nn.py, 가슴 스킬 2 b841a96a) ③ 세리나 가슴 D(ember/looks/bust_D.json, EM_BODY=… make_ember.sh) ④ K 비키니 컵이 꼭지 모양을 살짝 따름(poke_fix.py 시험했으나 안 됨, 컵 모양 자체를 펴야 함) ⑤ 미도리 다른 옷 춤 자세 점검
- 준비물: pip scipy, MPFB2 재료(files.makehumancommunity.org/plugins/mpfb2-latest.zip), 한글 글꼴(apt-get update 후 fonts-noto-cjk)
## 룸1009호12 → 룸1009호13 (2026-12-17)
- 브랜치 claude/great-davinci-okohbx. 룸1009호12가 한 일(docs/room1009.md "어깨털기·가슴 모션" 줄, CHANGELOG "룸1009호12" 줄들): Room1009 어깨털기(GEST.shim)·가슴 모션(GEST.boob, 케이·베스·세리나, 첫 인사·대사 20%·춤 무작위), 케이 춤 6가지 무작위, 세리나 코트 벌리기(coat_open.js), 케이 가운·잠옷 벌리기(cloth_open.js, MAX 67.5°, 손이 자락 끝을 따라감 BHO .13). 배포 요청은 CA배포 세션에 보냄(마지막 커밋 번호는 그 요청 참고). 미도리는 아직 안 넣음
- 남은 일(사용자 요청, 이 순서로): ① 가슴 모션 대사를 인물(케이·베스·세리나) 성격에 맞게 여러 줄로(world 스킬로 docs/WORLD.md 먼저 읽기, 지금은 세 사람 모두 "Were you just looking at my boobs? My boobs aren't small." 한 줄, BOOB.t·BOOB.v, 목소리는 tools/voice/*_lines.py와 같은 목소리·빠르기, voice-check 스킬로 발음 확인) ② 크롭티 잡아 끌어올려 가슴 보여 주기 후보 A~D(케이 tee 모양, cloth_open.js 방식 응용) ③ 뒤돌아 DROP 내리고 엉덩이 내밀어 보여 주기 후보 A~D(엉덩이춤 hipdance3_shake.js 뒤돌기·DROP 참고). 후보는 한 장에 A~D, 영상은 소리 포함
- 시험 도구(스크래치, 새 세션엔 없음): 녹화는 tools/room1009/record_video.js "outfit=robe_01&kind=word&g=boob". 손 자리 재기는 BHO·BCR·COPEN 시험값(room1009/index.html GEST.boob 주석)

## 가슴 스킬 3 → "가슴 스킬 4" 인수인계 (2026-12-17)
- 브랜치 claude/practical-brahmagupta-bjxhtl. 한 것: ① 메이 가슴 KFE 확정(K F 모양 컵 .85, looks MAY·MAY_BARE, mayparker/README 18차) → 게임 반영은 어려운 일 30에 넘김(30이 db985c3로 배포 요청함) ② 베스 가슴 36.2인치 모은 물방울 확정(outfits/bess38/README 마지막 줄, tools/bess_bust_fit.py) → 게임 반영은 어려운 일 31(session_01CejgdETvt6ANDbj9VtDbwF)에 넘김, git fetch로 확인
- 주의: 베스는 0.508에서 다른 세션이 36-26-22-34인치로 바꿨음. 베스 후보는 옛 몸이 아니라 지금 게임 몸(chars/bess/outfits/mh138.json skin + hero_game 머리)을 바탕으로. 둘레는 bess_size_fit.py의 meas(단면 볼록 껍질, |x|<1.6)로 잰다
- 다음: 사용자 지시 대기(마지막 "대기"). 남은 후보: 세리나 모은 물방울, 네이비스·블랙레이·케이트·제이미
- 재료 준비: makehuman 재료(mpfb2-latest.zip, system assets)를 스크래치에 받고 pip scipy, fonts-noto-cjk. 찍기는 witch/shots_bust.json 뒤 3장(ty 1.3, d 2.1)

## 가슴 스킬 2 → "가슴 스킬 3" 인수인계 (2026-12-17)
- 브랜치 claude/practical-brahmagupta-bjxhtl. 한 것: 베스·세리나·딥다크·픽시를 K F 방식(MakeHuman 가슴 조절값)으로 후보 시안. 사용자 선택 베스 D(`outfits/bess_bust_D.json`)·세리나 D(`ember/looks/bust_D.json`) → 게임 반영은 어려운 일 25에 넘김(지금 담당은 어려운 일 26, git fetch로 결과 확인). 딥다크(`witch/bust_cands_kf.json`)·픽시(`pixie/bust_cands_kf.json`)는 사용자가 보류. 배포 요청 보냄(도구·문서만, 커밋 56354b67)
- 다음: 사용자 지시 대기(마지막 "대기"). 남은 인물 후보: 네이비스·블랙레이·케이트·제이미
- 재현법: 재료는 make_all.sh/README 1번대로 받음(MPFB2·기본 재료·머리 h1677/h2477/h2667). 베스 = K 옛 몸(git show 021ffd4c:room1009/outfits/base.json)+face_morph→hair_swap→face_oval(bust_adj 뺌)+`outfits/kmorph_nn.py`. 세리나·딥다크·픽시 = 몸 설정의 breast/* 값을 바꿔 다시 조립(make_ember.sh·make_witch.sh 앞부분, 픽시는 cfg_v33 build→rig→expr→mannequin). 딥다크 맨몸 사진은 body tex를 skin_base.jpg로. 찍기: witch/shots_bust.json 뒤 3장(ty 1.3, d 2.1, 픽시는 ty 1.5 d 2.3), 줄=후보 바둑판

## 가슴 스킬 수정 → "가슴 스킬 2" 인수인계 (2026-12-17)
- 한 것: 가슴 스킬에 성형외과 이상형 기준(`.claude/skills/bust-shape/ideal.md`, 점검표 8가지)과 'MakeHuman 가슴 조절값' 방법을 넣음. 브랜치 claude/practical-brahmagupta-bjxhtl
- 사용자 선택: **K = F**(`tools/characters/makehuman/outfits/k_bust_F.json`, `kmorph.py`로 옛 몸 021ffd4c판 room1009/outfits/base.json에 얹음), **미도리 = G**(`midori/settings/bust_G.json`, fix_b162 + 가슴 조절값, bust_mix 65% 대신). 둘 다 몸·옷·게임 모델 반영과 배포는 '어려운 일 25'에 넘김(여러 도시 영향). 메이 후보(B 권장)는 사용자 답 없음
- 다음(가슴 스킬 2): 어려운 일 25 결과를 git fetch로 확인(완료 메시지는 오지 않음). 사용자 말대로 다른 인물(베스·세리나·네이비스·딥다크·블랙레이·케이트·제이미 등, 어린 인물 제외)도 점검표로 차례로 확인
- 사용자 요청(2026-12-17 가슴 스킬 2): 베스·세리나 다음에 픽시·딥다크도 같은 방식(MakeHuman 가슴 조절값, K F와 같은 값·같은 순서)으로 후보 시안. 픽시는 어린 인물이라 마네킹으로
- 사용자 선택: 베스 D·세리나 D(게임 반영은 어려운 일 25에 넘김). 딥다크·픽시 후보(A 지금/B K F/C·D 크기 단계)는 사용자가 둘 다 보류(2026-12-17)
- 시안 만드는 법: 스킬 SKILL.md '가장 잘 되는 방법' 항목. 맨몸 사진은 스크래치에서만

## 댄스게임13 → "댄스게임14" 인수인계 (2026-12-17)
- 브랜치 `claude/sweet-cerf-ya05l9`. 한 일(CHANGELOG "댄스게임13" 줄들, 전부 배포됨 0.486~0.505): VINTAGE DRESS(mh2762) 댄스에서만 뺌(dance/index.html NODANCE) / PINK PANTY(mh132)·PINK PANTY II(mh133)·UNDERWEAR(mh23) 모든 게임에서 삭제(네 인물 dance_list, room1009/outfits/list.json·mh/list.json, 파일까지. 미도리 under_game의 mh23 층은 기본 몸이라 그대로) / 고르기 화면 미도리 구두 기본 kal_heels 고정(지금 기본 옷은 미도리10이 킥복싱 kbx로 바꿈) / 메이 뺐다가 다시 넣음 / 고르기 화면 RANDOM 버튼(ORDER에서 인물 무작위, 옷·춤은 원래 무작위)
- 옷 지우는 법: "댄스에서만"은 NODANCE에 shape 추가, "모든 게임"은 위 목록 항목 + chars/<인물>/outfits/<id>.* + room1009/outfits/mh/<번호>.json·mh<번호>.* 삭제. room1009/outfits/list.json도 꼭 볼 것(13에서 한 번 빠뜨림)
- 구두 파일 이름과 실제 색이 다름: kal_heels=베이지, black=빨강, red=흰색, nude=검정
- 남은 보기(사용자 안 고름): 메이 카지노 손님 — 목소리 후보 A af_heart / B af_nova / C af_aoede / D af_heart+af_nicole 반반(속도 .92/.92/.92/.9, 스크래치에서 보냄, 아직 선택 없음). 고르면 casino/index.html SPECIAL에 MAY 대사 + CAST_IDS·GUEST_ONLY + kay.js ONE(모델 chars/mayparker/may_game.json) + tools/voice/casino_special.py VX로 목소리. Kokoro 모델은 github thewh1teagle/kokoro-onnx 릴리스에서 받음
- 사용자가 물어본 것: Suno 등으로 만든 mp3 → 게임 음악 목록에 넣기(지금 곡은 index.html SONGS 코드 곡)
- 로컬 백업 브랜치 backup/local-be90374(옛 케이 표정 자료실 커밋, 원격엔 없음, 컨테이너와 함께 사라짐)

## 댄스게임12 → "댄스게임13" 인수인계 (2026-12-17)
- 브랜치 `claude/sweet-cerf-ya05l9`. 한 일(CHANGELOG "댄스게임12" 줄들): 어깨 털기 골반 반동 rc A~D 무작위(dance/moves.js shimmy), 어깨 털기 팔 벌림 op 0~1 무작위, 어깨 털기 D(손 허리 옆) 뺌(B만), 무작위 춤에서 골반 돌리기 뺌(엉덩이 춤·어깨 털기 반반), 미도리 브랜치(midori-game-hard25) 합침 + 고르기 화면 미도리 = 케이·세리나 사이 뒷줄(Z -6), 옷 에메랄드 칵테일 cocktail_01(?m0=로 시험)
- 마지막 배포 요청: c1b5c92d(CA배포, 모아서). 실제 주소 반영 확인 아직 → 댄스게임13이 https://cityarcade21.com/dance/ 열어 확인
- 시험 쿼리: ?move=shimmy|circle &form=B|D &rc=1~3.4 &op=0~1 &m0=옷id. 후보 비교 dance/moves_cand.html?k=shimmy&rc=…|op=…&form=B&rcn=이름|…
- (끝남) 미도리 고르기 화면 구두 = 기본 kal_heels 고정(댄스게임13)
- 사용자가 물어본 것: 댄스 음악을 다른 AI(Suno 등)로 작곡해 오려 함 → mp3 받으면 게임 음악 목록에 넣기(지금 곡들은 index.html SONGS에 코드로 만든 곡)

## 댄스게임11 → "댄스게임12" 인수인계 (2026-12-16)
- 브랜치 `claude/sweet-cerf-ya05l9`. 한 일(CHANGELOG "댄스게임11"): 댄스 표정 5개 삭제(남은 케이 2·베스 14·세리나 6), 배경음악 24곡 추가(48곡 무작위). 커밋 30b791e까지 배포 요청 보냄(CA배포, 모아서 올리기) → 실제 주소 반영 확인 아직
- 표정·의상 전체 번호 바둑판 사진 도구: 스크래치에 만든 `_sheet.html`(dance/에 두고 열기)·`shot.js` 방식 = 표정 1~27, 의상 28~111(케이 48·베스 18·세리나 18)로 보냈음. 사용자가 의상 번호로 빼라고 할 수 있음
- 새 세션 "새로운춤웨이브1"(session_01CejgdDvHP9BQc7Rp4LLv2V)이 새 춤 웨이브를 맡음
- **댄스게임12가 할 일**: 사용자 "어깨털기할 때 반동 때문에 엉덩이도 좀 흔들려야 되는데" → 어깨털기 동작(hips.js·dance/index.html에서 찾기)에 반동으로 골반·엉덩이가 같이 흔들리게. 3~4개 후보(세기 차이)를 소리 넣은 짧은 영상으로 나란히 보여 주고 고르게

## 새 세션: "새로운춤웨이브1" (2026-12-16, session_01CejgdDvHP9BQc7Rp4LLv2V)
- 댄스게임11이 사용자 요청으로 만듦. 맡은 일: 댄스게임에 새 춤 "웨이브" 더하기. 시작 브랜치 `claude/sweet-cerf-ya05l9`(9a92573)

## 댄스게임10 → "댄스게임11" 인수인계 (2026-12-16)
- 브랜치 `claude/sweet-cerf-ya05l9`. 0.469로 모두 배포됨, 실제 주소 반영 확인함(댄스게임10)
- 한 일(CHANGELOG "댄스게임10" 줄들): 세리나 자료실 옷 17벌 얼굴·바지 깨짐(hide 번호가 얼굴 면 옮기기 전 번호) 고침, 음악을 1.5초 앞까지만 조금씩 만들기(휴대폰 소리 밀림), 고르기 화면부터 음악, 케이·베스 눈썹·웃음 = 세리나와 같게(B), PLUGSUIT 댄스에서 뺌(NODANCE), 후드 머리 구멍(hoodHair), 칵테일 실버 스팽글 모든 게임 삭제, 앞뒤 돌기 모션 A·D·E·H 무작위(?turn=A~D+배수로 하나만)
- 케이 WIND SKIRT 뒷모습은 원래 자료 모양이라 그대로 둠(사용자 선택)
- 도구: `dance/_face.html`에 `fit=<dance_list id>` 추가. 소리 넣은 영상 = 스크래치 방식(OfflineAudioContext에 currentTime 속임수로 music() 전부 만들고 WAV → ffmpeg), 표정 점검 영상은 window.setCam을 얼굴 가까이로 바꿔 찍음(cam = 머리뼈 +.02h, 거리 .75h, 보는 곳 -.06h)
- 마지막: 사용자 "케이 표정 3개 삭제"(사진 3장) → 사진과 표정을 맞대어 A15 우와·B01 포즈 짓기·I 애교를 뺌(남은 B05·B11·B17). 다른 표정이었다면 되돌릴 것. 배포 요청 보냄
- 사용자에게 휴대폰에서 음악이 들리는지 아직 답을 못 들음

## 댄스게임9 → "댄스게임10" 인수인계 (2026-12-16)
- 브랜치 `claude/sweet-cerf-ya05l9` @ e2b7e08(main 합침). 댄스게임8의 배포 요청은 0.464로 반영됨
- 한 일: 사용자 "음악이 안 나오는 것 같다" → 실제 주소 크롬에서는 정상(곡 재생·소리 남). 아이폰 무음 스위치·앱 복귀 때 멈춤을 막음(dance/index.html audio(): audioSession playback + 소리 없는 audio 태그 + 복귀·터치 때 다시 켬). 시험: 스크래치 mus.js처럼 AudioNode.connect에 분석기를 붙여 소리 크기 확인
- 0.466으로 배포됨, 실제 주소 반영 확인함(댄스게임9). 아이폰에서 직접 들어 보지는 못함 — 사용자에게 휴대폰에서 들리는지 물어볼 것
- 사용자가 고르지 않은 것(댄스게임8에서 넘어옴): 세리나 표정을 실제 춤 화면에서 확인, 케이·베스 눈썹·웃음 올림, 케이 WIND SKIRT 뒷모습, 소리 넣은 점검 영상
- 사용자에게 짧게 인사하고, 배포 반영 확인과 다음 할 일을 번호 보기(마지막 "전부 다 하기")로 물어 시작

## 댄스게임8 → "댄스게임9" 인수인계 (2026-12-15)
- 브랜치 `claude/sweet-cerf-ya05l9` @ a54a434a(main 합침). CA배포 세션에 배포 요청함(케이 표정·베스 11개·세리나 안어색·세리나 6개). 반영은 `git fetch origin main` 후 CHANGELOG·실제 주소로 확인, 확인 뒤에만 완료라고 말하기
- 한 일(CHANGELOG "댄스게임8" 줄들): 베스 XP에 자료실 11개(기존 E·D·G·I·J 둠), 세리나 XP에 자료실 6개(16 23 26 27 38 39, C·I 둠). 세리나: 비키니 몸 눈꺼풀 점 빠짐 → 제복 몸 얼굴 면 옮김(`tools/characters/makehuman/head_swap.py <받을> <줄> 7.0`, 열린 모서리 전후 같음), 입속 sRGB(FXN), 표정 법선 `dance/facenorm.js`(이음매 점 묶고 쉬는 얼굴과 차이만), 눈썹 A(BROW lift .02·안쪽 올림 1배·나머지 2배 — B는 울상이었음), 웃음 올림 C(`FaceNorm.addSmile` .55·.2, 입꼬리 당김 1.5배+기본 .12). 모두 dance/index.html BROW·FXN, 세리나만
- 시안: `dance/_face.html?c=ember&file=bikini_game.json&km=1&srgb=1&nm=1&lift=.02&bm=2&bmi=1&smile=.55,.2,1.5,.12&fy=0&fd=.36&L=...`(L=[[이름표,이름,값]], 값은 face_mh 값에 입 1.2배). 바둑판은 7칸, 칸 위에 번호·이름(CLAUDE.md 새 규칙)
- 사용자가 고르지 않은 것: 케이 WIND SKIRT 뒷모습, 소리 넣은 점검 영상, 케이·베스에도 눈썹·웃음 올림 적용할지, 세리나 표정이 실제 춤 화면에서 어떤지(시안 페이지로만 봄)
- 사용자에게 짧게 인사하고, 배포 반영 확인과 다음 할 일을 번호 보기(마지막 "전부 다 하기")로 물어 시작

## 댄스게임7 → "댄스게임8" 인수인계 (2026-12-15)
- 브랜치 `claude/sweet-cerf-ya05l9`. 댄스게임7이 한 일(CHANGELOG "댄스게임7" 줄들): 댄스 손 네 가지 안어색(허리손 IK로 허리 옆·베스 K.hipK 1.15, 머리손 hx .13·베스 K.hd, UP 안 든 손 허리손·손가락 UPCU 20도, BOTH UP UP2A [.25,.65,.15]) → 0.462 배포·실제 주소 확인함. 주의: `tools/dance_sync_hips.py`를 다시 돌리면 hips.js의 이 수정이 덮임
- 표정: 케이 A 새침 뺌. 케이에 자료실 표정(room1009/face_mh.js) 우와 A15·포즈 짓기 B01·아래 보고 감탄 B05·걱정 B11·무표정 B17 추가(사용자 선택 "15 23 27 33 39", 사용자가 본 1배 사진 그대로라 dance/index.html XP에 ÷1.5로 넣음, 입 값 1.2배·mouth-open은 open으로). **배포 아직**(이 커밋)
- 도구(스크래치, 새 세션엔 없음): 손 모드 고정 20장 = 실제 dance/index.html을 시계 멈춰 열고 #start 누른 뒤 `front=..;P=nextParams(c);P.hands=H;dance(c,P)`, `tDance` 바꿔 찍음. 표정 사진 = `dance/_face.html?c=kay&file=hero_game.json&km=1&fy=-.01&fd=.45&L=...`(뷰포트 높이 넉넉히, 한글 글꼴 apt fonts-noto-cjk)
- 사용자가 고르지 않은 것: 케이 WIND SKIRT 뒷모습(치마가 옆 조각만 남음, 원래 그런지 확인 안 함), 소리 넣은 점검 영상, 베스·세리나도 자료실 표정으로 바꿀지
- 사용자에게 짧게 인사하고, 먼저 케이 표정 배포 요청 여부와 다음 할 일을 번호 보기(마지막 "전부 다 하기")로 물어 시작

## 룸1009호11 → "룸1009호12" (2026-12-16)
- 브랜치 `claude/great-davinci-okohbx`. 한 일(0.463 배포·실제 주소 확인): Room1009 세리나 정식 인물(케이50·베스30·세리나20%, 코트·군복), 베스·세리나 엉덩이춤 6가지 무작위+주의 항목 DCAU(엔진 tools/room1009/hipdance3_shake.js). 자세한 것은 docs/room1009.md 맨 아래 "세리나 정식 인물" 절

## 세리나표정2 (2026-12-15)
- 브랜치 `claude/epic-brown-iv1qqt`. 상황별 표정을 본게임·Room1009·카지노에 넣음(CHANGELOG "세리나표정2"). 표 `chars/face_expr.js`(MAP 인물별 8칸 = 출발·인사, 신남·속도, 도착·성공, 충돌, 쫓김·위험, 늦음, 비·눈·밤, 짐·문 / KEY 본게임 대사 열쇠 → 묶음 / CKEY 카지노 열쇠 → 묶음). 시안 face_plan 1~4(스크래치, 사용자 승인)
- **올드킹은 사용자 요청으로 모든 곳에서 뺌 → 나중에 다시 넣음**(MAP에 oldking 줄 추가 + chars/oldking/oldking_game.json에 `UNITS=all expr_game.py` 후 `expr_seal.js oldking`). 블랙레이·오크는 얼굴 데이터 없음
- 게임 모델을 다시 만들면: `UNITS=all python3 -I tools/characters/makehuman/expr_game.py <파일>` 뒤 `node tools/characters/makehuman/expr_seal.js <id> <파일>` 한 번(서버 8811)

## 세리나표정1 → "세리나표정2" 인수인계 (2026-12-15)
- 브랜치 `claude/epic-brown-iv1qqt`. 한 일: 세리나·케이·베스·픽시·네이비스·딥다크·잭·오딘 표정 40개 시트(자료실 43개에서 메스꺼움 A02·눈 오른쪽 위 B03·잠2 B16 뺌)를 찍고 어색한 곳 고침 → 게임에 적용·배포(0.451 세리나, 0.452 7명, 실제 주소 확인함)
- 고친 방법: 눈꺼풀 번짐 = `lidfill.py <body.jpg> room1009/outfits/base.json <out> 4 2.5 0.97` + 깜빡일 때 눈 둘레 법선 다시 계산(index.html kayFace, 모든 인물) / 입 안쪽 입술 빨간 면 = `innerdark.py <in> <out> 110 45 42 2` / 웃을 때 입꼬리 틈 = `expr_seal.js <id> <game.json...>`(게임 모델에 이미 구움, **다시 돌리지 말 것**, 모델을 새로 만들면 expr_game.py 뒤에 한 번) / 입 벌림은 mouth.js, 뽀뽀·황홀은 내밀기 0+오므림(round 1)
- 시트 도구: `node tools/tests/face_sheet_game.js <모델json> <저장접두어>`(env ID·FILE·TITLE·ONLY·EX·MG·SL=0,0.9·NM=1·PHONE=1·TEX·Z, 서버 8811). 시트용 모델은 `UNITS=all python3 -I tools/characters/makehuman/expr_game.py <복사본>`로 34개 unit(게임 모델은 17개)
- 사용자 선택: 웃음 세기 A(입 값 1.2배, MG=1.2)
- **세리나표정2 할 일(사용자 선택 2)**: 40개 표정을 게임 장면(대사 등)에서 쓸 수 있게 넣기. 게임 모델엔 unit 17개뿐이고 kayFace는 말할 때 값 B+깜빡임만 씀. 새 기능이라 먼저 어디서·어떻게 쓸지(예: 대사마다 표정 이름, 인물 카드, 장면별) 번호 객관식으로 묻고 시안부터. 필요한 unit(입 벌림 제외 mouth-retraction·nose 등)을 게임 모델에 더하면 파일이 인물당 약 +70KB

## K표정개선2 → "케이표정3" 인수인계 (2026-12-14, 사용자 요청 "케이표정3에서 이어서")
- 브랜치 `claude/dreamy-brown-anws1u` @ 이 문서를 올린 커밋. 자산3 패치(표정 43개 face_mh.js·머리 hair_lib·옷 cloth_lib) 받음
- 한 일: Room1009 케이가 한마디·방 안 대사 끝에 웃음 A(`FACE.SET.smile`)로 약 1초 웃고 풂(`smileEnd`, index.html 205줄 근처). 흐뭇한 웃음(A16)을 넣었다가 사용자 "웃음이상한데" → 웃음 A로 바꿈. 배포 요청 39ca4f2(배포 세션 session_01CejgdBMB12DMDaFzW4JBMx), 실제 주소 확인은 아직
- 다른 인물 게임 말할 때 눈·눈썹(케이와 같은 B + 깜빡임)은 어려운 일 23(Fable)에 넘김: 게임 모델 중 표정 morph는 chars/kay/hero_game.json(17개)뿐. 블랙레이·오크는 뺌. 그 세션이 같은 브랜치에 8ee8dcf(expr_game.py, kayFace 일반화)로 올림 — 배포·실제 주소 확인 여부는 CHANGELOG로 확인
- **케이표정3 할 일(사용자 선택 2)**: 웃을 때 입꼬리 양끝에 보이는 흰 줄 없애기. 입꼬리 당김(mouth-corner-puller)을 쓰는 모든 웃음(웃음 A·A16·후보 모두)에서 입꼬리 안쪽 이가 비쳐 흰 줄로 보임. 방법: 웃을 때 입꼬리 쪽 이(teeth2.jpg/이 재질)를 어둡게 하거나 이 점을 안으로 넣기 등. 고친 뒤 3~4개 후보를 한 장에(390×844, 배율 2, 파일 이름에 한국 시간) 보여 주고 고르게
- 얼굴 사진 찍는 법: Room1009 `?dbg&outfit=slip_01`, K.start() 뒤 `K.fc=true;R9.FACE.w={...};R9.FACE.apply()`, 카메라는 머리뼈 위치로 `K.cam={d:z+.76,y:y+.015,ly:y-.005}`. 후보 값은 `Object.assign(R9.FACE.SET,{...})`로 끼워 넣음
- **댄스 케이 짧은 옷 구멍(어려운 일 23, 2026-12-14 끝, 배포 요청함)**: 원인은 살 조각(skin)을 여러 옷에서 모은 것 — 조각마다 그 옷에 덮인 자리가 잘려 있어 속옷만 입으면 허리띠 높이·엉덩이 아래가 빔. `tools/dance_mh_fits.py`가 이제 고해상도 케이 몸(room1009/outfits/base.json)에서 게임 몸에 없는 자리(티셔츠·반바지 밑)를 통째로 떠서 씀(6445점). 뒤모습 확인: mh23·mh674·mh295·mh2762·mh3440·mh246. 앞모습은 따로 찍지 않음

## 댄스게임6 → "댄스게임7" 인수인계 (2026-12-15)
- 브랜치 `claude/sweet-cerf-ya05l9`. 댄스게임6이 한 일(CHANGELOG "댄스게임6" 줄들, 0.447~0.455 배포·실제 주소 확인함): 손 KNEES 뺌, 손 UP 쇄골 자동 올림(재킷 어깨선), BOTH UP(up2) 추가, 손 HIPS 손끝 드레스 뚫음 고침(HIPZ .12), 세리나 속옷 mh23 가슴 끝 구멍·조각남 고침(tools/fill_skin_holes.py·hide_under_cloth.py·push_cloth_out.py), 파비콘 HIP CLUB 네온(?v=3), 동작 과함 줄임(SWAY 최대 1.2배, FLOW 튕김 dmp 8~5·osc 3), 비밀 의상 지정(docs/decisions.md "비밀 의상", dance_list secret, 카지노 girlFit에서 뺌)
- **배포 확인 아직**: 마지막 요청 커밋 ae371752(관객 픽시·블랙레이 머리 CSC .5, 보이는 높이 CPEEK .065~.09, 춤마다 자리 무작위 rndCrowd). 실제 주소 https://cityarcade21.com/dance/index.html 에 `rndCrowd`가 있는지 확인
- 도구: 점검 영상(소리 포함) `node tools/dance_record.js <저장.mp4> "" https://cityarcade21.com/dance/` (CH=kay,bess,ember SEC=10). 전체 의상 착용샷은 게임 loadGirl·makeGirl로 찍음(스크래치 fits.js 방식: dance/index.html?select 열고 girlLists·kayList 기다린 뒤 인물별 앞·뒤 렌더, 한글 글꼴은 apt fonts-noto-cjk)
- 사용자가 고르지 않은 것: 댄스 js `?v=` 캐시 번호, 오늘 고친 것이 모두 들어간 점검 영상 다시 찍기
- 사용자에게 짧게 인사하고 다음 할 일을 번호 보기(마지막 "전부 다 하기")로 물어 시작

## 댄스게임5 → "댄스게임6" 인수인계 (2026-12-15)
- 브랜치 `claude/sweet-cerf-ya05l9`. 댄스게임5가 한 일(CHANGELOG "댄스게임5" 줄들, 대부분 배포·실제 주소 확인함): 춤 90초, NEXT FIT = 옷·7개 값·음악·표정 모두 무작위, 음악 24곡, 파비콘(사용자 사진), 표정(dance/index.html `XP`·`Face`: 베스 E·D·G·I·J, 케이 A·I, 세리나 C·I, 시안 페이지 `dance/_face.html`), 새 춤 요소 SWAY·DROP·TWIST·FLOW·HANDS(hips.js) + 막대 7개 패널, 아무 버튼 누르면 전체 화면, 가슴·엉덩이 출렁임(`danceJig`, 세리나 가슴·세 사람 엉덩이 뼈는 dance.js `softBones`가 불러올 때 더함), 빈티지 드레스 부츠·밑단, 우주선 제복 허리(`tools/waist_tuck.py`), 베스 후드면 티아라 벗김, JACKET & BRA 댄스에서 뺌, OFF-SHOULDER KNIT 본게임·카지노·댄스·Room1009에서 삭제, 잭 셔츠 어깨 고침(어려운 일 23 브랜치에서 셔츠만 가져옴)
- **배포 확인 아직**: 마지막 요청 커밋 e0c79bab(가슴 흔들림 50% `JG.g .5`, 잭 셔츠 `chars/jack/outfits/suit.json`). 실제 주소 https://cityarcade21.com/dance/ 에서 `pel:.4,g:.5,`가 보이는지, 잭 셔츠 파일이 저장소와 같은지 확인
- 사용자가 고르지 않은 것: 픽시는 댄스에 넣지 않음(어린 인물), 딥다크 취소. 세리나 속옷(mh23)에서 가슴 끝 작은 구멍(원래 흠). 댄스 js에 `?v=` 캐시 번호 없음
- 사용자에게 짧게 인사하고 다음 할 일을 번호 보기로 물어 시작

## 댄스게임4 → "댄스게임5" 인수인계 (2026-12-15)
- 브랜치 `claude/sweet-cerf-ya05l9`. 댄스게임4가 한 일(모두 배포 요청함): ① 케이 롱드레스 댄스 종아리 깨짐 고침(0.427, dance.js longW + `_cut`) ② 댄스 베스·세리나에 케이 새 옷 17벌씩(0.429, chars/<bess|ember>/outfits/dance_list.json) ③ 카지노 특별 손님 베스·세리나(0.430, casino/index.html SPECIAL·casino/kay.js girlFit·목소리 casino/voice/bess, af_sarah, 시험 `casino/?special=bess,ember&gfit=mh2762`) ④ 댄스 중 버튼 시안 A(왼쪽 ⟲ FRONT/BACK, 오른쪽 NEXT FIT ▸, 커밋 e6a269c 배포 요청 — 들어갔는지 `git fetch origin main` 후 CHANGELOG로 확인)
- 실제 주소 확인은 아직 하나도 안 함: https://cityarcade21.com/dance/ (버튼·새 옷), https://cityarcade21.com/casino/?special=bess,ember
- 옷 옮기기 도구 `tools/fit_other.py <bess|ember> <번호…>`(LIST=dance_list.json). 베스는 바탕 몸이 비어 머리·손만 바탕 몸, 나머지 살은 옮긴 맨몸 통째 + 맨몸 뼈 무게(허리 찢어짐·발목 점 고침). 착용샷 페이지 `dance/_try.html?c=…&base=…&ids=…`(id `file:<모델>`이면 인물 원래 옷), 전체 착용샷 14장 사용자에게 보냄
- 남은 흠: 빈티지 드레스(mh2762) 흰 부츠 위에 하이힐이 겹침, 베스 우주선 제복 바지 허리선 들쭉날쭉, 댄스 js `?v=` 캐시 번호 없음
- 사용자에게 다음 할 일을 번호 보기로 물어 시작(실제 주소 확인 권장)

## 댄스게임3 → "댄스게임4" 인수인계 (2026-12-14)
- 브랜치 `claude/sweet-cerf-ya05l9`(= main 0.424, 할 일 없이 깨끗함). 댄스게임3이 한 일: 케이 새 옷(빈티지 mh2762·우주선 제복 mh1239·플러그수트 mh3239)을 본게임 옷장(chars/kay/outfits/list.json)·Room1009 옷장에 넣음(0.420), 세리나에게 빈티지·우주선 제복(chars/ember/outfits/, index.html `emberPick`: 제복·코트·새 옷 중 하나, 새 옷은 bikini_game.json 몸), 산타 드레스(mh3606) 전체 삭제(0.421), 자산5 의상 패치 받음(main 합침)
- 다른 인물에 케이 옷 옮기기 도구: `tools/fit_other.py <bess|ember> <번호…>`(Room1009 맨몸 기준 이동량 + 빈 몸 메움 + 숨김). 베스는 착용샷만 만들고 게임에는 안 넣음(사용자 "베스는 0개")
- 남은 흠: 케이 롱드레스(longtee) 댄스 종아리 깨짐(longW를 케이에도 쓰면 됨), 댄스 페이지 js에 ?v= 캐시 번호 없음
- 새 할 일은 사용자에게 번호 보기로 물어 시작
## 자산5 → "자산6" 인수인계 (2026-12-14 23시 59분, 사용자 "자산6")
- 브랜치 `claude/wonderful-clarke-ks904t`. 자산5가 한 일: ① Room1009 조절값 ?morph 313개 뺌 ② MakeHuman 옷 211·소품 155 휴대폰용 한글 묶음 사진(도구 `tools/characters/makehuman/cloth_lib/oshot.js`·`osheet.py`, 이름 `clothlab_ko.txt`·`acclab_ko.txt`) ③ 사용자가 고른 옷 15벌(A05 A06 A07 A15 A16 A18 A20 B06 B10 B11 B22 B33 F13 F19 F20)만 Room1009 케이 옷장(room1009/outfits/list.json)에 넣고 나머지 옷·소품(모자 포함)은 room1009/outfits/mh/에서 지움 → 배포 요청 커밋 dfb5029(실제 주소 반영 확인 아직) ④ 15벌을 댄스게임에도 넣었으나 짧은 옷 엉덩이·허리 구멍 → 어려운 일 23(Fable)에 넘김(커밋 40dd16a, 배포 보류)
- **자산6 할 일(사용자 "모자목록 케이가써서보여주기")**: 모자 37개(acclab_ko.txt의 분류 "모자" 줄, 번호 I…)를 케이에게 씌운 모습을 휴대폰용(1080×1920, 한글 이름) 사진으로 보여 주기
  - 모자 파일은 dfb5029에서 지워졌으니 `git show aa6ee7f:room1009/outfits/mh/<번호>.json`·`mh<번호>.jpg`(그 커밋의 mh/list.json에 모자 이름 있음)로 스크래치에 꺼내 쓴다. 저장소에 되살리지 않는다(사용자가 고르면 그때 넣음)
  - Room1009는 옷을 한 벌만 입혀 모자만 씌우면 몸이 맨몸으로 나옴. 옷 하나(예: 기본 옷)를 입힌 뒤 모자 메시를 더해 찍는 방법이 필요(K.wear는 한 벌만). 찍는 방식 참고 oshot.js(모드 head: 전신 정면·뒤, 얼굴 정면·60°)
  - 로컬 서버 `python3 -m http.server 8809`, 다 쓰면 끄기. 사진 파일 이름에 한국 시간
- 남은 일(사용자가 고르기 전엔 하지 않음): 피부·눈썹·속눈썹·손톱 152개(?skin) 정리, 실제 주소에서 Room1009 15벌 확인

## 자산4 → "자산5" 인수인계 (2026-12-14, 사용자 "자산5")
- 브랜치 `claude/wonderful-clarke-ks904t`. 자산4가 한 일: ①② 신발·모자·장신구·보석·장갑 155개(`?outfit=mh<번호>`, 실제 주소 반영 확인함) ③ 조절값 313개 `?morph=T…` ④ 피부·눈썹·속눈썹·손톱 152개 `?skin=S…`(방법·번호표 `tools/characters/makehuman/morph_lib/README.md`)
- **자산5 첫 일**: ③④ 배포 요청 보냄(커밋 0f825c2, 배포 세션). `https://cityarcade21.com/room1009/?dbg&morph=T028`(눈이 아주 큰 얼굴)을 실제로 열어 반영을 확인할 것. 손톱(S002 등)은 손이 보이는 사진으로 아직 확인 안 함
- 사용자가 고르지 않은 남은 일(묻기 전엔 하지 않음): 옷이 조절값을 따라 움직이지 않음, 부츠·양말 딸린 옷 211벌 중 슬리퍼를 함께 신는 흠, 옷 201벌 게임 화면 확인 안 함, 한 페이지에서 K.wear를 오래 반복하면 가슴이 옆으로 넓어지는 일(cloth_lib/README.md)
- 재료는 스크래치라 사라짐: 받는 법 `tools/characters/makehuman/README.md`, 자료실은 빨리 받으면 429 → `morph_lib/dl2.py`로 천천히

## 댄스게임2 → "댄스게임3" 인수인계 (2026-12-14)

- 브랜치 `claude/sweet-cerf-ya05l9`(커밋 2d07649c, main 0.418 합침). 배포 요청 보냄(2d07649c): 댄스 케이 새 옷 4벌만 남김 + 허벅지·골반 살 빈틈 고침. 들어갔는지 `git fetch origin main`으로 보고 https://cityarcade21.com/dance/?t=3&c=kay&fit=mh3606 직접 확인
- 댄스게임2가 한 일(CHANGELOG "댄스게임2" 줄들): 베스 롱드레스 종아리 깨짐(dance.js longW), 엉덩이 춤 손바닥 뒤통수(hips.js 손 목표 × K.U=10, 메인 게임 0.1배 모델 기준이었음), 케이 소품 무작위 16가지(시안 A, `tools/dance_acc.py` → chars/kay/outfits/acc/), 케이 새 옷(`tools/dance_mh_fits.py` → chars/kay/outfits/mh<번호>.json + dance_list.json, 댄스만 읽음)
- 새 옷 만드는 법(dance_mh_fits.py): Room1009 MakeHuman 옷(room1009/outfits/mh/<번호>.json, 좌표·뼈 자리가 게임 케이와 같음)을 ① 뼈 번호 이름으로 바꿈(lowertwist→부모) ② 게임 몸 hide: 몸 점에서 바깥으로 쏜 선이 0.6 안에서 옷 면에 닿는 면만 ③ 몸통 살(skin)은 비키니 살+속 살+칵테일 허벅지 살(y<.3)+바니 골반 살(y<1.2)에서 옷에 덮인 면 뺌(게임 몸은 티셔츠·반바지 밑이 비어 있음) ④ 구두는 칵테일 heels
- **사용자 최신 요청(댄스게임3가 할 일)**: "16 19 20 25 4벌만 적용(끝남) / 본게임에도 케이옷장에 4벌넣기 / 룸1009에도 4벌 / 베스 세리나 착용샷도 주세요"
  - 4벌 = mh2762 VINTAGE DRESS(빈티지), mh3606 SANTA DRESS(산타 드레스), mh1239 STARSHIP UNIFORM(우주선 제복), mh3239 PLUGSUIT(플러그수트)
  - 본게임(루트 index.html) 케이 옷장: chars/kay/outfits/list.json을 메인 게임·카지노가 읽음(casinoOnly 등 표시 있음). 게임 파일 mh<번호>.json은 이미 chars/kay/outfits/에 있음 → list.json에 4줄 더하고 메인 게임 옷장 화면 이름 표시 확인(index.html은 CODEMAP대로 grep). 카지노에도 나오게 할지 물을 것
  - Room1009: 이미 `?outfit=mh2762`처럼 열림(room1009/outfits/mh/list.json). 옷장 목록(room1009/outfits/list.json, 93개)에 4벌을 이름 붙여 더하기
  - 베스·세리나 착용샷: 베스(chars/bess/, 몸이 케이와 다름)·세리나(chars/ember/)에게 4벌을 입힌 앞·뒤 사진(번호 1~4, 파일 이름에 한국 시간). 몸이 달라 옮겨 맞추는 일이 필요(자산3 cloth_lib 도구 `tools/characters/makehuman/cloth_lib/` 참고). 착용샷만 요청, 게임에 넣을지는 사진 뒤 번호 객관식으로 물을 것
- 남은 흠(사용자에게 알림): 케이 롱드레스(longtee) 종아리 깨짐(베스와 같은 원인, longW를 케이 옷에도 쓰면 됨), 댄스 페이지 js에 ?v= 캐시 번호 없음(휴대폰이 10분 동안 옛 파일 씀)

## 자산4 진행 (2026-12-14 15시 50분)
- 앞 배포(be14b70) 실제 주소 반영 확인함(`?dbg&outfit=mh12` 케이 옷 보임)
- ①② 끝: 신발 44·모자 37·장신구 37·보석 22·장갑 15 = 155개 → `room1009/outfits/mh/`(`?outfit=mh<번호>`, 이름표 `cloth_lib/acclab.txt` H01~L15, 신발은 noBase slippers). 3735·3736·3739 신발은 자료실 404. 방법 `cloth_lib/README.md` 끝 절
- ③④ 끝(사용자 ③1·④1 "전부 넣되 주소로만"): `room1009/?morph=T001~T323`(얼굴·몸 모양), `?skin=S001~S152`(피부·눈썹·속눈썹·손톱). 번호표·방법 `tools/characters/makehuman/morph_lib/README.md`
- 자료실은 빨리 받으면 429를 줌(README에 적음)

## 자산3 → "자산4" 인수인계 (2026-12-14, 자산3 대화가 약 20만 토큰이 되어 넘김)
- 브랜치 `claude/wonderful-clarke-ks904t`. 자산3이 한 일: ① 표정 43개 → `room1009/face_mh.js`(FACE.SET.mh_<번호>·A01~B21, `?face=A01`) ② 머리 37개 케이에게 씌운 사진(사용자 "그대로 두기", 도구 `tools/characters/makehuman/hair_lib`) ③ 옷 211벌 → Room1009 케이 옷 `room1009/outfits/mh/`(`?outfit=mh<번호>`로만, 무작위 옷 아님. 도구·방법 `tools/characters/makehuman/cloth_lib/README.md`). 배포 요청 보냄(커밋 be14b70, 배포 세션) — **실제 주소 반영 확인 아직**(`https://cityarcade21.com/room1009/?outfit=mh12`)
- **자산4 할 일(사용자 선택 "5 전부 다 하기")**: 자료실 CC0 ① 신발·양말 47개(category `Shoes/Boots/Socks`) ② 모자·장신구·보석·장갑 약 110개(`Hat/Helmet` 37, `Accessory` 37, `Jewelry`, `Gloves` 15 등) ③ 얼굴·몸 조절값 326개(type `target`) ④ 피부·눈썹·속눈썹·손톱 약 155개(type `skin` 127 등, category `Eyebrows`·`Eyelashes`·`Nails`)
  - ①②는 옷과 같은 방식: `cloth_lib/dlc.sh`로 받기(목록 줄 `번호 종류 주소`, 두 줄 동시) → `mh2outfit.py`로 `room1009/outfits/mh/`에 변환 → `mhlist.py`로 list.json 다시 만들기(mhlist는 clothlab.txt·cloth.json을 읽으니 신발 등 분류 이름을 더해야 함). **신발은 모양 json에 `"noBase":["slippers"]`를 넣어 기본 슬리퍼를 숨길 것**. 한 켤레·한 개씩 따로(사용자 선택). 확인은 `gshot.js`(게임 화면), 묶음 사진은 이름표 A01…·파일 이름에 한국 시간
  - ③④는 형식이 다르니(조절값은 몸 모양, 피부는 그림) 먼저 케이에게 적용한 묶음 사진으로 보여 주고 넣을 번호를 객관식으로 물을 것
  - 재료(스크래치는 사라짐): MPFB `mpfb2-latest.zip`, 기본 재료 `makehuman_system_assets_cc0.zip`(주소는 `tools/characters/makehuman/README.md`), `assets.json`. scipy는 `pip install scipy`. 한글 글꼴 `apt-get update` 뒤 `fonts-noto-cjk`
  - 사용자가 고르지 않은 남은 일: 부츠·양말 딸린 옷(옷 211벌 중)도 슬리퍼를 함께 신는 흠, 옷 201벌은 게임 화면 확인 안 함
  - 맨몸이 보이는 묶음 사진은 스크래치에서 파일로만 보내고 커밋하지 않음(CLAUDE.md)

## 자산2 → "자산3" 인수인계 (2026-12-14, 사용자 요청 "자산3")
- 브랜치 `claude/wonderful-clarke-ks904t`. 자산2가 한 일: MakeHuman 자료실 **표정** 43개(CC0)를 Room1009 케이 얼굴 모양 값으로 옮김 + 케이 이 손질
- 도구(모두 `tools/characters/makehuman/expressions/`): `mh2units.py`(자료실 .mhpose 얼굴 뼈 57가지 → 우리 morph 35가지 근사 짝. 혀·눈동자·볼 부풀림·턱 옆은 버림, 입은 좌우 평균. 입을 크게 벌리면 입술 값(올림·당김·다물기·내밀기)을 줄여 입속 살이 볼을 뚫지 않게 함), `teeth_soften.py`·`teeth_gray.py`(이 그림), `newteeth.py`(MakeHuman 이 자료를 케이 입에 옮김: 기본 이→케이 이 아핀(오차 0.0012) + mouth-open 자료로 입 벌림)
- 배포됨(0.413, 실제 주소 teeth2.jpg 같음 확인): Room1009 케이 이 = 아랫니 사이 흰색에 가까운 회색 + 그림자 절반(`room1009/outfits/teeth2.jpg`) + 이 재질 emissive 0x4d4d4d (사용자 선택 D)
- 이 모양 후보 14개(기본 이 모양 1~5, Mind Teeth 01~06, Star 2, 만화 이)를 보여 줬고 사용자는 **"지금 이 그대로"**(15번)를 고름 → 이 모양은 바꾸지 않음
- **사용자가 아직 고르지 않은 것**(자산3이 처음에 번호로 물을 것, 답 없으면 하지 않음): ① 표정 43개 중 넣을 번호 고르기(묶음 사진 A01~A22·B01~B21, 이름은 자료실 번호 순: A=648,649,650,651,742,771~775,892,1063,1221~1224,1454,1848,1989~1992 / B=1993,1994,2236~2239,2830~2834,2842,2843,2916,3026,3169,3170,3483~3485,3682) ② 43개 모두 표정 모음으로 넣기 ③ 다른 종류 가져오기(머리 38·옷 약 215·신발 47·모자·장신구 약 110·얼굴·몸 조절값 326·피부 등 약 155) — 마지막에 "전부 다 하기"
- 남은 흠: 뽀뽀(A12)는 입술을 오므려도 이가 안 따라가 아랫니가 아랫입술 위로 보임. A01 '크게 웃음' 파일 안에는 AGPL3라고 적혀 있음(자료실 표기는 CC0)
- 다시 찍기: 스크래치는 사라짐. 자료실 목록 assets.json(type expression, CC0) → `files.mhpose` 받기 → `python3 -I mh2units.py <폴더>`. 사진은 Room1009를 playwright로 열고 `R9.FACE.w={...};R9.FACE.apply()`, `K.fc=true`(깜빡임 멈춤), 카메라는 머리 뼈 높이 기준(`K.cam={d:1.1,y:머리y+.05,ly:같음}`, 입 확대 d .45·-.04). 신발이 실행마다 바뀌어 키가 달라지니 고정 높이 쓰지 말 것. 받는 재료: MPFB `mpfb2-latest.zip`(base.obj, targets/expression), 기본 재료 zip의 `teeth/`

## 자산1("Makehuman 자산 선택") → "자산2" 인수인계 (2026-12-14, 사용자 요청 "자산2에 이어서")
- 자산1은 대화가 약 27만 토큰이 되어 멈춤. 브랜치 `claude/wonderful-clarke-ks904t` @ 이 문서를 올린 커밋(main에 안 들어감, 사진 도구만이라 배포 없음)
- 끝난 것: 포즈 138개(아래 절). 사용자에게 보낸 것: 묶음 사진 A·B·C(105개), 뺀 것 D·E·F·G(132개), 각도 바꾼 H·I(33개), 더한 것 J(33개), 아홉 인물 큰 사진 105장 zip
- 사용자가 아직 고르지 않은 질문(자산2가 처음에 다시 물을 것, 답이 없으면 하지 않음): ① 더한 33개를 아홉 인물 큰 사진 zip으로 받기(`MH=only node tools/characters/pose100.js <폴더> 7 <mh_… 이름들>`) ② 남은 뺀 포즈 98개 중 넣을 번호 ③ 포즈 말고 다른 종류 가져오기(아래 절 마지막 줄의 개수)
- 스크래치 재료는 사라졌으니 다시 받는다: `assets.json` → 번호별 `files.bvh`(http를 https로, 주소의 빈칸은 %20으로, 2개씩 천천히 — 8개씩 받으면 429). 미리보기 그림은 `files.render`·`files.thumb`
- 한글 글꼴: `apt-get update` 뒤 `apt-get install -y fonts-noto-cjk`(update 없이는 패키지를 못 찾음). 묶음 사진은 PIL로 5칸×7줄(1080 폭), 이름표 `A01`처럼, 파일 이름에 한국 시간
- 확인 못 한 것: 더한 33개는 케이 한 명으로만 찍어 봄(다른 인물·여럿 사진은 안 찍음). 처음 105개는 케이·잭 전부 + 아홉 인물 섞은 105장으로 봄


## MakeHuman 자료실 포즈 가져오기 (2026-12-14, 사용자 요청 "makehuman에서 괜찮은것들 가져오기" → 1번 포즈)
- 브랜치 `claude/wonderful-clarke-ks904t`(배포할 것 없음: 사진 도구만, 게임 파일은 안 바뀜). 자료실 CC0 포즈 241개 중 138개(처음 105개 + 각도 바꿔 더한 33개, 사용자 선택)를 우리 뼈대 값으로 옮김 → `tools/characters/pose_mh.js`(이름 `mh_…`)
- 쓰는 법·옮기는 원리·다시 만들기: `tools/characters/makehuman/poses/README.md`, 단체사진 스킬(group-photo)의 "MakeHuman 자료실 포즈" 항목. 케이·잭과 아홉 인물 섞은 105장으로 확인함
- 사용자 확인 끝: 105개 그대로 + 아홉 인물 큰 사진 105장 zip 보냄 + 뺀 것 132개 묶음 사진 보냄 + '정면에서 안 읽힘' 33개는 각도 바꿔 전부 넣음. 남은 뺀 것 98개(발만·비슷한 프레임·도구 필요 등)는 사용자가 말할 때만
- 자료실에는 포즈 말고도 머리 38·옷 약 215·신발 47·모자·장신구 약 110·표정 43·조절값 326·피부 등 약 155개(CC0)가 있다. 사용자가 9번(전부)을 눌렀다가 1번(포즈)으로 바꿨으니 나머지는 사용자가 말할 때만 한다


## 케이표정개선1 → "K표정개선2" 인수인계 (2026-12-14)
- 브랜치 `claude/dreamy-brown-anws1u`. 끝낸 것(모두 실제 주소 반영 확인): 케이 Room1009 딱 자름 C·이리 와 B·웃음 A(`FACE.SET.smile`, 장면엔 아직 안 씀)·깜빡임 B, 게임에서 케이 말할 때 눈·눈썹 B + 깜빡임(`kayFace`, index.html), 웃을 때 팔자주름 줄임 D(`tools/characters/makehuman/smile_fold.py`, base.json 100회·game json 25회, 세기 .9, 입술 타원 .8)
- 베스·세리나 웃을 때 팔자주름: 영상 브랜치 `claude/keen-gauss-tlavo7` 커밋 965218a3에 단셀9가 rebuild_models.sh 한 줄로 반영함(게임 모델엔 표정 데이터 없음)
- 사진 찍는 법(Room1009 얼굴): `K.face(0,0)` 부르지 말 것(표정 morph를 지움), 시계 멈추면 그리기도 멈춤, 장면 흐름이 카메라를 바꾸므로 매번 머리뼈(`K.g.getObjectByName('head')`) 위치로 `K.cam={d:z+.76,y:y+.015,ly:y-.005}`. FACE는 `window.K=K;` 뒤에 `window.FACE=FACE;`를 page.route로 끼워 넣어 씀. 주름은 빛 방향을 다시 계산해야 보임(게임·Room1009는 안 함)
- **다른 인물 말할 때 눈·눈썹(어려운 일 23, 2026-12-14 끝, 배포 요청함)**: `kayFace`가 표정 데이터(m.morph)가 있는 모든 인물에서 돎(값은 케이와 같은 B + 깜빡임). 데이터는 `python3 -I tools/characters/makehuman/expr_game.py <game.json...>`로 넣음 — 인물을 다시 만들지 않고, 몸 UV가 모두 같아서 고해상도 케이(room1009/outfits/base.json)의 점을 UV로 찾아 옮김 값을 가져옴. 눈 unit은 속눈썹으로 잰 눈 뜬 높이 비(베스 0.88·픽시 0.93·잭 1.00·오딘 1.10·세리나 1.17·네이비스 1.18·딥다크 1.26)를 곱하고, 감긴 눈꺼풀이 눈알 안으로 들어가는 점은 눈알 겉으로 밀어냄. **게임 모델을 다시 만들면(decimate 등) 표정이 지워지므로 이 도구를 다시 돌릴 것**. 잭은 게임이 `chars/jack/outfits/base.json`을 읽으므로 거기에 넣음(jack_game.json은 카드용이라 안 넣음). 블랙레이·오크는 안 넣음. 확인: `node tools/tests/face_game_shot.js <접두어> <인물>`(게임 안 운전석·걷기, 서버 8802), `node tools/tests/expr_face_shot.js <폴더> <인물,...>`(모델만 가까이, 서버 8811, EYE=1·2 눈 확대)
- **K표정개선2 할 일**: 사용자 지시를 기다림. 남은 보기: 웃음 A를 넣을 장면 정하기, 다른 인물 게임 말할 때 눈·눈썹(게임 모델엔 케이만 표정 데이터 있음)

## 케이배스 팔자주름개선1 → "케이표정개선1" 인수인계 (2026-12-13)
- 브랜치 `claude/dreamy-brown-anws1u`. 팔자주름 펴기 끝: 케이·베스(0.409 배포·실제 주소 파일 같음 확인) + 잭·픽시·네이비스·딥다크·세리나·오딘, 카드 사진 8장, 딥다크 점 자국 지움 → 커밋 c7ea6ed 배포 요청함(반영 확인 아직: `curl https://cityarcade21.com/chars/deepdark/body.jpg | md5sum`과 `git show c7ea6ed:chars/deepdark/body.jpg | md5sum` 비교, 카드 img/chars/*.webp도). 블랙레이(바이저)·오크(나무)는 뺌, 오딘은 콧수염이 그림에 있어 모양만
- 도구 `tools/characters/makehuman/nasolabial.py`: 모양(`<json> <json> 0.8 6`, 법선은 원래 값 + 바뀐 만큼), `tex <jpg> <jpg> 1 75 3 20 86`(딥다크는 입술 반폭 108), `spots <jpg> <jpg> 7 10`. 얼굴 점은 MakeHuman 공통 UV로 고름(rot() 좌표)
- 얼굴 확인 사진: `tools/characters/mouth_test.html`(서버 8802)을 playwright로 열고 `__mt.sheet([{cells:[{id,zoom,yaw,open,round}]}],w,h)`. 다른 json·텍스처는 page.route로 `/chars/<id>/*game.json`·`body.jpg`를 바꿔 끼움. Room1009 얼굴은 `tools/room1009/motion_pose_shot.js`(cam {d:.75,y:1.5,ly:1.48})
- **케이표정개선1 결과(2026-12-14)**: c7ea6ed 배포(0.410) 확인함. 딱 자름 C·이리 와 B·웃음 A(FACE.SET.smile, 장면엔 아직 안 씀)·깜빡임 B(Room1009·게임) + 게임에서 케이 말할 때 눈·눈썹 B(kayFace) 넣고 배포 요청(5155613). 사진 찍는 스크립트: K.face(0,0) 부르지 말 것(표정 morph를 지움), 시계 멈추면 그리기도 멈춤, 카메라는 머리뼈(K.g.getObjectByName('head')) 위치로 매번 맞춤(cam d=z+.76, y=+.015, ly=-.005)
- **케이표정개선1 할 일(사용자 요청 "케이표정개선1 세션 만들고 이어서")**: 케이 표정 개선. 먼저 지금 케이 표정(게임 mouth.js 입 벌림·Room1009 얼굴 morph: eye-*-closure/slit, eyebrows-*, mouth-corner-puller/elevation/depression/pursing/compression)을 한 장에 찍어 보여 주고, 고칠 곳을 번호로 고르게 한 뒤 후보 A~D(한 장에 나란히, 390×844 세로, 배율 2, 파일 이름에 한국 시간)

## 세리나비키니5 (2026-12-13) — 케이 옷 남은 흠 3가지 끝
- 브랜치 `claude/sweet-cerf-ya05l9`. ① 반바지 밑단(뒤는 없어짐, 앞 안쪽은 작게 남음) ② 오프숄더 니트 밑단 흰 선 ③ 군복 벨트 뒤 끊김을 고치고 배포 요청 보냄. 방법·값은 CHANGELOG "세리나비키니5" 줄. 앞 배포(0.406, 세리나비키니4 ②~⑦)는 실제 주소 반영 확인함
- 남은 흠: 반바지 앞 안쪽 밑단 작은 톱니, 베스 롱드레스 어깨(그대로 둠), 롱드레스 뒤 겨드랑이 소매 그늘, 후디 뒤 밑단 가운데 아주 작은 홈, 니트 등 위쪽 작은 무늬 없는 세모 1개. (니트·후디 등 가운데 얼룩·틈은 고침, 후디·칵테일 밑단 틈은 없음을 확인)

## 세리나비키니4 (2026-12-13) — 케이·베스 옷 ①~⑦ 끝
- 브랜치 `claude/sweet-cerf-ya05l9`. ②~⑦을 고치고 배포 요청 보냄(반영은 `git fetch origin main` 후 CHANGELOG·실제 주소 VERSION으로 확인하고 https://cityarcade21.com/dance/?t=2.0&c=kay&fit=kal_01&s=1.6&b=.8 등을 열어 본 뒤 사용자에게 알리기). 방법·값은 CHANGELOG "세리나비키니4" 줄
- 남은 흠: 베스 롱드레스 어깨(그대로 둠), 반바지 다리 안쪽 밑단 톱니 조금, 오프숄더 니트 밑단 앞 가는 흰 선 2개(치마 안단이 허벅지를 뚫음), 군복 벨트 뒤 가운데 작은 끊김, 롱드레스 뒤 겨드랑이에 접힌 소매 그늘
- **세리나비키니5로 넘김(사용자 선택 "2 남은 흠 더 고치기")**: ① 반바지 다리 안쪽 밑단 톱니(dance.js shortsW, 시험 `&sh=a,b,c&shz=`. 앞 안쪽 밑단은 반바지 자체 면이 거칠어서 남음 → 밑단 점 펴기(game_relax를 hero_game.json shorts에) 후보) ② 오프숄더 니트 밑단 앞 가는 흰 선 2개(4.8초 앞, `4.8,0,pelvis,0,-1,7`. 치마 안단이 채운 허벅지 살을 뚫는 것으로 보임 → dbg.js로 offknit를 숨겨 확인, 그 자리 살을 조금 안쪽으로 또는 안단 면 정리) ③ 군복 벨트 뒤 가운데 끊김(`2.0,180,spine_03,0,.3,9`. game_uv_seam_fix가 벨트 자리 가는 면에 이웃 가운데 색을 써서 생김 → 벨트 높이의 면은 벨트 쪽 이웃을 고르게). 끝나면 전·후 사진을 보내고 배포 요청, 번호 객관식으로 묻기. 앞 배포 요청(12d606a)이 반영됐는지도 확인해 알리기
- 찍기: 스크래치에 shot.js(`node shot.js <앞이름> <인물> <옷 id> "t,각도,뼈,dx,dy,거리;..." [쿼리] [포트]`)·dbg.js(조각 숨기기·철사로 원인 가리기)를 만들어 씀. 시험 쿼리: `ss= tm= col= nonk nocov nosh sh= shz= notuck tk= nopants bl=`

## 세리나비키니3 → "세리나비키니4"(Fable) 인수인계 (2026-12-13)
- 브랜치 `claude/sweet-cerf-ya05l9`. 세리나 회색 비키니 2차는 0.405로 배포됨(실제 주소 파일이 커밋 6a34ac2와 같음을 확인). 아래 ①②는 **아직 배포 요청 안 함**(③~⑦까지 끝난 뒤 한 번에, 또는 사용자가 "지금 배포"라고 하면 바로)
- **끝난 것** ① 케이 흰 비키니 탑: 빠진 살 채움(`bikiniwide_under.json`, `tools/dance_under_skin.py bikiniwide 2.4,3.2,6.6`, dance.js UNDER) + 이 옷만 ClothFix 끔 + 탑 전체를 몸 면에 붙임·목끈·컵 옆 매듭 꼬리 폄(CHANGELOG "세리나비키니3" 줄에 순서). 케이 옷에 game_* 도구를 쓰는 법: `game_kay_combo.py pack <옷> <임시>` → 도구 → `unpack <옷> <임시> <조각>`
- ② 소매 찢김: dance/sleevefix.js `SleeveSmooth`(어깨 관절 둘레 옷 무게를 이웃 평균으로 폄 + 옷 속 살이 옷 무게를 따라감), dance.js `SMOOTH=['hoodie','officer','kal']`. **목폴라(turtleneck)·케이 롱드레스(longtee)는 뺌**: 넣으면 목폴라는 게임 몸(hero_game body) 어깨 살이 옷을 뚫고, 롱드레스는 뒤에서 짧은 소매가 팔에서 떨어져 뜸 → 다른 방법 필요(목폴라는 그 몸 삼각형 숨기기, 롱드레스는 소매 고리 무게). 시험 쿼리 `&ss=<횟수>,<반경>`. **베스 롱드레스 소매는 아직 안 봄**
- **남은 것**: ② 목폴라·케이 롱드레스·베스 롱드레스, ③ 밑단 앞 가운데 톱니 4벌(skirt-fix 스킬), ④ 승무원 재킷 밑단 구멍·뒷깃 얼룩, ⑤ 군복 등 가운데 금(game_seam_flat 후보), ⑥ 검정 바지 엉덩이 옆 살 점(brasuit·bikiniwide: 바지 속 살이 뚫고 나옴 → game_cloth_hug 또는 그 살 숨기기), ⑦ 칵테일 어깨끈 톱니(game_relax → hug). 묶음마다 전·후 사진을 파일로 보내고(이름에 한국 시간) 끝나면 번호 객관식으로 묻기
- 찍기: 스크래치에 `shot.js`(`node shot.js <저장 앞이름> kay <옷 id> "t,각도,뼈,dx,dy,거리;..." [쿼리]`, 옷 id는 list.json의 `bikiniwide_01`처럼 번호까지)를 만들어 씀. 전 사진은 `git worktree add <스크래치>/before <예전 커밋>` 후 다른 포트로 띄우면 편함(**git stash는 쓰지 말 것**: 중간에 끊겨 작업이 치워진 채 남은 적 있음). 어깨 확대는 `2.0,0,clavicle_l,.6,0,6`, 비키니 컵 옆은 `2.0,50,neck_01,0,-2.3,5`. scipy가 없으면 `pip install scipy`

## 세리나비키니2 → "세리나비키니3"(Fable) 인수인계 (2026-12-13)
- 브랜치 `claude/sweet-cerf-ya05l9`. 세리나 회색 비키니는 끝남(1차 0.403 배포·확인, 2차 커밋 1cd7ebe 배포 요청 보냄 → `git fetch origin main` 후 CHANGELOG·실제 주소 VERSION으로 들어갔는지 보고 https://cityarcade21.com/dance/?t=4.1&c=ember&fit=bikini&s=1.6&b=.8 확인해 사용자에게 알리기)
- **할 일(사용자 선택 "5 전부 다 하기")**: 아래 "케이·베스 옷 점검" 줄의 ①~⑦을 모두 고치기. 순서 권장 ① 케이 흰 비키니 탑(세리나와 같은 도구) → ② 소매 찢김 6벌 → ③ 밑단 톱니 4벌 → ④~⑦. 다른 세션 "댄스게임2"가 베스 롱드레스를 만지고 있으니 고치기 전에 `git fetch origin main`으로 최신을 합칠 것
- 도구(모두 `tools/characters/makehuman/outfits/`, 쓰는 법은 파일 첫 줄, 순서·값은 CHANGELOG "세리나비키니2", "세리나비키니2(2차)" 줄): game_relax.py(가장자리·구김 펴기), game_cloth_hug.py(끈을 몸 면에 붙임, 구역을 꼭 줄 것: 몸 면을 지운 옷 속에 쓰면 살이 뚫고 나옴), game_seam_flat.py(뒤 가운데 이음매 띠 펴기, 맨 마지막), game_weld_normals.py. 이 도구들은 게임 모델 한 파일 안에 body 조각이 있어야 함(세리나 bikini_game.json 구조). 케이 옷(chars/kay/outfits/*.json)은 몸이 hero_game.json에 따로 있으니 body를 거기서 읽게 손봐야 함
- 배운 것: 선·톱니의 원인은 대개 ① 뒤집히거나 옆으로 선 가는 면(양면 그리기에서 뒷면이 무대 분홍빛을 받음) ② 서 있는 자세에서 이미 살 속에 있는 끈 ③ 가까운 몸 '점' 평균 무게. 면 수 늘리기·무게 고르게 펴기는 효과 없었음. 원인 찾기는 몸 숨기기·철사 모양·앞면만/뒷면만 그리기가 빨랐음
- 찍기: 서버 `python3 -m http.server 8813`, 전체 훑기 `tools/dance_survey.js`, 확대는 페이지에서 `cur.K.B[뼈].getWorldPosition` 기준으로 cam을 놓고 `R.render(S,cam)`(뼈 pelvis 기준 엉덩이 dy 0, 윗단 dy .85, 허리 옆 dx 1.45 dy .75 / neck_01 기준 목끈 dy -.8). 사용자에게 전·후 사진과 30장을 파일로 보내고(이름에 한국 시간) 번호 객관식으로 묻기. 서버는 끝나면 끄기

## 비키니수정 → "세리나비키니2"(Fable) 인수인계 (2026-12-13)
- 브랜치 `claude/sweet-cerf-ya05l9`(커밋 c2f18a5, 배포 전). /dance/ 세리나 회색 비키니(`chars/ember/bikini_game.json`) 고친 것: ① dance.js에서 이 옷만 ClothFix 끔(맨팔 각짐·홀터 끈 끊김 원인) ② 게임 모델 후처리 4단계(CHANGELOG "비키니수정2" 줄, 도구 `tools/characters/makehuman/outfits/game_*.py`)
- 세리나비키니2(Fable, 2026-12-13)가 남은 흠 3가지를 고침(CHANGELOG "세리나비키니2" 줄: game_relax → game_cloth_hug(끈 구역만) → game_weld_normals → game_seam_flat). 1차는 0.403 배포·실제 주소 확인함. 2차(패임·매듭·목끈 더 폄, CHANGELOG "세리나비키니2(2차)" 줄)는 배포 요청 보냄 → main에 들어갔는지 보고 실제 주소 확인. 남은 것: 뒤 윗단 왼쪽 작은 계단(확대해야 보임)
- 다시 만들기 재료: 원본은 git의 bikini_game.json(커밋 e507a5a) 또는 ember/README "재료 받기"로 make_ember.sh → kay_outfit_share.py bikini_01 → decimate(halter 8000) → textures_game
- 찍기: `python3 -m http.server 8813` 후 30장 스크립트(시각 0.6~7.0 10개 × 각도 180·0·90, 페이지 `/dance/?t=<초>&c=ember&fit=bikini&s=1.6&b=.8` 열고 `cur.K.root.rotation.y` 바꾼 뒤 `setCam();R.render(S,cam)`, 확대는 cam.position.set(0,y,z)·lookAt). 끝나면 서버 끄기. 보낼 파일 이름에 한국 시간
- **케이·베스 옷 점검(세리나비키니2, 2026-12-13, 사용자 선택 "3")**: /dance/ 12가지 모양을 t=2.0·4.8 × 뒤·앞·옆으로 찍어 봄(`node tools/dance_survey.js kay:tee,kay:offknit_01,...,bess:suit,bess:longtee`, 서버 8813, 스크래치에 `sv/` 폴더를 만들고 거기서 실행). 고치지는 않음. 찾은 것: ① 케이 흰 비키니 탑(bikiniwide): 홀터 목끈 가장자리 톱니, 컵 옆 검은 틈, 등끈 옆 톱니 = 세리나 비키니와 같은 종류(같은 도구 game_relax → game_cloth_hug로 될 가능성 큼) ② 팔 들 때 어깨·겨드랑이 소매 찢김: 후드티, 목폴라 니트, 장교 군복, 케이 롱드레스, 승무원 유니폼, 베스 롱드레스(어려운 일 20의 dance_under_skin 방식 대상) ③ 치마·반바지 밑단 앞 가운데 톱니: 흰 티 반바지, 오프숄더 니트, 후드티, 칵테일 드레스(skirt-fix 스킬 대상) ④ 승무원 유니폼 재킷 밑단에 속 옷이 비치는 구멍(뒤 왼쪽·앞 오른쪽), 뒷깃 흰 얼룩 ⑤ 장교 군복 등 가운데 세로 금 ⑥ 검정 바지(brasuit·bikiniwide) 엉덩이 옆 살 점 2~3개 ⑦ 칵테일 드레스 어깨끈 톱니. 멀쩡: 베스 정장, 목폴라의 청바지

## 댄스게임1 → "댄스게임2" 인수인계 (2026-12-13)

- 게임: /dance/ 댄스경연대회(걸3 케이·베스·세리나가 옷을 바꿔 입고 엉덩이 춤, 속도 1.4~1.7·탄력도로 최고의 춤 찾기, 플레이어 별점). 브랜치 `claude/sweet-cerf-ya05l9`
- 파일: `dance/index.html`(게임 본체: 클럽 입구 ENTER → 전체화면 → PICK A DANCER → 춤 → 별점·NEXT DANCE, 왼쪽 위 BACK, BEST DANCES), `dance/dance.js`(불러오기·옷 입히기·관객), `dance/hips.js`(메인 index.html kayShake 복사, 다시 옮기기 `tools/dance_sync_hips.py`), `dance/clothfix.js`(room1009 옷 깨짐 처리 복사, `tools/dance_sync_clothfix.py`), 시안 `docs/mockups/dance_*`
- 지금 모습: 곡 6개(NEXT마다 바뀜), 정후방 시점, 관객 픽시·블랙레이 뒤통수(PEEK .045), 케이 옷은 종류를 먼저 고르게 뽑고 그다음 색, 베스 = 정장·롱드레스, 세리나 = 군복·회색 비키니(코트·핑크 드레스 제외). 고르기 화면 줄 서기에서는 베스 롱드레스·세리나 군복 고정
- 시험 주소: `?t=초&c=kay|bess|ember&fit=<id>&s=&b=`(그 순간에 멈춤), `?nofix`(옷 처리 끔). 서버 8813, 390×844
- 배포: 0.401까지 들어감(0.399·0.400은 실제 주소에서 직접 확인함). 커밋 `3f6e7858`(베스 롱드레스 고정)은 배포 요청만 보냄 → `git fetch origin main`으로 들어갔는지 보고 실제 주소에서 고르기 화면 확인 뒤 사용자에게 알리기
- 다른 세션: "세리나비키니수정1"(세리나 비키니 수정, 그쪽이 사용자에게 무엇을 고칠지 묻는 중). 케이 니트 소매는 어려운 일 세션이 고침(0.401)

## 어려운 일 20 (2026-12-13, session_01CejgdBXgXsRmh6chdkhMHM) — /dance/ 오프숄더 니트 톱니
- 댄스 세션이 넘긴 일. 브랜치 `claude/sweet-cerf-ya05l9`에서 고치고 배포 요청 보냄. 내용·원인은 CHANGELOG 맨 아래 "어려운 일 20" 줄. 다른 옷에서 팔 들 때 같은 구멍이 보이면 `python3 tools/dance_under_skin.py <옷>` 후 dance.js `UNDER`에 옷 이름을 더하면 됨(소매가 따로 떨어진 옷만 sleevefix가 맞음, 붙은 옷은 살 파일만 쓰게 손봐야 함)
- 어려운 일 19 → 20 인수인계 글은 브랜치 `claude/keen-gauss-tlavo7`의 HANDOFF 맨 위에 있음(19가 끝낸 일 2개, 남은 것 없음)

## 비키니3 → "비키니4" 인수인계 (2026-12-13)
- 브랜치 `claude/great-lovelace-hysxg5`(커밋 aab4972, main 0.394 합침). 배포 전. 비키니3에서 Room1009 케이 몸 고침 3가지(CHANGELOG 맨 아래 "비키니3" 세 줄): ① 겨드랑이 펴기(armfix)를 입은 옷도 같이 따라가게(OFX, 홀터 끈 묻힘 해결) ② 신체오류수정 패치 중 베스에만 켜져 있던 쇄골 자동 올림(K.acl 기본 [-30,.35,28])·어깨 무게 펴기(bessSmooth + 옷 kayClothW)를 케이에도 켬(`?noksm`로 끔) ③ 뒷짐처럼 손이 몸 뒤로 가면 쇄골을 뒤로·아래로 돌림(KARB [5,.8,30,.45]). 사진 도구 `tools/room1009/outfit_ten.js`(시작 기다림 4초로 늘림: 어깨 무게 펴기로 처음 불러오기가 약 0.7초 늦어짐)
- **사용자 최신 요청(비키니4가 할 일)**: "비키니입고 다양한모습 릴스15초" → 케이 흰 홀터 비키니(`?outfit=halter_01`)로 여러 몸짓(R9.GEST m0xx, 각도 다양, 줌인 섞기)을 이어 붙인 세로 1080×1920 15초 릴스, 소리 꼭 넣기(CLAUDE.md 영상 규칙: `tools/room1009/record_video.js` 방식, OfflineAudioContext+ffmpeg). 쇼츠·릴스 규칙은 스킬 shorts-reels-guide. 잘 나온 몸짓·각도(비키니3 10장): m048 0 / m046 30 / m049 −25 / m068 50 / m021 −40 / m063 90 / m041 15 / m051 −60 / m070 160 / m047 180. 보낼 파일 이름에 한국 시간. 서버·녹화는 끝나면 끄기
- 그 뒤 물을 것(번호 객관식, 권장 표시): 배포 요청 / 다른 색 시안 A·B·C·D / 파일 크기 줄이기(halter 1.7MB) / 전부 다 하기

## 비키니2 → "비키니3" 인수인계 (2026-12-13)
- 브랜치 `claude/great-lovelace-hysxg5`(main 0.394 합침 = 신체오류수정 패치 포함: Room1009 `armfix.json` 팔 들 때 겨드랑이 앞 주름 펴기, 쇄골 자동 올림·어깨 피부 무게 펴기 등). 케이 흰 **홀터 비키니** 완성: `room1009/outfits/halter.json` + list.json `halter_01` '홀터 비키니(흰색)'(배포 전, 1.7MB). 시안 `docs/mockups/kay_bikini_white_line.jpg`(마지막). 값·만드는 순서는 CHANGELOG 맨 아래 "비키니2" 줄들(최종 값은 '가슴 옆 감쌈' 줄 + '컵 옆 라인' 줄의 CO=2.3 WTOP=40 WTN=10)
- 후처리 스크립트: princess/bikini_merge.py(0, slippers 뺌) → 법선 같은 자리 평균 → `CLFADE=0.4 bikini_cleft.py … 0.35` → bikini_seam.py → bikini_island.py → bikini_renorm.py 2. halter.json은 bk.json(shape·hide·noBase)에 처리한 비키니 조각을 넣고 name 'halter', tex bikini_01.jpg
- **사용자 최신 요청(비키니3가 할 일)**: "신체오류개선 패치 받아서 다시" — 패치가 들어간 몸(main 합친 이 브랜치)으로 Room1009 실제 화면 사진 10장(다양한 각도·포즈·줌인)을 다시 찍기. 찍는 법: 서버 `python3 -m http.server 8811` 후 `node tools/room1009/outfit_ten.js tools/room1009/outfit_ten_halter.json <스크래치>/ten`(`?dbg&outfit=halter_01`, K.start(), **몸 돌림을 먼저 넣고** R9.GEST[m0xx](6000), 2.2초 뒤 clip 스크린샷 배율 3). 지난번 몸짓·각도: m048 0 / m046 30 / m049 −25 / m068 50 / m021 −40 / m063 90 / m041 15 / m051 −60 / m070 160 / m047 180. 팔 드는 몸짓에서 비키니 홀터 끈·컵이 패치된 몸과 어긋나지 않는지(겨드랑이·쇄골 쪽) 보고, 어긋나면 고친 뒤 찍기. 보낼 파일 이름에 한국 시간. 서버는 다 찍으면 끄기
- 그 뒤 물을 것(번호 객관식, 권장 표시): 배포 요청 / 파일 크기 줄이기(1.7MB) / 다른 색 A·B·C·D / 전부 다 하기
- **비키니3 결과**: 패치 몸으로 찍으니 팔 든 몸짓(m049·m048)에서 홀터 끈이 가슴 위부터 살 속에 묻힘(원인: armfix가 몸 점만 옮김) → room1009/index.html ARMFX에 OFX(옷도 같이 펴기) 넣어 고침, 다른 옷(slip·hoodie·offknit) 깨짐 없음. 사진 10장 다시 보냄. 배포 전. 사용자 "1 3 아직 이상한데 패치받은건가" → 패치 중 쇄골 자동 올림·어깨 무게 펴기가 베스에만 켜져 있었음 → 케이에도 켬(CHANGELOG 비키니3 둘째 줄), 사진 10장 다시 보냄

## 베스 비키니 → "비키니2" 인수인계 (2026-12-13, 배스노란비키니개선1)
- 브랜치 `claude/great-lovelace-hysxg5`(main 0.389 위). 베스 비키니 최종 시안 `docs/mockups/bess_bikini_final.jpg`(파스텔 버터 #f5e2a0, 홀터 끈 + 컵 사이 끈만(밑 끈 없음) + 넓은 컵 C + 옆 가는 끈·하이컷 팬티). 값과 겪은 것은 CHANGELOG 맨 아래 "배스노란비키니개선1" 줄들
- **사용자 최신 요청(비키니2가 할 일)**: "케이로 모델 변경, 같은 모양 흰색 비키니" → 케이 몸(`room1009/outfits/base.json`, 베스와 점 수 같음)에 같은 값으로 `tools/characters/makehuman/outfits/bikini.py`를 돌려 흰색(케이 흰 비키니 #ecece6, `bikini_01.jpg`)으로. 베스 값: `SUB=3 CUPZ=0.2 CUPN=-0.5 KBLEND=0.9 BSMK=0.04 KF=0.7 KB=1.1 SBAND=0.04 TOPF=1.6 TOPB=1.7 NOBAND=1 CT=5.08 CBC=0.15 CBO=0.2 CB=3.8 CTRY=3.93 CO=1.48 CI=0.07 CX=0.8 CBX=0.77`. 케이는 가슴 앞 폭이 베스보다 약 1cm 넓고 가슴 밑 높이도 다를 수 있으니 컵 바닥 CB·CTRY는 사진 보고 맞출 것(베스에서 CB 3.7은 갈비뼈를 판처럼 덮고 3.88부터는 가슴 밑이 드러났음)
- 후처리(베스에서 만든 것, `tools/characters/makehuman/princess/`): `bikini_merge.py <몸 모델> <bikini.json> <그림> <저장> 0`(마지막 값 0 꼭) → 법선 같은 자리 평균 → `bikini_cleft.py … 0.35` → `bikini_seam.py`(뒤 가운데 이음선 틈 = 검은 세로줄). 순서는 `bikini_post.sh`. 케이 몸 모델 json은 base.json 그대로 쓰면 됨(gown 등 뺄 조각 없음)
- 사진: `tools/characters/makehuman/gallery/run.py`(MHDIR·MODEL). 시안은 390×844 HTML 목업, 이름표 A·B·C, 보낼 파일 이름에 한국 시간. 사진 찍을 때 천 옆 들쭉날쭉한 밝은 얼룩이 보이면 그림자 탓이 아니라 천 모양 탓이었음(MeshBasic으로 칠해 확인)
- 게임 넣기는 사용자가 아직 안 정함(베스 시안 끝에 물은 '넣을 곳'은 답 대신 이 요청이 옴)
## 어려운 일 17 → 18 인수인계 (2026-12-13)

- 어려운 일 세션은 이제 "어려운 일 18 (Fable)"(session_01CejgdD7JNdRc7tftqCmKXu). 17(session_01CejgdEZs5pUfsrXc4rnVmi)은 대화가 약 35만 토큰이 되어 넘김
- 17이 끝낸 것: ① 촬영 도구 케이·베스 겨드랑이 앞 접힘(`group/armpit_fix.py`, group.js가 팔 든 각도로 섞음) ② 케이·베스 머리카락(밑면 그늘 `GHAIR2`, `hair_edge.py`·`hair_subdiv.py`·`scalp_cap.py`, 누운 컷 `haircol.js`) — 둘 다 브랜치 `claude/keen-gauss-tlavo7`, 자세한 것은 `tools/characters/makehuman/group/README.md` ③ 게임 Room1009 케이 겨드랑이 앞 어두운 삼각형(`room1009/outfits/armfix.json`, `docs/room1009_outfits.md` 맨 아래) — 브랜치 `claude/great-davinci-okohbx` @ da6622cb, 배포 요청 보냄(반영은 `git fetch origin main` 후 CHANGELOG로 확인)
- 18이 받은 일(감독13이 넘김): 1화 감독판 얼굴 가까운 샷에서 케이 단발 겹 끝이 갈라져 보임("전보다 이상해졌다"). 머리카락 패치(HAIRFIX·HAIRRIGID)를 꺼도 그대로 → 먼저 group.js 머리카락 그리기 방식(`GHAIR2=0`이면 예전 양면 한 번 그리기)을 의심할 것. 브랜치 `claude/keen-gauss-tlavo7`

## 엉덩이춤2 결과 (2026-12-13)
- 브랜치 `claude/amazing-wright-odze0l`. 베스 엉덩이 흔들기 게임 값 확정(사용자 승인): `HIPS.c`·`HIPS.cd`(드레스 rl 24·ha 1.3). 양옆만, 무릎 35 고정(pbs 0), 윗몸 고정(up .85 = 가슴이 엉덩이를 15%만 따라감, 가슴 자리를 재서 맞춤), 두 손바닥 뒤통수(palm·`palmOn`), 박자 1.5배(f .825), 끝날 때 손이 귀 옆→가슴 앞으로 내려옴(rm 2·rel .75, 사용자 선택 B), 흔들 때 대사 자막 41%(#ksub.hi). 값 기록은 CHANGELOG "엉덩이춤2" 줄들
- 도구: `tools/tests/shake_video.js`에 ORBIT=1(카메라 한 바퀴), STILL=t(머리 가까이 5방향 사진). 로컬 시험 `bess_shake_test.js` 통과(오류 없음, 12명 모임)
- main과 합칠 때 bessFile(옷 3벌)에 `window.__bessFit` 기록을 되살림(드레스면 HIPS.cd). 배포 요청 보냄
- 사용자가 말한 "속도 1.5배로 하기로 했다"는 저장소·이전 세션 대화에서 기록을 못 찾아 지금 박자(.55)의 1.5배로 넣음

## 블랙레이1 (2026-12-13) — 눈 모양 바꿈(표절 논란 피하기)
- 사용자 선택: 흰 렌즈 두 개(검은 눈가 안) → **흰 한 줄 바이저**(시안 H "양끝 뾰족·가운데 두꺼움"을 조금 두껍게, 가운데 두께 0.16). 검은 눈가(둥근 모양)는 그대로
- 도구 `tools/characters/blackray_visor.py <원본 json> <원본 body.jpg> <출력 json> <출력 body.jpg>`(원본은 커밋 7c8cc0cd의 chars/blackred/): lens·eyes 조각 빼기, 눈구멍을 렌즈 높이까지 메우기(점 344개, 법선 다시), 얼굴 3D 좌표로 바이저 그리기. 카드 사진 `img/chars/blackred.webp`는 card_photo.js로 다시 찍음
- 시안(스크래치만 보냄): 눈 모양 10종 → 새 모양 10종 → 흰 바이저 20종 → H 다듬기 A~D

## 새 인물 메이파커 진행 중 (2026-12-16~17, 세션 "새인물 메이파커" → "메이2" → "메이3", 브랜치 `claude/cool-cray-tt6nl8`)
## 새 인물 미도리 (2026-12-16, 세션 "새인물 걸그룹카리나" → "미도리2" → "미도리3" → "미도리4" → "미도리5")

- 기록·만드는 법 전부 `tools/characters/makehuman/midori/README.md`. 실제 인물을 닮게 하지 않는 새 인물. 브랜치 `claude/great-ptolemy-g0xtbd`
- (2026-12-17 미도리6) main에 먼저 배포된 어려운 일 25의 임시 미도리(0.473, under_game.json·임시 목소리)를 미도리5 것으로 바꿔 합침. 댄스 고르기 화면(뒷줄·칵테일 드레스)은 main 것 유지
- (2026-12-17 미도리5 → 미도리6) 기본 옷 brasuit_02, 카지노 손님, Room1009 25%씩, 목 +3.2cm, 눈썹·아랫입술·턱·아이라인 고침(배포 전). 남은 일은 README 맨 위 "미도리5 → 미도리6"
- (2026-12-17 미도리4) 몸·머리 다듬기 끝, 댄스게임·Room1009에 넣음(배포 전), 카지노 손님은 미도리5가 이어 함. 남은 일은 README 맨 위 "미도리4 → 미도리5 인수인계"
- (2026-12-17 미도리2 → 미도리3) 얼굴·머리(커뮤니티 477, 안 넘김) 확정. 지금은 "키가 커 보인다" → 다리 길이 후보 A~D를 전신 사진으로 보여 줄 차례. 자세한 것은 README 맨 위 '지금 상태와 다음 할 일'
## 새 인물 메이파커 진행 중 (2026-12-16, 세션 "새인물 메이파커" → "메이2", 브랜치 `claude/cool-cray-tt6nl8`)
- 사용자: 스파이더맨 이모 메이 파커와 비슷하게, 40세 동안, 사용자 사진의 옷(빨강→보라→파랑 물든 셔츠·허리 매듭·연청 바지·링 귀걸이). 얼굴은 실제 배우를 닮게 하지 않음
- 확정: 후보 A 옷, 가슴 D, 몸매 D(어깨 좁고 팔 가늘게), 얼굴선 A(사각턱만 매끈). 기록·다시 만들기·남은 일은 `tools/characters/makehuman/mayparker/README.md`
- 메이2(2026-12-17)에서 확정: 입 B 하트 입술 90%, 눈 95%, 얼굴 폭 .28(head-scale-horiz-decr), 턱 짧게 .3, 표정 21개(`mayparker/faces.json`, 입 벌림·윙크·이 보임 제외). 신체 사이즈는 인치로 말하기(CLAUDE.md). 치수: 키 165cm, 약 45kg
- 가슴: Fable(어려운 일 25)이 MakeHuman 가슴 값으로 B 확정(32.8인치, README 17차), 셔츠 꼭지 비침은 nipflat.py로 고침. 가슴 스킬에 꼭지 이상적 비율 추가
- 선택 기다림: 귀걸이(머리카락에 가려짐) A 고리를 바깥으로 / B `mayparker/tuck.py`로 귀 뒤로 머리 넘기기
- 다음: 입술 색 후보, 게임용 모델·카드·대사·목소리·게임 연결(번호로 묻기), 세계관 설정(WORLD.md에 없음)
- **메이3(2026-12-17) 한 일**: 댄스게임에 넣음 — 게임 모델 `chars/mayparker/may_game.json`(옷 TIE-DYE SHIRT, 표정 21개 XP.mayparker, BROW·FXN·SOFT), 카드 사진 `img/chars/mayparker.webp`(chars/idle.js WHO.mayparker, 본게임 미연결), 고르기 화면 베스·케이 사이 뒷줄(사용자 "미도리처럼 뒷줄"), 앞머리 빈 곳 메움(nohairpaint 0), **안경 A 금색 얇은 테 확정**(looks MAY glasses_env). 배포는 아직 안 함
- **메이4(2026-12-17) 한 일**: 케이 옷 전체를 메이 댄스 NEXT FIT으로(맨몸 바탕 chars/mayparker/maybare_game.json, chars/mayparker/outfits, 춤 처음 옷은 TIE-DYE). 후드티 뒤 머리 사이 비침은 그대로. 배포는 사용자 답 기다림
- **메이4 추가(2026-12-17, 0.507 직접 배포·실제 주소 확인)**: 키 158cm, 가슴 KFE(가슴 스킬 3), 몸통 치수 31-20-19-36인치(looks MAY·MAY_BARE `post_targets` → make_may.sh가 scale 뒤 `outfits/kmorph_nn.py`, 일부 지운 몸은 uv로 MakeHuman 점을 찾음), 표정 5개(2 11 21 38 39), 기본 옷 다듬기(cloth_taper·knot_surf·cloth_normal, decimate KEEPW). 케이도 33-23-21-36인치로(room1009/outfits/base.json kmorph_nn, Room1009 옷 23벌 bust_outfit_move·layer_keep ?v=hi18, 게임 K hero_game CLOTH=tee,shorts·outfits 29개 bust_game_outfit_move). 치수 재기·맞추기 도구는 메이5가 필요하면 다시 만듦(몸 단면 둘레, 밑가슴 = 가슴 꼭대기 9cm 아래)
- **메이5가 할 일**: 사용자 "메이 다양한 포즈·각도·줌인·앉아서·뛰면서 사진 100장" → 옷 입은 모습으로(기본 TIE-DYE 또는 케이 옷), 스킬 group-photo의 pose_lib.js 100가지 자세. 맨몸은 서 있는 정면·비스듬히·옆·뒤 한 장만(CLAUDE.md 알몸 보기). 사진은 스크래치에서 zip으로
- **메이5 한 일(2026-12-17)**: ① 메이 사진 100장(사용자 요청으로 맨몸, 성적인 자세 제외, 스크래치 zip으로만 보냄·커밋 안 함). 만드는 법: 스크래치 `may100.js`(pose_lib 98가지 − 눕기 2 + mh_run1·2, 서는 자세만 상반신·얼굴 줌, 몸 돌림·카메라 높이 섞기) + 맨몸은 저장소를 심볼릭 링크로 복사한 폴더에서 chars/idle.js의 mayparker file만 maybare_game.json으로 바꿔 scene_photo.js로 찍음. 의자 앉기는 의자도 몸과 같이 돌리고(bench yaw 라디안), 쪼그려 앉기는 옆(yaw 75~80) ② 댄스 메이 옷 정리(0.511): 사용자 "1~8, 32~34, 41~끝 삭제, 기본은 9번" → dance/index.html `MAYNO`(hoodie_01·02, cocktail_01~05, bikiniwide_01, mh1239, mh338·674·3440·3453, TIE-DYE는 GIRLS.mayparker에서 뺌)·`MAY0='cocktail_06'`(샴페인 골드, 목록 맨 앞·고르기 화면 모델). 남은 30벌(케이 tee 포함 — 사용자가 tee는 답 안 해서 둠) ③ 롱드레스(longtee) 뒤 천 조각(엉덩이 밑 트임 안쪽이 드러남): dance/dance.js에서 케이 다리 무게 `longW`와 `_cut`을 메이(0.513)·미도리(배포 요청 f1a73c4)에도 쓰되 앞쪽 천(z > 골반)은 원래 무게로 되돌림(앞까지 바꾸면 골반 앞 살 비침). 옷 확인 사진: 스크래치 `mayfit.js`(옷마다 hip 앞·뒤·up2, 댄스 화면 `?t=0.1&c=mayparker&fit=<id>`)
- **메이6가 할 일**: 사용자에게 다음 할 일 번호로 묻기 — 1 옷 입은 메이 100장(자세·각도·줌) 2 메이 남은 30벌 앞·뒤·팔 위 다시 보기 3 미도리 옷 전체 보기 4 전부. 미도리 롱드레스 배포(0.514 예정)는 실제 주소에서 확인
- **메이5 추가(2026-12-18, 메이7로 넘김 — 사용자 "끝나면 메이7로")**: ① 어깨 모양 A(자료실 1597 Shoulder Shape 1.0, tools/may_shoulder.py, d1f4769c) ② 태닝 자국(tools/may_tan.py, 세기 C·짧은 반팔·반바지·얼굴 A) — 둘 다 배포 요청함, 실제 주소 확인은 메이7이 ③ 사진 도구(chars/idle.js·group_photo.html)에서 팔 든 어깨 깨짐은 어려운 일 32에 넘김(댄스 화면은 괜찮음). 고친 뒤 메이 100장 중 팔 든 장 다시 찍기는 사용자에게 번호로
- **메이7 한 일(2026-12-18, 메이8로 넘김 — 사용자 "메이8에서 기본의상변경")**: 전부 배포·실제 주소 확인(0.522·0.524). ① 댄스: 메이 모델 Root가 케이보다 .91 높아 떠서 커 보이던 것 → dance/index.html makeGirl에서 Root를 케이(-7.994)에 맞춤 ② Room1009에 메이(?char=mayparker, 다섯 명 20%씩, 한 벌 모델 chars/mayparker/may_game.json, BFIT 'may'·MAY 분기) ③ 카지노: 메이 = 늘 바카라 딜러(CAST fix.bac, 자기 딜러 대사 SP.mayparker.L.dealer → dsay), casino/kay.js ONE ④ 설정 docs/WORLD.md 메이 절(38세·158cm·간호사 겸 카지노 딜러·퀸즈), 케이 키 165cm ⑤ 대사 '은근하게 아닌 척 섹시'(tools/voice/may_lines.py, Room1009 36줄+가슴 6, 카지노 SPECIAL MAY), 목소리 af_heart+af_bella 반반 속도 1.08(사용자 선택 D) → sfx/mayparker/·room1009/voice/boob_mayparker_*·casino/voice/mayparker/(tools/voice/casino_special.py VX mayparker). 대사 바꾸면 해당 mp3 지우고 두 스크립트 다시 돌림 + voice-check. **메이8 할 일**: 기본 의상 변경(Room1009·카지노는 may_game.json 한 벌 모델의 cloth=물든 셔츠+흰 바지, 댄스 기본은 MAY0='cocktail_06'). 어느 화면·어떤 옷(간호사복 후보 등)인지 사용자에게 번호로 묻기
- **메이8 한 일(2026-12-18)**: 메이 기본 의상 변경(사용자 "랜덤"). 딜러복 4벌(A 클래식 블랙·B 버건디 스커트·C 올블랙 금장식·D 넥타이·팔 밴드)·간호사복 4벌(A 네이비·B 하늘색+흰 이너·C 흰 원피스·D 와인 스크럽, 청진기) — `tools/may_uniform.py`(장교복·승무원복 재킷을 조끼·소매로 나눔, 어깨 둥글게) → `chars/mayparker/outfits/uni_*.json`·`chars/mayparker/uni/`. 올림머리 2가지(자료실 2477 쪽머리·3542 헝클) 바탕 모델 `maybare_up1/up2_game.json`(`tools/may_updo.py`, 맨몸 모델에 없던 머리통 면 head2·두피 칠 지움). 카지노 딜러 = 딜러복 4벌 무작위(긴 머리), Room1009 = 간호사복 4벌 × 머리 3가지 무작위(`chars/mayparker/uni.js` MayUni, 시험 `?mayfit=uni_nB&mayhair=up1`), 댄스 기본 = 간호사복 무작위 + 머리 무작위, 8벌 모두 옷 목록 맨 앞(MAYUNI). 옛 한 벌 모델 may_game.json은 카드 사진(chars/idle.js)만 씀. 알려진 흠: 딜러복 팔 들면 어깨 끝 흰 셔츠 조각, 승무원복 바탕 치마는 쪼그리면 갈라짐(원래 승무원복과 같음)
- **메이8 → 메이9(2026-12-18 대화가 길어져 넘김)**: 메이8 추가로 한 일 — 어깨 둥글게, 간호사 청진기, 가슴 두 덩이를 한 덩어리로(tools/may_uniform.py bridge: 겹 간격 유지·미는 양 고르게, smoothn 솔기 법선, covered 안 셔츠 가린 면 지움), 딜러 소매 윗부분 조끼 밑(capin). 배포 0.526·0.527 완료(0.526 실제 주소 확인함), 마지막 c3d3f35 배포 요청함(실제 주소 확인은 메이9가). 승무원복 바탕 치마(uni_dB·uni_nC) 쪼그릴 때 갈라짐은 어려운 일 32에 넘김(메이9는 그 파일 고치지 않기). 사진 도구 tools/may_shots/README.md. 올림머리 등 새 머리를 만들려면 MakeHuman 재료(README 1번 mpfb2·system assets, 자료실 머리는 assets.json nid로 받아 sys/hair/h<번호>/, diffuse 그림 이름에 diffuse 넣기)를 받고 scipy 설치(pip install scipy) 뒤 tools/may_updo.py 머리말 순서. **메이9 할 일(사용자 요청)**: "안경 벗은 얼굴과 헤어스타일 의상 다양하게 시안" — 안경(glasses 메시) 뺀 메이를 머리 여러 가지(긴 머리·쪽머리 up1·헝클 올림머리 up2·새 머리 예: 시스템 ponytail01·bob01/02, 자료실 머리) × 옷 여러 가지(딜러복·간호사복·칵테일·목폴라 등)로 바둑판 시안(후보 A~D, 칸마다 이름)
- **메이9 한 일(2026-12-18)**: 안경 벗은 얼굴·머리×옷 바둑판, 안경 비교, 눈 크기 단계 시안(사용자 취소, 반영 안 함). 가슴 한 덩어리는 페이블35가 고침(법선·가슴 밑 턱, 흰 간호사복 nC 가운데 솔기·가슴 밑 선은 사용자가 그대로 두기로). 새 머리 후보 4가지(시스템 ponytail01·bob01·bob02·braid01, tools/may_updo.py) 중 포니테일 선택 → maybare_pony_game.json, 이마 머리선 C(tools/may_hairline.py). 머리 무작위 4가지(긴 머리·up1·up2·pony)를 Room1009·댄스·카지노 딜러 모두에(chars/mayparker/uni.js, dance/index.html mayHair). 규칙: 메이 반영은 카지노에도 같이(CLAUDE.md). 0.532·0.533 배포, 실제 주소에서 카지노 딜러 포니테일·Room1009 포니테일 확인함
- **메이9 → 메이10(2026-12-18 사용자 "메이10")**: 남은 일 없음(사용자 다음 지시 기다림). 사진 도구 tools/may_shots/README.md(실제 주소 찍기는 스크립트 주소만 바꿈). 새 머리를 또 만들려면 재료(mpfb2·system assets) 받고 pip scipy → tools/characters/makehuman에서 looks MAY_BARE에 hair만 바꾼 항목으로 make_may.sh → decimate(body 26000, hair 4000) → textures_game → 저장소 뿌리에서 python3 tools/may_updo.py <폴더> <머리> <이름>
- **메이10 한 일(2026-12-18)**: 간호사복 버건디(와인 스크럽 uni_nD) 삭제(간호사복 3벌), 태닝 B(흰 부분 +18%→+5%, 반팔 .27→.12·반바지 Y -0.4→0.4, tools/may_tan.py, bodybare·uni/bodybare_pony·up1·up2는 머리 부분만 두고 새 몸 그림으로 맞춤), 댄스게임 눈 감는 표정 제거(베스 A05·A21, 세리나 B16·C, 메이 A21·B16; Room1009는 그대로), 메이 쪽머리 up1 무작위에서 뺌(Room1009·카지노·댄스, 파일은 ?mayhair=up1 시험용으로 남김). 전부 배포·실제 주소 확인함. 맨몸 혼자 찍기: tools/body_shot/shot.js를 L=[메이]·W600 H1200·X ±5로 바꾼 사본을 스크래치에 만들어 씀
- **메이10 → 메이11(2026-12-26 사용자 "메이11")**: 남은 일 없음(사용자 다음 지시 기다림)

## 새 인물 킹 → 오딘 (2026-12-12, 세션 "새로운인물 킹", 브랜치 `claude/dreamy-ritchie-c3903o`)

- 흐름: "새로운인물 킹" → 위대한 왕 26명 3D 시안 → 위인 13~31번 → 오딘·토르, 그리스 신화 8명 → 사용자가 뉴턴·오딘·아테나 고름 → "일단 오딘만"
- 도구·값: `tools/characters/makehuman/king/`(README). 오딘 = `figures.json`의 `O_oldking`(모자·안대 없음, 오른손에 창, 흰 긴 머리·긴 수염, 회색 옷 + 털 단 푸른 망토, 옷 껍질 cloth)
- 다시 만들기: `LOOKS=king/figures.json bash king/make_king.sh <재료> <출력> O_oldking` → `HEADY=7.9 LIPS=0 SHARP=0 COVERS=cloth,skirt,shoes NORMAL_MESHES=body,cloth TARGET='{"body":4300,"cloth":1900,"eyes":200,"brows":120,"lashes":200,"shoes":480,"hair":1100,"skirt":520,"cape":816,"beard":160,"mus":160,"prop":32}' python3 decimate.py king.json tmp.json` → `LIPS=0 SHARP=0 python3 textures_game.py tmp.json game/` → `chars/oldking/oldking_game.json`(삼각형 약 11,900, 망토는 줄이면 털 테두리가 깨져 그대로 둠)
- 게임 모델 `chars/oldking/`(게임 미연결), 비교 `docs/mockups/oldking_game_cmp.jpg`. 남은 것: 카드 이름·문구, 대사·목소리, 게임 연결(사용자에게 번호로 묻는 중)
- **사용자 결정(2026-12-12)**: 카드 이름 "올드킹"(카드 표기 OLD KING, 파일·코드 이름은 oldking), 다음 작업 "전부 다 하기" = ① 대사 약 180줄 + 목소리 후보 A~D(후보마다 짧은 대사 한 줄, 한 파일에 A·B·C·D 순서) ② 고르기 카드 시안(390×844) ③ 오딘 기술 시안 A~D(예: 창 던지기, 까마귀 떼). 세션 "킹2"가 이어 함
- **킹2(2026-12-12)**: 대사 초안 `docs/OLDKING_LINES.md`(182줄, 승인 전), 목소리 후보 `docs/mockups/oldking_voice_ABCD.mp3`(A bm_lewis .82 / B bm_daniel .84 / C am_fenrir .80 / D bm_fable .85, 대사 "The old king rides again."), 카드 시안 `oldking_card.html·png`(4쪽, 소개 문구 A~D), 기술 시안 `oldking_skill.html·png`(A 창 던지기 / B 까마귀 떼 / C 여덟 다리 말 / D 룬 결계), 카드용 사진 `oldking_cut.png`(gallery/run.py 정면 사진에서 하늘을 빼 만듦. chars/idle.js 대기 자세로 찍으면 창이 손에서 떨어져 나감 → 게임 연결 때 손볼 것). → 사용자 선택 "1 1 1 1"(목소리 A bm_lewis .82, 문구 A, 기술 A, 대사 승인) + "창말고 지팡이": 대사·문구("One staff. Two ravens.")·기술("지팡이 던지기") 고침, 목소리 `sfx/oldking/` 183개. 지팡이 모양 후보 `oldking_staff_ABCD.jpg`(A 옹이 knob / B 말린 끝 curl / C 갈라진 끝 fork / D 푸른 보석 gem, `figures.json` prop `{"t":"staff","st":..,"over":0.6,"r":0.11}`) 선택 기다림. 기술은 사용자 요청으로 "벼락이 하늘에서 내려와 꽂힘"(obolt, "Strike from the sky!")으로 바뀜, 꽂히는 모습 후보 `oldking_bolt.png`(A 앞에 큰 벼락 하나 / B 세 줄기 차례로 / C 둘레 고리 / D 경찰차에 꽂힘) 선택 기다림. 고르면 O_oldking을 바꾸고 게임 모델·카드·기술 시안 다시 만듦
- **킹2 이어서(2026-12-13)**: 사용자 선택 벼락 A(앞에 큰 벼락 하나, obolt), 지팡이 C(갈라진 끝) → `figures.json` O_oldking prop `{"t":"staff","st":"fork","over":0.6,"r":0.11}`, `chars/oldking/` 다시 만듦(prop 목표 64). 시안 `oldking_card.png`·`oldking_bolt.png` 새 모습. 사용자 요청 "목소리 좀 더 할아버지" → 후보 `docs/mockups/oldking_voice2_ABCD.mp3`(A bm_lewis .78 피치 .90 / B bm_lewis .76 피치 .86+떨림 / C bm_george .76 피치 .86+떨림 / D bm_daniel .78 피치 .84+떨림 강, ffmpeg asetrate·vibrato) → 사용자 선택 D, sfx/oldking 183개 다시 만듦(oldking_lines.py 맨 위에 변환 명령). 남은 것: 게임 연결(사용자에게 아직 안 물음)
- **게임 연결(2026-12-13, 사용자 선택 1)**: index.html — CHARS 10번째 `{id:'oldking',name:'OLD KING',tag:'One staff. Two ravens.'}`, heroChar·kayModel에 oldking, 대사 `ODLINES`(자막 "Old King:"), 목소리 sfx/oldking/, 팔 `KA.oldking`(왼팔 잭, 오른팔 지팡이 쥔 채 굽힘 r:-14 f:40 e:62 t:-50, 흔들기 .25배 `rsw`), 지팡이는 모델 prop 대신 코드로 손뼈에 붙이고 `oldkingStaff()`가 매 장면 몸 기준으로 곧게 세움(운전 중 숨김, K.wand 재사용), 기술 버튼 BOLT(파란색) `oldkingBolt()`·`oldkingBoltFx()`: 앞 7m·오른쪽 1.6m에 벼락, 3.2m 안 행인 쓰러짐·수배 +1, 2.5초 쉼. chars/idle.js WHO.oldking(staff·sx·tp·cut, 카드에서 지팡이가 틀에 들게), 카드 사진 img/chars/oldking.webp. 확인 `tools/tests/oldking_game_shot.js`·`oldking_bolt_shot.js`. 운전 중 벼락(쫓길 때, AB_SET.oldking, 경찰차 2대 4초 멈춤, `ability_shot.js <접두어> oldking bolt`). 벼락 쓸 때 동작 = 사용자 선택 A 하늘로 치켜들기(`ODP` r150 f15 e10, 지팡이 6 위로, 0.45초에 `oldkingStrike`)
- **카드 고유 동작(2026-12-13)** `docs/mockups/oldking_idle_ABCD.png`, 사용자 선택 5 = 4가지 모두 넣음(WHO.oldking.sig). 시안에 쓴 chars/idle.js 동작(그대로 mk로 넣으면 됨, D는 지팡이를 손 위로 5 밀어야 함): `mk('otap',3.6,u=>{const k=en(u,.2,.2),q=Math.max(0,S(u*2));return{k,r:{r:-14+12*q,f:40+14*q,e:62+48*q,t:-50},fr:78,hd:[-4*k,0,0]}});` / `mk('obeard',4.6,u=>{const k=en(u,.25,.25);return{k,l:{r:-8,f:72,e:150-12*Math.abs(S(u*2)),t:-35},fl:30,hd:[-12*k,-6*k,0]}});` / `mk('ofar',4.6,u=>{const k=en(u,.3,.3);return{k,hd:[-24*k,12*k,0],sp:[-6*k,0,0],cl:[4*k,-4*k]}});` / `mk('ohail',4,u=>{const k=en(u,.2,.25);return{k,r:{r:150,f:15,e:10,t:0},fr:78,hd:[-12*k,0,0]}});`
## 도메인 (2026-12-12)
- 실제 주소가 **https://cityarcade21.com/** 으로 바뀜(DNS Cloudflare, DNS only). 예전 cityarcade21.github.io 주소는 새 주소로 넘어가므로 아래 예전 기록의 주소도 그대로 열림. 자세한 것은 `docs/decisions.md` "도메인" 줄

## 의상공유1 (2026-12-12) — 케이 옷을 다른 인물에게
- 브랜치 `claude/eager-mccarthy-zs4gr1`. 사용자 선택: 베스 = 목폴라 롱드레스 아이보리(longtee_03, 살색 하이힐), 세리나 = 장교 군복 차콜 블랙(officer_02, 검정 하이힐), 딥다크 = 검정 재킷+브라 미디엄 그레이(brasuit_03). 시안 `docs/mockups/share_{bess_longtee,serena_officer,deepdark_brasuit}.jpg`(승인 전, 게임 미반영)
- 새 도구 `tools/characters/makehuman/outfits/kay_outfit_share.py <인물 모델.json> <옷 id> <출력.json>`(쓰는 법·조절값은 파일 머리말). 몸 점 수가 달라도 됨(피부 UV로 대응). 예전 `princess/kay_outfit_fit.py`는 베스 전용
- 만든 순서(재료는 `princess/make_all.sh`가 받는 것 + 머리 1677·2667을 `sysx/comm/h<번호>/`에, ember는 `<재료>/mpfb`=mpfb/mpfb·`sysx`, witch는 `<재료>/mpfb`·`sys`=sysx로 연결):
  - 베스: `bash princess/make_all.sh <작업>` → `KEEPBODY=1 python3 make_princess.py <작업>/n <작업>/out looks/v1_nobun.json` → `HEELS=kal_heels_nude.jpg DROP=gown,piping,shoes kay_outfit_share.py <작업>/out/princess.json longtee_03 <출력>`. Room1009 롱드레스 그림은 분홍 조명 보정이 들어 있어 낮 사진에서는 ×(231/216, 226/229, 210/199)로 되돌린 그림을 씀
  - 세리나: `bash ember/make_ember.sh <재료> <출력>` → `HEELS=kal_heels_black.jpg DROP=shoes kay_outfit_share.py <출력>/ember.json officer_02 …`(ember.json = 코트 입히기 전 몸)
  - 딥다크: witch.json의 shoes에 no_delete를 넣은 설정으로 `SOFT=2 JIG= CFG=… bash witch/make_witch.sh` → `MAKEUP=1 python3 -I witch/paint_witch.py <출력>/witch.json <출력>/skin_base.png <출력>/skin_mk.jpg` → `BODYTEX=skin_mk.jpg DROP=coat,cat,book kay_outfit_share.py <출력>/witch.json brasuit_03 …`
  - 사진: gallery/run.py, 장면 post 끝에 하이힐 `;for(const s of ['l','r']){BB['foot_'+s].quaternion.multiply(qa(X,40));BB['ball_'+s].quaternion.copy(qa(X,-40))};__S.g2.position.y+=0.0545`(한 번만 더해지게), 팔은 jack/stand_shots.json 값(raise −70처럼 크게 내리면 팔이 몸속으로 들어감)
- 겪은 것: 가까운 몸 점 6개로만 옮기면 가슴 큰 몸(딥다크)에서 재킷 앞자락이 가슴 밑에서 꺾이고 어깨끈이 지그재그 → 이동량을 몸 면에서 고르게(BS) + 옷 면에서 고르게(SM) + 몸 밖으로 밀기(CAP, 옷 면 법선 쪽. 몸 법선 쪽으로 밀면 가슴 사이에서 브라가 접힘). 베스 롱드레스 어깨의 소매 이음새 턱은 케이 원본도 같은 자세에서 똑같음
- 사용자 결정(2026-12-12): **베스·세리나 승인**(게임에 넣기 — 아래 "게임 넣기" 줄), **딥다크는 "안어색 개선"** → 3회 다듬어 시안을 다시 보냄(`share_deepdark_brasuit.jpg` 새 그림, 승인 전)
- 딥다크 다듬으며 도구에 넣은 것(지금 기본값): 구두는 덩어리째 선형 변환(RIGID, 점마다 옮기면 앞코가 구겨짐) / 밀어낼 때 가슴골을 메운 몸을 씀(BRIDGE: 브라가 케이 원본처럼 한 장으로 걸쳐짐) / 미는 방향은 고르게 한 몸 법선(NS 400, 옷 면 법선은 접힌 깃에서 흔들려 깃이 들쭉날쭉) / 미는 양 퍼뜨림 PSM 8·PIT 10 / 최소 띄움 MINC 5mm / 옷 가장자리 선 고르게 EDG 12. 베스·세리나 승인 시안은 이 변경 전 도구(`outfits/kay_outfit_share_v1.py`)로 만든 것
- 사진 찍을 때 주의: gallery는 쉬는 자세의 가장 낮은 점(구두 굽 끝)을 땅에 세우므로 하이힐 post에 몸 올리기(+0.0545)를 **넣지 않는다**(넣으면 5cm 뜸. 베스·세리나 첫 시안은 떠 있음). 바지 밑단 뒤 트임·등 가로 줄·엉덩이 가운데 선·구두 뒤 흰 줄은 케이 원본에도 있는 것
- **딥다크 브라 다듬기**(2026-12-12 사용자 "딥다크가 가슴이커서 브래지어가 이상하게 나오는거 안어색개선"): 브라가 평평한 통처럼 나오던 것을 케이 원본 모양(둥근 두 컵·하트 윗선·곧은 띠·곧은 끈)으로 맞춤. 시안 `share_deepdark_brasuit.jpg` 다시 교체(승인 전). 도구에 넣은 것(지금 기본값): 가슴골은 절반만 메움(BRF 0.5, 전부 메우면 통 모양) / 딱 붙던 점은 떠 있으면 몸 쪽으로 당김(TIGHT 6mm) / **컵 끝 둥글게(APX 0.3)**: 가슴 꼭대기 둘레 3cm 안의 이동량을 둘레 값에서 이어 채우고(bfill) 밀어낼 몸의 끝도 같은 모양으로 — 꼭지 자국처럼 보이던 것은 꼭지가 아니라 인물 가슴 끝이 케이보다 약 1.6배 뾰족해서 컵 끝이 뾰족해진 것이었음(단계별로 재서 확인). 해 봤지만 끈 것: SNAP(딱 붙던 점을 몸의 같은 자리에 붙임 → 끈이 구불거리고 아랫단이 W 모양), GSM(옷 면 고르게 → 가장자리가 줄어듦), CSM을 크게(150 → 울퉁불퉁), ENV=0(가슴 밑에서 살이 뚫고 나옴), APX 0.5(가운데가 깊게 파이고 구멍). 확대 촬영 장면은 ddf 자세에 `d 1.25, ty 1.40, yaw 0·35·90`
- **게임 넣기(베스·세리나, 2026-12-12 끝)**: `chars/bess/longtee_game.json`(삼각형 12,817) + `longtee.jpg`·`heels_nude.jpg`, `chars/ember/officer_game.json`(11,520) + `offjk·offsh·offpt.jpg`·`heels_black.jpg`. 엔진 `bessFile()`(셋이 같은 확률, 시험 `?char=bess&fit=dress|suit|longtee`), `emberFile()`(코트·군복 반반, 시험 `?char=ember&fit=coat|officer`). 로컬 390×844에서 걷기·달리기·운전석 확인(콘솔 오류·404 없음). 확인 도구 `node tools/tests/share_fit_shot.js <접두어> bess longtee`(서버 8802를 켜고 돌린 뒤 끔)
  - 다시 만들기 베스(S=작업 폴더, T=tools/characters/makehuman): `bash princess/make_all.sh $S/pw` → `KEEPBODY=1 python3 princess/make_princess.py $S/pw/n $S/bl/gs princess/looks/game.json` → `HEELS=kal_heels_nude.jpg DROP=gown,piping,shoes python3 outfits/kay_outfit_share_v1.py $S/bl/gs/princess.json longtee_03 $S/bl/gs/p_lt.json` → `python3 outfits/share_slit_longtee.py $S/bl/gs/p_lt.json $S/bl/gs/princess.json chars/kay/outfits/longtee.json $S/bl/gs/p_lt2.json -1.2`(운전석에서 치마가 판처럼 뻗고 종아리가 비어, 케이 게임 롱드레스의 옆트임 면을 가져오고 정강이 살을 되살림) → gs 폴더에서 `TARGET='{"body":5600,"hair":1200,"eyes":320,"tiara":1200,"longtee":3400,"heels":500}' COVERS=heels NORMAL_MESHES=body,longtee python3 $T/decimate.py p_lt2.json lt_tmp2.json` → `LIPS=0 BROW=1 python3 $T/textures_game.py lt_tmp2.json $S/bl/g2` → G=$S/bl/g2/hero_game.json에 차례로 `game_fixnan.py $G` / `YF0=0.0 YF1=1.6 game_skirt_follow.py $G $G longtee 8` / `game_wsm.py $G longtee 10 -1.5` / `game_lap_crease.py $G $G longtee` / `game_calf_back.py $G $G longtee` → heels 조각 tex를 `heels_nude.jpg`로 바꿔 저장, 그림은 g2/heels.jpg → `chars/bess/heels_nude.jpg`, `chars/kay/outfits/longtee_03.jpg` → `chars/bess/longtee.jpg`
  - 다시 만들기 세리나: `bash ember/make_ember.sh $S/re $S/em` → `HEELS=kal_heels_black.jpg DROP=shoes python3 outfits/kay_outfit_share_v1.py $S/em/ember.json officer_02 $S/eo/eo.json`(em의 그림을 eo에 복사) → eo 폴더에서 `COVERS=offjk,offsh,offpt,heels NORMAL_MESHES=body,offjk LIPS=0 SHARP=0 TARGET='{"body":5000,"eyes":200,"brows":120,"lashes":200,"hair":1100,"offjk":2600,"offsh":500,"offpt":1300,"heels":500}' python3 $T/decimate.py eo.json eo_tmp.json` → `LIPS=0 SHARP=0 python3 $T/textures_game.py eo_tmp.json $S/eo/game` → heels tex를 `heels_black.jpg`로 바꿔 저장, 그림 offjk·offsh·offpt.jpg와 game/heels.jpg(→ `heels_black.jpg`)를 `chars/ember/`에
  - 남은 흠: 베스 게임 롱드레스에는 옆트임이 있음(시안에는 없음), 게임 조명에서 아이보리가 시안보다 하얗게 보임, 실제 휴대폰 성능은 안 봄
- **"의상공유2" 세션으로 넘김(2026-12-12 23시)**: 배포 요청 보냄(배포 세션, 커밋 `73362312` = main 0.374를 합친 것). 남은 일 ① 반영 확인: `git fetch origin main` 후 CHANGELOG·실제 주소 VERSION을 보고, 들어갔으면 실제 주소에서 `?char=bess&fit=longtee`, `?char=ember&fit=officer`를 열어 확인한 뒤에만 완료라고 말하기 ② 딥다크 브라 다듬은 시안(`docs/mockups/share_deepdark_brasuit.jpg`)에 대한 사용자 답 받기(보기: 1 승인하고 게임에 넣기 / 2 더 다듬기 / 3 다른 케이 옷으로 바꾸기 / 4 딥다크는 그만두기). 스크래치 파일은 넘어가지 않으므로 딥다크 몸·옷은 위 "만든 순서"대로 다시 만듦
- 남은 것: 딥다크는 브라 다듬은 시안의 승인을 기다림(게임 넣기는 사용자가 아직 고르지 않음 — 넣게 되면 세리나와 같은 순서, 도구는 지금 판 `kay_outfit_share.py`)

## 입벌림개선2 (2026-12-12) — 크게 벌릴 때 입 둥글게
- 사용자 선택 A(타원): `mouth.js` 기본값 `oval:2`. 벌린 입 둘레를 타원에 맞춤(9명 모두, 벌림 크기 그대로). 시안 A~D·말하는 영상은 스크래치로만 보냄. 자세한 것은 스킬 talk-mouth '겪은 것' 3차

## 입벌림개선1 (2026-12-12) — 말할 때 입 벌리기(게임 인물 9명)
- **"입벌림개선2" 세션으로 넘김(2026-12-12, 사용자 선택 "1 1")**: 할 일 = 크게 벌릴 때 입 모양이 각진 것(마름모·육각형)을 둥글게(9명). 먼저 A~D 후보 시안 한 장(`mouth_shot.js close`, `MOPT`), 고르면 적용. 시작 브랜치 `claude/ecstatic-darwin-hvocsj` @ 8c7a599c(배포 세션에 요청함, 반영 여부는 `git fetch origin main`으로 확인). 각진 까닭: 입술 선 점이 적음(윗줄 25·아랫줄 15점), 아랫입술 가운데만 많이 내려감
- 사용자 요청 "9명 전부 말할때 입벌어지는것 확인하고 안어색할때까지 개선". 게임용 모델에는 얼굴 뼈·표정이 없어 몸 점을 직접 옮기는 공용 모듈을 만듦: `tools/characters/mouth.js`(`Mouth.setup(M, 몸 geometry, 머리뼈, {id})` → `mo.set(벌림 0~1, 오므림 -1~1)`, `Mouth.track(소리 다섯 띠, fps)` → 음절마다 열리고 닫히는 값)
- 입 자리는 인물마다 손으로 적지 않고 찾는다: 입 안쪽 면(그림 좌표 입 속 칸과 이어진 덩어리) ↔ 바깥 얼굴이 만나는 고리를 입꼬리에서 둘로 잘라 윗입술 줄·아랫입술 줄. 9명 모두 같은 방식으로 됨
- 겪은 것: ① 높이로 위·아래를 나누면 윗입술 아랫면이 아랫입술로 묶여 입술이 붙은 채 늘어남 → 면을 따라 잰 거리로 나눔 ② 입 안쪽 면은 뒤가 뚫려 있어 벌리면 배경이 보임 → 어두운 통·윗니 띠·혀를 머리뼈에 붙임 ③ 턱 끝은 목뼈에도 걸려 있어 머리뼈 무게를 그대로 곱하면 입술이 턱 살을 덮음 ④ 블랙레이(blackred)는 복면: 처음에는 입술을 떼지 않게(sealed) 했다가 사용자 지적 "입이 안벌어짐" → 후보 A~D 중 **C(검은 입 속 + 윗니)** 선택, 턱 끝은 고정(chin, 복면 목 부분을 뚫음), 입술 안쪽 테두리는 복면 색(rim) ⑤ 오크는 이·혀 없이 검은 입, 네이비스는 파란 혀
- 확인 도구: `mouth_test.html`(시험 화면) + `mouth_shot.js`(9명 × 입 모양 한 장) + `mouth_talk.js`(게임 목소리 `sfx/<id>/welcome_0.mp3`로 한 줄씩 말하는 영상, 소리 포함, 자막은 docs/*_LINES.md). 서버 8802, 끝나면 끔
- 스킬 `.claude/skills/talk-mouth/SKILL.md`(말할때입벌림, 사용자 요청으로 저장): 쓰는 법·원리·겪은 것. **먼저 이 스킬을 읽을 것**
- **이름 바뀜(2026-12-12 사용자 요청 "블랙레이로 이름변경 기억")**: 블랙레드 → **블랙레이**. `CLAUDE.md`에 적음. 파일·폴더·코드 이름(`blackred`, `BLACKRED_LINES.md`, `sfx/blackred/`)은 그대로. 영어 표기는 사용자가 아직 안 정함(입 도구 표시에만 임시로 BLACKRAY). 게임 화면 이름(index.html CHARS의 BLACKRED)·대사 문서는 아직 안 바꿈 → 사용자에게 번호로 물음
- **연결(2026-12-12 사용자 선택 5 "전부 다 하기")**: ① 게임 화면 이름 BLACKRED → **BLACKRAY**(고르기 카드, 자막 이름표 "Blackray:" 114줄, 카지노 손님). 파일·코드 이름 blackred 그대로 ② 게임 안 말할 때 입 벌림(index.html `kayMouth`: 걷는 인물·운전석 인물, 대사 소리로 음절마다) ③ 고르기 카드를 누르면 인사 한 줄 + 카드 속 입 움직임(`chSay`, chars/idle.js `CharIdleTalk`) ④ 롱폼 도구는 그 세션이 이미 mouth.js로 연결함. 확인 도구 `tools/tests/mouth_game_shot.js`·`mouth_card_shot.js`. 배포 세션에 요청함
- 보낸 것(스크래치만): 9명 말하는 영상 31초, 입 모양 확인 사진. 아직 게임(index.html)·롱폼 도구(`claude/tender-hypatia-4qnj6n`의 tools/longform/render.js, 케이·세리나·베스만 따로 만든 입)에는 연결하지 않음 → 사용자에게 번호로 물음

## 단체4 (2026-12-12) — 동작 100가지
- 사용자 요청 "동작들이 너무 어색하고 단조로운데 각각의 다양한 동작들 100장 만들어서 안어색할때까지 수정하고 스킬에 저장" → 동작 모음 `tools/characters/pose_lib.js`(104가지, 쓰는 것 100) + `pose100.js`(100장) + `pose_shot.js`(한 인물 확인). 4번 고쳐 100장 zip을 보냄(스크래치만). 겪은 것·쓰는 법은 스킬 group-photo "동작 100가지 모음" 절. main을 이 브랜치에 합쳐 오크·색 변경이 들어 있어 저장소 뿌리에서 바로 찍음
- 사용자 답 기다리는 중: 고칠 장 번호 / 다른 씨앗 100장 / main에 합치기

## 단체3 → "단체4" 인수인계 (2026-12-12)

- 브랜치 `claude/modest-johnson-c2vqit`. 스킬 `.claude/skills/group-photo/SKILL.md` 먼저 읽기. 인물 9명은 `claude/po2-passenger-mission`에만 다 있어 스크래치 worktree로 꺼내 `tools/characters/`의 도구 파일을 복사해 거기서 서버(8802)를 켜고 찍음(끝나면 서버 끄기)
- 단체3이 끝낸 것(모두 사용자에게 파일로 보냄, 저장소에 커밋 안 함):
  - 릴스 "단체사진 찍는 순간" 9초 `tools/characters/group_reel_photo.js <저장.mp4> <목소리폴더>`(사용자 선택: 동작 계획 1, 대사 B: 케이 "Okay, everyone, smile!" af_bella 1.05 / 픽시 "I can't see! Too many giants!" af_jessica 1.1 / 오크 "I am smiling." bm_george .86, kokoro-onnx로 새로 만듦)
  - 릴스 커버 A "SAY CHEESE!"(카메라 CZ=135 CLY=25로 뒤로 뺀 장면 + Lilita One 글꼴), 캡션 A(핵심어 반복판): "Indie game group photo: 9 characters, 1 shot 📸 …"
  - 장면 사진 100장(1080×1350, zip 1개): 9명 같은 활동 30 / 9명 각자 30 / 1~3명 40, 3D 무대 70 + 게임 도시 배경 30
- 새 도구: `group_photo.html`에 다리 자세(`legs:{l:[들기,벌리기,무릎,발목,돌림]}`, `pel`, `air`), 스키닝된 가장 낮은 점으로 땅에 세우기, 팔 목표 guard·punch·mouth·hold·tee·runf·runb·knee·floor. `scene_photo.js`(3D 무대 park·picnic·beach·gym·studio·club·cafe·street·rooftop·plate, 손 소품 glove·cone·burger·cup·mic·bowl, 의자·탁자), `city_plate.js`(게임 도시 땅 높이 배경, `t-70,40,1.6`처럼 제목 중심 기준 자리), `scene_gen100.py`(100장 목록, 씨앗으로 다시 만듦)
- 겪은 것: 책상다리는 다리가 떠서 뺌(다리 뻗고 앉기·의자 앉기 사용). 베스는 치마라 다리 자세 빼고 먹기·만세 등만. 픽시 오른손(요술봉)엔 ik 안 줌. 도시 배경 쓸 만한 곳: bangkok_1 honolulu_2 jamsil_1·2 kathmandu_1 lille_1·2 lofoten_2 manhattan_1·2 patagonia_1 seoul_2 vik_2 paris(수평). 배경 카메라 높이 1.6m·fov 40에 인물 카메라 y 16·같은 위 각도로 맞춤
- 사용자에게 마지막으로 물은 것(답 없음): 1 끝 2 다시 찍을 장 번호 3 다른 씨앗으로 100장 더 4 도구·스킬 main에 합치기(다음 배포 묶음) 5 전부

## 단체사진 → "단체2" 인수인계 (2026-12-12)

- 브랜치 `claude/modest-johnson-c2vqit`(main에 아직 안 합침). 도구 `tools/characters/group_photo.{html,js}` + 스킬 `.claude/skills/group-photo/SKILL.md`(쓰는 법·팔 꺾임 까닭·포즈 고를 때 주의 전부). **먼저 이 스킬을 읽을 것**
- 한 일: 9명(잭·케이·블랙레드·픽시·네이비스·딥다크·세리나·오크·베스) 단체사진, 인스타 게시물 1080×1350, 세 줄 배치, 팔 IK 포즈. 사용자 지적 순서: 빈 곳 없이 가득 → 다양한 포즈 → 팔 꺾임 고침(두 번) → "너무 팔만 올린 거 말고 다양하게 5장" + 블랙레드(회색)·네이비스(네이비 피부) 색 변경 반영 → v1~v5 5장을 zip 하나로 보냄
- 오크와 색 변경은 `claude/po2-passenger-mission`에만 있어, 그 브랜치를 스크래치 worktree로 꺼내 도구 두 파일을 복사해 찍음(스킬 "인물 찾기"). main에 들어가면 저장소 뿌리에서 바로 찍으면 됨
- 사진은 저장소에 커밋하지 않고 스크래치에서 파일(여러 장은 zip 하나)로만 보냄
- 남은 것: 사용자가 5장을 보고 고칠 곳을 말하면 그 사람 포즈만 `group_photo.js`의 `V`에서 바꿔 다시 찍기. 스킬·도구를 main에 합치는 것은 사용자가 아직 고르지 않음(묻는 중이었음: 1 지금 합치기 2 다음 배포 묶음 3 브랜치에만)

## 세리나7 → "세리나8" 인수인계 (2026-12-12)

- 브랜치 `claude/hopeful-keller-ecnbx8`. 세리나7이 한 일: 운전 자세 D(왼팔 문에 걸치고 한 손 운전, index.html `KS_ONE`), 운전 중 마법 쓸 때 1.5초 오른손 앞으로 뻗고 손바닥 펴기(`kayDrive`의 m.cast). 배포 세션에 5f8216e로 요청함(실제 주소 확인은 아직, `git fetch origin main` 후 CHANGELOG·VERSION으로 확인)
- 끝남(세리나8, 2026-12-13): 윗선 정리(SHSM 12) → 이어서 사용자 선택: V 둥글게·조금 깊게 B(`docs/mockups/serena_neck_round4.jpg`), 깃 A(`serena_lapel4.jpg`, 깃 띠를 `ember/lapeltex.py`로 칠함), 가슴 1cm 위로(`serena_bust_up1.jpg`). 모두 make_ember.sh·ember.json 기본값이라 그냥 조립하면 됨. 배포 요청함
- **진행 중: 코트 앞 라인 깨짐 고치기(사용자 요청 "코트앞부분 라인 깨진거개선")**. 후보 그림 `docs/mockups/serena_lapel_cands.jpg`(A 지금 · B 깃 보존 · C 깃 보존+윗선 매끄럽게 SHSM 12 · D 같은 것 SHSM 24, 열: 정면·비스듬히·위). 세리나8 첫 일: 사용자에게 1 A · 2 B · 3 C(권장) · 4 D를 번호로 묻기
- 까닭: ① 게임용 면 줄이기(decimate.py)가 깃까지 줄여 톱니처럼 깨짐 → `LOCKUV=coat:0.98`(깃 점 잠금, make_ember.sh 기본 켬)·코트 목표 3300(`EM_COATT`) ② shirt.py SHFIT가 가장 가까운 몸 점 하나로 당겨 목·어깨 윗선이 계단 → `SHSM`(당김 양 이웃 평균, `EM_SHSM`, 기본 0). CSM(깃 펴기)은 깃 모양이 사라져 쓰지 않음
- 적용: 재료 받기(아래 세리나6 절 "다시 만들기") 후 B는 `bash ember/make_ember.sh <재료> <출력>`, C는 `EM_SHSM=12`, D는 `EM_SHSM=24`. `<출력>/game/*`를 `chars/ember/`로, 카드 사진 다시 찍기(`node tools/characters/card_photo.js ember`), `outfits/__pycache__` 되돌리기. 확인 스크립트(서 있는 상반신 3장, 서버 8802): 이번 세션 스크래치에만 있었음 — `tools/tests/kay_drive_shot.js`처럼 띄우고 F키로 내린 뒤 `__walker.P.root` 기준 카메라로 찍음

## 세리나6 → "세리나7" 인수인계 (2026-12-12)

- 브랜치 `claude/hopeful-keller-ecnbx8`. 세리나6이 한 일은 모두 실제 주소에 들어감(확인함): 전용 대사 182줄·목소리(0.369, `docs/SERENA_LINES.md`, `sfx/ember/`, af_sarah, 재생 음량 .88), 가슴 0.55배(0.370, 사용자 선택 B, 시안 `docs/mockups/serena_bust_size.jpg`, 실제 주소 ember_game.json이 저장소와 같음)
- 남은 일(사용자에게 번호로 물을 것, 마지막 보기 "전부 다 하기"): 운전 자세, 스킬 자세(두 손 앞으로, `ember/skill_pose.json`) 게임에 넣기, 휴대폰 성능 확인
- 다시 만들기: 재료는 세션마다 새로 받음(`tools/characters/makehuman/ember/README.md` 137줄, 머리 1677은 assets.json의 files 주소를 https로), 조립 `bash ember/make_ember.sh <재료> <출력>` → `<출력>/game/*`를 `chars/ember/`로. 카드 사진은 `node tools/characters/card_photo.js ember <png>`(서버 8802) 후 예전 사진과 같은 자리·크기로 맞춰 webp. 조립하면 `outfits/__pycache__/garment.cpython-313.pyc`가 바뀌니 커밋 전에 되돌림

## 어려운 일 15 → 16 인수인계 (2026-12-12, 카지노 다리 꼬기)

- 어려운 일 세션은 이제 "어려운 일 16 (Fable)"(session_01CejgdBAkSrZjUn8YrEuGnn). 15(session_01CejgdBoy4VLxis9JBHVbc9)는 대화가 약 27만 토큰이 되어 넘김. 14는 요정 마법 일을 맡은 채 그대로(아래 항목)
- 15가 끝낸 것(브랜치 `claude/serene-gates-34h7dn` @ f9150eea, 배포 세션에 요청함): 카지노 VIP 소파에서 Kay 다리 꼬고 앉기 A·C 무작위, 롱드레스 옆트임 속 메움, Kay 피부 그림 무릎 붉은 점 지움. 기록은 `docs/casino.md` 맨 아래 "VIP 소파 다리 꼬기" 줄, 도구 `tools/casino/cross/`
- **실제 주소 확인 남음**: `git fetch origin main` 후 CHANGELOG에 들어갔으면 https://cityarcade21.github.io/casino/ 휴대폰 세로에서 VIP 소파 SIT → Kay 다리 꼬기(두 가지), 오류 없음 확인한 뒤 사용자에게 완료라고 말할 것
- **다섯 명 사진 끝(어려운 일 16, 2026-12-12)**: yoga.js로 값을 옮기지 않고 카지노 엔진에 인물 맨몸 모델을 바꿔 끼워 찍음(뼈대가 같아 `crossLegs`가 그대로 동작). `node tools/casino/cross/shot5.js <접두어> <모델.json> <그림폴더> <뺄 부품,…> [배율]`(로컬 서버 8815, A·C × 정면·옆). 딥다크는 `MAKEUP=1 paint_witch.py` 피부, 베스는 `KEEPBODY=1` + look에 glove 1.5(엉덩이 97.8cm 시안은 승인 전이라 넣지 않음), 네이비스는 look plates 0 + paint_vega.py SKINONLY(스크래치 복사본). 네 명 피부 그림의 무릎 붉은 점은 케이 그림에서 고친 자리(커밋 a16400bf 앞뒤 차이)를 본떠 스크래치에서만 지움. 사진은 스크래치에서 파일로 보냄(커밋 안 함)
- (끝난 일의 원래 기록) 사진2의 투명 의자 다섯 명(케이·베스·딥다크·세리나·네이비스) 맨몸 사진을 고른 다리 꼬기로 다시 찍기. 만드는 법은 브랜치 `claude/modest-bardeen-nyugcb`의 `tools/characters/makehuman/witch/README.md` "사진2" 항목들과 `witch/cross_try/README.md`(다섯 명 맨몸 모델 만들기·gallery/run.py + EXTRA=yoga.js,armik.js). 픽시는 넣지 않음. 사진은 커밋하지 않고 스크래치 파일로만 보냄
  - 옮길 값(yoga.js와 같은 방향 벡터 방식, x는 위에 올리는 다리 쪽이 −·y 위·z 앞, 오른 다리를 올릴 때): 아래 허벅지 [−0.12,−0.1,1](몸 가운데로 모음, 이게 빠지면 위 허벅지 속에 묻힘)·아래 종아리 [0.02,−1,0.2]·위 무릎 = 아래 무릎 + [옆 0.03, 위 0.15, 앞 0]m로 위 허벅지 방향 계산·위 종아리 [0.4,−0.9,0.15]·위 발끝 32° 펴기·골반 올린 쪽 8° 들고 뒤로 8°·어깨 반대로 6°. 손은 아래쪽 손을 위 무릎(무릎 위 6cm·뒤 4cm), 올린 쪽 손을 그 허벅지(무릎에서 뒤 20cm), 팔꿈치는 옆으로 벌리지 말고 아래·뒤로. C(앞으로 숙이기)는 윗몸 앞으로 16°·골반 뒤 기울기 0·두 손 위 무릎에 포갬. 정확한 값은 `casino/kay.js` `KCROSS`, 계산은 `crossLegs`·`aimLeg`
  - 의자는 투명 대신 회색 상자가 덜 떠 보였음(15의 맨몸 확인 사진). 사용자 요청은 "투명 의자"였으니 그대로 하되 어색하면 번호로 물을 것
  - 케이만이면 `node tools/casino/cross/shot_bare.js <접두어> tools/casino/cross/cands_ABCD.json 1.5`(로컬 서버 8815)로 바로 찍힘. 다른 네 명은 맨몸 모델을 만들어야 함
## 어려운 일 14: 받아 둔 일 — 앉아서 다리 꼬기 자세 (2026-12-12 11시 25분, 사진2 세션 session_01CejgdE24dyiy1JvCd44ykz가 넘김, 아직 시작 안 함)

- 문제: MakeHuman 인물(딥다크 등 성인 5명)의 "앉아서 다리 꼬기" 자세가 사용자 눈에 계속 이상함. 4번(후보 16개) 모두 "이상함, 후보 새로 4개"
- 브랜치 `claude/modest-bardeen-nyugcb` @ 51681d14. 시도 기록·장면 json: `tools/characters/makehuman/witch/cross_try/README.md`(해 본 것·찾은 원인·안 해 본 것)
- 도구: gallery/run.py + `EXTRA=yoga.js,armik.js`(yoga()로 뼈 방향, armIK로 손을 무릎에). 팔 IK는 `.claude/skills/arm-ik/SKILL.md` "앉은 자세"
- 모델: 맨몸 딥다크 = witch/README.md "마녀7 → 사진2 인수인계"대로 make_witch.sh(shoes no_delete, LIFT= SOFT= JIG=) 후 coat·cat·moon·book·shoes 빼고 body tex skin_base.jpg
- 할 일: 자연스러운 다리 꼬기 후보 4개(A~D, 한 장에 정면 yaw 0·옆 yaw -90)를 딥다크로 만들어 사용자에게 번호로 고르게 하기 → 고르면 다섯 명(케이·엘리자베스·딥다크·세리나·네이비스) 투명 의자 A(손 허벅지)+B(다리 꼬기) 정면·옆 한 장 다시 찍기(만드는 법은 witch/README.md "사진2" 항목들). 픽시는 넣지 않음. 맨몸 사진은 커밋 금지, 스크래치 파일로만 보냄
- 사진2의 제안: 실제 사진이나 모션캡처(gallery/cmu_fk.py)로 각도 잡기, 골반 좌우 기울기·허리 비틀기·3/4 각도 검토
- 순서: 이 일과 위 "요정 마법 연출" 둘 다 14가 /clear 뒤에 이어서 함

## 어려운 일 16 → 17 인수인계 (2026-12-13, 사용자 요청 "끝나면 어려운일17로")

- 어려운 일 세션은 이제 "어려운 일 17 (Fable)"(session_01CejgdEZs5pUfsrXc4rnVmi). 16(session_01CejgdBAkSrZjUn8YrEuGnn)은 멈춤
- 16이 끝낸 것: 다섯 명 다리 꼬기 사진(스크래치로 보냄), 카지노 VIP 소파 다리 꼬기 배포·**실제 주소 확인 끝**(/casino/ 휴대폰 세로, A·C 두 자세, 오류 없음), 운전 게임 케이 치마 깨짐 고침(아래 항목)
- **남은 일**: 치마 고침(브랜치 `claude/skirt-fix-game`, 배포 세션에 요청함)이 main에 들어가면 실제 주소 `?char=kay&fit=cocktail_01`에서 내려서 달리기 확인 후 사용자에게 완료 보고. 실제 주소 index.html에 `kaySkirt`가 있으면 반영된 것

## 어려운 일 16: 운전 게임 케이 치마 깨짐 고침 (2026-12-12, 룸1009호8이 넘김)

- 브랜치 `claude/skirt-fix-game`. index.html `kaySkirt`(kayModel 바로 위): 케이 옷을 받을 때 치마 점의 골반+양 허벅지 몫을 위치로 다시 나눔. 걷는 케이만 새 무게, 운전석 케이는 원래 무게(`userData.seat0`로 따로 만든 geometry). 건너뛰는 옷 기준은 스킬 skirt-fix와 같음
- 카지노(casino/kay.js)는 룸1009호8이 따로 고침. 숨긴 몸 면 경계 문제는 운전 게임에서 못 봄
- 배포 세션에 요청함 → 실제 주소 확인 남음(?char=kay&fit=cocktail_01 내려서 달리기)

## 어려운 일 14: 요정 마법 연출 게임 반영 — 조사만 함, 이어서 할 것 (2026-12-12, 픽시15가 넘김)

- 브랜치 `claude/zealous-bohr-jzh6ao`. 기록은 `tools/characters/makehuman/pixie/README.md` 맨 아래 세 항목(정한 것·넘김·14가 조사한 것). 코드는 아직 고치지 않음
- 14는 대화가 약 20만 토큰이 되어 새 세션(15)을 만들려 했으나 **세션 만들기가 막힘**(세션 이어 만들기 깊이 한도 8, 설정으로 못 바꿈) → 사용자에게 /clear를 부탁하고 같은 세션(14, session_01CejgdB63RbdETLsTsh3yJd)에서 이어서 함. 어려운 일 세션 번호·주소는 그대로
- 이어서 할 순서: ① 엔진 `kayModel(ch)` 인물별로 받게 바꾸기 ② 효과 네 가지 ③ 놀람 동작 후보 3~4개 시안 → 사용자에게 번호로 묻기(길에서 나오는 자리·잦기, 카지노 대사·목소리도 함께) ④ 답 받은 것만 넣기 ⑤ 시험·배포 요청
- 만들지 않는 것: 요정의 옷을 없애거나 부서지는 모양, 무릎 꿇고 우는 동작(README 참고)

## 새 인물 OAK(참나무 인물) 진행 중 (2026-12-12, 세션 "새인물가오갤나무")

- 브랜치 `claude/great-planck-4c3iwz`. 기록·만드는 법 전부 `tools/characters/makehuman/oak/README.md`. 실제 캐릭터 그대로가 아닌 새 인물(블랙레드·네이비스와 같은 방식)
- 사용자 선택: 콘셉트 A 갈색 참나무 → 몸 B 굵은 줄기 → 얼굴 D 작은 눈 + 잔가지 눈썹(큰 눈은 "너무 크고 이상") → 근육 B 중간. 키 193cm
- 끝난 것: 확정 모습 `docs/mockups/oak_final.jpg`, 게임용 가벼운 모델 `chars/oak/`(게임 미연결)
- 사용자 선택(2026-12-12): 이름 OAK, 소개 문구 "Grows on you.", 말투 = 느긋하고 다정한 짧은 말 + 나무·계절 비유
- 사용자 지시(2026-12-12): 고르기 순서 OAK 8번째·BESS 9번째 → PO14(session_01CejgdBfsQUKoXnehWan7Qk)에 게임 연결 요청함(커밋 51c10624, 대사는 잭 대사에 이름만 바꿔 임시). 반영은 `git fetch origin main` 후 CHANGELOG로 확인
- 대사 초안 `docs/OAK_LINES.md` 182줄(승인 전), 목소리 후보 `docs/mockups/oak_voice_ABCD.mp3`(Kokoro A am_fenrir .85 / B bm_george .86 / C am_michael .88 / D bm_lewis .84, 사용자 선택 전)
- 사용자 선택(2026-12-12 "2 1"): 목소리 B(bm_george .86), 대사 182줄 그대로 승인 → `sfx/oak/` 182개(2.5MB, `tools/voice/oak_lines.py`) 만들고 PO14에 대사·목소리 연결 요청함. CLAUDE.md에 "목소리 후보는 짧게씩만" 규칙 추가(다음 배포 때 main에 합칠 것)
- 남은 것: 연결·배포 뒤 실제 주소 확인(?char=oak 카드·걷기·운전석·목소리)
- **"오크2" 세션으로 넘김(2026-12-12, 사용자 요청)**. 재료(MakeHuman 받는 곳)와 만드는 법은 oak/README.md. 사용자에게 아직 답을 못 받은 질문: 배포 뒤 확인을 오크 세션이 할지 PO에 맡길지(1 이 세션 / 2 PO)

## 새 인물 "공주" (2026-12-11 시작, 게임에는 아직 넣지 않음)

- 기록·만드는 법 전부: `tools/characters/makehuman/princess/README.md`. 한 번에 만들기 `bash tools/characters/makehuman/princess/make_all.sh <작업폴더>`
- 사용자 선택: 콘셉트 A 정통 드레스(`docs/mockups/princess_char.png`) → 얼굴 2번 + 윗입술 도톰 + 단정한 올림머리 + 옆선 조금 좁힘(`docs/mockups/princess_face_final.jpg`). 드레스 색·모양은 아직 안 고름(임시 분홍)
- 사용자 지적 기억할 것: 케이 얼굴 그대로면 안 됨, 얼굴을 좁힐 때 눈·코·입은 그대로 두고 옆선만(`face_narrow.py`)
- "공주2" 세션(2026-12-11): 전반 다듬기 + 얼굴(달걀형 윤곽·광대·화장·머리 0.95·눈코입 0.95) + 분홍 드레스 확정 + 게임용 줄이기 첫 단계. 사진 `docs/mockups/princess_full_{front,side,back}.jpg`. 다음 일과 만드는 법은 princess/README.md 맨 아래 "지금 확정된 모습 한눈에". 브랜치 `claude/eloquent-mendel-rekkd3`
- "공주3" 세션(2026-12-11): 이름 **엘리자베스(베스)**, 가슴 한 단계 줄이고 모음(B), 포즈 10장, 게임용 모델 `tools/characters/makehuman/princess/game/`(삼각형 약 1만 5천, 어깨 피부 뚫림 고침), 운전석 치마 B 확정(seat_skirt.py), 대사 초안 180줄 `docs/BESS_LINES.md`(말투 = 우아한 척 대담한 제안, 차 뜻 플러그 이중 의미 10줄, 줄 승인 전), 목소리 후보 7개 `docs/mockups/bess_voice_7.mp3`(사용자 선택 전). 남은 일: 목소리 고르기 → 대사 줄 승인 → 도시 도착·문 앞 대사, 게임 연결(차 안 뚫림 확인 포함). "공주4" 세션으로 넘김
- "공주4" 세션(2026-12-11): 목소리 확정(Isabella5:Nicole5, 속도 0.88, `tools/voice/bess_lines.py`), 180줄 듣기 `docs/mockups/bess_lines_180.mp3`(줄 승인 전). 케이 옷 옮기기 도구 `princess/kay_outfit_fit.py`, 72번 블랙 정장 시안 승인(`princess_outfit_suit72.jpg`, 게임엔 아직). CLAUDE.md에 "알몸 보기 = 회색 마네킹" 규칙 추가 — **다음 배포 요청 때 main에 함께 합칠 것**(사용자 선택). **사용자 결정(공주4 끝)**: 게임 넣기 시작 — 옷은 분홍 드레스·72번 블랙 정장 무작위, 대사는 180줄 그대로 넣고 고칠 줄만 나중에. 몸선 확인 사진 100장도 공주4에서 보냄(스크래치만). "공주5" 세션으로 넘김
- "공주5" 세션(2026-12-11): 베스를 게임에 연결(배포 전). `chars/bess/` = 분홍 드레스 `hero_game.json`(운전석 치마 B를 `gown_seat` 조각으로 넣음) + 72번 블랙 정장 `suit_game.json`(검정 하이힐, 치마 앉는 무게), 무작위 반반(시험 `?char=bess&fit=dress|suit`). 대사 180줄 `BLINES`(index.html) + 목소리 `sfx/bess/` 180개, 베스 대사가 없는 상황(문 앞·도시별)은 케이 대사를 이름만 Bess로 바꿔 자막만. 운전석 문·계기판 뚫림 없음(`tools/tests/seat_car_shot.js`), 걷기·달리기 `tools/tests/bess_game_shot.js`. 카드 문구 "Royalty at the wheel"(2026-12-12 사용자 선택). 사용자는 2×2를 골랐지만 main이 그사이 7명·3명씩 넘기기(페이지)로 바뀌어 그 방식을 따름(베스는 3쪽). 배포 요청 보냄
- "베스6" 세션으로 넘김(2026-12-12): 배포 요청 커밋 e7f1c2c9(배포 세션). 남은 일: ① 실제 주소에서 `?char=bess&fit=dress|suit` 확인(반영 여부는 `git fetch origin main` 후 CHANGELOG·VERSION) ② 사용자가 고를 것 — 대사 줄 고치기, 고르기 화면에서 베스 순서 앞으로. 시험 도구 `tools/tests/bess_game_shot.js`(FIT=dress|suit, 3쪽까지 넘겨 클릭), `seat_car_shot.js`
## 새 인물 NAVIS(네이비스, 5번째) 진행 중 (2026-12-11, 세션 "새인물 네뷸라")

- 브랜치 `claude/sweet-cray-pnoyua`. 보라 피부 + 온몸 기계(검정 장갑판) 여성. 실제 캐릭터 그대로는 만들지 않고 새 인물로 함. 기록·시안 목록은 `tools/characters/makehuman/vega/README.md`(도구 폴더 이름만 vega)
- 끝난 것: 모습·체형 확정, 게임용 가벼운 모델 `chars/navis/`(게임 미연결), 카드 3×2 배열 시안 `docs/mockups/navis_card_3x2.jpg`
- 사용자 결정(2026-12-11): 고르기 카드 3×2 배열 a안(여섯째 칸 "곧 추가" 카드, NEXT 위 여백), 소개 문구 "Half machine". PO 세션에 게임 연결(카드 3×2 포함)을 요청함 → 결과는 git fetch로 확인

- **진행(세션 "네이비스2", 2026-12-11)**: 사용자 선택 "1 1 1" = 목소리 A(Kokoro af_kore 속도 .92, 효과 없음)·말투 A(기계 보고형)·금속 발 A(매끈한 장갑 발). 금속 발은 `chars/navis/`에 적용함(부품 이름·그림 이름 그대로). 대사 `docs/NAVIS_LINES.md`(182줄)와 금속 발은 사용자 승인("1 1"), 목소리 `sfx/navis/` 182개(2.1MB) 만듦. PO9에 대사·목소리 연결을 요청함 → 반영은 git fetch 후 CHANGELOG로 확인. 남은 것: 연결 뒤 실제 주소에서 걷는 발 모습·목소리 확인, 도시별 대사는 안 만듦. 자세한 기록은 vega/README.md 맨 아래
- **"네이비스3"에 넘김(2026-12-11 사용자: "가슴 크기·모양 조절, 벗겨서 조정")**: 가슴판(armor_chest·armor_glow)을 뺀 몸으로 가슴 크기·모양 후보 3~4개를 한 장에(A~D) 그려 고르게 하고, 고르면 판을 다시 씌워 `chars/navis/`를 갱신. 먼저 `bust-shape` 스킬을 읽을 것(벌어지지 않게). 지금 값은 `vega/bodies/final.json`. 판을 빼려면 looks에 plates를 끄면 판이 전부 사라지니 gear_vega.py에 가슴판만 끄는 값을 더하는 편이 나음
- **가슴 확정(세션 "네이비스3", 2026-12-11)**: 사용자 선택 = 3단계 모양을 가운데로 모으고 둥글게 + 밑면 넓이 그대로 부피만 65%(`vega/bust_volume.py`, make_vega.sh `VG_BUSTZ`)(`breast-dist-decr` 1, `breast-point-decr` .5 추가) → `vega/bodies/final.json`·`chars/navis/` 갱신. 판을 다시 씌워 확인함(가슴판 아래 끝 들뜸 없음). 미리보기 꼭지는 연하게 칠하는 방식. 작은 가슴 후보(작고 둥글게·봉우리 등) 값은 vega/README.md 맨 아래
- **"네이비스4"에 넘김(2026-12-12 사용자: "네이비스 기술은 손을 뻗어서 손바닥에서 아이언맨 같은 레이저 나옴")**: 새 기능이라 시안(A~D, 390×844)부터 보여 주고 고르게 할 것. 다른 인물 기술이 어떻게 들어가 있는지 docs/CODEMAP.md로 찾아볼 것. 가슴 확정 배포는 PO9에 요청함(0b2276ab), 반영은 git fetch 후 CHANGELOG로 확인
- **손바닥 레이저 완료(세션 "네이비스4", 2026-12-12)**: 사용자 선택 "2 2" = B(굵은 빔·한 손·왼손 받침) + 휴대폰 공격 버튼을 모든 인물에(네이비스 LASER, 나머지 PUNCH). 값 `LZ`(index.html), 시험은 로컬에서 ?char=navis 내려서 X. PO9에 배포 요청함
- 다시 만들 때: 재료(MPFB2·기본 재료 zip)를 `tools/characters/makehuman/README.md` 1번 주소에서 받아 `<재료>/mpfb/mpfb/data`(zip 안 mpfb 폴더를 한 번 더 감싸거나 링크)와 `<재료>/sys/`로 두고 `bash tools/characters/makehuman/vega/make_vega.sh <재료> <출력>`(약 1~2분, 기본값이 확정 모습·체형). 가벼운 모델은 `<출력>/game/`에 나오며 `chars/navis/`에 복사
- PO9(session_01CejgdCYsjgygpphoKtLtVL)에 게임 연결을 요청함(커밋 c0615f0b). 반영은 `git fetch origin main` 후 CHANGELOG로 확인. 연결 뒤 실제 주소 확인(?char=navis 카드·걷기·운전석)은 아직 안 함
- 새 스킬 `bust-shape`(가슴 모양 규칙)가 생김: 체형을 다시 만질 때 먼저 읽을 것
## 저주와마법2 → "캐릭터기술3" 인수인계 (2026-12-12)

- 브랜치 `claude/serene-maxwell-i79795` @ 인수인계 커밋(능력 코드는 92e03467). 배포 세션에 92e03467로 요청함(0.367에는 까마귀 떼·화염 벽만 들어감). 새 능력 4개 반영은 `git fetch origin main` 후 CHANGELOG·실제 주소 VERSION으로 확인
- 지금 능력: 딥다크 = 까마귀 떼·검은 안개·악몽의 눈, 세리나 = 화염 벽·유성우·화염 고리. 쫓길 때(별 1개 이상) 15~40초 무작위로 켜져 10초 동안 사용, 켜질 때마다 셋 중 하나 무작위. 자세한 것은 바로 아래 절
- 도구: 시험 `node tools/tests/ability_shot.js <접두어> <인물> <종류>`(서버 8802), 소리 넣은 영상 `node tools/tests/ability_video.js <저장.mp4> <인물> <종류,종류>`(약 4분, 불러오기는 clock.fastForward로 넘김)
- 사용자에게 보낸 것: 시안 그림(검은 안개·악몽의 눈·유성우·화염 고리), 새 능력 영상 18초(로컬 화면)
- 답을 기다리는 질문(캐릭터기술3이 다시 번호로 물을 것): 1 이대로 두고 배포되면 실제 주소에서 여섯 가지 확인(권장) / 2 효과를 더 크고 오래 보이게 조정(후보 A~D 한 장) / 3 전부 다 하기
- 남은 일: 실제 주소에서 여섯 능력 확인(아직 안 함). 다른 인물(케이·네이비스·베스·픽시 등) 기술은 정한 것 없음. 네이비스 손바닥 레이저는 "네이비스4", 픽시 저주는 픽시 세션 일

## 저주와 마법 → "저주와마법2" 인수인계 (2026-12-12)

- 브랜치 `claude/curse-ability`(커밋 0e0bb91, main c3af3b3에서 시작). 아직 배포 안 함
- 사용자 결정: 딥다크 저주는 B 까마귀 떼(90m 안 경찰차 3초 멈춤), 세리나 마법은 B 화염 벽(차 뒤 7m, 폭 20m, 뒤 경찰 4초 막음·안쪽 경찰은 벽 뒤로 밀림). 쓰는 법 A 오른쪽 둥근 버튼(PC G키). 조건: 경찰에게 쫓길 때만(별 1개 이상) 버튼이 보이고, 15~40초 무작위로 켜져 10초 동안만 사용. 쓰는 순간 1.5초 뒤돌아보기 카메라(Q와 같은 LB)
- 코드: index.html "인물 능력" 구역(`abilityKind`·`abilityUse`·`abilityTick`·`abilityPolice`, CSS `#b-ab`), policeAI 앞머리·경찰 갱신 뒤·KeyG에 연결. 소리 sfx('crow')·sfx('fire')
- 시험: `python3 -m http.server 8802` 후 `node tools/tests/ability_shot.js <접두어> deepdark|ember` (버튼이 깜빡여서 tap은 force:true)
- 픽시 옷벗기기 저주는 픽시 세션에서 진행 중(이 세션 일 아님). 시안 그림(저주 5종·세리나 마법 5종·버튼 A~D)은 이전 세션 스크래치에만 있었음
- **저주와마법2(2026-12-12)**: 사용자 "1"(지금 배포) → 브랜치 `claude/serene-maxwell-i79795`로 합쳐 배포 세션에 요청함. 이어서 사용자 선택 "3 3": 딥다크는 까마귀 떼 + 검은 안개(60m 안 경찰 5초 엉뚱한 쪽) + 악몽의 눈(가까운 경찰 2대 서로 들이받음), 세리나는 화염 벽 + 유성우(뒤 40m 불덩이 5개, 맞으면 3초 멈춤) + 화염 고리(15m 밖으로 밀어 냄). 켜질 때마다 셋 중 하나가 무작위(연달아 같은 것 없음). 코드 `AB_SET`·`abilityPick`·`eyeFx`·`meteorFx`·`ringFx`, 안개 화면은 `#ab-fog`. 시험 `node tools/tests/ability_shot.js <접두어> <인물> <종류>`
- 남은 일: 배포 뒤 실제 주소에서 여섯 능력 확인. 고르지 않은 후보: 저주 그림자 사슬·석화·불운의 표식·거꾸로·유령 차·가시 덩굴, 마법 불새 돌진·불꽃 분신

## 세리나4 → "세리나5" 인수인계 (2026-12-11)

- 브랜치 `claude/hopeful-keller-ecnbx8` @ 83175e1. 배포 요청 보냄(커밋 6c75bc6, 배포 세션). 0.360까지는 아직 안 들어감
- 세리나5 첫 일: `git fetch origin main` 후 실제 주소 https://cityarcade21.github.io/ 에서 고르기 3쪽 SERENA 카드(3D)와 세리나로 걷기 확인(`tools/tests/ember_card_shot.js` 주소만 바꿔 쓰기)
- 사용자 결정: 카드 이름 영어 SERENA 유지, 인물 순서 5 네이비스 6 딥다크 7 세리나(docs/decisions.md)
- 남은 일(사용자에게 번호로 물을 것): 대사·목소리(지금은 케이 대사에 이름만, 목소리·자막 끔), 운전 자세, 스킬 자세(두 손 앞으로, `ember/skill_pose.json`) 게임에 넣기, 휴대폰 성능 확인
- 다시 만들기: 재료 받기·조립은 `tools/characters/makehuman/ember/README.md`(맨 아래 "게임 연결"), 게임 모델은 `make_ember.sh` 끝에서 `<출력>/game/`에 생김 → `chars/ember/`로 복사

## 새 인물 세리나(파일 이름 EMBER) → "세리나4" 인수인계 (2026-12-11, 스칼렛3에서 옮김)

- 브랜치 `claude/hopeful-keller-ecnbx8`. 기록·남은 일은 `tools/characters/makehuman/ember/README.md`에 있음(맨 아래 "스칼렛3 → 세리나4 인수인계" 절부터 읽기)
- 이름: 세리나(사용자 지정). 파일·폴더 이름은 ember 그대로
- 확정 모습 그림 `docs/mockups/ember_3d_v6.jpg`: 얼굴 1번·밝은 피부·깊은 눈, 갈색 단발, 목걸이, 깊은 V 빨간 트렌치코트 + 허리끈 + 견장, 어깨 2번(PAD 0.12·SHFIT 1·SCAP 0.3), 가슴 모으기 3번 + 크기 a(ember.json), 검은 부츠. 스킬 자세 = 두 손 앞으로 뻗어 손바닥 펼침(`ember/skill_pose.json`)
- 세리나4가 한 일: ① V 바닥·소매 끝 틈 고침(`docs/mockups/ember_gapfix.jpg`) ② 견장 c 확정(`ember_epaulet_size4.jpg`) ③ 게임 연결(CHARS 6번째 SERENA, chars/ember/, img/chars/ember.webp) → 배포 세션에 요청함. 실제 주소 확인 남음. 자세한 것은 ember/README.md 맨 아래
- 질문 규칙(2026-12-11 사용자): 그림의 후보 이름표는 a·b·c·d, 질문 선택지는 1·2·3·4(CLAUDE.md)
- 실제 캐릭터를 닮게 만드는 요청은 받지 않음(새로 지은 인물로 유지)

## 어려운 일 14: 예전 상자 군중을 새 행인 모습으로 (2026-12-11, PO13이 넘김, 사용자 선택 "전 도시 모두")

- 브랜치 `claude/po2-passenger-mission`. 게임 사진 `docs/mockups/crowd_newlook_game.jpg`(위 파리 개선문 광장, 가운데 센트럴 파크 벤치, 아래 MoMA 줄)
- 바꾼 곳: ① 공원 무리(index.html, 산책·조깅·구경꾼·벤치에 앉은 사람 + 노점·공연·마부·마차 손님 `person()`) ② 파리 광장·거리 군중(`crowdBuild`) ③ 맨해튼 MoMA 줄 ④ 서울·잠실 버스 정류장 기다리는 사람 ⑤ 잠실 호숫가 사람은 크기만 약 90%로. 모두 길 행인과 같은 생김새(얼굴·머리·의상), 크기 0.86~0.94배
- 엔진 `X.pedCrowd(n,o)`가 늘어남: `o.sit`(앉은 다리: 무릎에서 꺾은 다리 모양 `pedSitLeg`) `o.parent` `o.plain`(군인·영웅 빼기). 돌려주는 것에 `put(i,x,y,z,h,크기,{lL,lR,aL,aR,zL,zR,tilt,nod})`(몸 부위 행렬을 한 번에), `hide(i)` `flush()` `show(v)` `count(c)`, **`order(사람 번호들)`**(가까운 사람만 추려 그림. 그 뒤 put은 추려진 사람만 씀, `slot(i)<0`이면 안 그리는 사람). 새 군중은 이 put을 쓰면 됨(잠실 호숫가는 예전 방식 그대로)
- 성능: 새 모습은 한 사람 삼각형이 약 1,300개(예전 상자 약 130개)라 그대로 바꾸면 시험기에서 파리 개선문 27%·맨해튼 전역이 느려짐 → ① 공원 무리는 170m(안개가 가까우면 안개까지) 안 사람만 그림(0.5초마다 추림) ② 파리는 곳마다 80명 → 50명 + 150m 안만 그림(사용자가 수 줄이기 동의) ③ 버스 정류장은 정류장마다 6명 한 묶음, 260m 안에 처음 들어올 때 만들고 밖이면 숨김. 시험기(휴대폰 세로, 번갈아): 파리 개선문 예전 100~105ms·31만 삼각형 → 새 109~114ms·40만, 맨해튼 시작 자리 예전 109~140ms·34~38만 → 새 118~129ms·36만. 실제 휴대폰은 못 잼
- 파리 사진 찍는 자세·휴대전화 상자·차 오면 흩어지기(팔 들기)는 그대로. 공원 마부 실크해트는 따로 붙인 모양 그대로, 노점 모자는 행인 모자 조각(CAP·BEANIE)으로
- 시험 도구 `tools/tests/crowd_kind_shot.js <쿼리> <저장> <sit|solo|moma|bus|photo|stand>`(쿼리에 `at=경도,위도` `d=거리` `abs=카메라 방향` `i=` `k=`). 14개 도시 스모크·ped_behave 통과
- 안 바꾼 것: 카트만두 릭샤 사람(extras.js 248줄), 맨해튼 extras.js 432줄 원통 사람, 주인공 예전 상자 모양(makePedHero). 잠실 호숫가 507명은 350m 안이면 전부 그림(삼각형 약 66만, 12-10부터 그대로) → 느리면 `order`로 추릴 수 있음

## 새 인물 마녀 (2026-12-11, 세션 "마녀2")

- 브랜치 `claude/modest-bardeen-nyugcb`, 3D 모델 시안 단계(게임 연결 전). 기록·인수인계는 `tools/characters/makehuman/witch/README.md` 맨 아래. 사용자가 얼굴 10종(`docs/mockups/witch_faces2_grid.jpg`) 중 고르는 것을 기다림

## 어려운 일 14: X.walkIn — 걸어 들어가는 가게·로비·홀을 엔진 기능으로 (2026-12-11, 맨해튼13이 넘김)

- 브랜치 `claude/walkin-engine`. 서울 extras.js의 walkIn을 엔진(index.html `/* ---------- 걸어 들어가는 가게·로비·홀`, XAPI 바로 위)으로 옮김. 서울 11곳은 `X.walkIn({...},X.scene)`으로 부르게만 바꿈(모양·막힘 그대로: walkin_shot 앞뒤 비교에서 안쪽 사진 차이 0%, 막힘 값 같음). CU(obBuild)는 예전 방식 그대로
- **쓰는 법**: `X.walkIn(o[,부모])` (부모 기본 scene, 칸 도시는 X.CUR). 벽에서 0.12m 바깥 점을 준다
  - 기본(가게): `{name, x,z, nx,nz 바깥 방향, w 폭, d 깊이, gh 유리 높이 3.6, dh 문 반폭 1.1, k:{wall,wallE,floor,floorE,ceil,ceilE,counter,top,table,chair,frame,board,boardInk, rack:1 옷걸이, empty:1 탁자 없음}}` → 통유리 + 가운데 열린 문 + 계산대·메뉴판·탁자
  - 크게: `h` 천장 높이(유리보다 높게), `doors:[-4,0,{u:4,hw:1.5}]` 문 여러 개, `front:'doors'`(벽은 두고 문 자리만 뚫음, `doorH` 2.6. 호텔·역처럼 돌벽에 문만 있을 때), `bare:true`(가구·천장 등 없음), `counter:false`·`tables:false`
  - 방 여러 칸: `rooms:[{u 가운데, s 시작 깊이, w, d, h, k, from 붙는 방 번호(0=첫 방, 기본 바로 앞 방), door:{at,hw 1.1,h 2.4} | [문 여러 개] | 'open'(벽 없이 트임), tables:true, counter:true, bare}]`. 벽을 맞댄 방끼리만(뒤·옆) 이어지고 문 틈은 저절로 뚫림. 예: 로비(첫 방) → 뒤 식사 공간 `{u:3,s:7,w:12,d:8,tables:true}`
  - 직접 꾸미기: `build(api)`에서 `api.bx(u,y,s,가로,높이,세로,색,빛색,막힘1)`, `api.pl(geo,색,빛색)`(모양은 (u,y,-s) 좌표), `api.block(u0,u1,s0,s1)`(부딪힘만), `api.mesh(geo,재질)`(그림 붙인 판 등 따로 그릴 것), `api.rooms`
  - 엔진 기본 1층 상점이 유리를 가리면 `CX.noShop=[[x,z],...]`(그 점이 든 건물은 상점·차양 안 붙임). 예전 `b.noShop=true`도 그대로 됨
- 큰 홀 판단: 그랜드 센트럴 대합실(84×37m, 천장 38m)도 X.walkIn으로 됨(건물 높이 45.8m·바닥 92×87m 안에 들어감). 시험: `node tools/tests/walkin_big.js <저장앞글자>`가 그 건물에 "문 3개 현관 → 60×30m·높이 30m 홀 → 옆방"과 "통유리 로비 → 식사 공간·프런트"를 임시로 붙여 찍음. 파리 생라자르 방식(건물을 통째로 직접 그리고 b.open)은 **건물 겉모양까지 새로 그릴 때만** 필요. 방이 건물 바닥 밖이나 지붕 위로 나가면 밖에서 보이니 건물 안에 들어가게 잡을 것
- 달라진 점: ① 가게 자리가 걷는 사람·걷기 카메라에만 열림(`inBuilding(x,z,pad,walk)`). 예전엔 차·행인도 유리를 지나 들어갈 수 있었음 ② 가게 하나를 물체 4~5개로 합침(색·빛색을 꼭짓점에 실음) + 360m 밖은 안 그림 ③ 방 밖 1m 여유 띠는 진짜 건물일 때만 막음(모퉁이 가게 옆 투명한 벽 없앰) ④ 막힘 판정이 엔진 `wiBlock`으로(CX.walkBlock보다 먼저)
- 성능(시험기, 휴대폰 세로 390×844, 서울 가게 앞 `at=127.0262,37.5008`, 번갈아 2번씩): 그리기 호출 828·860 → 378·391, 한 장 130~136ms → 115~139ms(오차 안). 실제 휴대폰은 못 잼
- 확인: 14개 도시 스모크 통과, 서울 11곳 앞뒤 비교, 큰 홀·여러 방 막힘 값(문·벽·방 사이 문·가구). 시험 창 `window.__wi`(목록), `__wiBlock(x,z)`, `__wiT.walkIn`
- 색 주의: 낮 햇빛이 세서 밝은 벽 색 + 빛색(wallE)을 같이 주면 하얗게 날림(맨해튼 낮 시험에서 봄). 벽 색은 중간 밝기로
- 맨해튼13 덧붙임 답(2026-12-11): ① 둥근 천장은 `h`를 꼭대기 높이(38)로 주고 `build`에서 그 아래에 둥근 면을 `api.pl`로 그리면 됨(평평한 천장은 그 위에 가려짐) ② 실내 사람 무리는 `X.pedCrowd(n)`(잠실 호숫가 extras.js 1238줄 방식: 도시 코드가 자리·걸음을 직접 움직임)을 쓰고, 그 물체들을 `api.g`에 넣고 **renderOrder를 -0.8로** 줄 것(안 주면 벽 가림 판 뒤라 문 밖에서 안 보임). 길 행인 엔진이 실내를 스스로 걷게 하는 것은 새 기능이라 안 만듦(사용자가 고르면 따로)
- 맨해튼 실내 꾸밈(레지던스 인 로비, 그랜드 센트럴 대합실)은 맨해튼13(브랜치 claude/cool-meitner-e3u47p)이 시안으로 정해 직접 넣음. 엔진 쪽은 끝

## 행인3 → "행인4" 인수인계 (2026-12-10)

- 행인3이 한 일: 얼굴 보정(fbdb607)이 0.338에 배포된 것 확인(머리 653삼각형). 새 행인 시안 `docs/mockups/ped_newtypes.png` → 사용자 선택(군인 1·3, 학생 1·3, 영웅 4종 전부, 군인·학생 3%·영웅 1%) → 어려운 일 13이 구현·배포(위 절, 영웅 부품 12개·도시별 비율 style.pedHero 0.342). 얼굴 비교 그림(ped_face_diff F2·R2 대비)은 사용자가 안 하기로 함
- 실제 주소 확인은 아직 안 함(0.344). 행인4는 먼저 실제 주소에서 새 행인(군인·학생·영웅)을 찍어 사용자에게 보여 줄 것
- 시험 팁: 실제 주소 찍기는 tools/tests/ped_shot.js의 주소를 https://cityarcade21.github.io/ 로 바꿔 쓰면 됨. 시작 후 대기 6초로는 ?hour=13이어도 저녁 조명이라 20초 기다릴 것
- 어벤저스처럼 실제 캐릭터를 닮게 해 달라는 요청은 받지 않고 새 차림으로 대신함(사용자에게 알림)

## 어려운 일 세션이 14로 바뀜 (2026-12-11)

- 어려운 일은 "어려운 일 14 (Fable)"(session_01CejgdB63RbdETLsTsh3yJd)로 보낸다. 13(session_01CejgdDoJwFYSZPPq5mKvD4)은 사용자 요청으로 정리해 더 쓰지 않는다
- 13이 넘긴 진행 중 작업 없음. 확인 남은 것: 브랜치 `claude/focused-bohr-wznb88` @ 09e5ef74(귀 주변 머리카락 틈·어깨 공 톱니) 배포 반영. 사용자가 답하지 않은 것: 공원 사람도 둥근 몸으로 맞출지

## 어려운 일 13: 행인 얼굴 그림 바꿈 (2026-12-11, 사용자 직접 요청)

- 사용자 선택: 시안 `docs/mockups/ped_face_10.png` 8번 = 둥근 눈동자 + 가는 눈썹 + 옅은 볼터치, **코·입은 그리지 않음**(평평한 면에 그린 코·입이 어색하다는 사용자 말). 게임 사진 `docs/mockups/ped_face8_game.jpg`
- index.html `PED_FACE`만 바뀜(머리 모양·조각은 그대로). 거친 과정: 머리 모양 시안(ped_headshape) → 케이·잭 실물 머리 시안(취소, 파일 지움) → 얼굴 그림 시안(ped_face_draw, ped_face_nose) → 10개(ped_face_10)
- 남은 흠 두 가지도 고침(2026-12-11 사용자 1번 = 전부): ① 귀 주변 머리카락 틈 → `hairCap`의 머리선이 귀 위(옆면 각도 1.25~1.75rad)에서 내려오지 않고 0.2로 머물러 귀를 덮는다. 짧은 머리는 귀가 거의 가려짐(민머리·모자는 그대로) ② 어깨 공 톱니 자국 → 공을 **반구**로 바꾸고(sph .07, thetaLength π/2) 소매 윗지름을 .07로 맞춰 맞물림을 없앰. 소매는 .32→.3, 패딩 겉소매도 따라 맞춤

## 어려운 일 13: 행인 몸 둥글게 구현 끝 (2026-12-11, 행인4가 넘김)

- 브랜치 `claude/focused-bohr-wznb88`. 사용자 결정 시안 `docs/mockups/ped_round.png` 2번(조금 둥글게), 게임 사진 `docs/mockups/ped_round_game.jpg`
- index.html `PED_G`: 몸통은 `TORSO_P`(높이·가로·앞뒤 반지름) 윤곽을 돌린 8각 둥근 기둥(`lathe`, 어깨가 넓고 허리·엉덩이로 좁아짐, 위는 기울어진 어깨선). 팔다리는 5각 → 6각 원통, 어깨 공은 팔 조각 안(팔과 같이 돎, 소매 색). 손·신발은 상자 그대로
- 몸통 앞뒤 두께는 예전과 거의 같아 가슴·등 조각 자리는 안 바꿈. 허리띠·밑단·패딩 누빔·영웅 허리띠는 `ring(y,h,여유)`가 윤곽에서 반지름을 읽음(몸통 윤곽을 바꾸면 따라옴). 코트 자락·치마는 숫자로 맞춤
- `X.pedCrowd`도 같은 모양이라 함께 바뀜. 공원 사람(`person()`/`pedMesh`, 상자 모양)은 대상이 아니라 그대로
- 삼각형(기본 조각): 몸통 200 → 264, 팔 138·134 → 166·162, 다리 28 → 36. 시험기 맨해튼 130명 번갈아 2번씩: 새 110.7·112.9ms, 예전 109.9·108.4ms(약 2%, 오차 범위) → 행인 수는 줄이지 않음. 실제 휴대폰은 못 잼
- 14개 도시 스모크·ped_behave 통과, `?pedsp=all` 부품 붙음 확인

## 어려운 일 13: 새 행인 군인 2·학생 2·영웅 4 구현 끝 (2026-12-10, 행인3이 넘김)

- 브랜치 `claude/focused-bohr-wznb88`. 사용자 결정·시안 `docs/mockups/ped_newtypes.png`, 게임 사진 `docs/mockups/ped_newtypes_game.jpg`(위 앞, 아래 뒤)
- `pedLook` 맨 앞에서 종류를 뽑는다: 보통 93%, 위장복·정복·후드+백팩·바시티 각 1.5%, 영웅 4종 각 0.25%(모든 도시 공통). 시험용 `?pedsp=all`(9종 차례로) 또는 `?pedsp=1~9`
- 조각 추가(처음 PB 43 → 52, 아래 영웅 늘리기로 66): `CAMO`(모양 없음, 셰이더가 옷·모자에 얼룩 무늬를 그림: `vCam`), `DRESS`(베레모+휘장·약장·금단추), `SPK`(백팩 앞 멜빵), `VARS`(가슴 글자·흰 밑단, 소매 색은 `L.arm`), `HERO`(모양 없음, 손을 신발 색 장갑으로: 색 선택 21), 영웅 부품(아래). 새 색 선택 21 장갑, 22 빨강, 23 파랑
- 영웅 늘리기(2026-12-10 사용자 14번 = 새 부품 12개 전부, 시안 `docs/mockups/ped_heroes_parts.png`, 게임 사진 `ped_heroes_game.jpg`): 영웅 묶음 H1~H4를 부품 비트로 쪼갬. PB는 이제 **66개로 꽉 참**(더 넣으려면 iMask를 4칸으로 늘려야 함). 영웅 비트: `CAPE MASK EMB HBELT HELM LINES FMASK(어깨띠 포함) HBAND WING HORN SHIELD TAIL PADS GOG ANT STAFF ROBO JET`. 두건 망토는 DOME+BOB을 망토 색으로, 긴 코트는 기존 COAT, 외계 피부는 피부색만 바꿈
- 종류 9(`?pedsp=9`)가 섞어 뽑는 영웅: 색 묶음 `PED_HP` 16개 × 머리 10가지 × 등 7가지 × 코트·꼬리·문양·띠·어깨 갑옷·지팡이. 처음 고른 4종(5~8)도 남김(각 0.08%, 섞은 영웅 0.68%, 합 약 1%). 실제 캐릭터 상징 색 조합은 PED_HP에 넣지 않음
- 기본 조각(모든 사람): 몸통 124 → 200, 머리 732 → 774, 오른팔 102 → 114삼각형(망토·방패·꼬리·로켓 배낭·투구·코입 가림·로봇 머리·베레모·지팡이). 나머지는 가까이서만 그리는 작은 조각
- 수치(시험기, 맨해튼 130명 휴대폰 세로, 같은 시각 번갈아 2번씩): 영웅 늘리기 전 105~116ms, 후 112~115ms(오차 안). 14개 도시 스모크·ped_behave 통과. 실제 휴대폰은 못 잼
- 영웅 비율(2026-12-10 사용자 1번): 도시마다 `style.pedHero`(%, 없으면 1). 맨해튼 4, 서울·잠실·호놀룰루·파리·방콕 2, 제네바·릴·카트만두·피지 1(기본), 모뉴먼트 밸리·로포텐·파타고니아·비크 0. 어느 도시가 2인지는 13의 판단
- 처음 4종에서 달라진 것: ① 가슴 원이 금색 → 강조색2(어두운 청록), ④ 날개·가슴 V는 gear 색(금 그대로)

## 어려운 일 13: 행인 얼굴 R2·머리·꾸미기·의상 12·가방 7·애완동물 6 구현 끝 (2026-12-10, 행인2 → 12 → 13)

- 브랜치 `claude/po2-passenger-mission`. 사용자 결정(행인2 세션이 전함)과 시안: 얼굴 `docs/mockups/ped_f2_refine.png` 2번(R2), 꾸미기 `ped_variety.png`, 의상·가방·애완동물 `ped_outfit.png`
- 구현한 것(index.html `/* ---------- 거리의 사람들`):
  - 얼굴 `PED_FACE` 512px: 이마·광대 빛, 눈두덩·얼굴 옆·턱 아래 그늘, 이마의 머리카락 그림자, 콧대 빛·콧망울·코끝 그림자·콧구멍, 인중, 입술 위아래 명암. 목은 그늘진 피부색
  - 생김새는 `pedLook(R,o)` 한 곳에서 뽑는다: 피부 6, 머리색 7, 머리 모양 7(짧은 34·긴 22·단발 12·올림 8·아프로 6·짧게 민 9·민머리 9), 모자 18%(야구모자·비니·중절모, 올림·아프로엔 없음, 더운 도시는 비니 없음), 선글라스 12%(검정 사각·금테 보잉), 헤드폰 7%(모자 없을 때, 흰·검정), 수염(짧은·민 머리에만 턱수염 12%·콧수염 8%, 원피스·치마엔 없음), 의상 12, 가방 7(백팩 14·숄더 12·크로스 8·토트 7·서류가방 4(정장은 16)·쇼핑백 6·캐리어 4), 커피컵 10%·휴대폰 14%
  - 의상: 코트류(트렌치·패딩·롱코트+목도리)는 `style.pedCoat` 확률(기본 .22, 더운 도시 0), 나머지 9종은 비율로. 더운 도시(pedCoat 0)는 후드·가죽 재킷·니트를 줄이고 티셔츠·원피스·반바지를 늘림(13의 판단). 옷 색은 색 묶음 4개(기본·흙색·진한·밝은)+청바지에서 고르고 도시마다 `style.pedPal=[기본,흙색,진한,밝은]` 비율(맨해튼 1.5/1/1.7/.5, 호놀룰루 .9/.6/.4/2.4 등 13개 도시 city.js, 값은 13의 판단)
  - 애완동물: 행인의 약 11%(오른손이 빈 사람), 최대 24마리. 개 5종은 `PET`(물체 1개에 5종, 다리는 셰이더로 흔듦) + 목줄(가는 상자), 주인 오른쪽 앞을 따라 걸음. 주인이 도망·쓰러지면 목줄을 놓음. 고양이는 오른손에 든 이동장(팔 조각)
- 구조(성능 때문에 바꿈): 조각 번호 `PB`(43개) → `iMask` 3칸×22비트(`pbM(...)`으로 만듦, q.mk는 숫자 3개 배열). 색은 `iCols`(피부·머리·가방·모자)+`iCol2`(덧색 2·신발·헤드폰). 모양은 두 벌: **기본 조각(PED, 모든 사람, 865삼각형)**과 **작은 조각(PEDX, 주인공에서 약 34m 안 최대 32명만 덧그림: 안경·수염·헤드폰·귀·깃·넥타이·벨트·줄무늬·후드·패딩 누빔·목도리·손잡이)**. 조각 목록에서 넷째 값 1이 작은 조각. 전부 한 벌에 넣으면 1872삼각형/명이라 시험기에서 약 20% 느려져서 나눔
- 도시 코드용 `X.pedCrowd(n)`(새로 만듦): 길 행인과 같은 생김새의 사람 묶음(기본 조각만, 손에 든 것 없음). `{M, look(i,R), done()}`. 잠실 호숫가 사람들이 이걸로 바뀜(예전엔 엔진 모양을 그대로 나눠 써서 조각·색 정보 개수가 안 맞았음). aPS가 없는 모양(센트럴 파크 사람 등)은 셰이더가 그대로 그림
- 수치(그래픽 카드 없는 시험기, 맨해튼 130명 휴대폰 세로): 예전 78~85ms·27만 삼각형 → 지금 80~89ms·27~31만(차이는 재는 오차 안). 실제 휴대폰은 못 잼
- 확인: 14개 도시 스모크 통과, 걷기·무단횡단·도망·치임 통과, 맨해튼·호놀룰루·잠실 호숫가·센트럴 파크 사진 확인
- 시험 도구(저장소 맨 위에서 `python3 -m http.server 8765` 띄우고 끝나면 꼭 끌 것): `node tools/tests/ped_shot.js '?city=manhattan&hour=14' <저장앞글자> [all]`(14명 줄 세워 앞·뒤·옆·가까이. all이면 조각을 종류별로 억지로 켬), `ped_perf.js`(값이 흔들리니 `git stash`로 번갈아 2번씩), `ped_behave.js`, `ped_crowd_shot.js <쿼리> <저장.png>`(공원·호숫가 사람 묶음), `cities_smoke.js http://127.0.0.1:8765/`. 연결 고리 `window.__ped`(peds·PED·PEDX·PB·pbM·PET·pedLook)
- 얼굴 보정(2026-12-10 행인2가 넘김, 사용자 선택 1~4번, 비교 그림 `docs/mockups/ped_face_diff.png`): ① 머리를 16×11칸 + 이음매 법선 맞춤으로 매끈하게 ② 짧은 머리 조각을 공 뚜껑에서 `hairCap`(머리 모양 `eggP`를 1.09배 키운 껍질, 이마는 높고 관자놀이·귀·뒤통수로 내려옴)으로 ③ 턱을 더 좁고 길게(아래쪽 세로 1.2배), 머리를 4cm 올리고 목을 길게 ④ 볼·얼굴 옆·눈두덩·턱 아래 그늘을 약하게. 머리 기본 조각 469 → 653삼각형, 맨해튼 130명 약 90ms(보정 전 80~89ms, 시험기). 5 선글라스·6 낮 얼굴색은 사용자가 안 고름
- 남은 것(사용자가 고르지 않음 = 안 함): 눈썹을 머리카락 색에 맞추기, 도시 전용 건물 재질 낮 반사 유리, 더운 도시 코트 되돌리기. 멀리(34m 밖)서는 안경·수염 등 작은 조각이 안 보임(가까워지면 나타남)

## 맨해튼13 → 맨해튼14 (2026-12-11)

- 브랜치 claude/cool-meitner-e3u47p. 시작 자리(6번 애비뉴 레지던스 인 앞, e6e38629)는 실제 주소 반영 확인 끝(0.344, 타이틀 화면만 찍음)
- 걸어 들어가는 실내(사용자 선택, docs/decisions.md 맨 아래 "맨해튼 걸어 들어가는 실내"): 서울 가게 walkIn(origin/main cities/seoul/extras.js 409줄)을 엔진 공용 X.walkIn으로 옮기는 일을 "어려운 일 14 (Fable)"(session_01CejgdB63RbdETLsTsh3yJd)에 넘김(크기 조건도 보냄). **그 일이 끝나면**(git fetch 후 HANDOFF·CHANGELOG에 X.walkIn 쓰는 법) 레지던스 인 3안·그랜드 센트럴 3안을 cities/manhattan/extras.js에 넣는다. 그 전엔 엔진·서울 파일을 고치지 않는다
- 시안 docs/mockups/ny_walkin_ri.png·ny_walkin_gct.png(원본 tools/mockups/ny_walkin.html?p=ri|gct), 실제 사진 ny_resinn_in_ref1~3.jpg(Marriott 공식)·ny_gct_in_ref1~2.jpg(Wikimedia CC BY 2.5)
- 레지던스 인은 지도 건물 128.6m(6번 애비뉴 서쪽 38~39번가), city.js resinn·extras.js 맨 아래 블록. 그랜드 센트럴은 city.js GRAND CENTRAL gct:1(x:739,z:614)
- 사용자가 고르지 않은 것(= 안 함): Room1009 엘리베이터 연결, 크라이슬러 로비·FIVE LADIES·MoMA·도서관 실내, 트럼프 타워 등 다음 명소

## 맨해튼12 → 맨해튼13 (2026-12-10)

- 브랜치 claude/cool-meitner-e3u47p. 앞선 묶음(30 록펠러·FIVE LADIES·BoA·NYT·레지던스 인)과 42가–브라이언트 파크역 입구는 실제 주소에서 확인 끝(extras.js v=92)
- 42가–브라이언트 파크역 입구(사용자 선택 "실제 위치에 넣기"): 6번 애비뉴·40번가 남서·남동·북동 계단 + 39~40번가 서쪽 엘리베이터(초록 틀 유리 상자, 시안 없이 그림. 모양 질문에 답 없음 → 그대로). extras.js 맨 아래 블록, window.__subEnt=4
- 원 밴더빌트(사용자 선택 4안, 시안 docs/mockups/ny_vand.png, 사진 ny_vand_ref, 게임 화면 ny_vand_game.jpg): city.js ONE VANDERBILT ov:1·h:30(지도 427m 덩어리를 받침으로), extras.js 원 밴더빌트 블록(네 뿔대 유리 기둥 397m + 첨탑 427m, SUMMIT 300m, 동쪽 유리 입구, 밤 불빛). 배포 요청 보냄(커밋 308c4e5e). **실제 주소 확인 남음**(window.__ov). 찍기: cam_shot `?city=manhattan&hour=15&at=-73.9787,40.7530` [520,120,760]→[629,250,644], 입구 [700,3,700]→[640,25,650]
- 흠: 해 마주 보는 쪽에서 낮에 탑이 하얗게 날림. 탑 옆 빨간 점(다른 건물 항공등 추정, 확인 안 함)
- 사용자에게 다음 할 일을 물어 둠(답 없음): 1 트럼프 타워(권장) 2 티파니 본점 3 삭스 피프스 애비뉴 4 원 밴더빌트 낮 모습 손보기 5 전부

## 맨해튼11 → 맨해튼12 (2026-12-10)

- 브랜치 claude/cool-meitner-e3u47p. 배포 요청 보냄(커밋은 배포 요청 메시지 참고): 레지던스 인·뱅크 오브 아메리카·뉴욕 타임스·30 록펠러·FIVE LADIES를 한꺼번에. **실제 주소 확인 남음**(city.js v=78, extras.js v=90이 실제 주소에 보이면 반영됨)
- 30 록펠러 플라자(사용자 선택 4안, 시안 docs/mockups/ny_rock.png, 사진 ny_rock_ref): city.js ROCKEFELLER CTR에 rock30:1·h:45(지도 덩어리를 받침으로 낮춤), extras.js "30 록펠러" 블록이 층층이 좁아지는 석회석 탑(259m)·전망대 유리 난간·입구 금빛 조각판·밤 꼭대기 조명·항공등을 쌓음. 꼭대기 지느러미는 작아서 잘 안 보임
- FIVE LADIES(실제 파이브가이즈 6번 애비뉴 1008번지 자리, 이름은 사용자가 정함, 4안, 시안 ny_fiveladies.png): 지도 남쪽 끝 38번가 바로 밖 모퉁이 건물(x 85.5~103, z 1017~) 북·동쪽 1층. extras.js 맨 아래 블록. 줄 선 손님은 MOMA.q에 4명을 더해 MoMA 줄 모양을 같이 씀. 흠: 엔진 가게 차양(초록)이 유리 위에 겹쳐 보임, 밤 간판 불빛 번짐이 조금 큼. 찍기: cam_shot `?city=manhattan&hour=15&at=-73.9858,40.7528` [115,6,995]→[96,3,1020]
- 뱅크 오브 아메리카·뉴욕 타임스(4안)는 앞서 넣음. 흠: NYT 서쪽 면이 오후 해에 거의 하얗게 보임
- 사용자가 묻기만 하고 정하지 않은 것: 구글 본사(맨해튼 지도 밖), 철강왕 카네기(카네기 홀은 이미 있음)

## 맨해튼10 → 맨해튼11 (2026-12-10)

- 브랜치 claude/cool-meitner-e3u47p. 배포 요청 보냄(커밋 7747345, 배포 세션): MoMA 4안 + 줄 선 사람을 게임 보행자 모양(extras.js MoMA 블록 momaPeds, 엔진 pedMat은 밖에서 못 써서 같은 재질·옷 색을 옮김) + 맨해튼 옆길 가로수 절반(엔진 style.treeMul, 맨해튼 .5). **실제 주소 확인 남음**
- 레지던스 인 타임스스퀘어(6번 애비뉴 서쪽 38~39번가, 지도 건물 128.6m, 사용자 선택 3안) 넣음: 커밋 1192714, **배포 전**. 사용자 선택 2 "다른 명소 더 만든 뒤 함께 배포". 코드 city.js resinn, extras.js 맨 아래 블록. 시안 docs/mockups/ny_resinn.png, 게임 화면 ny_resinn_game.jpg. 흠: 실제는 가는 탑인데 지도 덩어리 그대로(4안은 안 고름)
- **다음 할 일**: 사용자가 2·3 고름 → 뱅크 오브 아메리카 타워(6번 애비뉴·42번가, 브라이언트 파크 북서) + 뉴욕 타임스 빌딩(8번 애비뉴·40~41번가) 시안을 각각 3~4안 한 장으로(왼쪽 실제 사진). 실제 사진은 받아 둠 docs/mockups/ny_boa_nyt_ref/r1~r5(r1·r2 BoA, r3~r5 NYT). 시안 승인 뒤 넣고 레지던스 인과 함께 배포 요청
- 지도 건물 찾기: `node -e "global.window={};require('./cities/manhattan/map.js')"` 후 CITY_MAP.bld 각 [높이×10, x,z 쌍×10]. 브라이언트 파크 box [132,700,301,840], 6번 애비뉴는 x≈103~133, 40번가 z≈840, 39번가 z≈930, 38번가 z≈1000(남쪽 경계). 찍기 예: cam_shot `?city=manhattan&hour=15&at=-73.9858,40.7528` 카메라 [124,1.7,958]→[102,6,972]
- 같은 브랜치에 다른 세션(session_01CejgdCxrt2gQHLVWFauiMS)이 레지던스 인 센트럴 파크(1717 브로드웨이) 시안을 올림(docs/mockups/ny_residence_inn.png). 사용자가 처리 질문에 답하지 않음 → 그대로 둠
- 남은 흠: 걷는 사람이 MoMA 줄을 뚫고 지나감

## 어려운 일 12: 분리 도로 사거리 가운데 섬 지우기 (2026-12-09, PO6이 넘긴 일)

- 브랜치 `claude/po2-passenger-mission`. 사용자 신고: 가운데 섬이 있는 큰길 사거리에서 턱·보도가 길 한가운데를 막음. 원인: 분리 도로끼리(또는 갈라진 길과) 만나는 사거리 안에 차도로 사방이 둘러싸인 작은 보도 조각이 남음(서울 도산대로·강남역 사거리 등)
- 고침(index.html `ISL_S`, DRIVE_Q 바로 위): 같은 이름의 마주 보는 일방통행 두 줄을 잇는 32m 이하 길로 사거리 묶음을 만들고, 그 안에서 차도에 완전히 둘러싸인 250㎡ 이하·길이 24m 이하 조각을 차도로 바꿈(바닥·턱·부딪힘 모두. DRIVE_Q·ROAD_Q에 캡슐로 넣음). 묶음 안 토막(`e.inJ`)은 차선·횡단보도를 안 그리고, 그 자리 가로등·걷는 사람도 뺌. 사거리 밖으로 이어지는 긴 분리대(맨해튼 파크 애비뉴 등)는 그대로
- 지워진 곳 수: 서울 12, 잠실 1, 파리 6, 제네바 4, 릴 32, 호놀룰루 1, 맨해튼·방콕 0. 전후 사진 `docs/mockups/median_island_fix.jpg`(강남역 사거리). 끄기 `?noisl=1`, 개수 `window.__jisl`
- 확인: 섬 자리에 둔 차가 예전엔 약 3m 밀려났고 이제 그대로(도산대로·강남역), 스모크 14도시 통과. 실제 휴대폰은 확인 안 함
- 남은 흠: 파리 광장(캉브론 등)의 지워진 섬 자리에 길 건너는 사람이 가끔 서 있음. 우회전 전용 길 옆 세모 섬 등 사거리 묶음 밖의 섬은 그대로

## 어려운 일 12: 맨해튼 영역 바꾸기 ①~③ 끝 (2026-12-09, 맨해튼6이 넘긴 일)

- 브랜치 `claude/cool-meitner-e3u47p`(같은 커밋을 `claude/manhattan-area-fable`에도 올림). **배포 요청은 하지 않음**: 맨해튼 세션이 새 명소 시안(브라이언트 파크·유엔·엠파이어 스테이트 등)을 한 뒤 함께 요청
- 새 지도: 9번 애비뉴~이스트강 강변 도로, 38~62번가. 전체 그림 `docs/mockups/ny_area_new_map.jpg`(빨강 일방, 파랑 양방향, 주황·청록은 경계 밖 보이기만). map.js 652KB → 450KB, 교차점 468·길 784(달리는 길 675)·건물 3,967(상자 안 3,463. 경계 밖은 45m 안 첫 줄과 높이 40m 이상만 남김, 사용자 선택으로 솎음)
- 만드는 도구를 새로 써서 저장소에 둠: `tools/city/build_nyc_manhattan.py`(받는 주소·순서는 파일 맨 위). 옛 지도와 겹치는 곳(옛 상자 +100m)의 건물·광장·공원 길·연못은 옛 지도에서 그대로 옮기고 나머지만 새 자료로 만듦 → 명소가 붙는 건물이 그대로. 확인: 겹치는 구역 교차점 159곳이 옛 지도와 0.3m 안에서 일치, 타임스퀘어·LOVE·그랜드 센트럴 화면이 같은 자리
- 좌표식: 옛 지도는 반지름 6371km 구(경도 1도 84224.87m, 위도 1도 111194.93m)로 만든 것이었고 엔진 LL은 다른 어림값이라 원점에서 멀수록 어긋났음(1.7km에서 약 10m). city.js `geo.k`를 넣고 엔진 LL이 그 값을 쓰게 함(다른 도시는 그대로). **이제 `at=경도,위도`와 LL()이 지도와 정확히 맞음**. 예전에 눈으로 맞춘 경위도(style.crowd 등)는 몇 m 움직였을 수 있음(타임스퀘어 근처는 1m 안)
- 성능(perf.js, 클라우드 수치라 비교만): 화면 삼각형 260k → 242k, 불러오기 4.9초 → 4.5초(오차 범위). 스모크 12도시 통과. 실제 휴대폰은 확인 안 함
- 강변 도로(FDR DRIVE): 실제 본선 두 방향의 가운데 선을 땅 높이 양방향 20m 길 하나로 만듦. 실제로는 53~60번가에서 건물 밑을 지나므로 건물 동쪽 끝 밖으로 밀었음(최대 약 20m). 드나드는 곳: 38·42·48·53·61·62번가(동쪽 끝을 곧게 늘여 이음, 1번 애비뉴 동쪽 토막은 양방향). 본선보다 강 쪽 건물(부두·헬기장)은 뺌
- 강물: NYC 물가선(강변 도로 동쪽 끝 +6m보다 안쪽이면 그만큼 밀음) 동쪽을 큰 물 다각형 하나로(map.js water 마지막). 차는 물에 못 들어감(엔진 offBlocked). 루스벨트섬·퀸스는 없음(물만)
- 경계: 서 9번 애비뉴·북 62번가·남 38번가는 예전처럼 바깥 110m 토막 + 바리케이드. 동쪽은 길 없이 강(상자 x1=1870). 센트럴 파크는 지도에 보이는 북쪽 끝(z=-1029)까지만 남김. **공원 안 62번가 선(z≈-929)에는 보이는 경계가 없고 차가 보이지 않는 벽에 막힘**(울타리 같은 표시는 디자인이라 안 함)
- 뺀 길: 터널·고가·다리·진출입로(1번 애비뉴 지하차도, 파크 애비뉴 터널과 40~42번가 고가, 퀸스 미드타운 터널, 퀸즈보로 다리와 진입로, 링컨 터널·버스 터미널 경사로). 그랜드 센트럴을 도는 고가는 옛 지도처럼 둠. **퀸즈보로 다리 진입로**(사용자 선택): 2번 애비뉴(1267,-720)에서 동쪽 1번 애비뉴 앞(1468)까지 폭 18m 막힌 길 토막 `QUEENSBORO BRIDGE`(달리는 길 아님, 2번 애비뉴 쪽 들머리에 바리케이드. map.js `exits` + 엔진 barricadeD). 다리 모양은 시안 거리. 유엔 북쪽 잔디·42번가 남쪽 1번 애비뉴 동쪽도 실제로 빈 터라 넓은 보도로 보임
- 유엔 앞 1번 애비뉴(41~50번가)는 원본이 지하차도 들머리 때문에 여러 갈래라, 곧은 한 줄(북행 일방 21m)로 다시 만들고 둘레 32m 안 교차점을 그 선에 붙임(사용자 선택). 유엔 플라자 길은 뺌
- 알려진 흠: 막다른 토막 몇 곳(E 41·E 43 동쪽 끝, 튜더 시티 플레이스)에 들어간 다른 차는 다시 배치됨. 브라이언트 파크는 공원 자료가 없어 빈 블록
- city.js: 지도 밖 명소 7곳(링컨 센터·다코타·동물원·울먼 링크·쉽 메도우·베데스다·프릭) 뺌, CENTRAL PARK 이름표를 (-20,-850)로, 도서관·크라이슬러는 이제 지도 안(옛 건물 그대로라 모양 같음). city.js v=70, map.js v=48
- 되돌리기: `git checkout 055d986 -- cities/manhattan/map.js cities/manhattan/city.js` 후 index.html의 v= 숫자만 올림(엔진의 geo.k 처리는 그대로 둬도 됨)

## 어려운 일 11 → 12 인수인계 (2026-12-09)

- 어려운 일을 받는 세션: "어려운 일 14 (Fable)"(session_01CejgdB63RbdETLsTsh3yJd, 2026-12-11부터. 13은 session_01CejgdDoJwFYSZPPq5mKvD4, 대화가 길어져 옮김). 12(session_01CejgdCsMzCtHkxAGACb5V7)는 대화가 길어져 정리함(더 보내지 않음). 11은 사용자가 멈춤
- 11이 끝낸 것 두 가지는 바로 아래 구역 맨 위 두 줄(보도 턱, K 하이힐 옷). 보도 턱은 커밋 c645ba9로 배포 세션에 배포 요청을 보냄(반영 확인 안 함: `git fetch origin main` 후 CHANGELOG나 실제 주소로 확인)
- 사용자가 아직 고르지 않은 것(고르지 않으면 하지 않음): ① 자연 코스 6곳(비크·로포텐·파타고니아·밸리·피지·카트만두)의 보도 턱: 지금처럼 끔 / 카트만두만 켬 / 6곳 모두 켬(켠 모습은 확인 안 함, city.js features.curb:true) ② K 하이힐 옷 결과(브랜치 ccr-5f71f659-525y55 @ c7efe47)를 K 의상 16(session_01CejgdAvH3Ge3bhMs2Rp1QB)에 알리기: 11이 보낸 send_message는 권한 검사에서 거부됨. 사용자가 허락하면 다시 보내거나, K 의상 16이 git fetch로 확인하거나, 사용자가 직접 알림
- 보도 턱에서 사용자에게 알린 승인과 다른 점: 보도 전체를 올리지 않고 테두리 뒤 1.2m를 비스듬히 이음, 돌색을 #d8d2c4 → #cfc8b8로 조금 낮춤(낮 햇빛에 흰색으로 보여서). 사용자 반응은 아직 없음

## 서버번 → 콜로라도 픽업 인수인계 (2026-12-09)

- 브랜치 `claude/range-rover`. 큰 검정 SUV(TYPES.suburban)를 FBI 차 닮게 다시 그려 게임에 넣음(커밋 8322877, 배포 세션에 요청함). **실제 주소 확인이 남음**: 오류 없이 출발하고, 길 차 중 큰 검정 SUV에 빨강·파랑 경광등이 깜박이는지. 결정은 `docs/decisions.md` "큰 검정 SUV" 줄
- (콜로라도 세션이 한 일) 픽업을 쉐보레 콜로라도(이전 세대 2015~2022) 닮게 바꿈: 사용자가 시안 1에서 연식 이전·후보 3·지금 픽업 바꾸기를 고르고, "보닛 많이 짧게·프레임(창 테두리) 두껍게" → 시안 2 후보 2(중간)를 고름. index.html에 coParts·coWheel, TYPES.pickup에 co·fr(win()이 T.fr만큼 유리를 줄임). 신형(g:'n')·오프로드(zr) 갈래도 coParts 안에 남겨 둠(지금은 안 씀). 시험 도구 tools/tests/newcars/pk_shot.js·pk_patch.js·pk_types.txt·co_sheet1·2.js. 스모크 12도시 통과, 배포 세션에 요청함. 실제 주소 확인 남음(길 픽업이 4도어 콜로라도로 보이는지)
- 사용자가 좋아한 방식: 실제 사진을 구해 **왼쪽 실제 · 오른쪽 그린 것**으로 줄마다 나란히, 같은 각도로. 후보 3가지를 한 장에. 게임 색과 모양 비교용 흰색 둘 다
- 실제 사진 구하기: 위키미디어 API는 요청 제한에 걸림. 영어 위키백과 문서 HTML(`en.wikipedia.org/wiki/Chevrolet_Colorado`)에서 `thumb.wikimedia.org/...` 주소를 grep하고 `…/960px-파일이름`으로 받는다. 저작자·라이선스는 commons 파일 쪽에서 확인해 `docs/mockups/<차>_ref/CREDIT.txt`에 적는다
- 도구(`tools/tests/newcars/`): `sub_shot.js <폴더> [주소] [배율] [종류들]`가 index.html에 `sub_patch.js`(바꿈 쌍)와 `sub_types.txt`(시안 종류)를 끼워 차만 찍는다(색 `SUB_COLOR=eeeeec`, 보기 pf·pf2·pr·side·front·rear). 지금 게임 모습만 찍으려면 두 파일을 비우고 찍는다. 한 장으로 묶기는 `sub_sheet2.js`~`sub_sheet6.js`가 예. 픽업용으로 복사해 쓰면 됨(서버 8802, 끝나면 끔)
- 차 전용 부품을 넣는 틀: TYPES에 전용 키(`rr`, `sb`)를 두고 carGeo에서 `rrParts`/`sbParts`를 부름, 휠은 `makeAxle`의 인자, 깜박이는 등은 `parts.flash`(updateSpecials에서 번갈아 켬). 상표 글자·로고는 그리지 않는다

## 어려운 일 10 → 11 인수인계 (2026-12-08)

- (어려운 일 11이 한 일) 보도 턱·돌 테두리·둥근 모서리: index.html '연석' 블록을 새로 씀(사용자 승인 2안, docs/decisions.md 맨 아래). 차도 끝에 15cm 턱 + 폭 30cm 돌색(0xcfc8b8) 윗면, 교차로 모서리 반지름 3m(깎인 자리는 차도로 칠함), 그림만 바뀜. 엔진이 높이 0 전제라 보도 전체는 올리지 않고 테두리 뒤 1.2m를 비스듬히 내려 예전 높이에 이음(건물·사람·소품 높이는 그대로). 다른 길 위에 걸치는 조각·폭 1.5m 안 되는 분리대는 뺌. 켜진 도시: 맨해튼·파리·서울·잠실·방콕·호놀룰루(FEAT.curb 기본값 = 오프로드·지형 없는 도시). 꺼진 도시: 비크·로포텐·파타고니아·밸리·피지·카트만두(자연 길·지형이라 뺌. 켜려면 city.js features.curb:true, 사용자에게 물어야 함). 시험: `node tools/tests/curb_shot.js <접두어> <도시들>`(Q='&wide=1' 넓은 길, Q='&nofeat=curb' 끄기), 사진 docs/mockups/curb_cities.jpg. 스모크 12도시 통과, 서울 불러오기 +0.4초. 안 한 것: 실제 휴대폰 확인, 턱 바로 옆(1.2m 안)을 걷는 사람 발이 경사에 최대 15cm 묻히는 것 올려 주기, 비·눈 때 턱 색 바꾸기
- (어려운 일 11이 한 일) 운전게임 K 하이힐 옷: 브랜치 `ccr-5f71f659-525y55` @ c7efe47에 올림(배포 전, 사용자 승인 전). 내용·남은 흠은 그 브랜치 docs/CHANGELOG.md 맨 아래 줄, 시안 docs/mockups/kay_heels_game_kal.jpg·kay_heels_game_bunny.jpg. K 의상 16에 보내는 메시지는 권한 검사에서 거부되어 못 보냄(K 의상 16이 git fetch로 확인하거나 사용자가 알려 줘야 함)

- 잭 어깨·팔(브랜치 `claude/po2-passenger-mission`, 배포 전, 사용자 확인 중). 한 일: ① 캐릭터 고르기 카드(`chars/idle.js`)에도 아래팔 18도 안쪽 접기(fz) ② 셔츠만 좌우 맞춤(화면 오른쪽 팔 = 잭의 왼쪽을 거울로 뒤집음, 벨트·바지는 그대로) ③ 케이 어깨의 뼈 묶임을 잭 셔츠 어깨에 옮김(사용자 "케이어깨 참조") ④ 어깨 끝만 살짝 다듬기(사용자 선택 "후보 2의 절반": 4번·반경 .35~.8). 다시 만드는 순서: `python3 tools/characters/jack_mirror.py l` → `python3 tools/characters/jack_shoulder.py` → `python3 tools/characters/jack_shoulder_morph.py -9 -8 4 0.35 0.8 1` → `python3 tools/characters/jack_pants_loops.py chars/jack/jack_game.json`(2026-12-09 바지 가로 줄, 달리기 천막 고침). 원본은 `tools/characters/makehuman/jack/game/jack_game.json`(손대지 않음), 결과는 `chars/jack/jack_game.json`. 모서리 이동량(`suit.mph`)은 팔을 내린 만큼 섞음(index.html `kayShoulder`·`SHF`, idle.js `shw`)
- 잭 남은 것: 운전석에 앉은 잭 확인 안 함(kay_seat_shot.js는 케이 옷용). 가슴 사선 주름이 좌우에 생겨 게임 정면에서 V자로 보임(펴면 셔츠가 안으로 들어가 되돌림). 달릴 때 가랑이 천 늘어짐은 원래 모델부터 있던 것. 잭은 셔츠 속에 어깨·팔 몸이 없음(목·가슴 위와 손만). 손바닥이 앞을 향함·손가락 펴짐·걸을 때 손 모양은 사용자가 아직 고르지 않음. 배포 요청은 사용자가 고르면 보냄
- 받은 어려운 일(끝남, 위 줄 참고): "K 의상 16"(session_01CejgdAvH3Ge3bhMs2Rp1QB) 요청, 브랜치 `ccr-5f71f659-525y55` @ 048280c. 운전게임(index.html)의 걷는·운전석 K가 하이힐 옷을 입게 하기: casino/kay.js의 noBase(기본 운동화 빼기, 25줄)·heel {foot:40, lift:0.083}(g2 높이 올림 39줄, heelFeet로 발끝 세움 84·94·101줄)·하이힐 색 무작위(list.json heels, fit())를 index.html로 옮김. 그다음 승무원(kal_01~03)·가능하면 바니걸(bunny_01·02)을 운전게임에서 시험(list.json casinoOnly: true라 index.html 약 4091줄 `Ls.filter(o=>!o.casinoOnly)`에서 빠짐. casinoOnly 빼기는 사용자 승인 뒤). 확인: `node tools/tests/kay_seat_shot.js <접두어> kal_01,kal_02,bunny_01`(서버 8802) + 걷는 K(발끝·몸 높이, 운동화 안 겹침). 운전석에서 치마 밑단·무릎이 뚫리면 game_calf_back.py·game_lap_crease.py. 결과 사진은 K 의상 16에 send_message로 보내면 그 세션이 사용자에게 시안으로 보여 줌(요청 세션이 그렇게 부탁함). K 의상 16은 그동안 index.html을 건드리지 않음

- (K 의상 18, 2026-12-09) 게임 하이힐 모양을 다시 만들 때는 kal·bunny뿐 아니라 cocktail·longtee·offknit·turtleneck·officer.json에도 game_heels_pump.py를 돌릴 것(이 다섯 벌도 같은 펌프스를 신음)

## 지금 상태

- 실행 주소: https://cityarcade21.github.io/ (2026-12-03에 trimarrai/nightdrive에서 옮김. 저장소 cityarcade21/cityarcade21.github.io. 예전 주소 trimarrai.github.io/nightdrive/와 /nightdrive/paris/는 새 주소로 넘겨 준다. 넘겨 주는 페이지는 새 저장소를 만들지 않고 사용자의 기존 사이트 저장소 trimarrai/trimarrai.github.io의 nightdrive/ 폴더에 두었다(새 저장소는 비공개로만 만들 수 있어 무료 Pages가 안 되므로). 예전 주소에 저장된 돈은 넘어가지 않는다)
- 버전 표기: MANHATTAN · PROTOTYPE 0.170 (2026-12-05 기준. 숫자는 index.html의 `VERSION`, 앞의 도시 이름은 city.js의 `label`) (시작 화면 맨 아래 작은 글씨 `#ver`, 지도 출처 옆. 앞의 MANHATTAN은 지금 도시 이름)
- 배포는 "배포" 세션이 전담한다(2026-12-03, 사용자 요청. 처음엔 맨해튼 세션이었으나 바꿈. 여러 세션이 동시에 main에 올려 부딪치지 않게). 다른 세션은 작업 브랜치에 올리고 배포 세션에 넘긴다. 맨해튼 세션도 이제 main에 올리지 않는다. 다른 세션에서 배포 요청이 오면 사용자 승인 없이 배포한다(2026-12-03, 사용자 요청). 여러 요청이 겹치면 충돌 없게 합쳐서 올리고, 문제가 생길 때만 사용자에게 말한다. 저장소를 옮긴 뒤 새 배포 세션은 제목 "배포"인 세션이다(session_01CejgdBMB12DMDaFzW4JBMx). 작업 브랜치에 올린 뒤 그 세션에 브랜치 이름, 커밋 번호, 확인할 항목을 보낸다
- 공통 엔진(index.html 공통 기능)·구조 결정은 PO 세션이 맡는다(2026-12-07 사용자 결정, Dev아키텍트 역할을 PO가 겸함). 지금 PO 세션은 "PO6"(session_01CejgdA3JBkK4oFt64fjpYy, 2026-12-09 PO5에서 옮김). 도시 세션의 엔진 요청은 PO 세션에 보낸다. 어려운 일을 Fable 세션에 넘기는 기준(CLAUDE.md)은 그대로
- 버전 번호는 배포 세션만 붙인다(2026-12-03, 사용자 요청. 세션마다 따로 올리다 0.31이 겹친 일이 있었음). 다른 세션은 작업 브랜치에서 버전 표기(index.html의 `VERSION`과 시작 화면 eyebrow)를 바꾸지 않고, 개선 기록에도 번호 없이 적어 넘긴다. 배포 세션이 main에 올릴 때 다음 번호를 붙인다. 0.99 다음은 1.00이 아니라 0.100, 0.101…로 이어 간다(2026-12-04 사용자 선택)
- 배포 요청 전에 main을 먼저 합친다(2026-12-03, 사용자 요청. 이미 배포된 커밋을 다시 요청하는 일이 있었음). 요청 직전에 `git fetch origin main`으로 최신 main을 작업 브랜치에 합치고, 합친 커밋 번호를 보낸다. 배포 세션은 요청 커밋과 main의 차이가 버전 표기뿐이면 다시 배포하지 않고 "이미 배포됨"으로 답한다
- 배포 완료 알림 안 보냄(2026-12-07 사용자 요청, 사용량 아끼기): 배포 세션은 배포가 끝나도 요청한 세션에 완료 메시지를 보내지 않는다. 요청 세션은 완료 소식을 기다리지 말고, 필요하면 `git fetch origin main` 후 개선 기록(CHANGELOG)이나 실제 주소의 VERSION으로 직접 확인한다. 문제가 생겼을 때만 배포 세션이 사용자에게 말한다
- 배포 방식: GitHub Pages, `main` 브랜치의 `/(root)`. `main`에 올리면 1분쯤 뒤 사이트에 반영된다.
- 게임 글자는 모두 영어다. 예외: 서울 거리 간판(가게·층 간판·창문 글씨·세로 간판·네온·아파트 동 번호·회사 이름)과 미니맵 명소 이름은 한글(2026-12-04 사용자 승인), 길 위 초록 방향 표지판은 한글+영어 함께(2026-12-04 사용자 선택). 안내·미션 글("near ○○" 포함)은 서울도 영어. 방콕도 간판·미니맵 명소 이름에 태국 글자를 섞는다(2026-12-04 사용자 선택, `docs/cities/bangkok.md`). 이 문서, `README.md`, `CLAUDE.md`는 한글이다.

## 주제별 문서 (필요할 때만 읽기)

- `docs/decisions.md`: 사용자와 정한 것(바꾸지 말 것). 세계관·Kay·시작 화면·도시 고르기·버튼·소리·새 차 등. 화면이나 규칙을 바꾸기 전에 해당 줄을 찾아 본다(`grep -n 키워드 docs/decisions.md`)
- `docs/game.md`: 게임 기능 상세(맨해튼 도시, 차, 행인, 특수 차량, 미션, 조작, 날씨, 네비)
- `docs/engine.md`: 자연 코스 공통 엔진 기능(city.js 키, style 키, CX.env). 계획은 `docs/NATURE_PLAN.md`, `docs/ENGINE_PLAN.md`
- `docs/cities/<도시>.md`: 도시별 작업 상태. paris, seoul, patagonia(파타고니아, 게임 안 이름 Patagonia, 실제 마을 엘 찰텐. 2026-12-04 이름 바꿈), vik(비크), valley(모뉴먼트 밸리, 게임 안 이름 Valley Road. "Monument Valley"는 같은 이름 모바일 게임의 미국 상표라 화면에 쓰지 않음), lofoten(+`docs/LOFOTEN.md`), bangkok(방콕 수쿰윗, BETA), kathmandu(카트만두 옛 시가지, 2026-12-04 시작, 2026-12-05부터 BETA), jamsil(잠실 석촌호수, 2026-12-05 시작·BETA 공개), lille(릴 대학가 빌뇌브다스크, 2026-12-09 시작·BETA 공개). 맨해튼은 `docs/game.md`
- `docs/CODEMAP.md`: index.html 구역 목차와 찾는 법
- `docs/KAY_LINES.md`: Kay 대사 목록과 규칙
- `docs/CASTING.md`: 게임 캐스팅 — 본게임·댄스·Room1009·카지노에 누가 어떤 역할로 나오는지. 인물을 넣고 빼거나 고칠 때 먼저 읽기(2026-12-20)
- `docs/WORLD.md`: 세계관 파일 하나(세계관 한 줄·악당 더 핸드·인물 9명의 나이·국적·결핍·사는 곳·취향·관계 상성·무기·러브라인). 대사·장면·이야기를 쓸 때 참고(2026-12-13 사용자 정리)
- `docs/tools.md`: tools 폴더 스크립트 주의 사항
- `docs/STATS.md`: 플레이어 데이터(처음 시작할 때 닉네임 필수·국가·연령대 선택, 플레이 기록)를 구글 시트에 쌓고 관리자 페이지(/admin/)에서 본다. `stats-config.js`, `admin/`, `tools/stats/Code.gs`. 많아지면 파이어베이스로 옮김(2026-12-03~04 사용자 승인)
- `docs/room1009.md`: Room1009(/room1009/, 1009호 문을 노크하면 K가 나와서 한마디·욕·들어오라·"어때?"(한 바퀴 돌기) 하거나 없는 척하는 작은 게임. 3D Kay, 옷 6벌이 노크마다 바뀜, 영어 자막·Bella 음성). 남은 일은 그 문서 맨 아래
- `docs/casino.md`: 카지노(/casino/, 블랙잭. 3D로 걸어 다님, 돈은 시티 아케이드와 따로, 2026-12-04)
- `docs/CHANGELOG.md`: 개선 기록. 읽지 말고 맨 아래에 한 줄만 이어 적는다

## 파일 구성

- `index.html`: 엔진 전체(화면, 도시 생성, 차량, 인물, 미션). 통째로 읽지 말고 `docs/CODEMAP.md`대로 구역만 읽는다
- `cities/<id>/city.js`: 도시 설정(이름, 시간대, 목표 금액, 저장 키, 소개, style·features). 엔진은 `window.CITY`를 읽는다
- `cities/<id>/extras.js`: 도시 전용 코드(랜드마크 등)
- `cities/<id>/map.js`, `terrain.js`, `tiles/`: 지도 데이터(매우 큼, 읽기 금지). 도구로만 만든다(`tools/city/README.md`, `tools/nature/`)
- 도시 목록: index.html `<!--CITY-LOAD-->` 안 `ALL` 한 곳
- `lib/`: three.js r128, GLTFLoader / `sfx/`: 소리(Kay 목소리 `sfx/kay/`) / `img/cities/`: 도시 카드 사진 / `tools/`: 도구와 시험 스크립트 / `docs/mockups/`: 시안

## 맨해튼9 → 맨해튼10 (2026-12-09)

- 강변(이스트강) 3안: 0.326 배포·실제 주소 확인 끝. 코드 extras.js "이스트강 강변" 블록, 엔진 훅 CX.walkX1(z). 기록은 CHANGELOG (맨해튼9) 줄
- **MoMA 4안: 브랜치 claude/cool-meitner-e3u47p 커밋 fc2a970a(main 0.326 합침), 배포 전.** 사용자가 "배포 요청할까요?"(1 배포 권장 / 2 명소 더 만든 뒤 함께 / 3 줄 선 사람을 보행자 모양으로)를 고르지 않고 맨해튼10으로 넘김 → 배포 요청 안 보냄. 맨해튼10이 다시 번호로 물을 것
- MoMA 코드: city.js 명소 moma·w53·mtw·gws(53번가 북쪽 면 z≈-202), extras.js 맨 아래 "MoMA" 블록. 시안 docs/mockups/ny_moma.png. 찍기: cam_shot `?city=manhattan&hour=15&at=-73.9776,40.7614` 정면 [232,1.7,-180]→[245,22,-215], 올려보기 [226,2,-189]→[232,120,-235]
- 흠: 1939 건물 지붕 피아노 차양이 길에서 잘 안 보임, 줄 선 사람이 단순한 모양. 원래 흠(회색 둥근 덩어리, FDR 쪽 하늘)은 그대로
- 배포 세션 session_01CejgdBMB12DMDaFzW4JBMx

## 맨해튼8 (2026-12-09)

- 사용자 선택 1: 엠파이어 스테이트·유엔·브라이언트 파크를 넣고 새 지도·LOVE와 함께 배포 요청함(커밋 dbfdde7, 배포 세션). **실제 주소 확인 남음**(VERSION이 0.321보다 오르고 맨해튼에서 ESB·유엔 깃발·스케이트장이 보이는지)
- 자리·모양 메모는 docs/CHANGELOG.md 맨 아래 (맨해튼8) 줄, 실제에 맞춘 점은 docs/decisions.md 맨 아래. 게임 화면 `docs/mockups/ny_new3_ingame.jpg`. 코드는 extras.js 맨 아래 "새 명소 셋" 블록, city.js landmarks의 esb·un·unGA·unPod·unGun·unFlags·bpark
- 시험: `?date=2026-07-01`(브라이언트 파크 여름 잔디), `hour=21.03`(ESB 정각 반짝임). 남은 할 일: 크라이슬러 로비(걸어서 건물 안 들어가는 새 기능 필요)
- **맨해튼8 → 맨해튼9 (2026-12-09)**: 사용자가 "강가시안보기" 요청 → 이스트강 강변 시안(HTML 목업 390×844, 3~4안 한 장)을 만들기 시작했으나 그리기 전에 넘김. 지금 강변은 하늘색 평평한 물 + 회색 상자 스카이라인뿐(사진 r.png 없음, 다시 찍기: cam_shot `?city=manhattan&hour=15&at=-73.9620,40.7540` 카메라 [1830,4,250]→[2100,10,150]). 생각해 둔 후보: 1 강변 산책로(철 난간·가로등·벤치)+물결 2 +건너편 루스벨트섬·롱아일랜드시티 스카이라인(보이기만) 3 +퀸즈보로 다리 철골·밤 조명, 루스벨트섬 트램 4 +강 위 배. 실제 사진 참조 필요(East Midtown Greenway, 53~61번가 서튼 플레이스 쪽 강변 산책로 2023 완공, 북쪽 퀸즈보로 다리·동쪽 루스벨트섬·LIC가 보임)
- 알려진 흠(새 지도 때부터, 맨해튼8 변경 전 acecce4에도 있음): FDR 근처 높은 곳 (1700,60,500)에서 북쪽을 보면 하늘에 큰 둥근 회색 덩어리가 보임. 광선 검사로는 안 맞음(하늘·안개 쪽 물체일 수 있음). 원인 못 찾음

## 맨해튼7 → 맨해튼8 인수인계 (2026-12-09)

- 브랜치 `claude/cool-meitner-e3u47p`, 마지막 커밋 69387f0(최신 main + 어려운 일 12 새 지도 합침, city.js v=70, map.js v=48, extras.js v=76). **배포 요청 아직 안 함**(어려운 일 12도 새 지도를 배포 요청하지 않고 맨해튼 세션이 명소와 함께 요청하기로 함)
- 0.314 LOVE 조각은 실제 주소 확인함(`docs/mockups/ny_love_live_0314.jpg`). 그 뒤 LOVE 다듬기 4안을 넣음(extras.js "LOVE 조각" 블록: 바닥등 상자 빼고 받침 앞 숨은 줄 조명 밤만, 둥근 사람 6명). 게임 화면 `docs/mockups/ny_love_fix_ingame.jpg`, 새 지도에서도 제자리 확인. 흠: 쪼그린 사람 다리 어색
- 사용자가 고른 시안(docs/decisions.md 맨 아래 "맨해튼 새 명소 시안 선택"): 엠파이어 스테이트 3안(`ny_esb.png`, 지도 밖 보이기만, 밤 꼭대기 색 조명·정각 반짝임), 유엔 3안(`ny_new_un.png`), 브라이언트 파크 3안(`ny_new_bp.png`, 겨울 스케이트장), 크라이슬러 로비 2안(`ny_new_chr.png`, 걸어서 건물 안 들어가는 새 기능 필요). 도서관 안은 하지 않음. 시안 원본 `tools/mockups/*.html`
- 새 지도 주의: 브라이언트 파크는 공원 자료가 없어 빈 블록. 엠파이어(34번가)는 지도 밖. 좌표식은 city.js `geo.k`(HANDOFF "어려운 일 12" 구역)
- **사용자에게 물었으나 답 없음**: 1 엠파이어·유엔·브라이언트 파크 넣고 새 지도와 한꺼번에 배포 요청(추천) 2 새 지도+LOVE 먼저 배포 요청 3 크라이슬러 로비부터 4 전부 다 하기
- 찍기: `node tools/tests/cam_shot.js '?city=manhattan&hour=15&at=-73.9787,40.7627' '[["a",[121,2.4,-331],[134,3,-336]]]' 저장앞글자 [실제주소]` (서버 8765, 끝나면 끔)

## 맨해튼6 → 맨해튼7 인수인계 (2026-12-09)

- 브랜치 `claude/cool-meitner-e3u47p`. deb1da6(전광판 글꼴·원 타임스스퀘어·걷는 사람 130명)은 0.313으로 실제 주소 반영 확인함(사진 `docs/mockups/ny_tsq_live_0313.jpg`)
- LOVE 조각(시안 `docs/mockups/ny_love.png` 3안 + 4안 1.3배, 게임 화면 `ny_love_ingame.jpg`): extras.js 끝 "2026-12-09 LOVE 조각" 블록, 6번가·55번가 남동(게임 134,-336), 6번가(서쪽)를 봄. 876edff(extras.js v=73)로 배포 요청함. **실제 주소 확인 아직**: extras.js에 'LOVE 조각'이 있는지 curl → 찍기 `?city=manhattan&hour=15&at=-73.9787,40.7627` [121,2.4,-331]→[134,3,-336] (밤 hour=21). 아쉬운 점: 낮에도 바닥등이 흰 네모로 보임, 사람이 네모 블록
- **영역 바꾸기 결정**(docs/decisions.md 맨 아래): 9번 애비뉴~이스트강가, 38~62번가. 엠파이어 스테이트는 지도 밖 보이기만. 그림 `docs/mockups/ny_area_*.png`. 어려운 일 12에 ①새 지도(같은 변환) ②perf 비교 ③경계·강물·FDR을 넘김(완료 메시지 없음 → `git fetch` 후 CHANGELOG·HANDOFF로 확인). 넘긴 동안 map.js·city.js landmarks·경계 관련 코드는 고치지 않는다
- 사용자에게 물었으나 답 없음: 1 엠파이어 스테이트 보이기만 시안(실제 사진) 2 LOVE 다듬기 3 원 타임스스퀘어 로비 4 전부. 그 뒤 새 명소(유엔·브라이언트 파크·도서관 안으로·크라이슬러 안으로) 시안
- 지도 그리기 요령: map.js edges의 e[4]가 names 번호. 애비뉴 x: 10번 -977, 9번 -703, 8번 -430, 7번 -156, 6번 118, 5번 429, 매디슨 584, 파크 739, 렉싱턴 895. 거리 z(n)=687-(n-42)*80.8

## 맨해튼5 → 맨해튼6 인수인계 (2026-12-09)

- 브랜치 `claude/cool-meitner-e3u47p`. 마지막 배포 요청 커밋 deb1da6(main 0.311 합침, city.js v=68, extras.js v=71). 이 안에 아직 실제 주소 확인 안 한 세 가지: ① 전광판 글꼴(시안 `docs/mockups/ny_tsq_font.png` 2안) ② 원 타임스스퀘어를 실제 103m 건물로 + 12m 화면 받침(시안 `ny_ots.png` 2안, 게임 화면 `ny_ots_ingame.jpg`) ③ 걷는 사람 130명 + 명소 5곳 둘레 몰림(city.js style.crowd)
- 확인 방법: `curl -s https://cityarcade21.github.io/cities/manhattan/city.js | grep -c crowdShare` 가 1이면 반영됨. 찍기(cam_shot 5번째 인자에 실제 주소): `at=-73.9855,40.7580` 밤(21) 광장 [-150,4,480]→[-140,25,628], 받침 [-118,3,585]→[-137,9,620], 위에서 [-125,25,570]→[-135,20,630]. cam_shot은 구글 글꼴을 막으므로 글꼴까지 보려면 cam_shot의 route 정규식에서 `fonts\.|`를 뺀 임시 사본을 쓴다(끝나면 지움)
- 0.304 타임스퀘어 개선(밤 바닥 빛·전광판·TKTS·소품)은 실제 주소 확인 끝
- 걷는 사람은 늘 내 차 반경 약 100m 안에만 생기고, crowd는 그 안에서 명소 쪽 길을 더 고르게 함. 둘레 길이 적은 곳(콜럼버스 서클)을 넣으면 한곳에 쏠림(128/130) → 뺌. 휴대폰 성능은 실제 기기로 확인 안 함
- 사용자에게 물었으나 답 없음(답 없으면 하지 않음): 1 배포 반영 확인 2 명소 앞에 멈춰 서서 구경·사진 찍는 무리(시안 먼저, 실제 사진 참조) 3 원 타임스스퀘어 1층 로비 불빛·입구 4 새 명소 5곳 아쉬운 점(플라자 뾰족 지붕, 탑 꼭대기 빛 띠, 원57 계단) 5 전부
- 새 규칙(CLAUDE.md 2026-12-09): 실제 장소는 실제 사진을 찾아 참조해 시안·모양을 만든다

## 맨해튼5 진행 (2026-12-09)

- 명소 5곳(53de37f)은 0.302로 실제 주소 반영 확인, 낮·밤 사진 `docs/mockups/ny_next5_live.jpg`
- 타임스퀘어 개선: 시안 `docs/mockups/ny_tsq_*.png`(5항목×3안), 사용자가 추천 조합(밤 바닥 2·전광판 3·TKTS 3·원 타임스스퀘어 3·소품 2) 고름 → 넣음. 게임 화면 `docs/mockups/ny_tsq_ingame.jpg`. 커밋 edadf22 배포 요청함(extras.js v=67). 배포 뒤 실제 주소 확인 필요: extras.js에 'tsqFace' 있는지 curl → 찍기 `at=-73.9855,40.7580` 밤 [-150,4,480]→[-140,25,628], TKTS [-180,2.5,350]→[-188,3,321], 원 타임스스퀘어 [-125,3,545]→[-139,55,625]
- 코드: extras.js 끝 "2026-12-09 타임스퀘어" 블록. 엔진은 상점 면마다 CX.tsqFace를 부르고, XAPI에 TSQ·PLAZAS·carRoad(광장 뺀 차도 이름). 더피 광장의 지도 상자 건물(4m)은 CX.building으로 안 그리고 계단을 세움. 광장은 지도상 도로라 roadD 대신 carRoad로 7번가·가로를 피함
- 성능: perf.js 화면 안 삼각형 220k→227k

## 잠실10 → 잠실11 인수인계 (2026-12-10)

- 브랜치 `claude/jamsil`. 잠실10이 한 일: ① BBQ치킨 석촌점(시안 jamsil_bbq.html 2번, extras.js lm10) → 배포 세션에 커밋 53acb7e로 요청함(실제 주소 확인 아직). ② BBQ 남쪽~석촌동 고분군 연립주택(시안 jamsil_villa.html 3, 사용자 "석촌고분까지 계속 연립주택") 코드 적용·로컬 확인까지, **배포 요청 안 함**. 자세한 건 `docs/cities/jamsil.md` 맨 아래 두 절
- 바로 할 일: 연립주택 결과 화면(docs/mockups/jamsil_villa_done_air.png·_street.png)을 사용자에게 보여 주고, 백제고분로 큰길 상가 줄을 남긴 것·새 빌라 흰 벽 밝기를 번호로 묻기 → 배포 요청(최신 main 합친 커밋). BBQ 배포가 올라갔으면 실제 주소(?city=jamsil&at=127.10130,37.50600)에서 window.__lm10 확인
- 로컬 시험: `node tools/tests/cam_shot_local.js '?city=jamsil&hour=14&at=경도,위도' '[["이름",[x,y,z],[보는x,y,z]]]' 저장앞글자 https://cityarcade21.github.io/`

## 잠실9 → 잠실10 인수인계 (2026-12-10)

- 브랜치 `claude/jamsil`. 잠실9가 한 일: 호텔 레이크를 실제 사진처럼 바꿈(2안: 흰 타일 벽+파란 창, 아래 베이지 아치 회랑, 맨 위 유리 식당층, 옥상 크림색 간판, 돔 없앰). 0.334로 배포되었고 실제 주소에서 확인함. 자세한 건 `docs/cities/jamsil.md` "호텔 레이크 실제 모습으로"
- 사진 도구 `tools/tests/insta_shot.js`(1080×1350, 실제 주소, fog:[250,1400]이면 사진에서만 회색 안개 걷힘, 맨 앞에 버릴 장 하나 둠). 호텔 좌표 (-215,291), 러버덕 (150,-204). 경도·위도 ↔ 게임 좌표 어림: lng=127.10351+x/88200, lat=37.5095−z/111000
- 로컬 서버(python http.server)는 권한에서 막힘. 로컬 시험은 playwright route로 저장소 파일을 직접 주는 방식(jamsil.md 호텔 절 참고). cam_shot의 "모든 물체 보이게" 줄은 벽 무늬를 가리니 뺄 것
- (잠실10, 2026-12-10) BBQ치킨 석촌점 넣음: 시안 jamsil_bbq.html 2번(옥상 bb·q 간판), extras.js lm10, 자세한 건 jamsil.md "BBQ치킨 석촌점". 배포 요청 보냄
- ~~바로 할 일: BBQ 석촌점~~ (끝남)
- 남은 선택지(답 없음 = 안 함): 호텔 밤 조명(3안), 1층 분홍 카페 테라스, 게임 하늘 시점 안개 줄이기(휴대폰 성능 → 어려운 일 세션)

## 잠실8 → 잠실9 인수인계 (2026-12-10)

- 브랜치 `claude/jamsil`. 잠실8이 한 일: 더 스피어 건너편 식당 7동+오피스텔(베이지 벽·위층 간판 없음), 러버덕 동호로(`docs/cities/jamsil.md` "더 스피어 건너편 블록"·"러버덕 동호로" 절). 커밋 8a2057e 배포 요청함, **실제 주소 확인 아직**(window.__sblock.n===8, window.__lm7.duck.x>100)
- **바로 할 일(사용자 요청): 호텔 레이크 개선.** 지금 모양: extras.js lm7 ⑦(LM7.hotel [-215,291,35], 석촌호수로 216, 실명) 옥상 반원 유리 라운지 + 호수 쪽 벽 "HOTEL LAKE" 간판, 벽은 CX.wallMat에서 업무 유리(M.off[1]). 게임 화면은 하늘색 유리 상자라 밋밋함(인스타 사진 24·25·30번)
- 순서: 실제 사진 찾기(CLAUDE.md 규칙) → 무엇을 고칠지 3~4안 시안(HTML 그림, 390×844) → 사용자 승인 뒤 적용 → 배포 요청
- 찍기 좌표: 호수 쪽 (-195,18,215)→(-215,22,291), 위에서 (-140,90,340)→(-235,0,170). 도구: 잠실8이 만든 인스타 촬영 방식은 tools/tests/cam_shot.js에 at=127.10107,37.50688 넣으면 됨
- 남은 선택지(답 없음 = 안 함): 휴대폰 속도 재기, 산책로 벚나무 분홍 줄이기, 길 건너 넓어진 보도 손보기, 인스타 글귀·릴스

## 잠실8 상태 (2026-12-09)

- 브랜치 `claude/jamsil`. 더 스피어 건너편 블록(시안 4번 식당 7동 + 오피스텔)을 넣음: `docs/cities/jamsil.md` "더 스피어 건너편 블록" 절. 이어서 시안에 가깝게(위층 간판 빼고 베이지 벽)·러버덕 동호로 옮김(같은 절 아래). 배포 세션에 요청함. **실제 주소 확인 아직**: ?city=jamsil에서 window.__sblock.n===8, signs===7, window.__lm7.duck.x>100이고 스피어 앞에서 길 건너 간판이 보이면 완료
- 남은 선택지(답 없음 = 안 함): 휴대폰 속도 재기, 산책로 벚나무 분홍 줄이기, 길 건너 넓어진 보도 손보기

## 잠실7 → 잠실8 인수인계 (2026-12-09)

- 브랜치 `claude/jamsil`. 잠실7이 한 일은 `docs/cities/jamsil.md` "더 스피어"·"호숫가 큰길 당기기" 절: 더 스피어(9m LED 공·화면 29종·밤 바닥 빛, 0.314 배포), 숲 30m 그대로·큰길을 물가 쪽으로 최대 33m 당김(&nopull=1, main에 들어감), 시작 화면 카메라 titleR·titleH(엔진에 추가), 시작 방향 북쪽(start.face, 커밋 cb9ec32 배포 요청함, 반영 확인 아직)
- **바로 할 일**: 더 스피어 건너편(석촌호수로 남쪽·송파대로 서쪽·송파대로49길 북쪽 블록, 원본 지도에 건물이 없어 비어 있음) 채우기. 사용자가 시안 `docs/mockups/jamsil_sphere_block.html` **4번 "식당 줄 + 뒤 오피스텔"** 을 고름: 앞(석촌호수로 쪽) 2~3층 식당 7동(1층 간판·차양, 이름은 지어낸 것), 뒤(49길 쪽) 12층 오피스텔 1동. 실제 사진은 못 찾음(실제 가게: 나리식당 석촌호수로 240 2층, 정원 송파나루 234, 제주 은희네 해장국 송파대로49길 10)
- 만들 때: 큰길 당기기 뒤라 블록 북쪽 끝이 바뀜 → 게임 안 X.roadD로 자리 잡기. map.js 건물 추가는 extras.js 맨 위 지도 손질 블록처럼 M.bld에 넣거나 CX.init에서 직접 세움. 끝나면 실제 주소에서 확인
- 남은 선택지(답 없음 = 안 함): 휴대폰 속도 재기, 산책로 벚나무 분홍 줄이기, 길 건너 넓어진 보도 손보기
- 시험 요령: 시작 화면에서는 CX.tick이 안 돌아 스피어 화면이 안 바뀜 → window.__sphere.show(k)로 고정해 찍음. 게임 시작은 #tapStart → #chGo → #idName(ClaudeTest) → #start

## 잠실6 → 잠실7 인수인계 (2026-12-09)

- 브랜치 `claude/jamsil`. 한 일은 `docs/cities/jamsil.md` "호숫가 숲"·"로딩 사진" 절: 낮은 산책로 7→14m, 옹벽 위~차도 사이 숲(잎 그림 판 X자, 짙은 초록 75%, 120m 구역마다 합침, &noforest=1로 끄기), 길가 줄만 꽃, 산책로 벚나무 벽 쪽+벤치, 숲 앞 보도 절반(차도 1.7m부터), 로딩·카드 사진을 게임 속 상공 화면으로(tools/shots/jamsil_air_shots.js)
- 커밋 81846d8(main 0.311 합침)로 배포 요청함(앞 7cc5de7 요청 대신). **실제 주소 반영 확인 아직**: VERSION이 0.311보다 오르고, ?city=jamsil에서 window.__forest.trees>1500, 로딩 사진이 게임 화면인지 본 뒤에만 완료라고 말한다. 0.311에는 처음의 무거운 분홍 숲이 올라가 있음
- 사용자에게 물은 것(답 없음 = 하지 않음): 1 배포 반영 확인 2 산책로 벚나무 분홍 줄이기 3 휴대폰 속도 재기 4 전부
- 시험 요령: 자동 시험 브라우저는 느려 하늘이 2초마다 바뀌는 게 늦음 → 찍기 전에 오래 기다리지 않으면 밤처럼 찍힘. 숲 보도 시점 카메라 (263.1,1.7,-140.2)→(291,0.6,-168.8), 위에서 (150,25,-60)→(230,0,-170)

## 맨해튼4 → 맨해튼5 인수인계 (2026-12-09)

- 브랜치 `claude/cool-meitner-e3u47p`. 명소 5곳(카네기·라디오 시티·플라자·억만장자 거리 탑 셋·허스트, 시안 `docs/mockups/ny_next5_*.png` 3안) 커밋 53de37f(main 합침, city.js v=66, extras.js v=65) 배포 요청함. **실제 주소 반영 확인 아직**: city.js에 'steinway:1'이 있는지 curl → 있으면 아래 "맨해튼4가 한 것" 좌표로 낮(15)·밤(21) 찍어 보고, 없으면 send_later 60분
- 코드: extras.js 끝 "2026-12-08 명소 5곳" 블록(wbox·canvasMat, lmWall 감싸기, CX.landmark 감싸기, 플라자만 CX.mansard·roofMat). 탑 꼭대기 빛은 밤 안개에 묻혀 fog:false
- 사용자에게 물었으나 아직 답 없음(답 없으면 하지 않음): 1 아쉬운 점 고치기(플라자 탑 뾰족 지붕 작음, 탑 꼭대기 빛 띠가 낮에도 하얀 줄, 원57 네모 계단→둥글게) 2 기존 명소 밤 조명(그랜드 센트럴·MetLife·월도프) 3 쉬기 4 전부

## 맨해튼3 → 맨해튼4 인수인계 (2026-12-08)

- 브랜치 `claude/cool-meitner-e3u47p`. 콜럼버스 서클 B안·월도프 계단식은 실제 주소 반영 확인함(사진 보고 끝)
- 이번에 넣은 것(사용자 시안 3·6·8, 시안 `docs/mockups/ny_stpat.png`·`ny_chrysler.png`·`ny_nypl.png`, 게임 화면 `ny_368_ingame.png`): 세인트 패트릭 하얀 대리석·금 십자가·밤 조명, 크라이슬러(지도 밖 렉싱턴 동쪽, city.js landmarks `chrysler`, 받침 70m→탑→왕관 6단→바늘 319m, 밤 삼각 창), 공공도서관(지도 밖 42번가 남쪽, `nypl`, 정면·사자·분수). 커밋 008ae2d(main 합침, city.js v=64, extras.js v=62) 0.298에 배포됨, 실제 주소에서 세 곳 찍어 확인함(2026-12-08 22시)
- 밤에만 켜는 것: extras.js `NIGHT`(mats는 emissiveIntensity, spr는 스프라이트 opacity)를 맨해튼 `CX.env(k)`에서 k.win으로 조절. 엔진 `CX.tiledMats`에 넣으면 먼 건물 단색 처리와 섞여 하얗게 뭉개지니 넣지 않는다
- 찍기 좌표(서버 8765, 실제 주소는 cam_shot.js 5번째 인자): 성당 `at=-73.9772,40.7570` `[["sp2",[420,4,48],[520,40,20]]]`, 크라이슬러 `at=-73.9760,40.7540` `[["z",[860,250,560],[937,262,645]]]`, 도서관 같은 at `[["ny",[425,4,705],[385,9,775]]]`. 맨해튼 좌표: 동쪽 +x, 북쪽 -z, 5번가 x≈425~440, 파크 애비뉴 x≈738, 렉싱턴 x≈895, 42번가 z≈687
- 맨해튼4가 한 것: 사용자가 3번(다른 명소 시안) → 5곳 전부 3안(실제 모양+밤 불빛)을 고름(시안 `docs/mockups/ny_next5_*.png`). 카네기·라디오 시티·플라자·억만장자 거리 탑 셋·허스트를 extras.js 끝 블록(lmWall 감싸기, CX.mansard·roofMat는 플라자만)에 넣고 배포 요청함. 실제 주소 확인: city.js에 'steinway:1'이 있는지 curl. 찍기 좌표(로컬·실제 같음): 카네기 at=-73.98032,40.76518 [-160,5,-390]→[-120,24,-475], 라디오 at=-73.98022,40.76018 [100,5,75]→[140,8,15], 플라자 at=-73.97391,40.76424 [420,20,-645]→[330,55,-642], 탑 셋 at=-73.97898,40.76511 [-80,90,-790]→[-80,300,-560], 허스트 at=-73.98315,40.76637 [-425,4,-390]→[-476,80,-475]
- 남은 후보: 1 기존 명소 밤 조명 손보기(그랜드 센트럴·MetLife·월도프) 2 쉬기

## 맨해튼2 → 맨해튼3 인수인계 (2026-12-08)

- 브랜치 `claude/cool-meitner-e3u47p`. 최신 main 합침
- 콜럼버스 서클 B안(c6ba6b96)은 배포 요청만 됨. 사용자가 "그대로 배포 대기"를 고름. 실제 주소 `cities/manhattan/extras.js`에 ccircle이 들어갔는지 확인하고, 들어갔으면 화면 보고(작업 브랜치 화면은 이미 보여 줌)
- 월도프 앞 파란 빌딩(지도 bld 735, 175m, 실제 299 파크 애비뉴)은 낮추지 않기로 함. 대신 월도프를 실제 높이로: 사용자가 시안 `docs/mockups/waldorf_tall.png` 1번 계단식을 고름 → 넣음(city.js h:62 받침 + extras.js 계단 3단·쌍둥이 탑, 끝 약 200m). 게임 화면 `docs/mockups/waldorf_tall_ingame.png`. 이번 커밋으로 배포 요청함. 배포 뒤 실제 주소에서 확인 필요
- 화면 찍기: `node tools/tests/cam_shot.js '?city=manhattan&hour=15&at=-73.9739,40.7564' '[["n",[740,3,-60],[805,95,100]]]' 저장앞글자` (서버 8765, 끝나면 끔). 카메라가 건물 안에 있으면 한 색으로만 나옴 → 파크 애비뉴 가운데(x≈738)에 둔다

## 맨해튼 → 맨해튼2 인수인계 (2026-12-08)

- 브랜치 `claude/cool-meitner-e3u47p`. 맨해튼 명소 코드는 `cities/manhattan/extras.js`(landmark·afterLandmarks), 목록은 `cities/manhattan/city.js` landmarks. 엔진 LANDMARKS에 `free`(건물에 안 붙이고 빈 자리에 세움) 있음
- 이번에 넣은 것(모두 배포됨, 0.112~0.141): MetLife·헬름슬리·그랜드 센트럴, 월도프(높이 70m, 탑은 파크 애비뉴 쪽), 세인트 바트 돔, 애플 큐브, 퓰리처 분수, 록펠러 스케이트장(트리 늘 켬). 립스틱 빌딩은 지도 밖이라 뺌
- 하던 일: 콜럼버스 서클 B안(가운데 기둥·분수·벤치·나무, 서쪽 쌍둥이 유리 탑, 북쪽 지구본, 메인 기념비). 커밋 c6ba6b96 배포 요청함(city.js v=57, extras.js v=51). **실제 주소에서 화면 확인은 아직 안 함** — 8번가에서 북쪽으로 들어가면 정면에 기둥, 센트럴 파크 사우스에서 서쪽을 보면 기둥 뒤 유리 탑
- 화면 확인 요령: 실제 주소는 `?at=lon,lat`로 출발하면 가까운 길 한가운데에 놓여 원하는 방향이 잘 안 나온다. 로컬에서는 index.html의 `placeOnEdge(player,e7,...)` 뒤에 임시로 `xzTMP=x,z&hdTMP=각도`(앞 방향 = sin h, cos h; h=3.14가 북쪽) 코드를 넣고 찍은 뒤 커밋 전에 꼭 지운다. 시작 화면은 `window.__cityReady` 뒤 `#start`를 click()
- 주의: extras.js?v 번호는 모든 도시가 같이 쓴다. main을 합칠 때 번호가 겹치면 하나 올린다. CHANGELOG 합칠 때 이미 번호 붙은 줄이 번호 없이 중복으로 남지 않게 본다

## PO15 → PO16 인수인계 (2026-12-12)

- 지금 PO 세션은 "PO16"(Opus, 사용자 요청). 브랜치 `claude/po2-passenger-mission`(다른 세션 커밋도 올라옴. 푸시가 거절되면 fetch 후 merge)
- PO15가 한 것
  - 네이비스 피부 보라 → 네이비(사용자 확정, 시안 `docs/mockups/color_navis_2.jpg`의 B): `chars/navis/body.jpg`, `img/chars/navis.webp`. 다시 구울 때 `vega/paint_vega.py`의 skin·lip은 아직 보라
  - 블랙레드 빨강 → 어두운 회색(사용자 선택, 시안 `docs/mockups/color_blackred_4.jpg`의 B): `chars/blackred/{body,cap,lens,swords}.jpg`, `img/chars/blackred.webp`. 허리띠 노랑 그대로
  - 위 둘 + PO14의 OAK 연결(28efef0)을 **배포 세션에 요청함(커밋 e1a549b). 실제 주소 확인은 아직**. `git fetch origin main` 후 `git merge-base --is-ancestor e1a549b origin/main`으로 확인
  - 오크 운전석 확인 끝: 인물이 타는 차는 주인공 차(eldo, 지붕 없음)뿐이라 지붕 뚫림 없음, 앉은 높이 잭과 같음. 고친 것 없음
  - 새 색은 로컬 카드 화면에서만 확인(게임 안 걷기·운전석은 안 봄)
- **사용자가 답하지 않은 것(= 안 함)**: 배포 뒤 실제 주소 확인 — 1 블랙레드·네이비스 새 색과 오크(카드·걷기·운전석) / 2 1번 + 요정·블랙레드 자막과 소리, 고르기 줄 맞춤, 네이비스 레이저 / 3 전부
- 색 바꾸는 법: 그림 파일의 해당 색조만 HSV로 바꿈(색조 범위·채도·밝기 배수는 CHANGELOG 2026-12-12 PO15 줄). 카드 사진은 `node tools/characters/card_photo.js <id> <저장.png>` 후 webp(quality 90)
- 운전석 사진: `node tools/tests/seat_car_shot.js <저장앞글자> "0&char=oak"`(서버 8802, 끝나면 끔)
- 207 SHOGUN은 "새인물쇼군1" 세션이 진행. PO는 건드리지 않음
- 나머지는 아래 "PO14 → PO15" 절 그대로

## PO14 → PO15 인수인계 (2026-12-12)

- 지금 PO 세션은 "PO15". 브랜치 `claude/po2-passenger-mission`(다른 세션 커밋도 올라옴. 푸시가 거절되면 fetch 후 merge)
- PO14가 한 것
  - CLAUDE.md 규칙 추가(사용자 요청): 게임 제작 업무에 부정적 견해 금지·게임 캐릭터 판단 금지 → main 반영됨
  - 블랙레드 카드 소개 문구 "Never shuts up"(사용자 선택) → 0.367 반영
  - 네이비스 손바닥 레이저·휴대폰 공격 버튼(claude/sweet-cray-pnoyua 033ed34, PO9가 넘김) 합쳐 요청 → 0.368 반영
  - 새 인물 OAK 게임 연결(사용자 결정: 8번째 OAK "Grows on you.", 9번째 BESS): CHARS·heroChar·kayModel·KA.oak(잭 값)·idle.js WHO.oak·img/chars/oak.webp, 전용 대사 OLINES 182줄·목소리 sfx/oak/(음량 기본 1.1). **배포 세션에 요청함(커밋 28efef0), 실제 주소 확인은 아직**. `git fetch origin main` 후 index.html에 `const OLINES=`가 있으면 올라간 것
  - 207 SHOGUN: 그림 시안 `docs/mockups/men_207_shogun.jpg`에서 사용자가 B·C·D를 골라 "3D로 보여줘" → "새인물쇼군1" 세션(session_01CejgdCUnBmBz7xj6W9Tvs5, 브랜치 claude/new-char-shogun)이 진행. PO는 그 일을 하지 않음
- **사용자가 답하지 않은 것(= 안 함)**: 오크를 지붕 있는 차에 태워 머리 가지 뚫림 확인·앉은 높이 맞추기(오픈카·걷기만 로컬 확인함) / 실제 주소 확인(요정·블랙레드 자막 'Pixie:'·'Blackred:'과 sfx 200, 고르기 화면 줄 맞춤, 블랙레드 문구, 네이비스 레이저 ?char=navis 내려서 X, 오크 ?char=oak와 고르기 3쪽 SERENA·OAK·BESS)
- 시험 요령: 서버 8802(`python3 -m http.server 8802 --bind 127.0.0.1`, 끝나면 바로 끔), `window.__cityReady` 기다린 뒤 `#start`를 evaluate로 누름(page.click은 시간 초과). 첫 대사·목소리를 꼭 나오게 하려면 시작 전에 `Math.random=()=>.1`. kayMurmur·kaySay는 밖에서 못 부름. 카드 사진은 `node tools/characters/card_photo.js <id> <저장.png>` 후 webp로 저장
- 나머지는 아래 "PO13 → PO14" 절 그대로

## PO13 → PO14 인수인계 (2026-12-12)

- PO14(2026-12-12): 블랙레드 문구 "Never shuts up" 적용, 네이비스 레이저(sweet-cray 033ed34) 합쳐 배포 요청, 새 인물 OAK 게임 연결(8번째, 베스 9번째. 전용 대사 OLINES 182줄·목소리 sfx/oak/ 연결됨, 음량은 기본 1.1). 오크 지붕 있는 차 운전석 뚫림은 확인 못 함(오픈카·걷기만 확인). 207 SHOGUN은 "새인물쇼군1" 세션(session_01CejgdCUnBmBz7xj6W9Tvs5, 브랜치 claude/new-char-shogun)이 3D 시안 B·C·D 진행
- 지금 PO 세션은 "PO14". 브랜치 `claude/po2-passenger-mission`(다른 세션 커밋도 올라옴. 푸시가 거절되면 fetch 후 merge)
- PO13이 한 것(배포 세션에 요청함, 마지막 요청 커밋 0aae6745, main 0.365 합침. **실제 주소 확인은 아직** — 요청 때 실제 주소는 0.365. `git fetch origin main` 후 index.html에 `const PLINES=`·`const BLINES=`가 있으면 올라간 것)
  - 요정(PIXIE) 전용 대사 182줄·목소리: 사용자 선택 목소리 B(Kokoro af_jessica 1.1, 후보 `docs/mockups/pixie_voice.mp3`), 말투 장난꾸러기 요정(사용자 승인). `docs/PIXIE_LINES.md`, `sfx/pixie/` 182개, index.html `PLINES`, 음량 .98, `tools/voice/pixie_lines.py`
  - 블랙레드 전용 대사 114줄·목소리: 데드풀대사1 세션(끝남)이 만든 것을 브랜치 claude/beautiful-hamilton-1uxj4x @ 57ffb8d에서 가져와 연결. `docs/BLACKRED_LINES.md`, `sfx/blackred/` 114개, `BLINES`, 음량 .74. door 대사 없음 → `line()`이 없는 상황 키를 cargo·cruise로 돌림(다른 인물에게 없는 키도 같은 길), meta 6줄은 cruise에 30% 섞음
  - 이제 게임 인물 7명(잭·케이·블랙레드·픽시·네이비스·딥다크·엠버) 모두 전용 대사·목소리 있음. 픽시·블랙레드·네이비스는 도시별 대사 없음
  - 고르기 카드 이름·설명 줄 맞춤(`#chPanel #chList button` 위쪽 맞춤, 이름 줄 높이 24px). 로컬 3쪽 모두 같은 높이 확인
  - 배포 뒤 확인할 것: 실제 주소 `?char=pixie`·`?char=blackred`에서 자막('Pixie:'·'Blackred:')과 sfx 파일 200, 고르기 화면 줄 맞춤. 시험 방법: `#start`를 눌러 시작(cities_smoke.js 방식) 후 #ksub·#toast q 글자와 sfx 응답을 봄. 소리 크기는 사용자 휴대폰으로만 확인 가능
- 넘긴 일: 예전 상자 모양 군중(파리 광장·거리, 서울 무리, 잠실 일부, 맨해튼 MoMA, 전 도시 공원 무리 drawCrowd)을 새 행인 모습으로 바꾸기 → 어려운 일 14(사용자 선택 "전 도시 모두", 2026-12-11). 그 파일은 PO가 고치지 않음. 결과는 CHANGELOG·HANDOFF로 확인
- 블랙레드 카드 소개 문구: 사용자 선택 "Never shuts up"(2026-12-12, PO14 적용)
- 사용자가 안 고른 것(= 안 함): 남자 인물 고르기(A GOLEM·B GRIM·C ZORP·D UGG, 권장 D), 3D 시안 더 고치기, 옷 메뉴 카드 겹침·엔진 소리·행인 크기 실제 주소 확인, 쪽마다 카드 높이 맞추기(1쪽 269px, 2·3쪽 252px)
- 나머지는 아래 "PO12 → PO13" 절 그대로

## PO12 → PO13 인수인계 (2026-12-11)

- 지금 PO 세션은 "PO13". 브랜치 `claude/po2-passenger-mission`(이 브랜치에 네이비스 대사·목소리 등 다른 세션 커밋도 올라옴. 푸시가 거절되면 fetch 후 merge)
- PO12가 한 것(모두 배포 세션에 요청함, 마지막 요청 커밋 3e772b7. **실제 주소 확인은 아직**)
  - 옷 변경 메뉴(관리자) 인물 탭을 고르기 화면 인물 목록 그대로 3칸 두 줄로(사용자 선택 A안, 시안 `docs/mockups/fit_tabs.jpg`). `STATS.chars()` 추가, 빈칸은 "?". 이 탭은 이미 실제 주소에 올라감(사용자 휴대폰 화면으로 확인)
  - 옷 카드 겹침 고침: 사용자 휴대폰에서 카드 줄 높이가 무너져 겹쳐 보임 → `#fitGrid`에 `grid-auto-rows`로 줄 높이를 직접 정함. 로컬 브라우저에서는 처음부터 안 겹쳐서, **휴대폰에서 고쳐졌는지는 배포 뒤 사용자에게 확인해야 함**
  - 행인 크기 90%: 거리 행인 `sc:rf(.81,.99)`, 공원 무리 사람 `drawCrowd`에서 0.9배(앉은 사람은 y +.047). 케이 옆에 선 비교 사진은 못 찍음
  - 자동차 주행 엔진 소리 절반: `egn=.005+throttle*.0075+revK*.00625`(2026-12-03에 이어 두 번째 절반). 소리는 직접 못 들음
- 남자 후보: 사용자가 PO11 대화창에 141 GOLEM·148 GRIM·152 ZORP·196 UGG를 고름. 그림 시안 `docs/mockups/men_141_148_152_196.jpg`, 3D 시안 `docs/mockups/men3d_{golem,grim,zorp,ugg}.jpg`(사용자 요청 "외계인 머리 안 크게", "좀 더 완성도 높게"를 반영한 판). **사용자가 아직 게임에 넣을 인물을 고르지 않음(= 안 함)**
  - 3D 시안 도구: `docs/mockups/men3d.html?who=golem|grim|zorp|ugg`(잭 몸 `chars/jack/outfits/base.json`을 그 자리에서 조립, 게임 자료 아님), 찍기 `node docs/mockups/men3d_shot.js [배율] [이름...]`(서버 8802). 뼈대에 붙는 재질과 소품 재질은 따로 써야 함(같이 쓰면 옷이 자세를 안 따라감)
  - 게임에 넣을 때: UGG가 가장 쉬움(잭 몸·동작 그대로). 골렘·외계인은 몸 비율이 달라 운전석·걷기 자세를 따로 맞춰야 하고 골렘은 차 지붕을 뚫을 수 있음. 사신은 옷자락이 걸을 때 다리를 뚫지 않게 손봐야 함. 소개 문구는 임시
  - 남은 흠: 외계인 윗옷·바지 경계가 들쭉날쭉하고 얼굴에 사람 코 윤곽이 남음, 원시인 가죽 옷 어깨 끈이 덜 뚜렷함
- 사용자가 안 고른 것(= 안 함): 실제 주소에서 고르기 화면·네이비스·옷 메뉴·행인 크기·엔진 소리 확인, 행인 키 차이 줄이기(0.86~0.94), 쪽마다 카드 높이 맞추기, 남자 후보 201~300
- 나머지는 아래 "PO11 → PO12" 절 그대로

## PO11 → PO12 인수인계 (2026-12-11)

- 지금 PO 세션은 "PO12". 브랜치 `claude/po2-passenger-mission`
- PO11이 한 것: 최신 main 합침(코드 변경 없음), 남자 후보 100명을 더 제안함(번호 101~200, 아래). 사용자가 아직 번호를 고르지 않음(= 안 함). 고르면 휴대폰 세로 시안부터
- 사용자가 말한 "남자후보100명1" 세션은 찾지 못함(제목 검색·최근 세션 40개에 없음). 그 세션의 100명과 겹치는지는 확인 못 함. 사용자가 목록을 붙여 주면 겹치는 이름을 빼고 다시 채울 것
- 남자 후보 101~200(PO10의 1~40과 안 겹침): 도시 101 BRICK(소방관) 102 PORTER(벨보이) 103 HANK(핫도그 노점상) 104 GUS(클럽 문지기) 105 LOU(이발사) 106 JUDGE(판사) 107 MAILMAN 108 WINSTON(집사) 109 WALLSTREET(증권맨) 110 SCOOP(기자) / 뒷골목 111 SAFECRACK(금고털이) 112 SMUGGLER 113 FIXER(해결사) 114 GETAWAY(도주 운전사) 115 GHOST(해커) 116 FINGERS(소매치기) 117 BOUNTY(현상금 사냥꾼) 118 FORGER(위조 화가) 119 WHISPER(정보원) 120 WARDEN(교도소장) / 탈것 121 BIG RIG(화물차 기사) 122 CHOPPER(폭주족 두목) 123 MACH(전투기 조종사) 124 SPOKE(자전거 배달원) 125 BLAZE(스턴트맨) 126 CRASH(충돌 시험 인형) 127 HOOK(견인차 기사) 128 CONDUCTOR(기차 차장) 129 JETPACK JIM 130 DEPTH(잠수함 함장) / 전사 131 SPARTAN 132 SIR GALLOP(기사) 133 MUSKETEER 134 SHADE(닌자) 135 KHAN(기마 궁수) 136 JAGUAR(아즈텍 전사) 137 CENTURION 138 HWARANG(화랑) 139 MATADOR 140 HUSSAR / 판타지 141 GOLEM 142 FANG(늑대 인간) 143 DRAKE(용 인간) 144 THORN(엘프 궁수) 145 ANVIL(드워프) 146 DJINN 147 HORN(미노타우로스) 148 GRIM(사신) 149 AEGIS(성기사) 150 TRITON(인어 왕자) / SF 151 GLITCH(홀로그램) 152 ZORP(외계인) 153 UNIT 7(복제 병사) 154 TIMEKEEPER 155 PILOT-X(로봇 조종사) 156 ORE(소행성 광부) 157 SLUDGE(돌연변이) 158 RUST(황무지 방랑자) 159 RED DUST(화성 이주민) 160 ORION(함대 사령관) / 스포츠 161 STRIKER(축구) 162 SLUGGER(야구) 163 GOALIE(하키) 164 YOKO(스모) 165 SENSEI(가라테) 166 BIRDIE(골프) 167 TANK(미식축구) 168 OLLIE(스케이트보드) 169 JOCKEY 170 ARROW(양궁) / 무대 171 PRESTO(마술사) 172 VELVET(재즈 가수) 173 MC BRONX 174 GIGGLES(광대) 175 CUT(영화감독) 176 BRUSH(화가) 177 SPIN(비보이) 178 STIX(드러머) 179 FIGARO(테너) 180 SPIKE(펑크 로커) / 세계 181 GAUCHO 182 PEMBA(셰르파) 183 DUNE(유목민) 184 MARIACHI 185 GONDOLIER 186 GINGA(카포에라) 187 TIMBER(벌목꾼) 188 OLD SALT(어부) 189 DORYEONG(조선 도령) 190 KOA(폴리네시아 불춤꾼) / 괴짜 191 GOURD(호박 머리) 192 BANDAGE(미라) 193 BONES(해골) 194 MONDAY(좀비 회사원) 195 MASCOT(인형탈) 196 UGG(원시인) 197 DR. VOLT 198 NOBODY(투명 인간) 199 NUTCRACKER 200 CLOVER(레프리콘). PO11 권장: 114·121·138·190(사람 몸이라 지금 방식에 맞음. 판타지·괴짜는 몸을 새로 만들어야 해 오래 걸림)
- 사용자가 안 고른 것(= 안 함): 실제 주소에서 고르기 화면·네이비스 배포 확인(커밋 6187056 요청분), 쪽마다 카드 높이 맞추기, 완전히 다른 100명 더(201~300)
- 나머지는 아래 "PO10 → PO11" 절 그대로

## PO10 → PO11 인수인계 (2026-12-11)

- 지금 PO 세션은 "PO11". 브랜치 `claude/po2-passenger-mission`
- PO10이 끝낸 것: 고르기 화면 3명씩 넘기기(B안, PO9 구현) 확인 + 카드 위쪽 빈칸 줄임(`#chPanel #chList .chF` 높이를 인물 비율 309/570에 맞춤, 최대 38vh), 네이비스 운전석·걷기·달리기 로컬 확인, 14개 도시 스모크 통과 → **배포 세션에 요청함(커밋 6187056, main 0.357 합침). 실제 주소 확인은 아직** (`git fetch origin main` 후 CHANGELOG·실제 주소 VERSION으로 확인, 고르기 1쪽 잭·케이·블랙레드 / 2쪽 픽시·네이비스·곧 추가). 확인 사진 `docs/mockups/char_pages_b.jpg`, 찍는 방법은 서버 8802 + `#chNext` 눌러 2쪽(네이비스 카드는 2쪽이라 blackred_game_shot.js를 그대로 쓰면 못 누름)
- 인물 순서 바뀜(사용자 결정): 6 마녀(딥다크) 7 공주(엘리자베스) 8 스칼렛(세리나). docs/decisions.md. 마녀 자료는 아직 이 브랜치에 없음
- 남자 후보 40명 제안함(사용자가 "여자만 많아졌다"고 함). 사용자가 아직 번호를 고르지 않음(= 안 함). 고르면 휴대폰 세로 시안부터. 목록: 1 DUKE(왕자) 2 WARLOCK(마법사) 3 TITAN(기계 인간) 4 PUCK(숲 도깨비) 5 ROOK(잭 동생) 6 WHITEBLUE(블랙레드 맞수) 7 VINNIE(택시 기사) 8 DIESEL(정비사) 9 ACE(레이서) 10 SARGE(전직 경찰) 11 DON(마피아) 12 LUCKY(도박사) 13 RONIN(무사) 14 COWBOY REX 15 CAPTAIN FLINT(해적) 16 COUNT(뱀파이어) 17 VIKING BJORN 18 PHARAOH 19 ASTRO(우주 비행사) 20 GRANDPA JOE 21 CHEF MARCO 22 DOC(의사) 23 COACH 24 PROFESSOR 25 BIG TONY(건설) 26 MAESTRO(지휘자) 27 K.O.(권투) 28 SLAM(농구) 29 EL TORO(레슬러) 30 RIFF(기타리스트) 31 DJ ZERO 32 SURF 33 DUSTY(탐험가) 34 FROST(극지) 35 MONK(승려) 36 GLADIUS(검투사) 37 MIME 38 SCARECROW 39 YETI 40 SANTA. PO10 권장: 1·3·7·13 또는 21·27·30·35
- 사용자가 안 고른 것(= 안 함): 쪽마다 카드 높이 다른 것 맞추기(1쪽은 소개 문구 두 줄이라 카드가 길어 넘길 때 ◀ n/N ▶ 줄이 움직임), 고른 카드 ✓가 머리 옆에 가까운 것, 네이비스 금속 재질
- 쓰지 않게 된 시안: `docs/mockups/char_swipe.*`(PO10이 그린 A~D, 사용자는 PO9의 char_pager B안을 골랐음)

## PO9 → PO10 인수인계 (2026-12-11)

- 지금 PO 세션은 "PO10". 브랜치 `claude/po2-passenger-mission`
- PO9가 끝낸 것(배포 요청함, 실제 주소 확인은 아직): 고르기 카드 사진→3D 크기 맞춤(0.346), 훔친 차 부스터 1.52, 사이렌 작게·최대 3초·빈도 낮춤, 맨손 공격(PC X·왼쪽 클릭, 잽→스트레이트→훅→어퍼컷, 맞은 행인 넘어졌다 도망·처음 맞으면 별+1, `kayPunch`·`punch`·`stepPunch`·`pedPunched`, 시험 `tools/tests/punch_test.js`, 자세 시안 `docs/mockups/punch_cands.jpg`). 마지막 배포 요청 커밋 7f914c6
- 인물 순서(사용자 결정, docs/decisions.md): 잭·케이·블랙레드·픽시·네이비스·마녀(딥다크)·공주(엘리자베스)·스칼렛(세리나)(2026-12-11 PO10에서 마녀를 6번으로 올림), 운전게임 인물과 카지노 손님 둘 다. 계속 늘어남
- **하던 일(배포 안 함): 네이비스(NAVIS) 연결 + 늘어나는 고르기 화면.** "새인물 네뷸라" 세션(session_01Cejgd9tHTr8AA3EeohfjkL) 요청, 자료는 그 브랜치 claude/sweet-cray-pnoyua에서 chars/navis·시안만 가져옴
  - 들어간 것: CHARS 5번째 navis, heroChar·kayModel(BR 묶음, chars/navis/navis_game.json)·heroLines(케이 대사에 이름만 Navis)·목소리·혼잣말 자막 끔, chars/idle.js WHO navis(케이 값)·`CharIdleStop`(v=357), img/chars/navis.webp, 3열 격자 CSS(`#chPanel #chList ...`, data-rows로 2줄 168px·3줄 이상 104px), 마지막 칸 "?" 곧 추가 카드(.chMore), #chSoon 띠 없앰, 고른 카드만 3D(`chLive`). 로컬 시험: 3D 캔버스 1개만, 고르면 그 카드로 옮겨감, 오류 없음
  - 사용자가 승인한 시안 `docs/mockups/char_grid.jpg`(왼쪽 5명 3×2, 오른쪽 8명 3×3 작게). 시안 도구 `tools/tests/char_grid_shot.js <접두어> [N]`
  - **사용자 새 생각(PO10에서 정할 것)**: "3명씩 나오고 밑에서 양옆으로 넘길 수 있게, 보이는 3명만 3D". 지금 격자 대신 한 줄 3명 + 좌우 넘기기(페이지 점 표시 등) 안으로 바꿀지 시안(3~4안)부터 보여 주고 고르게 할 것. 고르면 chLive를 '보이는 3명 3D'로 바꾸면 됨(CharIdle/CharIdleStop 그대로 씀)
  - **PO9가 이어서 한 것(2026-12-11, 배포 안 함):** 사용자가 3명씩 넘기기 시안(`docs/mockups/char_pager.html`·`.jpg`) 중 **B(양옆 화살표 + 아래 ◀ n/N ▶)**를 고르고 "상단 공백 제거"를 요청 → 구현함: #chWrap·.chArw(#chPrev/#chNext)·#chPg, `chPage(n)`(3개씩 .off로 숨김, 고른 인물 쪽부터), 휴대폰 밀기, `chLive`는 보이는 3명만 3D. 위 빈칸: #chPanel .idHd margin 0·min-height 24px, padding-top st+4px. 로컬 시험(390×844): 1/2쪽 잭·케이·블랙레드 3D, 2/2쪽 픽시·네이비스 3D, 오류 없음. 마지막 고침(1쪽에 "곧 추가" 카드가 보이던 것 → `#chPanel #chList>.off{display:none!important}`)은 다시 찍어 확인하지 못함. PO10은 확인 후 배포 요청
  - 남은 것: 네이비스 금속 재질(armor·gear metalness .55·roughness .38, 어려우면 빼도 됨), ?char=navis 걷기·달리기·운전석 확인, 스모크, 배포 요청. 끝나도 네뷸라 세션에 완료 메시지 보내지 않음(저장소 문서에만)
- **받은 요청(PO10이 할 것, 2026-12-11 22시대 "네이비스2" 세션 session_01CejgdCueeZMTQPmouqQLbM, 급하지 않음·다음 묶음 배포)**: 브랜치 claude/sweet-cray-pnoyua @ 1156eec. 사용자 승인(대사 182줄 기계 보고형·목소리 A·금속 발 A)이라고 적혀 있음. ① 대사 원본 docs/NAVIS_LINES.md(상황 19가지 각 10줄, door 2줄, 영어 문장만), 목소리 sfx/navis/<상황>_<번호>.mp3 182개(잭 sfx/jack과 같은 규칙) → heroLines에서 navis를 요정 묶음에서 빼고 NAVIS 전용 대사(말머리 'Navis:')·소리·자막 켜기. 도시별 대사는 없음(일반 대사만). 음량 평균 -19dB로 잭(-22.5dB)보다 큼 → 재생 음량 낮추기 ② chars/navis/navis_game.json·shoes.jpg 등을 그 브랜치 것으로 덮기(금속 발, 코드 변경 없음), 가능하면 shoes에도 금속 느낌. 확인: ?char=navis 출발 대사 소리·자막, 걷기 발 모양. 완료 메시지 보내지 않음
- 다른 할 일(사용자 안 고름): 실제 주소에서 오늘 배포분 확인, 몽둥이·총 단계(맨손 반응 본 뒤), 피지 PC 로딩 사진, 비크 로딩 안개

## PO8 → PO9 인수인계 (2026-12-11)

- 지금 PO 세션은 "PO9". 브랜치 `claude/po2-passenger-mission`
- PO8이 끝낸 것
  - 낮 창문: 시안 4안(docs/mockups/day_windows.png) 중 사용자가 B 하늘 반사 유리 선택 → 어려운 일 12가 구현, 0.331로 배포됨. **PO8은 실제 주소에서 직접 확인 안 함**
  - 블랙레드(BLACKRED) 게임 연결(새인물 데드풀 세션 요청): index.html CHARS·heroChar·kayModel(chars/blackred/blackred_game.json, 옷 없음)·KA.blackred=KA.jack, 카드 폭 같게·긴 이름 15px(b.long), chars/idle.js v=285(WHO blackred, 칼 swords는 틀 높이에서 뺌), 대체 사진 img/chars/blackred.webp. 대사는 임시로 잭 대사에 이름만 Blackred, 목소리(kaySay)·혼잣말 자막(kaySub) 끔. 0.340으로 배포됨. **실제 주소 확인 남음**
  - 요정(PIXIE) 게임 연결(2026-12-11 요정12, 사용자 요청): 블랙레드와 같은 방식 + 날개(kayInst). 자세한 것은 `tools/characters/makehuman/pixie/README.md`의 '게임 연결'. 대사·목소리·소개 문구는 임시
  - 딥다크(DEEPDARK, 마녀) 게임 연결(2026-12-11 마녀5, 사용자: 네이비스 5번·딥다크 6번): 요정과 같은 방식. 네이비스를 넣을 때 CHARS에서 딥다크 앞에. 자세한 것은 `tools/characters/makehuman/witch/README.md` 맨 아래. 대사 182줄(DLINES)·목소리 af_nicole(sfx/deepdark/) 연결됨, 소개 문구는 임시
  - 새 도구: `tools/characters/card_photo.js <id> <저장.png>`(카드 대체 사진, 서버 8802), `tools/tests/blackred_game_shot.js <접두어>`(카드·운전석·걷기)
- 할 일(사용자가 아직 안 고름): ① 실제 주소에서 0.331 낮 창문·0.340 블랙레드 확인 ② 피지 PC 로딩 사진 다시 찍기 ③ 비크 로딩 사진 안개 고치기
- 블랙레드 대사·목소리·소개 문구는 "데드풀대사1"/"데드풀2" 세션 결과를 기다림(나오면 heroLines·kaySay·kaySub의 blackred 예외를 바꿈)

## PO7 → PO8 인수인계 (2026-12-09)

- 지금 PO 세션은 "PO8". 브랜치 `claude/po2-passenger-mission`
- PO7이 끝낸 것(배포할 게임 코드 변경 없음, 영상·도구만)
  - 뉴욕 장면 릴스 개선판 `docs/videos/nyc_reel_scenes_v2.mp4`(8초: 타임스스퀘어+제목 → 낮 고층 → 이스트강 실루엣 → 비 오는 렉싱턴가 → 드론 밤 불 30% + 끝 문구·주소). 미리보기 `docs/mockups/nyc_reel2_*.jpg`
  - 낮 거리 6초 릴스 `docs/videos/nyc_reel_day_crossing.mp4`(사용자가 준 인스타 참고 영상 느낌, 6번가·42번가, 문구 "One day, you'll be crossing here.", 3안 시안 `nyc_reel3_day_3plans.jpg`)
  - 영상은 세로만 찍기(decisions.md). 한글 글꼴은 apt로 fonts-noto-cjk 설치해서 씀(새 컨테이너엔 없을 수 있음)
  - 찍기 도구 drone_frames.js 새 환경 변수: SIM(게임 시계 넘기기) CROWD·CARS(행인·택시 모으기, 내 차는 카메라 뒤 60m에 숨김, 버스 숨김) SHAKE EASE SKIP WIN·WINC(창문 불) NOSC NOVIS(반투명 대역 숨김=차 유령 없앰). index.html은 찍을 때만 window.__G를 끼워 넣음(파일은 안 바꿈)
- 넘긴 일: 행인 디자인 → "행인1" 세션(session_01CejgdCYygyQoaiXWdyBQHs), 아래 절 참고
- 사용자가 답하지 않은 것(= 안 함): 드론 장면 밝게, 릴스 소리 고치기, 낮 릴스 카메라·횡단보도 고치기
- 낮 창문 = 하늘 반사 유리(사용자 선택 B안, 2026-12-09 어려운 일 12가 구현, 배포 세션에 요청함). 비교 사진 `docs/mockups/day_windows_result.png`(왼쪽 예전, 오른쪽 새것)
  - 방식: 그림을 하나 더 만들지 않음(휴대폰 메모리 그대로). `windowMat`의 낮 그림(map)은 모든 창을 반사 유리로 칠하고, 불 켜진 창은 밤 그림(emissiveMap)에만 둠. applyEnv에서 windowMat 재질(`WIN_MATS`, `userData.dayGlass`)은 불빛 세기 = k.win(낮 0, 밤 1). 밤 불빛 배치는 예전과 같음
  - 남은 한계: 도시가 직접 그린 재질(서울·잠실·제네바·릴·호놀룰루·피지의 CX.tiledMats 등)은 손대지 않아 낮에도 예전 그대로(.12 불빛). 맨해튼 랜드마크 일부(NIGHT.mats)는 낮 .05

## 행인 디자인 개선 → "행인1" 세션 (2026-12-09, PO7에서 넘김)

- 사용자 선택: 게임 행인 자체를 꾸미기(영상 전용 아님). 시안 `docs/mockups/ped_design.png`(HTML `ped_design.html`): A 머리카락+신발+반팔 / B A+키·체형·가방·모자 / C B+둥근 모서리·코트 / D C+휴대폰·커피컵. **사용자가 D를 고름(2026-12-09, 행인1)** → 구현은 "어려운 일 12 (Fable)"에 넘김
- 얼굴(행인1, 2026-12-09): 얼굴형은 사용자가 **계란형 하나로 통일**을 고름(실물형 시안 `docs/mockups/ped_headshape2.png` F2). → 게임 행인 얼굴을 이 F2 그림처럼(실물형 눈·눈썹·코·입술, 계란형 윤곽) 만들기로 하고 어려운 일 12에 넘김(머리는 계란형으로 다듬은 낮은 다각형 + 얼굴 그림, 시험 시안 `ped_face_b.png` B2 정도). 안경은 안 고름(하지 않음)
- 행인1 → "행인2" 인수인계(2026-12-09): 사용자가 F2 계란형(`docs/mockups/ped_f2.png`, 원본 그림 `ped_headshape2.html`의 F2)을 **조금 더 다듬은 시안**을 행인2에서 보자고 함. 실물에 더 가깝게(명암·코 입체감·머리카락 결 등) 3~4개 후보를 한 장에(휴대폰 세로 390×844, 배율 2). 사용자 혼동 주의: 사용자는 '구현 방식(A~D, 3D 렌더)'이 아니라 이 2D 얼굴 그림 자체를 보고 고름. 묻지 말고 F2 그림 기준으로 그릴 것. 어려운 일 12에는 이미 F2 기준으로 행인 얼굴 구현을 넘김(D안과 함께) → 다듬은 안이 정해지면 어려운 일 12에 바뀐 점만 send_message. 3D 시험 시안 `ped_face_methods.*`·`ped_face_b.*`는 참고용
- 행인2 결과(2026-12-10): 사용자가 R2(`ped_f2_refine.png`) + 꾸미기 잘 보이는 것만(`ped_variety.png`: 피부6·머리색7·머리 모양7·모자3·사각/보잉 선글라스·헤드폰·턱수염/콧수염. 눈색·립스틱·귀걸이·둥근 안경·수염 자국·염소수염 제외) + 의상12·색 묶음·가방7·애완동물 6종(`ped_outfit.png`)을 고름(2026-12-10 애완동물 포함으로 바꿈). 구현은 어려운 일 12에 넘김
- 행인2 → "행인3" 인수인계(2026-12-10 13시대 KST): 0.332에 R2 얼굴·꾸미기·의상12·가방7·애완동물6이 다 들어감(어려운 일 13). 사용자가 실제 얼굴이 F2처럼 안 보인다고 함 → 비교 그림 `docs/mockups/ped_face_diff.png`(다른 곳 6개). 사용자가 1~4번(머리 윤곽 매끈하게·머리카락이 얼굴선 따라 내려오게·턱 좁고 목 보이게·볼 그늘 은은하게)만 골라 어려운 일 13에 넘김(커밋 c39e7401). 5 선글라스 육각판·6 낮 얼굴 하얗게 뜸은 안 고름. 행인3 할 일: `git fetch origin main` 후 CHANGELOG·실제 주소 VERSION(0.333 이상)으로 반영 확인 → `tools/tests/ped_shot.js`(주소만 실제 주소로 바꿔) 뉴욕 낮 `?hour=13`·밤으로 찍어 ped_face_diff.png와 비교해 사용자에게 보여 주기. 그 전에는 넘긴 파일(index.html 행인 코드)을 고치지 않음
- 행인 코드: index.html `/* ---------- 거리의 사람들` 근처(약 3920줄~), InstancedMesh 6개(torso·head·legL·legR·armL·armR, PED_N 기본 90), 색 CLOTH·PANTS·SKIN, initPeds·placePed
- 모든 도시·휴대폰 성능에 영향 → 고른 뒤 구현은 CLAUDE.md 규칙대로 어려운 일(Fable) 세션에 넘김
- **D안 구현 끝(2026-12-09, 어려운 일 12, 배포 세션에 요청함. 반영은 `git fetch origin main` 후 CHANGELOG로 확인)**. 결과 사진 `docs/mockups/ped_design_result.png`
  - 물체 6개(그리기 6번) 그대로. 머리카락·모자·숄더백·백팩·코트·커피컵·휴대폰은 같은 모양 안에 넣어 두고 사람마다 켤 조각(`iMask` 비트 `PB`)과 색(`iCols`: 피부·머리카락·가방·모자)을 셰이더(pedMat.onBeforeCompile)에서 고름. 키 0.9~1.1배(`q.sc`), 몸통 폭(`q.w`)
  - 비율(initPeds): 긴 머리 38%·짧은 50%·민머리 12%, 모자 15%, 숄더백 22%·백팩 18%, 코트 22%(`style.pedCoat`, 피지·호놀룰루·방콕은 0), 긴소매 40%, 커피컵 10%·휴대폰 14%. 도망·싸움·쓰러질 땐 든 물건을 놓음(`q.mk0`)
  - 성능(맨해튼 130명, 휴대폰 세로, 그래픽 카드 없는 시험기): 그리기 횟수 같음, 프레임 75ms(예전 77ms)로 차이 없음. 처음 만든 모양은 삼각형 +28%·프레임 +7%라 모양을 줄이고 꼭짓점을 함께 쓰게 바꿈. 그래서 먼 거리·저사양에서 소품을 빼는 장치는 넣지 않음
  - **얼굴 F2 계란형 추가(2026-12-10, 어려운 일 12, 배포 세션에 요청함)**. 결과 사진 `docs/mockups/ped_face_result.png`. 머리 물체 안에서 공 머리를 계란형(세로 1.12배, 턱 좁힘, 코·눈썹뼈·턱끝, 귀·목)으로 바꾸고, 얼굴 그림 한 장(`PED_FACE` 256×256, 눈·눈썹·코·입술만, 바탕 투명)을 피부색 위에 얹음(정면 투영 `aUV`). 안경 없음. 그리기 횟수 그대로, 시험기 프레임은 약 5% 느려짐(삼각형 +2만, 재는 값이 흔들려 어림값). 실제 휴대폰은 못 잼
  - 시험용 `window.__ped`(peds·PED·PB·upd·act). 걷기·무단횡단·도망·치임 동작 그대로, 14개 도시 스모크 통과. 실제 휴대폰 프레임은 재지 못함
- PO7이 한 영상(모두 소리 포함, 세로만): `docs/videos/nyc_reel_scenes_v2.mp4`(8초 장면 릴스), `docs/videos/nyc_reel_day_crossing.mp4`(6초 낮 6번가·42번가). 도구 `tools/video/drone_frames.js`(SIM·CROWD·CARS·SHAKE·EASE·SKIP·WIN·WINC·NOSC·NOVIS, 첫 줄 주석), `reel_post.py`, `reel_day.py`

## PO6 → PO7 인수인계 (2026-12-09)

- 지금 PO 세션은 "PO7". 브랜치 `claude/po2-passenger-mission`
- PO6가 끝낸 것(배포 요청 안 함, 분리 도로를 넘겨받은 "어려운 일 12"가 고친 뒤 함께 배포 요청하기로 사용자가 고름. 다음에 `git fetch`로 확인)
  - 무단횡단 빈도 .012→.005(d1b6ec0), 사이버트럭 진한 회색+낮 칠 보정(시안 docs/mockups/cyber_grey.png 4안, ac5f211), 다른 앱 다녀와 전체 화면 풀리면 첫 터치에 다시 켬(7a466ae, 아이폰 사파리는 원래 안 됨)
  - 분리 도로 사거리 가운데 섬 지우기는 어려운 일 12가 e65afe0으로 이 브랜치에 올림
- 영상(모두 docs/videos, 소리 포함): 드론 6초 노을·밤 × 가로·세로(manhattan_drone_6s*.mp4, 창문 불 켬), 뉴욕 장면 릴스 nyc_reel_scenes.mp4(8.6초, 1080×1920, 첫 장면 제목 NEW YORK CITY, 장면 미리보기 docs/mockups/nyc_reel_storyboard.jpg)
- 찍기 도구 `tools/video/drone_frames.js`(게임 장면을 자유 카메라로 찍음, 첫 줄 주석에 사용법). 환경 변수: PORT(서버), DETAIL=1(먼 건물 단색 사본 숨겨 창문 불빛 보이게), SKY(하늘 색 띠 JSON), FC(안개색), FN·FF(안개 거리), FOV, WX(날씨), Q(추가 주소, 예 &at=경도,위도), DARKW(강물 색 덮기). 하늘은 게임 하늘 대신 직접 그린 구(게임 하늘은 높이 오르면 실루엣이 벽처럼 보임)
- 릴스 장면 값(540×960으로 찍어 1080×1920로 키움, 25fps, 43장=1.7초). GS(낮 하늘)=[[0,"#3a62a8"],[0.3,"#6f93c8"],[0.42,"#c9a7b0"],[0.47,"#f2b98a"],[0.5,"#ffd9a0"],[0.51,"#8a6a70"],[1,"#2a2230"]], NS(밤 하늘)=[[0,"#02030c"],[0.3,"#080b26"],[0.44,"#171a44"],[0.485,"#2e2a5a"],[0.5,"#4a3a6a"],[0.51,"#221a34"],[1,"#0c0a14"]]
  - A 낮 고층(콜럼버스 서클): Q=&at=-73.9817,40.7681 SKY=GS FN=500 FF=3000 FOV=60, 시각 16.6, [-466,1.7,-596,-472,1.7,-602,-522,40,-702,-530,135,-710]
  - B 이스트강 노을: Q=&at=-73.9600,40.7560 DARKW=#1d2a40 FN=900 FF=4000 FOV=50, 18.6, [1950,8,420,1950,8,300,900,80,320,900,80,200]
  - C 비 오는 밤 렉싱턴가·51번가: Q=&at=-73.9722,40.7566 WX=rain SKY=NS FC=#2a2a3a FN=60 FF=700 FOV=62, 21.5, [887,1.7,60,887,1.7,28,880,10,-60,880,10,-92]
  - D 타임스스퀘어(기본 출발점 근처): SKY=NS FC=#1a1832 FN=250 FF=1600 FOV=62, 22, [-150,1.3,400,-150,1.3,440,-147,16,580,-147,16,620]
  - E 드론 밤: 시각 22, DETAIL=1 SKY=NS FC=#1a1832, [1990,535,810,1760,505,600,530,0,110,420,0,0] 540×960 150장 중 뒤 43장
  - 소리: ffmpeg anoisesrc 갈색(바람, lowpass 320)+분홍(도시, bandpass 900)+흰(비, C 구간 3.44초부터 1.72초). 제목: DejaVuSans-Bold 90px 흰 글자 그림자, y 880 가운데, 0~1.72초
  - 좌표: 게임 북쪽=-z. 42번가 z≈690, 59번가 z≈-680, 렉싱턴가 x≈895, 파크가 x≈730, 타임스스퀘어 x≈-149 z 284~687
- 사용자가 고른 다음 일(PO7이 할 것): 릴스 "개선점 전부 다 하기" ① 첫 장면을 가장 화려한 것(타임스스퀘어 또는 드론)으로 ② 찍는 곳 가까이 행인·노란 택시 채우기(사람·차 배열은 index.html peds·traffic) ③ 컷마다 다른 움직임+약한 손떨림 ④ 색보정·필름 알갱이·가장자리 어둡게·빛 번짐 ⑤ 비 장면 바닥 불빛 반사 ⑥ 강 장면 물 덜 보이게(카메라 높이기) ⑦ 컷 길이를 1초 박자 단위로 ⑧ 끝에 "이 거리를 직접 달려 보세요"+게임 주소. 음악은 넣지 않음(앱에서). 쇼츠·릴스 스킬(shorts-reels-guide) 따라 미리보기 먼저 보여 주고 승인 뒤 렌더링
- 사용자가 준 참고 사진(인스타 릴스 캡처, 맨해튼 드론·뉴욕 거리 12장)은 이 세션 업로드라 새 세션엔 없음. 필요하면 사용자에게 다시 받기

## PO5 → PO6 인수인계 (2026-12-09)

- 지금 PO 세션은 "PO6"(session_01CejgdA3JBkK4oFt64fjpYy). 브랜치 `claude/po2-passenger-mission`
- PO5가 끝낸 것(0.326까지 실제 주소에서 확인함)
  - 도시 선택 화면 = 탑승권 카드(사용자 선택 시안 10-A, 시안 10종 중 10 → 날씨 크게 3안 중 A). 휴대폰 1열·PC 2~3열·가로 2열, 오른쪽 꼬리표 = 큰 날씨 칸(SUNNY·CLEAR·CLOUDY·FOG·RAIN·SNOW·STORM별 색), 제목 Boarding, 고른 도시로 자동 스크롤, 날씨 못 받으면 꼬리표에 도시 약자+순번. 코드: index.html `#cpList`·`.cp` CSS, draw·cpTime·CPW·cpWx
  - PC 도시 선택 아래 잘림 고침: 스크롤 칸 아래 여백 대신 `.cpIn::after` 빈칸(고정 GO 칸 높이만큼)
  - PC·가로 화면 로딩 사진: `img/cities/<id>_ldw.jpg`(1600×900, 13개 도시), ldPhoto가 가로 화면이면 _ldw, 없으면 _ld. 찍기 `WIDE=1 node tools/shots/loading_shots.js`, 출처 `img/cities/CREDITS.md`
  - "메뉴얼 (게임하는법)" 세션을 만들어 How to play 4개 언어 창을 맡김 → 0.321로 배포됨
- 보류: 블루투스 게임패드 조작(지금 게임은 키보드·터치만 읽음, Gamepad API 없음). 사용자가 "홀딩"
- 남은 선택지(답 없음 = 안 함): 1 피지 PC 로딩 사진을 게임 화면으로 새로 찍기(지금은 세로 위성사진을 잘라 키워 조금 흐림) 2 게임패드 조작 넣기(보류 풀리면) 3 비크 로딩 사진이 안개로 흐림

## PO4 → PO5 인수인계 (2026-12-08)

- PO4가 끝낸 것
  - 1인칭 차: 눈 1.62m·기울기 .12, 세로 화면 3D 핸들 숨김, 앞유리 위 틀 올림, 보닛 번짐 고침(1인칭 동안 내 차 재질을 복사해 반사 끔. 원인: 2초마다 낮밤 광택 조정이 원본 광택을 되돌림). 커밋 fbbd159
  - 걷기 1인칭(시안 docs/mockups/walk_fpv.png 1안): 어려운 일 10이 만듦(814e21a3). 걷기 1인칭 조작은 좌우=몸 돌리기, 앞뒤=걷기
  - 화면 도시 이름 Seoul→Seoul Gangnam, Jamsil→Seoul Jamsil(주소·저장 이름은 그대로, 사용자 선택). 도시 카드 긴 이름 두 줄(시안 city_name_long 2안)
  - 위 셋은 배포 세션에 c5242a38로 배포 요청함(반영 확인 안 함)
  - 플레이어 정보 화면 캐릭터 칸 지우고 STEP 옆 ‹ Back(커밋 2dafdf0). **배포 요청 안 함** → 다음 묶음과 같이 요청할 것
- 넘긴 일(완료 메시지 안 옴, git으로 확인)
  - 보도 15cm·30cm 밝은 돌색 테두리·모서리 3m, 부딪힘 그대로(decisions.md 맨 아래, 시안 sidewalk_curb 2안): 어려운 일 11
  - 레인지로버 닮은 SUV: 새 세션 "레인지로버 (Fable)" session_01CejgdAvQEugdjwEwHtx4is, 브랜치 claude/range-rover. 타이칸은 사용자가 포기
- 사용자가 아직 고르지 않은 것: 걸을 때 차 안 대사("Glad I'm in the car." 등 잭 fight 4줄, 케이도 확인) 빼기 / 새 대사 만들기, 배포 뒤 실제 주소 확인
- 규칙 변경: 어려운 일(Fable) 세션도 완료 메시지 안 보냄(CLAUDE.md)

## PO3 → PO4 인수인계 (2026-12-08)

- PO3가 끝낸 것(모두 배포 요청함, 0.278까지 실제 주소 반영 확인 일부): 고르기 실사 사진(img/chars/*.webp)+숨쉬기, 잭 앞·기본값, GO 버튼 아래 고정 칸(시안 A, 0.278), 도시 고르기 오른쪽 위 사람 아이콘 #cpChar로 캐릭터 바꾸기·닉네임 줄 지움(시안 1), 버드 모드 끌기 시야 반대로(스트리트뷰 방식). 마지막 두 개는 커밋 dee1037d로 배포 요청함(반영 확인 안 함, 사용자가 "확인 필요 없음"이라 한 적 있음)
- 어려운 일 10이 한 것: 고르기 카드 3D 대기 동작(chars/idle.js), 도시 바꿔도 전체 화면 유지(틀 iframe, docs/decisions.md "도시 바꾸기")
- 하던 일: 1인칭(1P) 세로 화면에서 계기판이 시야를 가림. 사용자가 3번(눈 1.62m, 기울기 .12)을 골라 "보닛 번짐·3D 핸들 겹침·앞유리 위 틀" 세 가지를 고친 모습을 보기로 함. `tools/tests/fpv_patch.js`(index.html 문자열을 고쳐 찍기만 함, 파일은 안 바꿈)에 ② 세로 화면 3D 핸들 숨김 ③ 위 틀·기둥·백미러를 눈 높이만큼 올림은 됨(`docs/mockups/fpv_eye162_fix.png` 왼쪽 고치기 전, 오른쪽 후). ① 보닛 하얀 번짐은 안 풀림: specular를 0으로 해도 그대로. 차 몸체 재질은 MeshPhong(+vertexColors, 흰색) 5개와 MeshBasic+vertexColors 1개라 번짐은 꼭짓점 색에 구워졌거나 Basic 쪽으로 보임. 다음: 보닛 메시를 찾아 1인칭 동안 꼭짓점 색 밝은 부분을 어둡게 하거나 그 메시만 숨기기. 2번 고쳐도 안 되면 어려운 일 10에 넘김. 사용자에게는 고친 사진을 보여 주고 승인받은 뒤 index.html에 넣는다. 찍기: 저장소 맨 위에서 서버(8802) 켜고 `node tools/tests/fpv_shot.js`
- 새 신고(사용자, 아직 답 안 함): ① 걸을 때 1P를 켜도 시야가 안 바뀜. 원인: index.html `const fp=fpv()&&!onFoot&&...` 로 1인칭은 차 안에서만(걷기 1인칭은 원래 없음). 걷기 1인칭을 새로 만들지, 걸을 때 1P 버튼을 숨길지 사용자에게 번호로 물어야 함 ② 걷는 중 거리 싸움 때 잭 대사 "Glad I'm in the car."가 나옴(JLINES fight에 차 안 전제 줄이 섞임, 케이 fight도 확인). 걸을 때는 차 안 대사를 빼는 방법을 물어야 함
- 사용자 규칙 다시: 고치기 전에 해결 방법부터 번호로 제시(사용자가 "알아서 하지 말고 방법부터"라고 함, 2026-12-08)

## PO2 → PO3 인수인계 (2026-12-08)

- 캐릭터 고르기(KAY·JACK) → 플레이어 정보 → 도시 고르기, 잭 게임 연결(chars/jack), 잭 대사 259줄·목소리 sfx/jack(am_onyx) 완성. 결정은 docs/decisions.md "캐릭터 고르기" 줄, 대사 docs/JACK_LINES.md, 사진 docs/mockups/jack_ingame.jpg
- 배포: 브랜치 claude/po2-passenger-mission 커밋 60fbcf1c를 배포 세션에 요청(10:12), 사용자 "지금 배포"로 재요청(10:14 KST). 반영 확인(실제 주소에서 JACK 골라 출발)이 남음
- 사용자 몫: 통계에 char를 남기려면 구글 Apps Script에 새 tools/stats/Code.gs를 붙여 넣고 새 버전으로 재배포
- 나중 할 일(사용자 미정): 잭 서 있는 자세(팔 8cm)·미소는 게임에 안 들어감(케이 걷기 동작 공유). 직업 등 개인정보 항목 추가 예정(사용자 "나중에")
- 잭 3D를 맡았던 "어려운 일 9"는 사용자가 되돌리고 멈춤(PO2가 직접 연결함). "잭 도시 대사" 세션 일은 끝남

## 남은 할 일 (사용자가 아직 고르지 않은 것)

- 골프 다듬기(브랜치 `claude/golf-car`, 2026-12-04): 후미등(시안 15)과 앞모습(시안 17)은 승인됨. 시안 18(뒷유리 사다리꼴·굵은 뒤 기둥·뒤 범퍼)도 승인되어 배포 세션에 배포를 요청함(2026-12-04). 시안 6~13의 몸통 변경은 따로 승인 기록이 없고 배포하면 함께 나간다. 밤 화면·게임 거리 확인은 못 했다. 시안 찍기: `node tools/tests/golf_shot.js <폴더> golf http://127.0.0.1:8802/ 2`(앞·뒤·옆·먼 거리 7장), 승인 내용은 `docs/decisions.md`의 골프 줄
- (2026-12-04 공통 작업 세션) 로딩 화면 도시 사진·도시 카드 높이·네비 끄고 켜기 버튼(#b-nav, PC N키)·겹침 고침은 0.136~0.140에 모두 배포됨. 남은 것 없음
- 배고픔(HUNGRY) 시스템: 2026-12-04 사용자가 "나중에"로 미룸(기름만 먼저 함). 규칙: 배고프면 편의점 또는 사망, 돈 떨어지면 벌어야 함, 아주 천천히

- 잠실(2026-12-08): 큰 모서리 계단광장 배포 요청(확인 전), 다음 명소 5곳(몰·실내 놀이공원 돔·호텔·서울놀이마당·수변무대). 자세한 건 `docs/cities/jamsil.md` 맨 끝 "잠실3 → 잠실4"

- 서울: 넓히기 D안(강남역~신사·압구정, 한남대교·동호대교, 한강)과 엔진 메모리 줄이기는 0.117에 배포됨. 남은 것은 실제 휴대폰 확인(메모리·처음 불러오기가 가장 걱정), 간판 1.5배(시안 seoul_towers_signs.html ②), 남은 명소 모양, 먼 건물 회색/숨김 손보기. 자세한 건 `docs/cities/seoul.md` 맨 끝

- 엔진 하나로 합치기 계획 초안: `docs/ENGINE_PLAN.md`(2026-12-03, Dev 세션. 단계는 사용자가 고르면 진행)
- 여러 도시 구조(2026-12-03 사용자와 정함): 값은 0.32에서 city.js로 뺐다. 구조(타임스스퀘어 광장 `TSQ`, 센트럴 파크 `PARK`, 명소 목록과 특별한 건물 모양 `LANDMARKS`, 네비·길 찾기)는 맨해튼 전용으로 섞여 있고, 두 번째 도시를 정할 때 그 도시를 보고 공통 부분을 정해 나눈다(미리 나누면 틀이 안 맞아 다시 뜯게 되므로). 다른 도시 지도는 NYC Open Data가 없으니 OSM → 게임 지도 변환 도구를 새로 만들어야 한다(map.js를 만든 스크립트는 없음). 대사 `LINES`와 화물 이름 `CARGO`는 공통으로 엔진에 두었다

- 릴스 영상 끝 문구: 만드는 스크립트(tools/video/trailer30.js)는 "PLAY NOW"로 바꿨다(2026-12-03). 이미 만든 영상 파일은 그대로 "COMING SOON"이다. 다시 만들려면 스크립트를 지금 게임 구조(game/index.html 경로, 예전 주인공 모델 전제)에 맞게 고쳐야 한다
- 실제 휴대폰에서의 속도와 터치 조작감은 한 번도 확인하지 못했다. 실제 지도(0.14)는 예전보다 무거우므로 특히 확인이 필요하다
- 더 가볍게 할 여지: 건물 창문 표현 단순화(밤 풍경이 조금 밋밋해질 수 있음)
- 달리기 다리 움직임이 빨라진 속도와 맞는지 화면으로 확인하지 못했다

## MakeHuman 여주인공·복싱 릴스 (게임에는 넣지 않음)

- 기록이 길어 `docs/HANDOFF_KAY.md`로 옮겼다(2026-12-04). 케이 사진·릴스 작업을 할 때만 그 문서를 읽는다. 다른 작업 세션은 읽지 않아도 된다
- 남자 캐릭터 잭(2026-12-07~08 확정, 케이와 같은 방식. 게임에 넣을지는 정하지 않음): `tools/characters/makehuman/jack/README.md`
- 요약: 스크립트·모델은 `tools/characters/makehuman/`. 게임용 가벼운 모델은 `game/hero_game.json`(게임에 넣을지는 정하지 않음). 영상용 고해상도 모델은 `bash make_reel_hi.sh 출력폴더`. 영상은 사용자가 말할 때까지 만들지 않는다

## 확인 방법

- 배포 후에는 실제 주소를 직접 열어 확인한다. `tools/tests/live4.js`가 그 예다(버전 표기, 화면에 남은 한글, 벽에 부딪칠 때의 속도, 오류를 본다)
- 모든 도시 한 번에: `node tools/tests/cities_smoke.js [주소]`(기본 로컬 http://127.0.0.1:8802/, 저장소 맨 위에서 `python3 -m http.server 8802 --bind 127.0.0.1`). 도시 목록을 index.html에서 읽어 도시마다 오류·404·출발 뒤 차가 움직이는지·거리 이름을 보고, 하나라도 틀리면 FAIL(2026-12-03 Dev 세션). 배포 전후에 돌린다
- 새 도시 추가: `tools/city/README.md`(OSM 공통 도구 `fetch_osm.sh`·`build_osm_city.py` → `cities/<id>/map.js`·`tiles/`, 시작용 city.js). 도시 목록은 index.html `<!--CITY-LOAD-->` 안 `ALL` 한 곳(이것이 `window.CITY_LIST`가 되고 extras.js를 읽을지도 `extras:1`로 정함). 저장 칸은 도시마다 city.js `bestKey`·`resumeKey`(맨해튼 기본값 solmare-best·md-resume, 파리 paris-best·pd-resume, 서울 seoul-best·sd-resume)
- 작업 환경의 네트워크는 전부 허용 상태다. 막히면 환경 설정의 허용 목록을 본다
- 저장소에 올리는 명령이 자동 안전 검사에 막힌 적이 있다. 사용자에게 번호 선택지로 승인을 받은 뒤 올리면 통과했다

## 라이선스

- three.js: MIT License (`lib/THREE-LICENSE`)
- 지도: NYC Open Data(뉴욕시 공개 데이터). 시작 화면에 출처 표시가 있다

## 페이블36 인수인계 (2026-12-23 22시)
- 배포됨: 0.632 Room1009 케이 잠옷·가운 벌리기(cloth_open.js FOLD), 0.633 케이 자료실 옷 4벌 가슴 뚫림(body_fit + tools/room1009/mh_hide_bust.py). 둘 다 실제 주소에서 확인함
- 배포 전: 브랜치 `claude/dance-poke-fable36`(의상점검2 `claude/hopeful-gauss-yalt2i` afa5918 위, main 안 합침) — 댄스 춤 자세 살 뚫림(세리나 mh26, 미도리 teeset, 비치는 스타킹 mh138·mh294, 케이 turtleneck). 사용자가 배포 요청 여부를 아직 고르지 않음. 배포하려면 main 합친 뒤 dance_check, Room1009·카지노 한 번씩(dance.js를 같이 씀)
- 방법 세 가지(도구): 옷 무게를 살 무게로 `tools/outfit_skin_weights.py`, 살과 틈 벌리기 `tools/outfit_gap.py`, 몸에 붙는 바지류에서 dance.js SK의 "숨긴 허벅지 면 다시 그리기" 끄기 = 옷 파일 `noCover:true`
- 남은 것: dance.js skirt()가 치마 아닌 옷(스타킹·바지·윗옷 조각)에도 켜지는 뿌리 문제는 안 고침(옷별 noCover로 막음). 미도리 mh138 앞 발목 작은 흰 점 2개. 가운 벌리기 끝 장면 자락 안쪽 잔 톱니
- Room1009 케이 스타킹·속옷 자료실 옷(mh 26·27·138·140·294·295·338)은 12-17·18 치수 변경이 안 들어가 있음(가슴과 무관해 그대로 둠)
- (22시 24분 추가) 의상점검2가 같은 원인 사례를 더 넘김: 미도리 승무원복 kal_01·02·03 뒤, 엉덩이 밑 치마 위로 살이 줄처럼 비침(`&nocov`면 거의 없어짐, 메이 kal은 깨끗). 아직 안 고침. 치마라서 noCover로 통째로 끄면 밑단 톱니가 돌아올 수 있음 → 카지노 kay.js skirtW처럼 "허벅지 앞쪽 절반만 다시 그리기"나 skirt()/SK 뿌리 수정 쪽. 확인: `SCALE=3 PER=1 CLIP="100,330,190,170" node tools/dance_outfit_shot.js midori <앞이름> kal_01`
- 이 뒤 일은 새 세션 "페이블37"이 이어받음(이 세션은 대화가 20만 토큰을 넘어 멈춤)

## 페이블37 (2026-12-23 22시 45분)
- 어려운 일 받는 곳은 이제 **페이블37**(session_01CejgdBoz4GkJHt24harZ7M, CLAUDE.md 반영). 브랜치는 그대로 `claude/dance-poke-fable36`(main 안 합침, 배포 요청 전 — 사용자 답 기다림)
- 고침: ① dance.js `isTube`(밑단 테두리가 골반 아래·두 다리에 걸침·그 조각의 맨 아래) — skirt()는 통치마가 있을 때만 SK를 켜고, 골반 아래로 내려오는데 통이 아닌 조각(스타킹·속살)은 치마 무게로 안 바꿈(골반 위에서 끝나는 윗옷은 전처럼 바꿈) ② 촘촘한 몸(DENSE)은 허벅지 앞쪽 절반만 다시 그림(카지노 cov.fr와 같음) ③ 미도리 `outfits/kal.json` 치마 tube [0.5,0.3,0.4] ④ 메이 `outfits/teeset.json` cover:true(숨김 목록이 반바지 밑단보다 길어 다시 그리기가 필요 — 옷 파일 `cover`면 치마가 아니어도 켬)
- 옷별 noCover(미도리 teeset, 케이 turtleneck)는 그대로 둠(이제 없어도 꺼지지만 해가 없음)
- 확인 방법: `QS="&oldsk&covall" node tools/dance_outfit_shot.js <인물> <앞이름>`(예전 방식)과 QS 없이 찍어 비교. 자세가 실행마다 조금 달라 픽셀 비교는 안 되고 눈으로 봄. kay·ember·midori·mayparker·eugene 모든 옷 모양 전후 같음(바뀐 곳은 미도리 kal·메이 teeset뿐)
- 남은 것: 미도리 mh138 앞 발목 흰 점 2개(흰 구두 조각이 스타킹 위로 나옴, 안 고침). 케이·유진 승무원 치마 kal은 tube가 없어 춤출 때 바지처럼 두 다리로 갈라짐(살 뚫림은 없음). 배포 전 할 일: main 합치기 → dance_check → Room1009·카지노 한 번씩

## 카지노18 → 카지노19 (2026-12-27)

- 최근 한 일은 CHANGELOG "카지노18" 줄들. 마지막 배포 0.669(슬롯머신 소리)
- 사용자 결정(바꾸지 않기): 대기 중 딜러 춤은 어깨 털기 반·뒤돌아 골반춤 반, 딜러는 1인칭에서만 앉음, 딜러 대사는 머리 위 흰 글씨, 음성 절반(1점 차 대사만 늘), 케이 바니걸 뺌, 테이블에서 사람 1.2배. 미도리 몸·피부는 지금 그대로
- 배경음악: 20곡 무작위로 되돌림(0.647, 잡음은 사용자 말로 오래된 폰에서만). casino/sound.js는 페이블 담당이라 고치지 않는다
- 답 못 받은 질문: 손님·바텐더·케이도 말할 때 입을 움직일지 / 케이 대사도 흰 글씨로 할지 / 세리나가 손님일 때도 무표정으로 할지 / 3인칭 안내 글씨를 앉은 딜러 머리 위로 옮길지 / 딜러가 일어서고 앉을 때 발이 튀는 것을 고칠지
- 블랙잭 테이블에서 일부 인물이 옷 없이 나오는 것은 물었으나 고르지 않음 → 다시 묻지 말고 사용자가 말하면 한다

## 미진 팔 올린 자세: 배포 확인 전 글 (2026-12-29에 docs/HANDOFF.md에서 옮김, 최신은 docs/DanceHandoff.md)

- **② 미진 팔 올린 자세(배포 요청 보냄, 실제 주소 확인 남음)**: 미진6이 넘긴 일. 사용자 C 고름 → dance/dance.js `ACLC.mijin=[-30,.65,52]`(K.acl, hips.js·moves.js가 읽음). 브랜치 `claude/funny-cray-4y0w2f` 8752d2f(미진 172cm 몸 포함)를 시티배포6에 배포 요청함(2026-12-27, 사용자 "2"). 할 일: `git fetch origin main` 뒤 CHANGELOG로 반영 확인 → `node tools/dance_check.js https://cityarcade21.com/dance/` → 실제 주소에서 미진 두 팔 위 자세 확인. **확인 못 한 것**: 옷(티·레이스) 입은 팔 올린 자세 사진 — 어깨선이 깨지면 사용자에게 사실대로 말할 것. Room1009 쇄골 올림은 따로라 안 들어감. 자세한 기록 tools/characters/makehuman/mijin/README.md 맨 아래
