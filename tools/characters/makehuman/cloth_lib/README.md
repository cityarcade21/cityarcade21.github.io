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

## 신발·모자·장신구·보석·장갑 155개 (2026-12-14 자산4, 사용자 "전부 다 하기")
- assets.json CC0 clothes 중 `Shoes/Boots/Socks` 47·`Hat/Helmet` 37·`Accessory` 37·`Jewelry` 22·`Gloves` 15 = 158. 3735·3736·3739(신발)는 자료실 파일이 404 → 155개
- 받기: 자료실이 빨리 받으면 429(Too Many Requests) HTML을 파일 대신 준다. 한 줄씩 쉬며 받고 429면 다시 받는 스크래치 `dl2.py` 방식으로 받을 것(dlc.sh를 여러 개 동시에 돌리면 절반이 429로 깨짐)
- 변환은 옷과 같음(`mh2outfit.py`). 신발은 모양 json에 `"noBase":["slippers"]`를 넣어 기본 슬리퍼를 숨김. 3555(The Moon)는 delete_verts가 몸 전체라 hide를 비움
- 이름표 `acclab.txt`(H01~L15, 옷 A~G 다음). `mhlist.py <assets.json> <outdir>`가 clothlab·acclab을 함께 읽어 list.json(366벌)
- 게임 확인 `node gshot2.js <사진폴더> <번호목록파일>`: 한 페이지에서 K.wear로 갈아입히며 찍음. 한 페이지를 오래 쓰면 가슴이 옆으로 넓어지는 일이 있어 15개마다 새로 연다
- 2026-12-14 자산5: 사용자가 고른 15벌만 room1009/outfits/mh/에 남기고 나머지는 지움(다시 만들려면 위 방법으로 받아 mh2outfit.py). 휴대폰용 묶음 사진은 oshot.js·osheet.py, 한글 이름 clothlab_ko.txt·acclab_ko.txt
