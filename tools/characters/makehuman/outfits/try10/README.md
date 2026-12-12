# 케이 새 옷 10종 시험본 (2026-12-12 의상2)

시안 `docs/mockups/kay_outfits_new10.jpg`(그림) → 케이에 입힌 시험본 `docs/mockups/kay_outfits_new10_try1.jpg`.
아직 게임(room1009/outfits, list.json)에는 넣지 않았다.

- `dress.py`: `../cocktail.py`를 시험용으로 고친 것(NAME 조각 이름, HEM>3.3이면 짧은 윗옷, NK=6 V넥, 긴 소매 CAP·SRS·SLB, 옆트임 SLITY·SLITA·SLITW, AFROM 퍼지기 시작 높이, 출력 옆에 그림용 `.meta`)
- `lib.py`: 그림 칠하기(Tex: 각도 a·높이 y·윗선 거리 dtop로 칠함), 장신구(tube·sphere), 살에 붙는 옷(tights), 합치기(save)
- `b1.py` A 산타·B 차이나·C 메이드·D 테니스·E 한복 / `b2.py` F 라이더·G 간호사·H 치어리더·I 요가·J 데님 (`python3 b1.py A` 처럼 한 벌만도 됨)
- 돌리는 법: `pip install scipy` → 스크래치에 `gen/`(이 폴더 파일)과 `ow/`(room1009/outfits 전체 + lib/three.min.js + ../view.html)를 나란히 두고 `python3 gen/b1.py`, `python3 gen/b2.py` → `ow/n_<옷>.json`이 생김 → `ow`에서 http.server를 켜고 `view.html?base=base.json&outfit=n_santa.json&cam=full&t=2`로 찍기

## 라이더와 나라별 옷 (2026-12-12, 시험본 `docs/mockups/kay_outfits_world_try1.jpg`)

- `b3.py`: 기모노(kimono)·스코틀랜드 킬트(scot)·아오자이(aodai)·디른들(dirndl)·플라멩코(flamenco)·사리(sari)·훌라(hula). `python3 b3.py aodai` 처럼 한 벌만도 됨. 라이더는 `b2.py F` 그대로
- dress.py에 더한 것: `SLITAS`(트임 여러 곳, 각도 쉼표 목록), `SLITKEEP=0`(트임 쪽 다리 살을 남기지 않음), `NK=7`(한쪽 어깨)
- 아오자이 바지: 있던 넓은 바지는 앞판을 뚫고 나와서 살에 붙는 바지(tights)로 바꿈

## 나라별 옷 8종 더 (2026-12-12, 시험본 `docs/mockups/kay_outfits_world_try2.jpg`)

- `b4.py`: 러시아 사라판(russia)·네덜란드(dutch)·멕시코(mexico)·그리스 키톤(greece)·이집트(egypt)·미국 카우걸(usa)·태국 쑤타이(thai)·몽골 델(mongol)
- 신발 색은 찍을 때만 바꿈: 보기 화면 주소에 `&btex=slippers:clog.jpg`(네덜란드), `&btex=slippers:boot.jpg`(미국·몽골). 게임에 넣으려면 신발 조각을 따로 만들어야 함
- `vshot.js`: 보기 화면 찍기(`node vshot.js --multi 저장.jpg "outfit=n_usa.json&cam=full&t=2" ...`, 선명하게는 `SC=2`). ow 폴더에서 `python3 -m http.server 8822`를 켠 뒤 쓰고, 끝나면 끈다
- 긴 소매 옷은 어깨가 각지지 않게 `XSH=1.75 SHB=0.05 CAP0=0.06`(소매를 어깨 아래에서 시작)
- 승인되어 Room1009에 넣은 것: 라이더(`b2.py F` → room1009/outfits/rider.json), 기모노(`b3.py kimono` → kimono.json). 넣는 법: `ow/n_<옷>.json`을 `<옷>.json`으로, 그림과 함께 room1009/outfits에 복사하고 list.json에 항목 추가
