# 케이 새 옷 10종 시험본 (2026-12-12 의상2)

시안 `docs/mockups/kay_outfits_new10.jpg`(그림) → 케이에 입힌 시험본 `docs/mockups/kay_outfits_new10_try1.jpg`.
아직 게임(room1009/outfits, list.json)에는 넣지 않았다.

- `dress.py`: `../cocktail.py`를 시험용으로 고친 것(NAME 조각 이름, HEM>3.3이면 짧은 윗옷, NK=6 V넥, 긴 소매 CAP·SRS·SLB, 옆트임 SLITY·SLITA·SLITW, AFROM 퍼지기 시작 높이, 출력 옆에 그림용 `.meta`)
- `lib.py`: 그림 칠하기(Tex: 각도 a·높이 y·윗선 거리 dtop로 칠함), 장신구(tube·sphere), 살에 붙는 옷(tights), 합치기(save)
- `b1.py` A 산타·B 차이나·C 메이드·D 테니스·E 한복 / `b2.py` F 라이더·G 간호사·H 치어리더·I 요가·J 데님 (`python3 b1.py A` 처럼 한 벌만도 됨)
- 돌리는 법: `pip install scipy` → 스크래치에 `gen/`(이 폴더 파일)과 `ow/`(room1009/outfits 전체 + lib/three.min.js + ../view.html)를 나란히 두고 `python3 gen/b1.py`, `python3 gen/b2.py` → `ow/n_<옷>.json`이 생김 → `ow`에서 http.server를 켜고 `view.html?base=base.json&outfit=n_santa.json&cam=full&t=2`로 찍기
