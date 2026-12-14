# MakeHuman 자료실 옷 215개(CC0) 케이에게 입혀 보기 (2026-12-14 자산3)

- 목록: assets.json `type=="clothes"`, `license=="CC0"`, 분류 속옷·드레스·상의·제복·바지·치마(Underwear, Gown/Robe, Shirt/T-shirt/Sweater, Uniform/Armor, Pants, Skirt) → 215개. 'Unsorted/other' 62개는 뺌
- 2956·3733·3734·3740은 자료실 파일이 404라 못 받음 → 211개
- 받기: `bash dlc.sh <폴더> <목록>`(목록 줄: `번호 종류 주소`, 두 줄로 나눠 동시에 받으면 약 15분)
- 맞추기: `FULL=1 KHAIR=<머리 1677 폴더> python3 -I fit2.py <mpfb/data> <기본재료> ../hero_v2.json <옷폴더> fitc` (몸 전체 + 케이 머리. 옷의 delete_verts는 json의 del로 넘겨 보기에서 몸 면을 숨김). 그림이 없는 옷은 mhmat의 diffuseColor를 `col`로 넣음
- 찍기: 저장소에서 `python3 -m http.server 8809` 뒤 `node cshot.js <스크래치> <사진폴더>`(정면·뒤), 묶음 `python3 csheet.py <스크래치>` → A~G(35개씩)
- 이름표: `clothlab.txt`(이름표 번호 분류 원래 이름). 묶음 사진에는 맨몸이 보이므로 저장소에 올리지 않는다(CLAUDE.md)
- 아직 게임에는 넣지 않음

## 게임 옷으로 넣기 (2026-12-14 자산3, 사용자 "전부 다 하기" + "한 벌씩 따로")
- `python3 -I mh2outfit.py <mpfb/data> ../hero_v2.json ../../../../room1009/outfits/base.json <옷폴더> ../../../../room1009/outfits/mh [번호...]` → `room1009/outfits/mh/<번호>.json`(모양) + `mh<번호>.jpg|png`(그림)
  - 자료실 몸(hero_v2 체형 ×0.913)과 게임 몸을 uv로 짝지어 점마다 이동값을 구하고, 옷 기준점에 그 이동을 더해 게임 몸에 맞춤. 살 밖으로 MIN(0.03) 띄움
  - 뼈 무게: 가까운 게임 몸 점 4개를 거리로 섞고, 몸에서 떨어진 천은 이웃끼리 30번 고르게(치마 밑단 찢어짐 방지)
  - 숨김(hide): 옷의 delete_verts에 해당하는 게임 몸 삼각형
- `python3 -I mhlist.py <스크래치> ../../../../room1009/outfits/mh` → `mh/list.json`(id mh<번호>, noHeel)
- 게임: 무작위 옷에는 안 들어감. `room1009/?outfit=mh<번호>`로만 입음(K.wear가 처음 mh 옷을 찾을 때 mh/list.json을 받음)
- 확인: `node gshot.js <사진폴더> mh12 mh22 …`(서버 8809)
