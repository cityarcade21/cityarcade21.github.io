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

## 딥다크 표정(2026-12-12 발견)
- make_witch.sh로 만든 딥다크 몸에는 표정·입 모양 morph가 없다(윙크·입 벌림이 안 됨, 대화 영상 v1~v3에서 딥다크 입이 안 움직였음)
- 사진용으로 고친 법: make_witch.sh의 rig.py 줄 바로 뒤에 `python3 -I expr.py $M $O $O/model.json $O/r.json $O/r.json >/dev/null`를 넣은 복사본으로, `BUSTSD=`(가슴 둘레 면 나누기 끔 — 점 개수가 바뀌어 morph가 어긋남)까지 주고 만든다. 몸 morph 34개 생김
- 가까이 얼굴 찍기: 카메라를 원 안(얼굴에서 1.0m, 화각 15)에 두면 사이에 가리는 사람이 없고 얼굴 왜곡도 적다(0.5m·화각 30은 코가 커 보임). group/gen_face.py
