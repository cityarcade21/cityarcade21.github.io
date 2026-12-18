# ※ chk8.py·mz.py·gap.py와 tools/bess_bust_fit.py·bess_size_fit.py·bess_bust36.py는 2026-12-18 지움(재기는 tools/body_size.py 하나만, 예전 것은 git d271d79). 아래는 기록.
# 베스 38인치 가슴 점검표 맞춤(2026-12-17 가슴 스킬 3)
- 바탕: 게임 베스 맨몸(chars/bess/outfits/mh138.json skin + hero_game 머리) → tools/bess_bust_fit.py TB=38(SKIPA=1 MM=skin NUDE=...)
- chk8.py: 점검표(ideal.md 8번) 재기(위:아래, 윗극 부풂, 꼭지 높이-위팔 가운데, 꼭지 사이, 앞으로, 밑주름-꼭지). mz.py: 둘레(인치, bsf.py 필요)
- upper.py 입력 출력 세기: 윗극 곧게. lift.py 입력 출력 올림: 덩어리만 위로
- 후보: A 38 그대로(위:아래 47:53, 윗극 부풂 2.4cm) / B upper .5(1.3cm) / C upper 1(1.0cm) / D lift .06+upper 1(45:55, 꼭지=위팔 가운데, 밑가슴 25.2인치)
- 모은 물방울(2026-12-17 사용자 "37인치 38인치 모은가슴 물방울로"): nude<37|38> → upper.py 1.0 <채움 .03|.06> → lift.py .06 → gather.py .25(안쪽 경계만 2.5cm 가운데로, 꼭지 그대로). A 37·.03 / B 37·.06 / C 38·.03 / D 38·.06. 밑가슴 25.4~25.8인치. upper 세기 1보다 크면 윗극 위끝에 가로 주름이 생김
- **확정(2026-12-17 사용자 "1")**: 36.2인치 모은 물방울 = 게임 베스(0.508)에 tools/bess_bust_fit.py TB=36.17 → upper.py 1.0 .03 → lift.py .06 → gather.py .25(셋 다 skin 한 메시 기준, 꼭지 자리는 skin에서 찾음). 잰 값 36.2-25.9-22-34인치, 위:아래 49:51, 꼭지 사이 19.5cm. 게임 반영은 어려운 일 31에 넘김
- **게임 반영(2026-12-17 어려운 일 32)**: `tools/bess_bust36.py`가 위 네 단계를 하나의 변형으로 묶어 chars/bess에 넣음(옷은 gather 대신 살 높이만 따라감). 자세한 것은 그 파일 머리말과 HANDOFF
