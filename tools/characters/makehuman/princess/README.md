# 공주 (새 캐릭터, 2026-12-11 시작, 게임에는 아직 넣지 않음)

- 사용자 선택: 콘셉트 시안 `docs/mockups/princess_char.png` 후보 A(정통 드레스 공주). 이름 LILY·문구는 임시. 실제 공주 캐릭터를 닮게 하지 않음(분홍 드레스+금발은 피하려고 갈색 올림머리)
- 만들기: `python3 make_princess.py <저장소>/room1009/outfits <출력> looks/v1.json` → `<출력>/princess.json`. 사진: `MHDIR=<출력> MODEL=princess.json python3 ../gallery/run.py ../jack/stand_shots.json <접두어>`. 재료 내려받기는 필요 없음(scipy·PIL만)
- 지금은 케이의 게임용 기본 몸(room1009/outfits/base.json)을 빌림 → **얼굴이 케이**. 새 얼굴·몸은 아직 안 만듦
- 드레스: `../outfits/cocktail.py`를 길게 뽑아(NK=3 캡 소매, NK=0 어깨 드러냄) 종 모양으로 부풀리고 큰 주름. 치마는 골반 뼈에만 묶고 속 다리 면은 지움(다리가 치마를 뚫을 일이 없음). 퍼프 소매는 캡 소매를 부풀림
- 장갑은 몸 그림에 흰색 칠, 머리는 케이 단발을 갈색으로 물들이고 둥근 쪽(bun) 추가, 티아라는 얇은 판 한 겹(가까이서 종이 같음)
- 3D 후보 4개 `docs/mockups/princess_3d_v1_4.jpg`(looks/v1~v4.json): 1 분홍 / 2 라벤더·은 티아라 / 3 어깨 드러냄·더 풍성 / 4 종아리 길이 민트(맨발 상태, 구두 없음)
- 남은 일: 사용자 선택 뒤 얼굴 새로 만들기, 티아라 입체, 구두, 운전석에 앉을 때 치마, 게임용 줄이기(지금 삼각형 약 4만), 게임 연결
