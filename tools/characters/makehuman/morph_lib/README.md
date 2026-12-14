# 자료실 조절값·피부·눈썹·속눈썹·손톱 미리보기 (2026-12-14 자산4)
- **2026-12-14 자산5: 게임의 조절값(?morph, room1009/outfits/mhm/)은 뺐음.** 다시 넣으려면 아래 mh2game.py(ONLYMORPH=1)로 만들고 index.html의 qM 코드를 되살림(커밋 dbf680d 이전 참고)
- 대상: assets.json CC0 `type=="target"` 326개(214·3146 자료실 404 → 324), `type=="skin"` 127개(1062·1443·1444·2491·3153은 그림 없음 → 122), clothes `Eyebrows` 15·`Eyelashes` 7·`Nails` 8
- `python3 -I prev.py <mpfb/data> <기본재료> ../hero_v2.json <머리 1677 폴더> <받은 폴더 cloth> <items.json> <out>` → `common.json`(케이 체형 전체 점 P와 몸·눈·눈썹·속눈썹·머리의 mhclo 맞춤 정보) + `<번호>.json`(조절값 점 이동 / 피부 그림 / 눈썹 등 맞춤 정보)
- `view3.html`: 조절값을 P에 더한 뒤 눈·눈썹·머리를 다시 맞춰 그림. 화면 face(얼굴 정면·40°)·full(전신 정면·옆)·hand(오른손)
- 찍기: 스크래치 `shot3.js`(cloth_lib/cshot.js와 같은 방식, VIEW=view3.html), 묶음 사진 이름표 T001~(조절값)·S001~(피부 등)
- 묶음 사진에는 맨몸이 보이므로 저장소에 올리지 않는다(CLAUDE.md)

## 게임에 넣기 (2026-12-14 자산4, 사용자 ③ 1·④ 1 "전부 넣되 주소로만")
- 번호표: `morph_list.txt`(T001~T323), `skin_list.txt`(S001~S152). 기계용 `kay_morph_labels.txt`·`kay_skin_labels.txt`(라벨 자료실번호 종류 분류 | 이름)
- `SYS=<기본재료> KHAIR=<머리 1677> PREV=<prev 폴더> python3 -I mh2game.py <mpfb/data> ../hero_v2.json room1009/outfits/base.json <cloth> kay_morph_labels.txt kay_skin_labels.txt room1009/outfits` (ONLYMORPH=1이면 조절값만)
  - T: `outfits/mhm/T….json` = {body:[게임 몸 점, dx,dy,dz, nx,ny,nz], parts:{eyes|brows|lashes|teeth|tongue|hair|earrings:[점,dx,dy,dz]}}. 게임 몸 점↔MH 점은 uv로 짝, ×0.913. 눈·눈썹·속눈썹·이·혀·머리는 MH mhclo 맞춤을 다시 계산해 따라감(눈이 커지는 조절값에서 눈알도 커짐). 귀걸이는 가까운 몸 점을 따름. 몸 점이 안 바뀌는 10개(T073·T074·T094·T095·T100·T101·T135·T263·T272·T273)는 파일 없음
  - S: 피부는 `outfits/mhs/S….jpg`(몸 그림 1024), 눈썹·속눈썹·손톱은 `mhs/S….json`({kind, mesh}, cloth_lib/mh2outfit.py로 MIN 0.004) + 그림
- 게임(`room1009/index.html` K.wear 앞): `?morph=T028` → K.xm(몸은 K.wear의 morph에 더하고, 다른 조각은 점·pb에 더함). `?skin=S003` → 몸 그림 바꿈, 눈썹·속눈썹은 새 조각을 붙이고 기본 조각 숨김(K.nb0), 손톱은 붙이기만. `?outfit=`과 함께 쓸 수 있음
- 옷은 조절값을 따라 움직이지 않음(몸을 크게 바꾸는 번호에서는 옷이 살에 묻힐 수 있음)
- 게임 화면 묶음 사진(2026-12-14 자산5): 로컬 서버 8809 켠 뒤 `node gmshot.js <폴더> 5 base T001 …`(비키니 bikini_01, 얼굴·정면·옆) → `python3 gmsheet.py <폴더> kay_morph_labels.txt <출력> <한국시간>`(저장소 루트에서 실행, 20칸씩). 게임에 없는 10개(T073 T074 T094 T095 T100 T101 T135 T263 T272 T273)는 뺌
- 옷 없는 몸·휴대폰용 한글 묶음 사진(2026-12-14 자산5): `node gmshot_nude.js <폴더> 5 base T001 …`(halter 모양을 빈 옷으로 바꿔 끼움, 얼굴·정면·옆·뒤) → `python3 gmsheet_ko.py <폴더> kay_morph_labels_ko.txt <출력> <한국시간>`(1080×1920, 한 장 3개, 한글 이름 kay_morph_labels_ko.txt). 맨몸 사진은 커밋하지 않음
