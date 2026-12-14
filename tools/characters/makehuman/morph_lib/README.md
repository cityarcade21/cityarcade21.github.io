# 자료실 조절값·피부·눈썹·속눈썹·손톱 미리보기 (2026-12-14 자산4)
- 대상: assets.json CC0 `type=="target"` 326개(214·3146 자료실 404 → 324), `type=="skin"` 127개(1062·1443·1444·2491·3153은 그림 없음 → 122), clothes `Eyebrows` 15·`Eyelashes` 7·`Nails` 8
- `python3 -I prev.py <mpfb/data> <기본재료> ../hero_v2.json <머리 1677 폴더> <받은 폴더 cloth> <items.json> <out>` → `common.json`(케이 체형 전체 점 P와 몸·눈·눈썹·속눈썹·머리의 mhclo 맞춤 정보) + `<번호>.json`(조절값 점 이동 / 피부 그림 / 눈썹 등 맞춤 정보)
- `view3.html`: 조절값을 P에 더한 뒤 눈·눈썹·머리를 다시 맞춰 그림. 화면 face(얼굴 정면·40°)·full(전신 정면·옆)·hand(오른손)
- 찍기: 스크래치 `shot3.js`(cloth_lib/cshot.js와 같은 방식, VIEW=view3.html), 묶음 사진 이름표 T001~(조절값)·S001~(피부 등)
- 묶음 사진에는 맨몸이 보이므로 저장소에 올리지 않는다(CLAUDE.md)
