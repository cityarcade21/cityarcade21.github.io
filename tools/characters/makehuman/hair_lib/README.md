# MakeHuman 자료실 머리 38개(CC0) 케이에게 씌워 보기 (2026-12-14 자산3)

- 목록: assets.json에서 `category=="Hair"`, `license=="CC0"` → 38개. 3738 'SR Scalp 01'은 자료실 파일이 404라 못 받음 → 37개
- 받기: 번호별 `files`의 mhclo·obj·diffuse·mhmat (http→https, 빈칸 %20)
- 맞추기: `python3 -I hairfit.py <mpfb/data> <기본재료> ../hero_v2.json <머리폴더(번호별)> <fit>` → fit/common.json(케이 어깨 위·눈·눈썹·속눈썹) + fit/<번호>.json
  - 126은 그림을 `princessirulanwig.png`로, 1404는 그림 없이(mhmat이 diffuse false) 바꿔 찍음. 126은 obj 점이 맞춤 파일보다 많아 넘치는 면은 버림
- 찍기: 저장소에서 `python3 -m http.server 8809` 뒤 `node hshot.js <스크래치(fit·code/view.html·dl/hair 있는 곳)> <사진폴더>` (정면·35도)
- 이름표: `hairlab.txt`(A01~A20·B01~B17, 묶음 사진과 같음)
- 아직 게임에는 넣지 않음. 고른 머리를 케이에 넣으려면 hero_v2.json의 hair part(`comm/h<번호>`)를 바꾸고 make_reel_hi.sh 흐름(hairtex_any·hairao 등)을 탄다
