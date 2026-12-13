# 손동작 1000장 도구(2026-12-12 손동작개선2)
- 준비: group/README.md "모델 준비"로 `$S/m/kay`·`$S/m/bess`·`$S/m/se`에 nude.json, `$S/ep2`에 ep2 목소리(lines.json + tts.py, Kokoro), 작업 폴더 `mkdir -p $S/h`(스크립트는 저장소에서 바로 실행, 절대 경로로)
- `S=<스크래치> bash <저장소>/tools/characters/makehuman/group/gest_tools/run4.sh k1` → `$S/h/k1/`에 1000장 + k1.log(LOG 숫자) → `cd $S/h && python3 <gest_tools>/sheet10.py k1` → 검토 묶음 k1_g0~g9.jpg(동작마다 한 줄 10칸)
- 검토: Sonnet 에이전트 두 개에 g0~g4·g5~g9, intent.txt(동작 뜻)와 "적지 말 것"(hand-gesture 스킬)을 함께 준다
