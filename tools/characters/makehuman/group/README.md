# 여러 인물 한 장면 촬영 도구 (2026-12-12 "사진2-둥글게" 세션)

맨몸 사진·영상은 커밋하지 않는다(스크래치에서만 만들어 보냄). 이 폴더는 도구만.

## 모델 준비(세션마다 다시)
- 재료: ../README.md 1번(MPFB2·기본 재료) + 머리 nid 2667(딥다크)·1677(세리나)을 `<재료>/sys/comm/h<nid>/`에 받기, `pip install scipy`
- 링크: make_ember.sh용 `<r2>/mpfb -> <재료>/mpfb/mpfb`, `<r2>/sysx -> <재료>/sys`
- 딥다크: witch.json의 shoes에 no_delete → `LIFT= SOFT= JIG= CFG=<설정> bash witch/make_witch.sh <재료> <출력>` → `python3 group/strip.py <출력>/witch.json <출력>/nude.json coat,cat,moon,book,shoes skin_base.jpg`
- 세리나: `EM_GAME=0 bash ember/make_ember.sh <r2> <출력>` → strip ember.json(shoes)
- 케이: room1009/outfits의 jpg·png를 출력 폴더로 복사 → strip room1009/outfits/base.json(slippers)
- 베스: claude/eloquent-mendel-rekkd3 브랜치 princess 폴더를 작업 트리에 꺼내(커밋 금지, 끝나면 지움) `bash make_all.sh <작업>`(작업/mh/mpfb·sysx는 재료 링크) → looks/v1_nobun.json에 "glove":1.5 → `KEEPBODY=1 python3 make_princess.py <작업>/n <출력> <looks>` → strip princess.json(gown,piping,shoes)
- 네이비스(이번엔 뺌): claude/sweet-cray-pnoyua의 vega 폴더를 makehuman 복사본에 넣고 vega.json shoes no_delete → `STAGE1=1 make_vega.sh` → paint_vega.py에 paint_vega_skinonly.patch 적용 후 `SKINONLY=1` 로 칠하기 → gear_vega.py → strip(shoes)

## 촬영
- `group.js`: gallery.js를 늘린 것. 모델 여럿을 한 장면에. `GD=<makehuman>/gallery MHDIRS=d0,d1,.. MODELS=nude.json,.. VW VH node group.js <저장소> <출력접두어> <spec.json>`
- `scene.js`: CIRCLE(반지름, 각도들)로 둥글게 세우고 서로 마주 봄, POSE(i,{look,w(wdir 팔 방향),fm(표정 섞기),lean,extra,hl,hr…}), SHOOT(카메라, 목표, 화각)
- `mk.py <makehuman> <장면.json> <spec.json>`: 장면 목록(R, angs, poses, cam, tgt, fov)을 spec으로
- 사진 10장 장면 예: `gen10.py`(네 명: 0 케이 1 베스 2 딥다크 3 세리나, 각도 0·90·180·270, R 0.62)
- 대화 영상: `tts.py`(kk 폴더에서 lines.json → l00_dd.wav…, Kokoro: 케이 af_bella .95, 딥다크 af_nicole .9 독일어, 베스 bf_isabella·af_nicole 반반 .88 스웨덴어, 세리나 af_sarah 1.0) → `anim5.py meta4.json <kk> meta` → `anim5.py p.json <kk> t1,t2,..`(프레임 시각 목록, 700장씩 나눠 찍기) → `sub4.py <작업> <kk>`(목소리 합치기 voice4.wav + 아래 흰 자막 칸 1080×300, 독일어·스웨덴어는 영어 해석) → ffmpeg
- 클로즈업 각도: 말하는 사람 반대편에서 ±22°(딥다크 22·338, 케이 202·158, 베스 292·248, 세리나 68·112) — 앞사람에 가리지 않음
- 손동작: anim5.py GSEQ(줄마다 BEAT·GR·WIDE·GR2·SHRUG·POINT·CR·GLH·GRL·COUNT 차례로). 팔을 뒤로 모으는 동작(BEH)은 사용자가 빼라고 함. 마지막 다 같이 웃기는 어색해서 뺌(미소로 끝)
- 표정 금지(2026-12-12 사용자 요청): 웃는 얼굴(smile·grin·cheer)은 아직 이상해서 쓰지 않는다. 입을 크게 벌리는 것도 금지(surprise·cheer·grin의 mouth-open, 말할 때 입 벌림도 작게 제한). 놀람은 눈·눈썹만 쓴다

## 콘크리트 방 회의(2026-12-12 "촬영2" 세션, 이어서 "촬영3")
- 배경 `room_concrete.js`: 노출 콘크리트 방(벽 깨끗, 벽 밑 경계·바닥만 어둡게·얼룩·금), 전구 하나, 생수병 10개. 사용자가 뺀 것: 픽시 낙서·분필 문, 벽 파손·물때·얼룩, 콘크리트 조각
- `bounce.js`: `JUMP(i,높이m)`, `BOUNCE(i,세기dm)`(가슴 부분만 위아래로 옮김, -는 아래. -0.38 넘으면 모양이 망가짐). 샷마다 처음에 둘 다 0으로 되돌림
- 사진: `python3 gen_cr_zoom.py <out.json> room_concrete.js bounce.js`(줌인 E~J) / `gen_cr_wide.py`(넓게 A~D) → `mk.py` → `group.js`(VW=VH=1080). 표정은 surp2(놀람에서 입 벌림 뺀 것)·focus·smug·neutral만
- 말할 때 입(2026-12-12 촬영3 사용자 선택 B): `FACES.talk={'mouth-open':0.11,'mouth-pursing':0.15}`, 미소 섞지 않음. 비교 그림 도구 `gen_mouth.py`(후보 A 0.07/0.10 · B 0.11/0.15 · C 0.15/0.20 · D 0.20/0.10)
- 90초 영상(촬영3): 목소리 `tts.py`(kk 폴더에 새 lines.json 15줄, Kokoro 모델 kokoro-v1.0.onnx·voices-v1.0.bin은 github thewh1teagle/kokoro-onnx 릴리스 model-files-v1.0, `pip install kokoro-onnx soundfile`) → `anim6.py <meta.json> <kk> meta` / `anim6.py all.json <kk> all`(새 대본 시간표·동작·점프·가슴 출렁임 용수철·생수병·전구 깜빡임) → 세 묶음으로 나눠 `mk6.py` → `group.js`(VW=VH=1080, 약 0.6초/장, 세 개 동시에) → `sub6.py <작업> <kk>`(목소리+손뼉·착지 소리, 자막 칸, 독일어·스웨덴어 영어 해석) → ffmpeg
- 자막(2026-12-12 촬영4 사용자 요청, 앞으로 모든 영상): 화면을 가리지 않게 아래 칸은 그대로 두되 너무 크지 않게(예전 300px보다 작게), 그 칸에 큰 글씨 자막으로 지금 말하는 만큼(몇 단어씩)만 나오게 한다(대사 전체를 한꺼번에 쓰지 않음). 말하는 사람 이름은 넣지 않는다
- 대본: `pixie_script.md`. 예전 남은 일(입 세기·90초 영상은 위에서 함): 말할 때 입(talk mouth-open을 약 1/3로, 오므림 섞기, 항상 섞던 smile 빼기) 세기 3~4개 비교 → 90초 영상(anim5.py를 새 대본·동작·점프에 맞게 고침, sub4.py 영어 해석 바꿈). 딥다크 가슴 아래 날카로운 그림자 선(옆 조명 sideL 그림자) 고치기

## 촬영3 → "촬영4" 인수인계 (2026-12-12)
- 브랜치 `claude/keen-gauss-tlavo7`(촬영2 브랜치 claude/modest-bardeen-nyugcb에서 이어 만듦). 모델·영상은 스크래치라 새 세션에서 다시 만들어야 함
- 한 일: 말할 때 입 B 확정, 픽시의 방 89초 영상 1판 → 사용자 지적(세리나 팔·생수병·손뼉·팔 올림 어색) → 팔을 손 자리(IK) 방식으로 바꿔 2판 보냄
- 팔 방식(anim6.py): 자세마다 한 팔 `t` 손목 자리(어깨 기준·팔 길이 단위, x 인물 왼쪽 y 위 z 앞) `p` 팔꿈치 방향 `hd` 손 방향 `hu` 손바닥 방향 `cl` 어깨 올림. 예전 방향 자세(RAW)는 `fk()`로 자동 변환. 섞을 때 손 자리는 방향을 돌려서(slerp_t) 팔이 접히지 않음. mk6.py `IKAPPLY`가 두 마디 IK로 풀고 손바닥은 wdir2(fight.js). 손뼉 손바닥은 HUS=1, 병은 hu [-1,0,0]·PNS=-1이 맞음. 병은 손바닥 중심에 knuckle 줄 방향으로 세워 붙임(`BOTTLE`), 쥐는 손 `HANDS.grip`
- 진단 사진: 스크래치 diag.py 방식(그 인물만 보이게, 앞에서 yaw 각도로) — 고칠 때 이렇게 여러 장 찍어 확인하고 영상은 마지막에 한 번
- 다시 만들기 순서: 재료(../README.md 1번 + 머리 2667·1677 + scipy) → 위 "모델 준비"대로 케이·베스·딥다크·세리나 nude.json → Kokoro 설치·`pixie_lines.json`을 kk 폴더에 lines.json으로 복사 → tts.py → anim6 meta·all → 세 묶음 mk6 → group.js 3개 동시(약 20분) → sub6.py → ffmpeg
- 남은 일(사용자에게 번호로 물을 것): ① 2판 보고 어색한 곳 ② 딥다크 가슴 아래 날카로운 그림자 선 ③ 가슴 앞 손뼉이 닿기 직전 2~3cm 틈 ④ 베스가 병 주울 때 바닥 병과 따로 손에 새 병이 생김

## 1화 "불길"(2026-12-12 촬영4, 약 27초 세로 9:16)
- 세 사람만(0 케이 1 베스 2 세리나, 딥다크 없음). 베스는 이번 화에서 프랑스어(Kokoro lang fr-fr), 자막은 영어 해석만(사용자 선택)
- 화면: 그림 1080×1400 + 아래 검은 칸(사용자 선택 1). 자막은 쇼츠 글자 안전 영역(y 1420~1550, x 60~890)에 큰 글씨로 말하는 만큼만. 얼굴은 위쪽 340px(상태바) 아래로 오게 잡음
- 도구: `ep1.py`(시간표·카메라 10컷·자세, 팔 도구는 anim6.py에서 가져옴) → `mk_ep1.py`(PLACE로 세움, 표정 brow·annoy·aloof·frown·blink·glare·wide 추가) → `group.js`(VW=1080 VH=1400) → `sub_ep1.py frames|board`(자막·소리 합성: 불길·쿵·연기·전구 지직, 25초 뒤 정적)
- 효과 `fx_ep1.js`: FIRE(손바닥 불길 입자 → 벽에서 흩어짐 → 연기 걷힘), GLINT(티아라 반짝임), SHOWBULB, CAMUP(부감 화면 방향). 주의: three.js는 visible이 정확히 false여야 숨김(0을 넣으면 보임)
- 목소리: kk 폴더 대신 ep1 폴더에 lines.json 6줄(대사는 스크립트 안 START 시각)

## 2화 "문"(2026-12-12 촬영4, 34초 세로, 클로드가 1화에 이어 지은 대본)
- 0~3 전구에서 빛 알갱이(픽시)가 떨어져 나옴(방울 소리) · 3~6 셋이 눈으로 쫓음(벽 쪽에서 셋을 잡음) · 6~10 케이 "There. That's her." 검지로 가리킴(케이 어깨 너머) · 10~13 세리나 "Hold still." 한 팔로 손바닥 겨눔(옆에서) · 13~16 베스 "Non. Pas de feu."(No. No fire.) 손바닥 들어 세리나를 멈춤 → 픽시가 벽으로 휙 · 16~20 픽시가 벽에 빛나는 문 윤곽을 그림 · 20~24 케이 "A door. She's showing us a door." 문 가리킴 · 24~28 세리나 "Or a trap." 팔짱, 눈만 날카롭게 · 28~31 베스 "Les deux."(Both.) 한쪽 어깨 으쓱 · 31~34 뒤에서 넓게, 문이 밝아짐, 33.3초부터 정적
- 도구: `ep2.py`(ep1.py를 늘림: 픽시 길 pix(t), 문 그리기 door_pt, 고개는 위로 38도까지만) → `HELPX="$(cat fx_ep2.js)" python3 mk_ep1.py` → group.js → `sub_ep2.py`(방울·휙·문 웅 소리)
- 시안은 영상 전에 3회 고침(사용자 요청 "안어색할때까지"): 세리나 목 꺾임, 케이 컷 뒤통수, 겨누는 손목, 베스 멈춤 손, 픽시가 화면 밖, 문 윗변 잘림, 마지막 컷 가림

## 촬영4 → "손동작개선1" 인수인계 (2026-12-12)
- 브랜치 `claude/keen-gauss-tlavo7`. 1화(27초)·2화(34초) 영상은 만들어 보냄(스크래치라 사라짐). 모델·목소리는 새 세션에서 다시 만든다: 위 "다시 만들기 순서"(케이·베스·세리나만 필요) + Kokoro, 목소리는 ep1/ep2 폴더에 lines.json(ep1.py·ep2.py 맨 위 대사와 같음)을 두고 `tts.py`
- 사용자 지적(2화 뒤): ① 세리나 손목이 꺾임 ② 불을 손등으로 쏨 ③ 팔을 안으로 오므리는 동작(팔짱·가로질러 가리키기·멈춤)이 다 이상함 → "스샷부터"
- 찾은 원인: IK의 hu(손바닥 방향)를 넣으면 실제 손바닥은 그 반대를 향함(손등 쪽이 hu). 손바닥을 앞으로 하려면 hu에 뒤쪽(-z)을 넣는다. 케이는 몸 왼쪽(픽시·문)을 오른팔로 가리켜 팔이 가슴을 가로지름 → 대상 쪽 팔을 쓴다(`aimset(i,'l',목표)`)
- 진단 도구 `diag_pose.py <out.json> <목록.json>`: 한 사람만 세우고 front·side·q·chest 카메라로 찍음, 자세는 `=파이썬식`(ep2.py의 P·side·both·aimset 사용). 손목 각도 LOG는 `wrist.js`(WRIST: 아래팔↔손 각도와 손등 방향)를 HELPX로 붙임 → `HELPX="$(cat fx_ep2.js; cat wrist.js)" python3 mk_ep1.py .. d.json spec.json` → group.js
- 보낸 후보(사용자 답 아직 없음, 새 세션에서 다시 물을 것):
  - 불 A `both(side([0.04,0.06,0.97],[1,-0.6,-0.2],[0,1,0.15],[0,0.15,-1]))`(손목 77도) / 불 B `both(side([0.04,0.02,0.92],[1,-0.8,-0.2],[0,0.75,0.65],[0,0.6,-0.75]))`(42도). 권장 A
  - 팔짱 A `{'l':side([-0.42,-0.36,0.3],[0.4,-1,0.1],[-0.5,0.15,-0.8]),'r':side([0.44,-0.3,0.38],[-0.4,-1,0.1],[0.5,0.2,-0.8])}` / 팔짱 B `{'l':side([-0.4,-0.38,0.27],[0.5,-1,0.0],[-0.3,0.3,-0.9]),'r':side([0.42,-0.3,0.36],[-0.5,-1,0.0],[0.3,0.4,-0.85])}`(손 soft). 권장 B
  - 멈춤 A(베스) `{'r':side([-0.12,0.02,0.85],[-0.6,-1,0],[0,0.85,0.4],[0.2,0.35,-1])}` / 멈춤 B `{'r':side([-0.05,-0.15,0.6],[-0.4,-1,-0.1],[0,1,0.1],[0,0.1,-1])}`. 권장 A
  - 케이 가리키기: 픽시 `{'l':side(aimset(0,'l',HOVER),[0.3,-1,0.1],aimset(0,'l',HOVER))}` 손 point, 문은 같은 왼팔 + 오른손 HIP
  - 세리나 겨눔(2화)은 고른 불 자세를 한 손으로
- 남은 일: 후보 고르기 → ep1.py FIRE, ep2.py AIM·STOP·POINTPX·POINTD·CROSS(anim6.py의 CROSS를 쓰는 곳 모두) 바꾸기 → 시안 스샷(손 확대 포함, 손목 각도 숫자 확인) → 사용자가 고르면 1화·2화 영상 다시
- 확인 규칙(이번 실수): 시안은 구도만 보지 말고 손·팔을 크게 잘라 따로 보고, 손목 꺾임(WRIST 각도)과 손바닥 방향을 숫자로 확인한다. 줄인 300px 묶음으로 판단하지 않는다

## 손동작개선1 (2026-12-12)
- 사용자 선택: 불 A, 멈춤 A, **팔짱은 아직 어색해서 모두 제외**(1화 베스 15.4초·2화 세리나 24.3초는 팔 내림 D). 팔짱을 다시 쓰려면 후보를 보여 주고 물을 것
- ep1.py·ep2.py: FIRE=불 A, 2화 AIM은 불 A 손 모양을 한 손으로(hd 위+목표 쪽 0.15, hu 목표 반대), STOP=멈춤 A, 케이 POINTPX·POINTD는 왼팔(대상 쪽 팔, 오른손 내림/HIP)
- 2화 카메라: 6~10초 케이 왼쪽 뒤(왼팔·픽시 같이), 13~16초 베스 손이 잘리지 않게 넓게, 20~24초 케이 팔이 다 보이게 넓게
- 손목 각도(WRIST): 불 76°, 겨눔 56°, 멈춤 42°, 케이 가리킴 24~25°
- diag_pose.py: 목소리 폴더는 `KK=<ep2 폴더>` 환경 변수, 손 확대 카메라 hf·hfr 추가. mk_ep1.py는 장면마다 window.__LOG(WRIST 결과)를 돌려줌
- 베스 모델: princess 폴더는 .git/info/exclude에 넣어 커밋되지 않게 함(세션마다)
- 안어색할때까지 3회(사용자 요청): 1회차 1화 세리나 팔 내림을 아래에서 올려 찍는 18초 컷에서 만세·팔꿈치 벌어짐으로 보여 → 앞아래 거침 자세 FIRELO를 두고 16.4~17.9초(베스 컷, 세리나 안 보임)에 끝냄. 2·3회차(전환 순간·엇갈린 시각 전체) 새로 찾은 것 없음
- 점검 방법: 스크래치 `board.sh <ep> <시각들> <접두어>`처럼 1초 간격 전체 + 팔 전환 순간을 6열 묶음으로 찍어 봄(원본 1080×1400을 따로 확대해 확인)
- 오므리는 동작 1~14번(사용자 요청, 번호 목록 `d4` 묶음)을 안어색할때까지 5회: 팔짱 CROSS를 손이 반대 팔 위에 얹히는 모양으로 새로(soft 손), 손뼉 CLAP·CLAPUP은 손바닥이 맞닿게, 포개기 STACK은 손바닥 아래로 위아래, 튕기기 SNAP은 위팔이 가슴을 뚫지 않게 팔꿈치 밖으로. 생수병 8·9는 배의 사선이 팔 그림자일 뿐이라 그대로. 케이·베스·세리나 세 몸에서 확인. 1화·2화에는 팔짱을 여전히 안 씀(넣으려면 물어볼 것)

## 촬영4 → "촬영5" 인수인계 (2026-12-12)
- 1화(27초 "불길", 사용자 대본)·2화(34초 "문", 클로드 대본)는 손동작개선1 세션이 불 A·멈춤 A·팔짱 제외·케이 왼팔로 다시 만듦(커밋 32980ca~e89f8ff). 손동작개선1은 영상에 안 쓰는 손동작(손뼉·생수병·튕기기 등)을 계속 고치는 중일 수 있으니, 시작할 때 `git pull`로 최신을 받고 그 세션 커밋을 확인한다
- 정해진 것: 세로 9:16, 그림 1080×1400 + 아래 검은 칸 자막(말하는 만큼만·이름 없음·프랑스어는 영어 해석만), 웃음·입 크게 벌림·팔 뒤로 모으기 금지, 팔짱 금지(아직 어색), 손바닥은 hu 반대 방향 주의, 대상 쪽 팔로 가리키기, 영상 전 시안 스샷을 안어색할때까지 고친 뒤 만들기
- 남은 일 후보(사용자에게 번호로 물을 것): 3화 대본 짓기 → 시안 → 영상 / 1·2화 남은 점(2화 7~9초 케이 얼굴 안 나옴, 1화 19~22초 올려 찍는 구도에서 세리나 가슴 모양) / 1화 불길을 더 선명한 불꽃으로 / 예전 남은 일(딥다크 가슴 아래 그림자 선, 손뼉 틈, 베스 병 줍기)
## 손동작개선1 → "손동작개선2" 인수인계 (2026-12-12)
- 브랜치 `claude/keen-gauss-tlavo7`. 1화(27초)·2화(34초) 영상은 불 A·멈춤 A·팔짱 제외·케이 왼팔로 다시 만들어 보냄(스크래치라 사라짐)
- 모델·목소리는 새 세션에서 다시: 위 "다시 만들기 순서"(케이·베스·세리나) + Kokoro. ep1/ep2 목소리 폴더 lines.json은 아래 그대로
  - ep1: [["se","en-us","Fire!"],["kay","en-us","Locked in a concrete box, by something the size of my thumb. Brilliant."],["bess","fr-fr","Cette petite peste."],["kay","en-us","English, Beth."],["bess","fr-fr","Non."],["se","en-us","Fire doesn't work. We need another way out."]]
  - ep2: [["kay","en-us","There. That's her."],["se","en-us","Hold still."],["bess","fr-fr","Non. Pas de feu."],["kay","en-us","A door. She's showing us a door."],["se","en-us","Or a trap."],["bess","fr-fr","Les deux."]]
  - 90초 영상은 pixie_lines.json을 kk 폴더에 lines.json으로
- 영상 만들기 요령: ep*.py all → 프레임을 둘로 나눠 mk_ep1.py → group.js 4개 동시(VW=1080 VH=1400, 약 5분) → 번호 이어 붙여 sub_ep*.py frames → ffmpeg(libx264 crf20, aac)
- 사용자에게 아직 물어볼 것(번호로): 1. 새 팔짱을 1화 베스(15.4초)·2화 세리나(24.3초)에 다시 넣고 영상 다시(권장) 2. 90초 "픽시의 방" 영상을 고친 동작(CLAP·CLAPUP·STACK·SNAP·CROSS)으로 다시(약 20분, anim6 → mk6 → group.js → sub6.py) 3. 그대로 4. 전부 다
- 남은 작은 점: 2화 7~9초 컷은 케이 팔만 보임(얼굴 없음), 1화 19~22초 올려 찍는 컷의 세리나 가슴 모양(이번 범위 밖), 손뼉은 베스 비스듬히에서 손끝이 조금 엇갈림

## 촬영5 (2026-12-12): 1·2화 남은 점 고침
- 사용자 선택: 1화 18~23초 세리나 컷 B(허리 높이에서 올려 찍기, 예전 무릎 높이), 2화 6~10초 케이 컷 B(케이 왼쪽 옆에서: 얼굴·가리키는 팔, 처음엔 픽시도). ep1.py·ep2.py CAMS에 반영
- 세리나 몸: 가슴 사이 세로 주름은 옆 조명(sideL)이 몸에 드리운 자기 그림자 → 영상은 `GNOSELF=1`(사람 몸에 그림자 안 받음, 바닥은 그대로)로 찍는다. 가슴 밑선 각진 것은 메시가 거칠어서 → 세리나 nude.json을 `bust_subdiv.py`(노멀 없는 모델은 임시 n을 넣고 돌린 뒤 지움) → `N=40 R=1.3 python3 bust_smooth.py`로 다듬은 것을 쓴다
- 남은 점: 세리나 가슴은 옆에서 원뿔처럼 뾰족해서(maxcup+maxfirmness) 올려 찍으면 위 비탈에 밝은 띠가 보임. 다듬기 100·200회로는 안 바뀜 → 모양 바꾸기(디자인 변경, 후보 보여 주고 고를 것)
- 도구: `CAMX="파이썬"` 환경 변수로 ep1/ep2 카메라를 바꿔 시안 찍기, group.js `GNOSELF=1`·`GSOFT=<반지름>`. 영상 4개 동시 찍기 순서는 "손동작개선2 인수인계"와 같음(ep*.py all → 넷으로 나눠 mk_ep1.py → group.js 4개 → 번호 이어 sub_ep*.py frames → ffmpeg)
## 손동작개선2 (2026-12-12)
- 사용자 요청: 손동작 100장 → 안어색할 때까지 고치기 → 스킬로 저장. 결과는 `.claude/skills/hand-gesture/SKILL.md`(도구 `gestures.py`·`gest.py`·`check.js`·`gest_hands.js`)
- 50가지 × 두 사람 100장을 4번 고쳐 보냄(스크래치). 찾은 큰 실수: IK `hu`는 손등이라 anim6.py의 CLAP·CLAPUP이 손등끼리 맞닿아 있었음 → 고침(90초 영상을 다시 만들면 반영됨)
- 질문 남음(이번 세션 처음 질문, 사용자가 대신 이 일을 시킴): 새 팔짱을 1·2화에 넣기 / 90초 영상 다시
- 남은 점: 세리나 오른팔을 앞·위로 들면 가슴이 일그러짐(몸 무게값), OK 손 모양 없음, 주먹 손가락이 덜 말림

## 3화 "손잡이"(2026-12-12 촬영5, 32초 세로, 클로드 대본·사용자 승인)
- 0~3 문 위 픽시(셋 뒤 넓게) · 3~7 케이 "If it's a door, it has a handle." · 7~10 픽시가 문 오른쪽에 빛 동그라미 손잡이를 그림 · 10~13 세리나 "Then I'll open it." 손잡이 겨눔 · 13~17 베스 멈춤 A "Attends. Elle veut quelque chose."(Wait. She wants something.) · 17~21 픽시가 서 있는 생수병(1.6,-1.2) 둘레를 돎 · 21~24.5 케이 병 가리킴(왼팔, 벽 쪽 옆에서) "Water? She's thirsty?" · 24.5~28.5 베스가 세리나를 흘끗 "Non. Elle a chaud."(No. She's hot.) · 28.5~30.3 세리나 시선 피하며 "Fine." · 30.3~32 넓게, 병뚜껑에 앉은 픽시·문 밝아짐, 31.3초부터 정적
- 도구: `ep3.py`(ep2.py를 늘림, 목소리 ep3_lines.json) → `HELPX="$(cat fx_ep2.js fx_ep3.js)" python3 mk_ep1.py` → group.js(GNOSELF=1) → `sub_ep3.py`. `fx_ep3.js` HANDLE(중심, 비율, 밝기)
- 손목: 손잡이 겨눔 50°(손잡이가 낮아 손끝을 목표 쪽으로 눕힘, 처음 88°), 멈춤 42°, 병 가리킴 28°
- 시안에서 고친 것: 손잡이 컷이 세리나에 가림·빛 덩어리 → 세리나 오른쪽 뒤에서, 빛 작게. 케이 병 컷은 세리나가 병 앞에 서 있어 어깨 너머가 안 됨 → 벽 쪽 옆에서 얼굴·팔·병. 베스·세리나 컷 시작 뒤통수 → 카메라·시선 시각 조정

## 촬영5 → "촬영6" 인수인계 (2026-12-12)
- 브랜치 `claude/keen-gauss-tlavo7`. 1화·2화(촬영5에서 카메라 고침)·3화 "손잡이"(32초) 영상은 보냄(스크래치라 사라짐)
- 사용자 요청(3화 본 뒤): "진도가 너무 느려서 전개가 좀 빠르게 다시 3화 34초" → 3화를 새로 짓는다. 지금 3화는 한 컷에 한 가지(손잡이 그리기 → 겨눔 → 멈춤 → 병 → 반응)라 느림. 34초 안에 이야기가 여러 걸음 나아가게(예: 손잡이 → 누가 손잡이를 돌림/문이 조금 열림 → 너머에 뭔가 보임 → 다음 화로 이어지는 끝). 반응 컷·말 없는 컷을 줄이고 컷을 짧게(2~3초)
- 순서: 새 대본을 번호 객관식으로 승인받기 → 시안 → 안어색할때까지 3회(손·팔은 크게 잘라 보고 손목 각도 숫자 확인, `hand-gesture` 스킬) → 영상 한 번
- 다시 만들기: 재료(../README.md 1번 + 머리 2667·1677 + `pip install scipy kokoro-onnx soundfile`, Kokoro 파일은 thewh1teagle/kokoro-onnx 릴리스 model-files-v1.0) → 케이(room1009/outfits jpg·png 복사 + strip base.json slippers) · 세리나(`EM_GAME=0 bash ember/make_ember.sh` → strip ember.json shoes → **임시 n 넣고 `outfits/bust_subdiv.py` → n 지우고 `N=40 R=1.3 bust_smooth.py`**) · 베스(eloquent-mendel-rekkd3의 princess 폴더 꺼내 .git/info/exclude, make_all.sh → glove 1.5 → KEEPBODY=1 make_princess.py → strip gown,piping,shoes)
- 찍기: 항상 `GNOSELF=1`. 3화는 `HELPX="$(cat fx_ep2.js fx_ep3.js)"`. 시안은 `CAMX` 환경 변수로 카메라만 바꿔 보기. 영상은 프레임을 넷으로 나눠 group.js 4개 동시(약 5분)
- 장애물: 세리나(0,-0.58)가 케이와 문·병 사이에 서 있어 케이 컷은 벽 쪽 옆(-KBP)에서. 걷는 동작은 아직 없음. 병 줍기는 손에 병이 하나 더 생기는 옛 문제
- 남은 일(나중에 물을 것): 세리나 가슴 원뿔 모양(올려 찍을 때 밝은 띠) 후보 / 팔짱 다시 넣기 / 불길 선명하게
- 1000장(같은 날 이어서): 손동작 100가지 × 두 사람 × 카메라 5(정면·오른앞·왼앞·옆·손확대) = 1000장을 Sonnet 에이전트 검토 3회로 다듬어 보냄. 새 장치: `AVOID`(손·팔이 몸에 묻히면 몸 표면 밖으로 밀기, gest_hands.js), `HANDCAM`(손 확대 카메라). 스킬 hand-gesture에 배운 것 정리
- 다음 세션이 할 일 후보(사용자에게 번호로 물을 것): ① 세리나 팔 들 때 가슴 일그러짐 ② AVOID를 영상 도구(mk6·mk_ep1)에 넣고 1·2화·90초 영상 다시 ③ 새 팔짱 1·2화 ④ 주먹·OK 손 모양 새로

## 3화 "틈"(2026-12-12 촬영6, 34초 세로, 빠른 전개로 새로 지음, 사용자 승인 1+2: 끝은 문이 쾅 닫혀 픽시만 갇힘)
- 0~2.5 픽시가 손잡이를 단숨에 그림 · 2.5~5 케이 "Handle. Done. Who's opening it?" · 5~7.5 세리나 "Me." 겨눔 → 불씨 · 7.5~10 손잡이 딸깍, 문틈 · 10~13 베스 "Doucement, Serina!"(Gently, Serina!) 멈춤 · 13~16 문이 손바닥 폭 열림, 바닥에 푸른 빛·찬바람 · 16~19 케이 "Cold air. There's a whole room back there." 가리킴 · 19~22 틈 속 두 눈 깜빡 · 22~25 세리나 "Something blinked." 틈 겨눔 · 25~28 픽시가 틈 안으로, 베스 "Elle y va. Sans nous."(She's going. Without us.) · 28~31 케이 "Then we follow." · 31~34 문이 쾅, 안에서 픽시가 두드림(문 윤곽 깜빡), 33.3초부터 정적
- 도구: `ep3.py`(옛 3화 "손잡이"는 git 기록 088706f) → `HELPX="$(cat fx_ep2.js fx_ep3.js)" python3 mk_ep1.py` → group.js(GNOSELF=1) → `sub_ep3.py`. `fx_ep3.js`에 HBAR(손잡이 막대 돌림)·EMBER(세리나 손 → 목표 불씨)·GAP(문틈 폭·밝기, 바닥 빛)·EYES(두 눈, 감김) 추가
- 시안 점검: `POSTX` 환경 변수(프레임 post 뒤에 붙음)로 `CHECK`·`WRIST`·손 클로즈업(HSHOOT: 손에서 떨어진 자리에서 화각 32)
- 손목: 손잡이 겨눔 50°, 틈 겨눔 46°, 베스 멈춤 42°, 케이 틈 가리킴 19°(목표를 0.3m 올리고 손끝 살짝 위로, 처음엔 손이 처져 바닥을 가리켰음)
- 시안에서 고친 것: 세리나 불씨 컷에 세리나가 안 보임 → 오른쪽 뒤로, 문이 열리는 컷이 엉덩이로 가득 → 왼쪽 낮게, 케이 가리킴 컷 2번(어깨 너머는 팔이 머리에 가림 → 케이 뒤 비스듬히), 케이 "Then we follow" 얼굴 안 보임 → 앞에서, 픽시가 틈 앞에 오기 전에 벽에 묻혀 사라짐 → 틈 앞에서 멈칫 후 안으로
- 손동작개선3(같은 날): 1000장 검토 3회 더(지적 17→11→실제 6). 가슴 밑·사타구니 앞 손 높이, 어깨 짚기, 가슴에 손, 넓은 동작 손 확대(한 손·안쪽에서) 고침, `GEXTRA` 후보 시험. 배운 것은 hand-gesture 스킬 "1000장 3차"
- 손동작개선4(같은 날): 새 동작 200가지(101~300: 새 95·왼손 거울 55·왼손 허리/배 섞기 50) × 두 사람 × 카메라 5 = 2000장, 검토 3회. `gest.py k2000`, 뜻 `gest_tools/intent2.txt`. 배운 것은 hand-gesture 스킬 "새 동작 200가지"

## 3화 다시 + 4화 "노크"(2026-12-12 촬영6, 사용자 요청: "베스도 이제 그냥 영어", "대사 칠 때 호흡이 너무 길다, 바로바로 받아치는 맛")
- 대사 규칙: 베스도 영어(Kokoro bess 목소리 lang en-gb). 앞 대사가 끝나면 0.2초 안팎에 다음 대사. 자막은 다음 대사 시작 전에 끝냄(sub_ep3/4 `nx`)
- 3화: 대사 20줄로 다시(ep3_lines.json, START 목록). 16~19초 케이 컷은 앞(베스 쪽)에서, 마지막 넓은 컷은 뒤 오른쪽(세리나에 안 가림). 불씨 6.7초, 첫 깜빡임 19.9초
- 4화 "노크" 34초: 안에서 톡톡 → 베스 "So knock back." → 세리나 불길(1화 불 A 자세, 손목 76°: 밀어내는 손바닥이라 그대로) → 문이 불을 먹어 붉게 → 주황 문 "It wants more." → 베스 "Something pretty." 티아라 빛줄기가 손잡이로 → 문 활짝, 픽시와 주황 빛 친구(틈 속 두 눈의 주인)가 나옴 → 주황 빛이 세리나 둘레를 돌다 오른쪽 어깨에 앉음 "Fine. One minute." → 케이 "So. Who's going in?" 세리나가 55° 돌아섬(place(t)) → 베스·세리나가 동시에 케이를 가리킴 "Oh, come on."
- 도구: `ep4.py`(목소리 ep4_lines.json) → `HELPX="$(cat fx_ep2.js fx_ep3.js fx_ep4.js)" python3 mk_ep1.py` → group.js(GNOSELF=1) → `sub_ep4.py`. `fx_ep4.js`: DOORCOL(문 윤곽 색), AMBER(주황 빛, 인물 뼈에 붙이기), BEAM(티아라 빛줄기)
- 손목: 베스 케이 가리킴 31°, 세리나 케이 가리킴 27°. 문이 활짝 열리면 GAP 조명이 얼굴을 하얗게 날려서 2.2로 제한

## 촬영6 → 다음 세션 인수인계 (2026-12-12)
- 브랜치 `claude/keen-gauss-tlavo7`. 3화 "틈"(대사 20줄, 바로바로·베스 영어)·4화 "노크" 영상을 보냄(스크래치라 사라짐). 다시 만들려면 위 "모델 준비"대로 케이·베스·세리나(세리나 가슴 다듬기 포함)와 Kokoro를 만들고, lines.json(ep3_lines.json·ep4_lines.json)을 목소리 폴더에 두고 tts.py → ep3/ep4.py → mk_ep1.py → group.js 4개 동시 → sub_ep3/4.py → ffmpeg
- 대사 규칙(사용자 요청, 앞으로 모든 화): 베스도 영어, 대사 사이 0.2초 안팎으로 받아치기, 한 화에 대사 15~20줄
- 남은 점: 4화 세리나 어깨 위 주황 빛이 작음, 4화 마지막 컷에서 세리나 가리키는 팔이 베스 머리에 가림, 4화 불길 손목 76°(1화에서 고른 불 A 자세)
- 남은 일(나중에 물을 것): 5화 대본, 세리나 가슴 원뿔 모양 후보, 팔짱 다시 넣기

## 5화 "손"(2026-12-12 촬영7, 34초 세로, 클로드 대본·사용자 승인, 5·6·7화 대본은 아래 "5~7화 대본")
- 0~6.7 4화 끝 자리(케이 "Me? Why me?" → "Fine. Just my hand.") · 6.7 컷부터 셋이 문 앞(걷기 없이 컷으로 건너뜀, 케이 (0.05,-2.0) 문을 봄) · 손을 문 안으로(벽 뒤로 들어간 손은 벽에 가려 사라짐) · "Something's in my hand"·"It won't let go"(당김 tug) · 세리나 손바닥 불꽃 "Want me to burn it?" · 베스 "No fire!" · 20.3 손을 빼며 돌아섬, 손바닥에 빛 열쇠 · "Not that door." 열쇠 빛줄기 → 픽시가 바닥 문 윤곽을 그림 · 문 속 두 눈 + 속삭임 "Kay." · "...It knows my name." 32.4초부터 정적
- 도구: `ep5.py`(목소리 ep5_lines.json, tts.py에 속삭임 'vo' = bf_emma 0.78 추가) → `HELPX="$(cat fx_ep2.js fx_ep3.js fx_ep4.js fx_ep5.js)" python3 mk_ep1.py` → group.js(GNOSELF=1) → `sub_ep5.py`(속삭임에 울림). `fx_ep5.js`: KEY(손바닥 열쇠), KBEAM(열쇠 → 바닥 빛줄기), HATCH(바닥 문 윤곽), DOORBACK, FLAME(손바닥 불꽃: 불꽃 모양 그림 + 깊이 무시. 더하기 빛 방식은 밝은 살·벽 위에서 하얗게 묻혀 안 보였음). fx_ep4 AMBER에 `AMBK`(어깨 위 주황 빛 크기, 5화 1.6)
- 배운 것: 벽 앞에 붙어 선 인물 얼굴은 방 쪽 카메라로는 옆·뒤통수만 나옴 → 벽 뒤(문 안쪽, z -2.9)에서 찍으면 벽이 안 보여 얼굴이 정면으로 나옴(어둠 속 무언가가 보는 시점). 이 컷에서는 GAP 빛을 0.25로 낮추고 HANDLE·HBAR를 숨김. 팔 자세 `hu`는 손등 방향(손바닥 위 = hu [0,-1,0])
- 손목: 케이 손 넣기 12~30°, 세리나 불꽃 26°, 베스 멈춤 42°

## 5~7화 대본(2026-12-12 사용자 승인 1)
- 6화 "이름": 세리나 어깨 주황 빛이 말함("Three of you." "The key opens the floor." "Two go down. One stays.") → 세리나 "I'll stay." / 케이 "No one stays alone." / 목소리 "Then no one goes." / 베스 "It's bargaining." 케이 "So are we." → 전구 꺼짐 → 세리나 "...Who turned off the light?" (18줄)
- 7화 "남는 것": 어둠 속 세리나 손바닥 불 → 베스 티아라가 떠올라 바닥 가운데에 남음("This stays." "I have three more.") → 목소리 "...Accepted." 전구 다시 켜짐 → 케이가 열쇠로 바닥 문 엶, 계단 → 픽시 먼저 → 목소리 "Bring the fire girl." → 세리나 "...Fire girl?" (19줄). 걷기 없어서 문턱에서 끝

## 촬영7 → "촬영8" 인수인계 (2026-12-12)
- 브랜치 `claude/keen-gauss-tlavo7`. 5화 "손" 영상을 보냄(스크래치라 사라짐). 사용자 선택: **6·7화를 이어서 한 번에 만들고 영상 두 편을 함께 보내기**(촬영8에서). 대본은 위 "5~7화 대본"(사용자 승인), 줄 그대로 쓴다
- 순서(화마다): lines.json(ep6_lines.json·ep7_lines.json) → tts.py(속삭임 'vo' 있음) → ep6.py/ep7.py(ep5.py를 늘림) → 시안 → 안어색할때까지 3회(손·팔 크게 잘라 보고 손목 각도 숫자 확인, WRIST 도구 `wrist.js`를 HELPX에 붙이고 POSTX로 찍기) → 영상 한 번 → sub_ep6/7.py → ffmpeg. 두 편 다 만든 뒤 함께 보냄. 시안은 사용자에게 보내지 않고 안에서 다듬음(5화와 같음)
- 다시 만들기: `bash group/rebuild_models.sh <스크래치>`(약 5분, 케이·베스·세리나 nude.json + Kokoro). 시안 판: `bash group/shoot_ep.sh <화> <스크래치> <이름> <시각들>`. 영상: `ep<화>.py <out> <목소리> all` → 4등분 → mk_ep1.py 4번 → group.js 4개 동시(약 2분 반) → 파일 이름을 이어 붙여 `sub_ep<화>.py frames` → ffmpeg(libx264 crf 20 + aac)
- 5화 끝 상태(6화 시작): 셋 다 문 앞 자리 PLB(케이 (0.05,-2.0) 방 쪽을 봄 0°/360°, 베스 (0.74,-1.28,-128), 세리나 (-0.72,-1.24,128)), 문 활짝(GAP 0.9), 바닥 문 HATCH 빛남(중심 (0,-0.95), 0.72×0.52), 픽시는 바닥 문 위, 주황 빛은 세리나 오른쪽 어깨(AMBK 1.6), 케이 오른손에 열쇠(KEY), 문 속 두 눈(EYES)
- 6화에서 새로 필요한 것: 주황 빛이 말할 때 밝아지며 맥박(AMBER 세기를 말소리 크기 env로), 전구 꺼짐(BULB(k)·SHOWBULB, 어두운 방 조명: 남는 빛은 바닥 문·주황 빛·문틈뿐 — 얼굴이 아예 안 보이지 않게 아주 약한 바탕빛)
- 7화에서 새로 필요한 것: 어둠 속 세리나 FLAME(5화 것 그대로, 빛 세기 키움), 베스 티아라가 머리에서 떠올라 바닥 문 가운데로 내려감(베스 모델 'tiara' 메시를 머리 뼈에서 떼어 옮기기), 전구 다시 켜짐, 열쇠를 바닥에 대면 바닥 문이 열림(HATCH 안쪽을 어둡게 + 아래에서 올라오는 빛 + 계단 몇 칸), 픽시가 아래로 쏙, 마지막에 아래 빛이 화면을 덮으며 끝(sub에서 흰색으로 서서히)
- 주의(5화에서 배움): 벽 앞 인물 얼굴은 문 안쪽(z -2.9) 카메라, 그 컷은 GAP 0.25·HANDLE/HBAR 숨김. 팔 `hu`는 손등 방향. 더하기 빛 스프라이트는 밝은 살·벽 위에서 안 보임 → 모양 그림 + 일반 섞기 + 깊이 무시. 고개(look)를 뒤로 돌리면 뒤통수만 찍힘
- 남은 일(나중에 물을 것): 5화 열쇠를 열쇠 모양으로 크게, 세리나 가슴 원뿔 모양 후보, 팔짱 다시 넣기, 걷는 동작

## 6화 "이름"·7화 "남는 것"(2026-12-12 촬영8, 각 34초 세로, 대본 위 "5~7화 대본"의 줄 + 빈 줄을 클로드가 채움)
- 6화(ep6_lines.json 18줄): 주황 빛(목소리 'vo')이 세리나 어깨에서 말함 → "I'll stay."(세리나 가슴에 손: 손동작 스킬 HEART 자세, 손목 4°) → "No one stays alone." → "Then no one goes." → 베스 "Speak for yourself."(티아라 반짝, 7화 복선) → 27.9 전구 깜빡이다 꺼짐 → "...Who turned off the light?"
- 7화(ep7_lines.json 19줄): 어둠 속 세리나 손바닥 불(FLAME 1.25) → "Something must stay." → 베스 티아라가 떠올라 방 바닥 가운데(전구 아래)에 섬 "This stays." "I have three more." → "...Accepted." 15.75 전구 켜짐 → 케이 열쇠 빛 → 바닥 문 뚜껑이 열리고 계단·아래 빛 → 픽시가 먼저 내려감 → 아래에서 "Bring the fire girl." → 세리나 "...Fire girl?" → 흰빛으로 덮으며 끝
- 도구: `fx_ep6.js` DARK(k,바탕)(방 조명만 줄임, 얼굴 바탕빛 0.06)·DIMFX(f)(효과 점광 줄이기, post 맨 끝)·AMBERL(점광 세기). `fx_ep7.js` TIARA(인물,k,[x,z],방향,띄움,빛)(바인드 자세 꼭짓점 + 머리 뼈×뼈역×바인드로 머리 자리 → 바닥에 똑바로)·HOPEN(바닥에 구멍(ShapeGeometry), 뚜껑, 계단 5칸, 아래 빛). `sub_ep6/7.py`(자막 칸 겹침 고침: 앞 조각은 0.06초 일찍 끝). `render_ep.sh <화> <스크래치>` 영상 한 번에(약 4분 반). `shoot_ep.sh`는 wrist.js·gest_hands.js도 붙임
- 배운 것: 주황 빛 같은 점광은 가까운 컷에서 얼굴을 하얗게 날림 → 카메라 거리로 크기(AMBK)·점광을 줄임. 전구만 끄면 문틈·바닥 문·픽시 점광 때문에 안 어두움 → DIMFX. 대화 상대를 볼 때 카메라는 그 상대 쪽(toward2(i, 보는 사람))에 둬야 옆얼굴이 안 됨. 아래를 보는 얼굴은 낮은 카메라. 앞을 가리키는 팔을 정면에서 찍으면 줄어 보여 사타구니 앞에 손을 내린 모양이 됨 → 위에서 비스듬히. 'attached' 스킨 메시의 정점 월드 변환은 뼈.matrixWorld × boneInverse × bindMatrix(메시 bindMatrixInverse는 오래된 값일 수 있음)

## 8화 "아래" 대본(2026-12-13 촬영9, 사용자 승인 1: 빠르게 고친 안, 18줄)
- 바닥 문 위: 세리나 "Why me?" → 베스 "Fire girl. Go." → 컷, 계단 아래 둥근 돌방·꺼진 화로(걷기 없이 컷으로 건너뜀)
- 목소리 "Light it." → 세리나 "Fine."(손바닥 불, 안 붙음) "It won't take." → 주황 빛 친구가 화로로 뛰어듦, 불이 확 붙고 벽에 문 셋 → "Hey! Come back!"
- 목소리 "Three doors. Each one costs." 케이 "Costs what?" 목소리 "Something you love." → 첫 문이 열려 위로 오르는 빛 → 베스 "That's the way out." 목소리 "Pay first."
- 케이 "Take the key."(열쇠를 내밀지만 문이 거절) 목소리 "Not yours. Hers." → 세리나 손바닥 불이 문으로 빨려 감 "My fire!" 베스 "Serina!"
- 첫 문 닫힘, 둘째 문에 불 → 케이 "It took her fire. And didn't open." 목소리 "That was the first door's price." 세리나 "...Then I want a refund."
- 9화 이후 줄기 후보(아직 안 고름): A 문마다 한 사람 / B 대가를 치르는 문(권장) / C 밖으로 나가는 길. 사용자 요청: 전개를 빠르게(한 화에 두세 걸음 이상)

- 도구(촬영9): `ep8.py`(3.4초에 아래 돌방으로 컷, 자리 PLD: 케이 (-0.82,0.12,140) 베스 (0.82,0.12,-128) 세리나 (0,0.38,180), 화로 HX (0,-0.35)) · `fx_ep8.js` ROOM8(on,흰빛)(콘크리트 방·생수병 숨기고 둥근 돌방 R 1.85, 판돌 바닥, +z 벽에 계단 입구) · HEARTH([x,z],불)(거친 돌 13개 + 재 + 불꽃 7개) · DOORS8([[빛,열림,붉음]x3])(0 가운데·1 오른쪽(+x)·2 왼쪽) · `sub_ep8.py`(화로 타닥·문 열림·거절·빨려 감 소리). `render_ep.sh 8`로 35초 영상
- 배운 것: 아래 방은 DARK(0.07~0.13, 0.05)로 어둡게 하고 화로 점광이 얼굴을 비추게. 화로 테를 밝은 원통으로 만들면 변기처럼 보임 → 어두운 거친 돌. 문 셋을 보여 주는 넓은 컷 말고는 뒷모습 컷을 줄이고 화로·문 쪽에서 얼굴을 찍음. 아래를 보는 얼굴은 카메라를 낮게(dy -0.35)
- 남은 점: 픽시가 넓은 컷에서 작은 흰 점, 주황 빛이 화로로 뛰어드는 컷(9.6~10.7)에서 빛이 작음, 세리나 불이 빨려 가는 컷의 팔이 뒤에서 보면 손 흔드는 모양

## 촬영8 → 다음 세션 인수인계 (2026-12-12)
- 브랜치 `claude/keen-gauss-tlavo7`. 6·7화 영상을 함께 보냄(스크래치라 사라짐). 다시 만들려면 `rebuild_models.sh` → 목소리 폴더 v6·v7에 ep6/7_lines.json을 lines.json으로 두고 tts.py → `render_ep.sh 6`·`render_ep.sh 7`
- 7화 끝 상태(8화 시작): 바닥 문 열림(뚜껑 열림, 계단, 아래 흰빛), 픽시는 아래로 내려감, 티아라는 방 바닥 가운데 (0,-0.05), 전구 켜짐, 세리나 어깨 주황 빛, 케이 오른손 열쇠
- 남은 점: 7화 케이 "The key." 컷에서 열쇠를 내미는 팔이 위에서 찍어 잘 안 보임, 바닥 문 둘레가 밝게 날리는 편, 넓은 컷에서 티아라가 날아가는 모습이 작음
- 남은 일(나중에 물을 것): 8화 대본(계단 아래), 5화 열쇠를 열쇠 모양으로 크게, 팔짱 다시 넣기, 걷는 동작(계단 내려가기에 필요)
- 2026-12-13 세리나 가슴 원뿔 모양 후보(bust_round.py: A 지금 / B K .5 T 1 / C K .8 T .95 / D K 1 T .9, 판은 bust_views.py)를 보여 줌 → 사용자가 **A 지금 그대로**를 고름. 이 일은 끝(남은 일 목록에서 뺌)

## 1화 새판 "깨어남" 사진(2026-12-13 촬영10, 사용자: 1화부터 B안으로 다시, 대본은 사용자가 새로 씀)
- **B안 = 인스타그램 올리기용(사용자 2026-12-13): 꼭지·아랫도리가 절대 보이지 않게 잘 가린다.** 세리나 가슴은 원래(A, nude.json)
- `wake.js`: BODY(yoga로 눕기·앉기·무릎), COVER(i,'r','chest')(팔뚝이 두 꼭지를 가로로 덮고 손바닥은 반대쪽 가슴) · COVER(i,'l','crotch')(손끝 아래), 목표는 바인드 몸에서 재어 spine_03·pelvis 스킨 변환으로 옮김. AIM(i,뼈,카메라 떨어짐,목표 dy,화각)으로 그 컷 카메라를 뼈에 맞춤
- `ep1b.py <out.json> [컷들]`(DIAG=lie|cover 점검 컷) → `HELPX="$(cat fx_ep2.js wrist.js gest_hands.js wake.js)" mk_ep1.py` → group.js(MODELS=nude.json,nude.json,nude_b.json). 10컷: 잠듦 넓게 → 케이 깸 → 베스 깸 → 케이 앎 → 케이 가림 → 세리나 가림 → 베스 가림 → 셋 앉음 → 일어남 → 섬
- 노출 점검: `EXPO=1`로 찍으면 꼭지 2·아랫도리 2(pub 위, vul 가랑이) 피부 점에 초록 작은 공(사람마다 파랑 0·30·55)이 붙고 `python3 expo.py 그림들`이 초록 픽셀을 센다(0이면 가려짐, 1~2는 공이 살갗 밖으로 삐져나온 가장자리). 빨강은 손톱과 헷갈려 쓰지 않는다
- 가리기 값: 가슴 손높이 dy(앉음 0.02, 베스 앉음 0.1, 서기 -0.1, 일어남 베스 0.06), 아래 손 서기 dy -0.06. 사람·자세마다 달라 컷을 바꾸면 EXPO로 다시 확인. COVER(..,{search:1})는 자동 찾기(아직 쓸모없음)
- 잠든 컷은 셋 다 웅크려 모로 누움(SIDE)+가리기, 세리나는 등을 보임(160°)
