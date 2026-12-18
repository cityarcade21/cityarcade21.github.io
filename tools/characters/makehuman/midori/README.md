# 미도리 (새 인물, 2026-12-16 세션 "새인물 걸그룹카리나" 시작, 2026-12-16 어려운 일 25가 댄스·Room1009·카지노 손님으로 넣음)

## 지금 상태와 다음 할 일 (2026-12-17 00:50, 미도리2 → 미도리3 인수인계)
- **몸 비율 바꿈(2026-12-17 미도리9, 사용자 "왜이리 커보이나요"·"머리가 너무 작고 목이 너무 길다")**: 정강이 C(`tools/midori_shin.py`, 무릎 높이/키 .279, shinK), 목 −2cm·머리 +8% C(`tools/midori_headneck_apply.sh`, headK), 게임 키 배율 .969(162cm). 게임 파일 전부(몸·한 벌 모델 8·옷 30)에 넣음. **고화질본**은 `finish_hi.sh` 결과에 `midori_shin.py <그 base.json 사본> 0.279 <base.json>` → 출력된 dy로 `midori_neck.py -0.189 B B 5.9+dy 6.55+dy` → `PZ=<head 뼈 z> midori_head.py 1.08 B B 6.55+dy-0.189` (팔 길이 92%는 고화질에 아직 안 넣음)
- **미도리9 → 미도리10 인수인계(2026-12-17 11:40)**: 브랜치 claude/great-ptolemy-g0xtbd(main 합침, 미도리 몸은 어려운 일 28·29가 촘촘한 몸으로 바꾼 것).
  - 머리숱: 사용자 선택 **A 원래대로**(20% 줄임 되돌림). 게임 모델 6벌 hair idx를 6fc3ff2^ 것으로(커밋 e26ae299, main의 촘촘한 몸 파일 위에 다시 넣음). **배포 아직** — 사용자는 팔 고치기와 묶어 배포할지 답하지 않음. 어려운 일 세션이 midori 게임 파일을 다시 만들면 머리숱이 다시 20% 줄어들 수 있으니 합칠 때 hair idx 길이(원래 6888, 줄임 5724) 확인
  - **킥복싱 의상(사용자 "킥복싱의상준비" → 시안 A~D 중 D 선택)**: 흰 스포츠 브라 + 블랙 무에타이 반바지(빨간 허리띠·앞에 빨간 MIDORI) + 빨간 장갑 + 빨간 정강이 보호대. 자료실 3006·2800·95·1988을 촘촘한 몸에 맞춤 → `tools/midori_kbx.py`(머리말에 만드는 법) → `chars/midori/outfits/kbx.json`, `chars/kay/outfits/kbx_*`. **아직 게임 목록에 안 넣음, 사용자에게 사진 안 보냄**
  - 입혀 보기: 서버 8830 뒤 댄스 페이지에서 `dance('midori',{hands:'hip'},{id:'kbx',file:'midori_game.json',name:'kbx',fit:{id:'kbx',shape:'kbx',name:'kbx',en:'kbx',tex:{mh3006:'kbx_bra.jpg',mh2800:'kbx_shorts.png',mh95:'kbx_glove.jpg',mh1988:'kbx_shin.jpg'}}})`
  - 지금 상태(확인함): 얼굴·몸 정상, 브라·장갑·정강이 괜찮음, 뚫림 0%(fit_check). **남은 흠**: ① 반바지 앞 MIDORI 글자가 위쪽 반만 보임(앞면 정면 투영 UV, 반바지가 500면뿐 — 글자 높이 H*.20 자리 조정 또는 앞면 판정·면 나누기 필요) ② 허리띠에 원래 청바지 고리(검은 조각)가 남음 ③ 반바지가 핫팬츠 모양(시안은 허벅지 중간까지 오는 무에타이 반바지) ④ 브라 점 28,819개로 무거움(줄이기 필요) ⑤ 장갑은 손가락 나온 MMA 장갑(시안은 복싱 글러브)
  - 다음: 흠 고친 뒤 춤 4자세(hip·head·up·up2) 앞뒤 바둑판을 사용자에게 보내고 승인받으면 댄스 목록(dance_list.json)·Room1009 등에 넣을지 번호로 묻기
- **확정된 것**: 얼굴(생김새 B·화장 A·표정 B + 광대 5단계·볼살 B·관자놀이 C·입 C·머리통 C), 머리 = 커뮤니티 477 "Hairstyle Curly 2"(CC-BY, 안 넘김). 값·명령은 아래 '미도리2에서 정한 얼굴'과 '머리' 항목
- **처음부터 다시 만들기**(새 작업 환경, 약 3분): `pip install scipy` → `bash make_face.sh <작업> comm/h492 settings/face2_b.json`(EXPR은 make_hair.sh 기본값과 같게 주거나 생략해도 됨. 몸·얼굴 바탕과 재료를 만듦) → `bash make_hair.sh <작업> <작업>/o comm/h477 settings/face2_b.json` → 확정 모델 `<작업>/o/face/base.json`
- **지금 하던 일**: 사용자 "키가 너무 큰 거 같은데?" → 재 보니 키는 케이의 95%(케이 16.44, 미도리 15.6 단위)로 163cm에 맞지만 **다리 비율이 김**(골반~바닥/키 = 미도리 0.586, 케이 0.552). 그래서 다리 길이만 줄인 후보 `settings/leg_a~d.json`(A 위·아래다리 길이 +0.25/+0.2, B +0.1/+0.1, C 0/0, D 줄임 0.2/0.2. 지금 값은 +0.4/+0.35)을 만들었고, **전신 사진(정면·비스듬히·옆·뒤)으로 A~D를 보여 줄 차례**. 만들기: 후보마다 `bash make_face.sh <작업>/k comm/h492 settings/leg_k.json` → `bash make_hair.sh <작업>/k <작업>/k/o comm/h477 settings/leg_k.json`, 전신 사진 `cd ../gallery; VW=540 VH=1080 MHDIR=<작업>/k/o/face MODEL=base.json python3 run.py ../jack/stand_shots.json <접두어>`(_0001~_0004가 정면·30도·옆·뒤). 키(cm)도 같이 알려 줄 것(케이 16.44 단위 기준 비례)
- **안어색 개선(2026-12-17 01:07, 미도리3)**: 사용자 "안어색개선". 다리만 줄이면 키가 154~161cm로 줄어서, 키 값(height)을 올려 **모두 163cm로 맞춘 후보** `settings/fix_a~d.json`(다리 비율 A .571 / B .558 / C .546 / D .530, 케이 .552. height 값을 올리면 다리 비율도 같이 줄어듦)을 만듦. 만들기: `python3 settings/mkset.py <a~d> <height> fix_k`(A .210, B .243, C .268, D .304. 살 값은 환경값 MAXW·WAIST·AF·LF·ARMC·THIGH·CALF·BUTT)
  - 같이 고친 것: 살 조금 붙임(averagemuscle-maxweight .25, 허리 줄임 .9→.6, 팔·다리 지방 줄임 낮춤, 허벅지 .3, 엉덩이 .35→.25) / 가슴 벌어짐 → make_hair.sh 결과에 `pixie/gather.py … .2` 한 번 더 + `bust_lift.py <in> <out> .12`(살짝 올림) / 머리 흰 번쩍임 → `hair_flip.py <폴더> <출력>`(머리 안쪽을 보는 가닥 면의 감는 방향만 뒤집음)
  - 해 보고 버린 것: mound.py(옷 없는 몸에 쓰면 꼭지 그림이 늘어나 구겨짐), sweep_hair.py 0도로 법선만 고르게(머리 전체가 회색으로 번들거림)
  - 남은 흠: 옆에서 엉덩이 위가 조금 꺾여 보임, 옆에서는 머리(477)가 얼굴을 다 가림, 뒤통수 아래 네모난 판. 사진은 스크래치에만(맨몸). **사용자 선택 대기: 다리 A~D**
- **몸 확정(2026-12-17, 사용자 "2, 162cm로")**: 다리 B + 키 162cm = `settings/fix_b162.json`(height .229, 잰 키 162.0cm, 다리 비율 .561). 확정 모델 만들기: `bash make_face.sh <작업> comm/h492 settings/fix_b162.json` → `bash make_hair.sh <작업> <작업>/o comm/h477 settings/fix_b162.json` → `python3 -I ../pixie/gather.py <작업>/o/face/base.json <같은 곳> .2` → `python3 bust_lift.py <같은 곳> <같은 곳> .12` → `python3 hair_flip.py <작업>/o/face <작업>/o/fin` = **확정 모델 `<작업>/o/fin/base.json`**(재료 받기 포함 약 3분, scipy 필요)
- **게임 넣기 요청(2026-12-17 사용자)**: 댄스게임·Room1009에 넣고, 카지노에는 손님으로만. 반영 후 배포. **미도리 세션이 직접 함(2026-12-17 사용자: Fable에 맡긴 것 삭제)**. 옷은 케이 옷을 같이 씀. **댄스게임에서는 케이 의상 전부를 미도리도 입음(2026-12-17 사용자)**
- **기본 옷(2026-12-17 사용자 "4개다")**: 추천 보기 4가지를 모두 미도리 기본 옷으로 = turtleneck_01(블랙 목폴라+진청 스키니진+금 십자가), suit_01(블랙 정장 재킷+흰 셔츠+블랙 미니스커트), officer_02(차콜 블랙 장교 군복), 블랙 크롭티+스키니진(케이 의상 12의 croptee, room1009/outfits/list.json에는 아직 포장 안 됨).
- **미도리3 → 미도리4 인수인계(2026-12-17 01:20)**: 미도리4 할 일: 아래 '그다음'의 남은 다듬기(머리 뒤통수 아래 네모난 판, 옆에서 엉덩이 위 꺾임, 옆에서 머리가 얼굴을 다 가림 — 머리는 넘기지 않기로 정했으니 다른 방법 후보로), 사용자 요청이 오면 그대로. 몸 살 붙이기·가슴 모으기는 안어색 개선에서 끝남(fix_b162). 맨몸 사진은 스크래치에서 파일로만
- **미도리4 다듬기(2026-12-17 01:30, 사용자 "전부 다 하기")**: ① 뒤통수 판 = 머리 가닥 덩어리 63번(hair_flip.py 결과 기준, x -0.7~0.2·z -1.1~0.2)이 밝게 비쳐 둥근 자국+네모를 만듦 → 빼면 사라짐(`hair_face.py`의 마지막 인자 63). 두피 살색·모자판(41)은 원인 아님 ② 엉덩이 위 꺾임 `hip_smooth.py <폴더> <출력> <횟수> <세기> 1.95` 후보 A 60 .5 / B 150 .6 / C 300 .7 / D 600 .8 ③ 옆에서 얼굴 가림(넘기지 않음) `hair_face.py <폴더> <출력> Z0 s sx 63` 후보 A 1.0 .3 1 / B 0.8 .25 1 / C 0.6 .2 1 / D 0.6 .2 .88(옆 부피 줄임). 사진은 스크래치에만. **사용자 선택 대기: 엉덩이 A~D, 옆머리 A~D**
- **사용자 선택(2026-12-17 01:35)**: 엉덩이 C(`hip_smooth.py … 300 .7 1.95`), 옆머리 '지금 상태'(hair_face.py 누름 없이 가닥 63만 빼기: `hair_face.py <폴더> <출력> 99 1 1 63`). 새 요청 "머리가 뒤로 길쭉한데 뒤통수를 깎아서 덜 길쭉하게" → `hair_back.py <폴더> <출력> s` 후보 A .75 / B .55 / C .4 / D .25(뒤통수 뒤 머리 부피를 누름, 목 아래 끝은 그대로) → **사용자 선택 C(.4)**
- **확정 모델 새 순서(2026-12-17 01:37, 미도리4)**: 위 '몸 확정' 순서로 `<작업>/o/fin` 만든 뒤 → `python3 hip_smooth.py <작업>/o/fin <작업>/h1 300 .7 1.95` → `python3 hair_face.py <작업>/h1 <작업>/h2 99 1 1 63` → `python3 hair_back.py <작업>/h2 <작업>/fin2 .4` = **확정 모델 `<작업>/fin2/base.json`**. 게임 모델은 이 모델로 뽑음
- **미도리7 가슴 60%(2026-12-17 03:30, 사용자 선택)**: 가슴 스킬로 고친 기록은 대화에서 못 찾음(미도리6 확인). 사용자 "A랑 B 사이" → 원복(맨 처음, gather 없음)과 '모으기·올림'(gather .2 두 번 + bust_lift .12) 사이 **65%**(처음 60%로 했다가 사용자 "65"). make_face.sh·make_hair.sh에서 gather 줄을 뺐고, 확정 모델은 `fin2` 뒤 `python3 bust_mix.py model <작업>/fin2 <작업>/b65 0.65` = `<작업>/b65/base.json`(위 '몸 확정'의 gather·bust_lift 줄은 이제 하지 않음). 게임 모델·옷 32벌은 `bust_mix.py game <fin2/base.json> <b65/full.json> <지금 비율> 0.65 chars/midori/*_game.json chars/midori/outfits/*.json`으로 그 자리에서 옮김(다시 돌리면 두 번 옮겨지니 주의)
- **고화질에도 같은 다듬기(2026-12-17 미도리7, 사용자 "고화질에도 반영돼야")**: `bash finish_hi.sh <작업>/b65 <작업>/hi` = 목 +0.3·눈썹 안쪽 +0.08·아랫입술 60%·턱 0.13·아이라인 B(lashes.png)를 넣은 **고화질 확정 모델 `<작업>/hi/base.json`**. 맨몸·얼굴 사진은 이 모델로 찍음(b65·fin2로 찍으면 얼굴 다듬기가 빠져 보임)
- **미도리8 → 미도리9 인수인계(2026-12-17 08:50)**: 브랜치 claude/great-ptolemy-g0xtbd.
  - 배포됨 0.477: 기본 옷 = 승무원 유니폼(kal, 색 3가지 무작위. 댄스 고르기·춤 처음 옷 = pickFit, Room1009 `chars/midori/kal_game.json` + MDRKAL, 카지노 kay.js), 댄스 미도리 입 벌린 표정 전부 뺌(XP.midori), 댄스용 뼈(midori_bones.py)
  - 배포 요청만 보냄(확인 전, 커밋 89ecc7e): 머리숱 20% 줄임(`tools/midori_hair_thin.py <in> <out> .2 1`, 게임 모델 6벌. 어려운 일 25의 옷 깨짐 고침 5cf71f2도 같이). 배포 끝나면 실제 주소에서 미도리 머리·얼굴 확인(눈썹 C 0.476 얼굴 확인도 아직 못 함 — 댄스 시험 화면은 처음에 뒷모습)
  - 팔 전·후 사진(댄스 4자세 head/hip/up/up2, 스크래치)을 보냄. 사용자 판단 기다림. 찍는 법: `chars/midori/_cand/before.json`(6cc34de 뼈) / `after.json` 만들고 댄스 페이지에서 `dance('midori',{hands:h,…},{id,file:'_cand/x.json',fit:GIRLS.midori.fits.find(o=>o.id==='kal_02').fit})` 후 `frame(40)`으로 시각 밟기. `chars/midori/_cand/`는 .git/info/exclude에 넣어야 함
  - 한글 글자를 사진에 쓸 글꼴: `/usr/share/fonts/opentype/unifont/unifont.otf`(다른 글꼴은 한글이 네모로 나옴)
- **미도리7 → 미도리8 인수인계(2026-12-17 03:41)**: 브랜치 claude/great-ptolemy-g0xtbd.
  - 배포됨: 0.475(가슴 65%·댄스 카메라 near 4). 배포 요청만 보냄(확인 전): 눈썹 C(커밋 6cc34de) → 실제 주소에서 얼굴 확인할 것
  - **팔 문제(사용자 "왜 미도리만 팔이 저러냐", 두 팔 위로 등에서 팔이 깨짐)**: 원인 = 미도리 뼈가 케이 뼈와 숫자까지 똑같음(make_base_p.sh가 케이 뼈를 붙임, 머리만 +0.3). 몸 살에서 잰 관절이 케이보다 어깨·팔꿈치·손목 0.26~0.33 낮고 무릎·발목 0.19~0.37 높음. `tools/midori_bones.py <기준 몸> 파일…`(케이 뼈 + 미도리·케이 잰 관절 차이)로 **chars/midori/midori_game.json(댄스용)만** 고쳐 둠(커밋, 배포 안 함). 비교 사진(스크래치)에서 조금 나아졌지만 사용자 확인 전. 남은 일: ① 사용자에게 보여 주고 충분한지 확인(안 되면 팔 살 무게·자세 쪽, 2번 고쳐도 안 되면 Fable) ② 좋으면 같은 기준(고치기 전 midori_game.json = git 6cc34de)으로 brasuit/suit/officer/turtleneck/under_game.json에도 돌리고 Room1009·카지노 화면 확인 ③ 배포. 다시 돌리면 안 되는 것 아님(케이 뼈에서 새로 계산하므로 여러 번 돌려도 같음)
  - 표정: 사용자 C 확정(눈썹 안쪽 -0.06) 끝. 미소 도구 tools/midori_smile.py는 시안용(미적용)
- **얼굴 눈썹 C(2026-12-17 03:34 미도리7, 사용자 "풀 죽은 표정 → 화난 기운 섞기", C 확정)**: 눈썹 안쪽 내림 `midori_face_soft.py 0 0 -0.06` — 게임 파일(눈썹 든 *_game.json 6개)에 넣었고 finish_hi.sh에도 넣음(고화질 = 게임과 같은 얼굴). 게임은 실행 때 BROW .02 올림이 더해지고, 고화질은 finish_hi.sh에서 같은 .02를 넣음
- **미도리6 → 미도리7 인수인계(2026-12-17 03:10)**: 브랜치 claude/great-ptolemy-g0xtbd, 커밋 아래 HEAD.
  - 끝난 것: ① main(0.473, 어려운 일 25의 임시 미도리)과 합쳐 0.474로 배포됨(미도리5 확정본) ② 휴대폰 옷 구멍·얼굴 까만 조각 = 댄스 카메라 가까운 경계 .1→4(`dance/index.html` 151줄, 커밋 b869c3f, **배포 요청 아직 안 함**). 컴퓨터에서는 안 보이고 휴대폰 낮은 깊이 정밀도에서만 생김 — cam.near를 1/256로 줄여 흉내 내면 재현됨. Room1009(near .1, 거리 약 4.7)는 확인 안 함
  - 가슴: 사용자 "가슴스킬로 수정했었는데 어디 갔지? 찾아줘". 저장소 커밋에는 미도리 가슴을 bust-shape 스킬로 고친 기록 없음 — 있는 것은 0965850의 gather .2(make_face.sh·make_hair.sh에 한 번씩) + `bust_lift.py .12`뿐이고 이것이 지금 몸(A). 미도리1~5·어려운 일 25 세션 대화 기록에서 찾는 중(미도리6이 찾아서 결과를 미도리7에 보냄). **사용자 지시: 못 찾으면 맨 처음 가슴으로 되돌림** = make_face.sh·make_hair.sh의 gather .2 두 줄과 bust_lift를 빼고 확정 모델 순서(위 '몸 확정'·'확정 모델 새 순서' → 아래 '순서')를 다시 돌린 뒤 옷 전부 다시 맞춤
  - 시안(맨몸, 스크래치만): A 지금 / B gather .18(0.5 1.0) / C gather .28 / D mound(RXI .8 RXO .7 H .55 YC .1 RYU .8 RYD .55) / E under_game.json. 게임 모델(낮은 면 수)에 gather하면 가운데 세로 줄이 생김 → 바꾸려면 원본(fin2 전)에서 해야 함. 찍는 법: 댄스 페이지에서 `dance('midori',{hands:'hip',…},{id:'n',file:'_cand/x.json'})` 후 옷 없이 찍음(`chars/midori/_cand/`는 .git/info/exclude)
- **미도리5 → 미도리6 인수인계(2026-12-17 02:45)**: 브랜치 claude/great-ptolemy-g0xtbd. 모두 배포 전.
  - 끝난 것: ① 기본 옷 = brasuit_02(검정 열린 재킷+더스티 로즈 브라+검정 슬랙스, 사용자 사진). `tools/midori_onepiece.py`에 brasuit 추가 → `chars/midori/brasuit_game.json`. Room1009 기본은 이 옷만, 목폴라·정장·장교복은 `?fit=`로만 ② Room1009 케이·베스·세리나·미도리 25%씩 ③ 카지노 손님(CAST_IDS midori + GUEST_ONLY, SPECIAL MIDORI 대사, casino/kay.js ONE에 midori → brasuit_game.json, 목소리 casino/voice/midori 48개, casino_special.py VX·MIXT·SAYAS. `?special=midori`로 확인함, 표정 바뀜은 없음) ④ 목 +3.2cm(`tools/midori_neck.py 0.3`을 midori_game.json·outfits/*.json 전부에. 다시 하면 두 번 늘어나니 주의) ⑤ 얼굴: 눈썹 안쪽 +8mm(`midori_face_soft.py 0 0 0.08`), 아랫입술 60%(`midori_lip_thin.py 0.6`), 턱 −14mm(`midori_chin.py 0.13`) — midori_game.json에 이미 넣음 ⑥ 아이라인: 굵은 띠는 속눈썹 조각 그림이 jpg(투명값 없음)라 검은 바탕이 보인 것 → 사용자 선택 B: `chars/midori/lashes.png`(색 ×0.45, 투명값 = 밝기, lashes.jpg 삭제). textures_game.py로 다시 뽑으면 lashes.jpg로 돌아가니 다시 만들 것
  - 순서(맨 처음부터 다시 만들 때): fin2 → decimate → textures_game → midori_neck 0.3 → face_soft 0 0 0.08 → lip_thin 0.6 → chin 0.13 → lashes.png → `fit_other.py midori <모양…>`·`ROOM=1 fit_other.py midori turtleneck suit officer brasuit` → midori_neck 0.3을 outfits에도(fit_other가 늘인 몸으로 맞췄으면 생략) → midori_onepiece.py
  - 남은 것: ① Room1009·카지노·댄스(`dance/?t=2.4&c=midori`)에서 새 얼굴·목·속눈썹 화면 확인(아직 게임 화면으로 안 봄. 얼굴 확대 촬영은 스크래치의 간단한 three 페이지로만 봄) ② CA배포 세션(session_01CejgdBMB12DMDaFzW4JBMx)에 배포 요청(보내기 직전 main 합치고 합친 커밋 번호) → 실제 주소 확인
  - 목소리 도구: kokoro venv·모델은 스크래치에만(새 세션은 casino_special.py 머리말대로). 발음 검사는 faster-whisper(av 버전 문제로 ffmpeg로 풀어 numpy로 넘김)
- **미도리4 → 미도리5 인수인계(2026-12-17 02:10)**: 게임 넣기는 미도리 세션이 직접 함(Fable 담당 삭제, Fable에 멈추라고 알림).
  - 끝난 것: ① 게임 모델 `chars/midori/midori_game.json`(fin2에서 `decimate.py`(HEADY 6.5, body 5600·hair 2200) → `textures_game.py`) ② 댄스게임: 고르기 4명, 케이 댄스 의상 23종을 `tools/fit_other.py midori <모양…>`로 `chars/midori/outfits/<모양>.json`(옷 그림은 dance.js가 케이 폴더에서 읽음, 기본 티는 teeset), 시험 `dance/?t=2.4&c=midori&fit=<옷 id>` ③ Room1009 한 벌 모델 `tools/midori_onepiece.py` → `chars/midori/{turtleneck,suit,officer}_game.json`(`ROOM=1 fit_other.py midori turtleneck suit officer`로 r_<모양>.json 먼저), room1009/index.html에 미도리(케이 40·베스 24·세리나 16·미도리 20%, `?char=midori&fit=turtleneck|msuit|officer`, 변수 MDR), 대사 36줄 `tools/voice/midori_lines.py` → `sfx/midori/`(목소리 af_jessica .9, 2026-12-19 사용자 선택 M — 확인은 midori_lines.py)
  - 남은 것: Room1009 문 열고 실제로 미도리가 서는지 화면 확인(VISIT→문 두 번 두드림) / 카지노 손님(CAST_IDS에 midori, 바텐더 무작위 풀에서 빼기, SPECIAL 항목 L 대사, casino/kay.js model()에 midori 한 벌 모델 3벌 무작위, tools/voice/casino_special.py VX에 midori=('jf_alpha',.9,'en-us')로 casino/voice/midori/ 생성, `?special=midori`로 확인) / 크롭티(croptee)는 Room1009 옷 목록에 아직 포장 안 돼 기본 옷에서 빠짐 / 댄스 남은 흠: 기본 티 뒤허리 작은 틈, 일부 바지 허벅지 뒤 살 비침, 춤 표정 없음 / Room1009 확률(20%)은 사용자에게 아직 안 물음 / 배포 요청(CA배포 세션)
  - 목소리 도구: kokoro-onnx venv + 모델은 스크래치에만 있음(새 세션은 casino_special.py 머리말대로 다시 받기)
- **그다음**: 몸 살 붙이기 후보(maxweight 크게, waist-circ-decr·fat-decr 작게. 미도리2가 만들다 멈춘 값: 살 조금~많이 = maxweight .15/.30/.45/.60, 허리 줄임 .70/.50/.30/.15), 가슴 '작은 가슴 모양'(bust-shape 스킬), 머리 다듬기(뒤통수 아래 네모난 판 비침, 어깨 앞 회색 번들거림), 케이 옷 공유·기본 옷
- **사용자에게 보여 주는 방식(이번 세션에서 받은 요청)**: 휴대폰에서 보기 쉽게 — 가로로 넓은 사진 대신 세로 사진, 한 줄 2~3칸. 후보가 많으면 한 파일 HTML(3칸 바둑판, 번호·이름을 **사진 아래**에. 위에 적었더니 확대했을 때 아래 칸 번호로 잘못 읽힘). 단계 조절은 "10단계로" 같은 요청이 올 수 있음. 손가락으로 돌려 보는 3D 페이지(three r128·모델·그림을 한 파일에 넣음)도 보냈었음 — 만드는 스크립트는 스크래치에만 있었음(필요하면 다시 작성: 팔은 위팔뼈 둘레로 36도 내려 굽고, 한 손가락 돌리기·두 손가락 확대)
- 맨몸이 보이는 사진·페이지는 저장소에 넣지 않고 스크래치에서 파일로만 보냄. 파일 이름에 한국 시간

## 게임 모델 (2026-12-16 어려운 일 25)
- 확정 모델(스크래치 `<작업>/o/fin/base.json`) → 줄이기: `cd <작업>/o/fin && HEADY=6.3 COVERS= NORMAL_MESHES=body TARGET='{"body":5800,"eyes":200,"brows":120,"lashes":200,"hair":2600}' python3 ../../decimate.py base.json g_tmp.json && LIPS=0 SHARP=0 python3 ../../textures_game.py g_tmp.json <작업>/o/g` = 온전한 몸 게임 모델(맨몸, **저장소에 넣지 않음**)
- 저장소 바탕 `chars/midori/under_game.json`: 저장소 뿌리에서 `export UVFULL=<작업>/o/fin/base.json FULL=<같은 것>` 후 ① `BASE=<작업>/o/g/hero_game.json LIST=_tmp.json python3 tools/fit_other.py midori bikiniwide 23` → 두 결과를 옮겨 두고 `python3 under_game.py cut <작업>/o/g/hero_game.json <bikiniwide.json> <mh23.json> <stage1.json>` ② bktop+mh23을 합친 임시 옷 `chars/kay/outfits/_mbase.json`을 만들어 `BASE=<stage1> python3 tools/fit_other.py midori _mbase` → `python3 under_game.py add <stage1> chars/midori/outfits/_mbase.json chars/midori/under_game.json`(임시 파일은 지움) ③ 그림 body.jpg·brows·eyes·hair·lashes는 `<작업>/o/g`에서, bikiniwide_01.jpg·mh23.jpg는 케이 옷에서 ④ `UNITS=all python3 -I tools/characters/makehuman/expr_game.py chars/midori/under_game.json` → `node tools/characters/makehuman/expr_seal.js midori chars/midori/under_game.json`(서버 8811, 한 번만)
- 케이 옷 전체: `UVFULL=… FULL=… LIST=dance_list.json python3 tools/fit_other.py midori hoodie cocktail turtleneck officer longtee bunny kal brasuit bikiniwide 2762 1239 3239 23 26 27 132 133 138 140 246 294 295 338 674 3440 3453` 뒤 dance_list.json에 en 이름(댄스 FITNAME)·mh3440·mh3453 secret 표시(비밀 의상 규칙, 베스·세리나와 같음). fit_other.py의 midori 줄: 같은 UV 자리로 옮김(UVFULL), 메울 살은 바탕 몸 UV에 없는 자리만
- 한 벌 모델: `python3 tools/characters/makehuman/midori/bake_fit.py turtleneck_01 turtleneck_game.json 1`(마지막 숫자 = 구두 색 번호). 카드 사진 `PORT=8811 node tools/characters/card_photo.js midori <png>` → img/chars/midori.webp
- 대사·목소리: docs/MIDORI_LINES.md → `tools/voice/midori_lines.py`(VOICE 환경값), 카지노는 casino/index.html SPECIAL midori → `tools/voice/casino_special.py … casino/voice midori`

## 사용자가 정한 설정
- 이름 **미도리**. 25세, 키 163cm, 49kg. 후쿠오카 출신, 어머니 일본인·아버지 이탈리아인 혼혈. 직업 패션 디자이너
- 처음 요청 "걸그룹 카리나"는 실제 인물을 닮게 하지 않고 새 인물로 만듦. 콘셉트는 C "레드 카리스마"(빨간 가죽 재킷·검정 가죽 바지·앵클부츠)를 골랐었음
- 얼굴: 고양이상인데 동그란 눈, 갸름하고 작은 얼굴, 색조 화장, 검정 긴 생머리. 케이 얼굴과 완전히 달라야 함(사용자: "이건 그냥 케이")
- 몸: 상체는 마르고 하체 근육형. 킥복싱 10년, 필라테스, 스쿼트로 다진 탄탄한 허벅지·엉덩이, 날씬한 허리, 팔다리 길게. 사용자: "키가 그렇게 크지 않고 그렇게 마른 몸이 아님"
- 가슴: 부피는 작지만 모으고 면적은 넓게(bust-shape 스킬의 '작은 가슴 모양', mound.py/dome.py). **아직 안 함**
- 옷: 케이 옷 전체를 같이 쓰고 어울리지 않는 것은 나중에 뺌(사용자 지시). 기본 옷은 사용자가 아직 안 고름(추천: turtleneck_01 블랙 크롭 니트+스키니진)

## 확정된 얼굴 (`bash make_face.sh <작업폴더>`, 약 2분 + 재료 370MB)
- 케이 얼굴에 차이를 얹는 방식(face_morph)은 "그냥 케이"라 버림. MakeHuman에서 처음부터 조립(make_base_p.sh 전체, ONLYF 없이)
- `settings/face_b_round.json` = 얼굴 A(혼혈 반반 asian .5 / caucasian .5) + "조금 둥글게"(B) 값. 사진 `docs/mockups/midori_face_round4.jpg`에서 B
- 그 위에 `face_narrow_dy.py … 0.55 0.7`(눈코입 그대로 옆선만 좁힘, D "아주 많이 갸름하게"). 사진 `docs/mockups/midori_face_slim4.jpg`에서 D
  - face_narrow_dy.py는 princess/face_narrow.py에 `DY`(높이 차) 하나 더한 것. 미도리 눈 높이가 케이보다 0.631 낮음
- 눈동자 진한 갈색, 눈썹 짙게, 머리 검정(make_face.sh 안에서 그림 칠함)
- `makeup_k.py`: 색조 화장(버건디 눈두덩·고양이 아이라인·볼 홍조·빨간 입술, 속눈썹 메시로 눈꺼풀 선을 찾음) + 머리카락 밑 두피를 머리색으로
- 가슴은 임시로 `pixie/gather.py … 0.2`만 함

## 머리 (진행 중)
- 44가지를 모두 찍어 보냄(사진은 맨몸이라 저장소에 안 넣음. 목록: 1 long01(지금), 2 MakeHuman 커뮤니티 482, 3 492 "Hairstyle Long2"(CC-BY punkduck), 4 2893 … 44 short04)
- **사용자 선택: 3번(492)으로, 얼굴을 가리지 않게 가운데 가르마로 양옆으로 내림.** `bash make_face.sh <작업> comm/h492`로 그 머리를 씌울 수 있음
- `part_hair.py`(앞머리를 얼굴 옆으로 밀고 얼굴 앞 삼각형 지우기)를 해 봤지만 **아직 앞머리가 눈을 가림**: 머리 z가 1.93까지(눈 1.19보다 훨씬 앞) 나와 있고, 앞머리 덩어리 점이 대부분 이마선 위(y > 눈+0.9)에 있어 지우기 조건에 안 걸림. 다음 할 일: 앞머리 점을 위쪽까지 포함해 머리 뼈 둘레로 뒤·옆으로 돌려 넘기기(가르마 x=0 기준 양쪽으로), 끝이 하얗게 보이는 것(그림 끝 투명 부분 색)은 make_face.sh 방식으로 고침
- **미도리2(2026-12-16)**: `sweep_hair.py <폴더> <출력> [세기(도)]`를 새로 만듦(part_hair.py 대신). 앞머리 점을 머리 세로축 둘레로 돌려 옆으로 넘기고(이마선 위는 그대로 두어 가르마), 얼굴 폭 바깥 가닥은 안 건드림, 턱 아래는 목 바로 앞만. 법선을 머리 바깥 방향으로 고르게 넣어 번쩍이는 흰 줄을 없앰(그림은 이미 검정이라 흰 끝의 원인은 그림이 아니라 가닥 판마다 다른 법선이었음). 후보 A 45도 / B 60도 / C 75도 / D 90도 중 **사용자 선택 A(45도)** → `python3 sweep_hair.py <작업>/final <작업>/hair 45`가 확정 머리. make_face.sh는 scipy가 필요(`pip install scipy`)
- **머리 다시 고르는 중(2026-12-17)**: 사용자 요청으로 ① 긴 생머리 10종 A~J(A long01, B 482, C 1471, D 1811, E 1812, F 1859, G 1862, H 2816, I 2893, J 2810) ② 나머지 머리 89가지를 휴대폰용 한 파일 페이지(3칸 바둑판, 번호 1~89)로 보냄. 번호↔머리는 `hair_numbers.json`([번호, 이름, 폴더, 라이선스]). 머리만 바꿔 씌우기: `bash make_hair.sh <make_face.sh 돌린 작업폴더> <출력> comm/h<번호>`(약 20초). **사용자 선택(2026-12-17): 25번 = 커뮤니티 477 "Hairstyle Curly 2"(CC-BY, 출처 표기 필요)**. 옆머리가 얼굴 앞을 가려 `SWEEP=30|50|70|90 bash make_hair.sh <작업> <출력> comm/h477` 후보 A~D를 보냈으나 **사용자 선택: 안 넘김**(넘기면 얼굴 옆 웨이브가 펴지고 이마 가운데 뾰족한 선이 없어짐, 뒤통수 아래 네모난 판 비침은 아직 안 고침). 재료가 깨져 못 만든 것 11가지: 72, 126, 1863, 2001, 2173, 2174, 2177, 2895, 2919, 3659, 3729. 사용자 선택 기다림
- 492는 CC-BY라 쓰면 출처(punkduck) 표기가 필요

## 미도리2에서 정한 얼굴 (2026-12-16, 사용자 선택 "2 1 2")
- 다시 만들기: `SWEEP=45 EXPR='{"mouth-corner-puller":0.5,"eye-left-slit":0.15,"eye-right-slit":0.15}' bash make_face.sh <작업> comm/h492 settings/face2_b.json` → `<작업>/final`
- 생김새 **B 부드럽게**(`settings/face2_b.json`: 눈 조금 크게, 코 작게, 입꼬리 살짝 올림. 바꾼 값은 파일의 `_`에 있음). 후보 C 고양이상(`face2_c`)·D 인형(`face2_d`, 한쪽 눈에 검은 얼룩이 생김)은 안 고름
- 화장 **A 그대로**(버건디 눈·빨간 입술). 다른 색 후보는 makeup_k.py 환경값(LIDC·LIPC·BLUSHC·…K)으로 만들었었음
- 기본 표정 **B 살짝 미소**: `expr_bake.py`가 make_base_p.sh의 `FHOOK` 자리(f.json, 표정 morph가 아직 있을 때)에서 얼굴 점에 구워 넣음. 게임 모델(final)에는 표정 morph가 없음. 입 벌린 표정은 이가 안 보임(final에 이 조각이 없음)
- **얼굴 다듬기(사용자 선택, 2026-12-16~17)**: make_face.sh 결과(`<작업>/final`)에 `FILL=0.06 TEMPLE=0.15 MOUTH=0.24 HEADV=0.10 python3 cheek_slim.py <작업>/final <작업>/face 5` → `<작업>/face`가 확정 얼굴. 광대 갸름하게 5단계(10단계 중 E, 1단계=광대 폭 3%), 볼살 채우기 B, 관자놀이·양 눈 옆 들이기 C, 입 작게 C, 머리통 위아래 짧게 C(10%). MakeHuman 값 `cheek-bones-decr`는 2.0까지 올려도 광대 폭이 거의 안 바뀌어(갸름하게 단계가 옆선을 다시 맞춤) 점을 직접 옮기는 cheek_slim.py를 만듦
- make_face.sh 순서가 바뀜: 갸름하게(n) → 머리 넘기기(SWEEP) → 화장. 화장을 머리 넘긴 뒤에 해야 이마에 두피 색이 안 남음. `HAIRLINE=0.58`(SWEEP이 있으면 저절로)은 이마 머리선을 머리색으로 둥글게 칠해 가닥 판 계단을 가림
- sweep_hair.py: SMOOTH(넘긴 가닥 매끄럽게 3번), NJIT(가닥마다 법선을 조금 달리해 윤기가 결 따라 나뉨, 0.12)
- 체중 값은 실제로 먹힘(averageweight 0.6→0.3 + averagemuscle-maxweight 0.4면 허리 폭 +3.6%). 효과가 작을 뿐이라 살을 붙이려면 maxweight를 크게, waist-circ-decr·fat-decr를 작게. 몸 후보는 만들다 사용자 "일단 얼굴부터"로 멈춤
- 휴대폰에서 돌려 보는 3D 페이지를 스크래치에서 파일로 보냄(맨몸이라 저장소에 안 넣음. 한 파일에 three r128·모델·그림을 넣고 팔만 36도 내려 구운 것). 케이도 같은 방식으로 보냄(room1009/outfits/base.json에서 슬리퍼 뺌)

## 몸 (보류, 사용자: "일단 얼굴부터")
- `settings/body_a~d.json`은 이전 몸 후보(하체 근육 A<B<C<D). 키 163은 `macrodetails/height/...-maxheight` 0.172로 맞음
- **체중 문제**: `universal-female-young-*-averageweight/maxweight` 값을 바꿔도 허리 둘레가 그대로였음(0.6→0.85, maxweight 0.5 모두 단면 폭 같음). 원인 못 찾음. make_base_p.sh 뒤 단계(size.py 등)나 macro 처리 확인 필요
- 사용자 지적: 너무 크고 너무 말라 보임 → 다리·팔 길이 값을 줄이고(이미 줄인 값이 settings에 있음) 살을 붙여야 함

## 기타
- Blender 4.2 LTS를 작업 환경에 설치함(`/opt/blender-4.2.23-linux-x64`, 사용자 요청). 새 세션에서는 다시 받아야 함: download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz
- 시안 바둑판 만드는 법·사진 각도: ../gallery/run.py, 얼굴 `../princess/face_shot.json`, 전신 `../jack/stand_shots.json`
- **옷 울퉁불퉁 고침(2026-12-17 어려운 일 25)**: 옷을 새로 옮기거나(fit_other.py) 바꾼 뒤에는 `python3 tools/midori_cloth_smooth.py chars/midori/midori_game.json chars/midori/outfits/<옷>.json …` 한 번 → `python3 tools/midori_onepiece.py`. 같은 파일에 두 번 돌리면 조금 더 매끈해질 뿐(망가지지 않음)
