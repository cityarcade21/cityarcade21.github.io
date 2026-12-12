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
- 대본: `pixie_script.md`. 남은 일: 말할 때 입(talk mouth-open을 약 1/3로, 오므림 섞기, 항상 섞던 smile 빼기) 세기 3~4개 비교 → 90초 영상(anim5.py를 새 대본·동작·점프에 맞게 고침, sub4.py 영어 해석 바꿈). 딥다크 가슴 아래 날카로운 그림자 선(옆 조명 sideL 그림자) 고치기

## 딥다크 표정(2026-12-12 발견)
- make_witch.sh로 만든 딥다크 몸에는 표정·입 모양 morph가 없다(윙크·입 벌림이 안 됨, 대화 영상 v1~v3에서 딥다크 입이 안 움직였음)
- 사진용으로 고친 법: make_witch.sh의 rig.py 줄 바로 뒤에 `python3 -I expr.py $M $O $O/model.json $O/r.json $O/r.json >/dev/null`를 넣은 복사본으로, `BUSTSD=`(가슴 둘레 면 나누기 끔 — 점 개수가 바뀌어 morph가 어긋남)까지 주고 만든다. 몸 morph 34개 생김
- 가까이 얼굴 찍기: 카메라를 원 안(얼굴에서 1.0m, 화각 15)에 두면 사이에 가리는 사람이 없고 얼굴 왜곡도 적다(0.5m·화각 30은 코가 커 보임). group/gen_face.py
- 100장 무작위 장면(2026-12-12): `python3 gen100.py <out.json> gen_act.py <시드>` — 대화 25·앉기 20·점프 15·춤 20·섞기 10·얼굴 10, 카메라 wide/med/two/low/high 섞음, 표정은 웃음 없이(neutral·focus·smug·surp2·윙크). 점프 med는 머리가 잘리기 쉬워 tgt를 0.45 올리고 화각 1.45배로 다시 찍음, 손이 남의 가슴에 겹쳐 보이는 컷은 카메라 각도를 45° 돌려 다시 찍음
- 100장 두 번째(2026-12-12): `python3 gen100b.py <out.json> gen_act.py gen100.py ../witch/shots_yoga20.json <시드>` — 요가 20·눕기 12·무릎 꿇기/정좌/무릎 안기 12·스트레칭 12·걷기 10·대화/춤/점프 24·얼굴 옆모습 10, 빛 day/sunset/dusk/warm 섞음. 고친 것: 요가 med는 몸이 잘려 넓게, 걷기는 보폭 크게·옆에서, 얼굴 컷은 주인공 말고 팔 내림(남의 손이 얼굴 가림). mk.py에 post0(CIRCLE 뒤 위치 덮어쓰기)
- 1000장(2026-12-12): gen100(짝수 묶음)·gen100b(홀수 묶음)를 시드 101+7b로 10번 → `fixall.py <장면.json> <시드>`(요가 med→넓게, 점프 med 위로, 얼굴 컷 남의 팔 내림, 걷기 보폭·옆 카메라) → mk.py → group.js. 100장 렌더 약 40초
