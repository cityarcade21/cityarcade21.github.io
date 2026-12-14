# MakeHuman 자료실 옷 215개(CC0) 케이에게 입혀 보기 (2026-12-14 자산3)

- 목록: assets.json `type=="clothes"`, `license=="CC0"`, 분류 속옷·드레스·상의·제복·바지·치마(Underwear, Gown/Robe, Shirt/T-shirt/Sweater, Uniform/Armor, Pants, Skirt) → 215개. 'Unsorted/other' 62개는 뺌
- 2956·3733·3734·3740은 자료실 파일이 404라 못 받음 → 211개
- 받기: `bash dlc.sh <폴더> <목록>`(목록 줄: `번호 종류 주소`, 두 줄로 나눠 동시에 받으면 약 15분)
- 맞추기: `FULL=1 KHAIR=<머리 1677 폴더> python3 -I fit2.py <mpfb/data> <기본재료> ../hero_v2.json <옷폴더> fitc` (몸 전체 + 케이 머리. 옷의 delete_verts는 json의 del로 넘겨 보기에서 몸 면을 숨김). 그림이 없는 옷은 mhmat의 diffuseColor를 `col`로 넣음
- 찍기: 저장소에서 `python3 -m http.server 8809` 뒤 `node cshot.js <스크래치> <사진폴더>`(정면·뒤), 묶음 `python3 csheet.py <스크래치>` → A~G(35개씩)
- 이름표: `clothlab.txt`(이름표 번호 분류 원래 이름). 묶음 사진에는 맨몸이 보이므로 저장소에 올리지 않는다(CLAUDE.md)
- 아직 게임에는 넣지 않음
