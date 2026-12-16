# 새 인물 KING 후보: 위대한 왕 26명 3D 시안 (2026-12-12, 게임에는 아직 넣지 않음)

- 사용자 요청 "새로운인물 킹" → "역사상 위대한왕 전부다" → "3d인물로". 26명(A 세종대왕 ~ Z 솔로몬) 값은 `kings.json`
- 만들기: `bash make_king.sh <재료폴더> <출력폴더> <왕 id>`(재료는 `../README.md` 1번, 한 명 약 15초). 사진: `MHDIR=<출력> MODEL=king.json python3 ../gallery/run.py shots.json <접두어>`(전신 비스듬히 + 얼굴)
- `prep_king.py`: 나이·근육·체중·인종 목표값을 섞어 cfg.json, 나이대·인종 피부 그림을 섞음, 머리털·신발 색
- `dress_king.py`: 몸 그림에 옷을 3D 위치로 칠함(곤룡포 용 원, 군복 단추·깃, 사슬·비늘 갑옷, 흉갑, 금 무늬, 띠, 이집트 목걸이 등) + 조각(긴 옷자락 skirt, 망토 cape, 수염 beard·mus, 관·모자). 모자 종류 `hat.t`: crown(points·crenel·octa·byz) ikseon gat helmet fur diadem laurel nemes bicorne tricorne flatcap mian qing turban turbanbig coifcrown indian
- 시안 그림은 스크래치에서만 보냄(`kings_3d.jpg`)
- 위인 13~31번(장군·전사·과학자 19명): `figures.json`, `LOOKS=king/figures.json bash king/make_king.sh <재료> <출력> <id>`. 더한 것: 여자 몸(sex), 피부 칠(skintint), 대머리(bald), 무늬 suit·plate·leather·tartan, 모자 scholar·softcap·topknot·투구 볏(crest), 허리 칼(katana), 옷자락 hem 'hip'(양복 윗도리)
- 다듬기(2026-12-12 사용자 선택: 뉴턴·오딘·아테나): 옷 껍질 `cloth`(옷 입은 살갗을 매끈하게 편 껍질에 몸 그림을 씌움), 네 방향 사진 `shots4.json`. 손 소품 `prop`(spear·trident·bident·bolt·club·caduceus)은 오른손 아래팔과 나란히 세움

## 새 인물 존윅풍 (2026-12-16, 세션 "새인물 존윅")

- 존윅 그대로가 아닌 그 분위기의 새 인물. 콘셉트 C(연필 한 자루) + 사용자 지시 "연필 대신 권총", "장례식용 검은 정장"
- 값 `wick.json`(W_A 깔끔 / W_B 수염 자국 / W_C 동양인 / W_D 큰 체격, 사용자 선택 D + "단발머리" → W_E bob01 안으로 말림 / W_F bob02 일자, 옷 껍질 띄움 0.22). `LOOKS=king/wick.json bash king/make_king.sh <재료> <출력> W_A`, 사진 shots4.json
- 더한 것(dress_king.py): 손 소품 `pistol`(총구 아래, 손잡이 손바닥 안), 수염 `stubble`(조각 없이 칠, a=진하기), 양복 깃 색 `lapel`·폭 `lapw`
- 사용자 "5대5단발"(2026-12-16): W_F(bob02)를 만든 뒤 `CUT=9.95,1.15,1.0 SWEEP=0.75,10.95,9.9,1.0 python3 king/hair_mirror.py <W_F king.json> <out> 1` (오른쪽 절반을 거울로 복사해 가운데 가르마 + 앞머리를 양옆으로 넘김)
- 확정(2026-12-16 사용자 "1 근육50% 안어색개선"): `wick.json` W_G = D 체격 근육 0.5, bob02 + 5:5(가르마 줄 `part` 칠, ∧ 이마선), 윗도리 자락 flare 0.2, 옷 껍질 0.14, 자락 끝선 검정(trim), 권총 굵기 w 1.35. `S=<재료> bash king/make_wick.sh 4 0,0,0`(앞머리 자르기 없음, SWEEP 0.75). 남은 흠: 목둘레 옷 껍질 테두리가 들쭉날쭉, 머리카락 광택
- 보류(2026-12-16 사용자 "일단 홀딩"): 잭과 차별화 질문(1 나이·흰머리 / 2 긴 코트 / 3 검은 셔츠 / 4 세계관만 / 5 전부) 답 없이 멈춤. 확정 사진은 W_G 4회차
