# 베스 38인치 가슴 점검표 맞춤(2026-12-17 가슴 스킬 3)
- 바탕: 게임 베스 맨몸(chars/bess/outfits/mh138.json skin + hero_game 머리) → tools/bess_bust_fit.py TB=38(SKIPA=1 MM=skin NUDE=...)
- chk8.py: 점검표(ideal.md 8번) 재기(위:아래, 윗극 부풂, 꼭지 높이-위팔 가운데, 꼭지 사이, 앞으로, 밑주름-꼭지). mz.py: 둘레(인치, bsf.py 필요)
- upper.py 입력 출력 세기: 윗극 곧게. lift.py 입력 출력 올림: 덩어리만 위로
- 후보: A 38 그대로(위:아래 47:53, 윗극 부풂 2.4cm) / B upper .5(1.3cm) / C upper 1(1.0cm) / D lift .06+upper 1(45:55, 꼭지=위팔 가운데, 밑가슴 25.2인치)
