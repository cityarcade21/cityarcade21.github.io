# 메이 확인 사진 도구(2026-12-18 메이8)
저장소 뿌리에서 `python3 -m http.server 8811` 켜고(끝나면 끄기) 이 폴더에서 실행. 결과는 v/ 같은 스크래치 폴더에.
- `vshot.js <out.png> <옷json 주소> <texmap> [cam]`: tools/characters/makehuman/outfits/view.html(세운 자세). 환경값 BASE=바탕 모델 주소(기본 /chars/mayparker/maybare_game.json), QX="&ry=40&cd=3.0&cy=1.3&ly=1.2"(cam back3일 때 돌림·카메라), DPR=2. view.html은 three.min.js가 같은 폴더에 있어야 함 → `ln -s ../../../../lib/three.min.js tools/characters/makehuman/outfits/three.min.js`(커밋하지 말고 끝나면 지움). texmap 그림 주소는 옷 json 폴더 기준(메이 옷: `../uni/<그림>`, 케이 옷: `../../kay/outfits/<그림>`)
- `rshot.js <out.png> "char=mayparker&mayfit=uni_nB&mayhair=up1"`: Room1009
- `cshot.js <out.png> "mayfit=uni_dA"`: 카지노 로비에 메이 세워 찍기
- `dshot2.js <out.png> "dance/?t=2.5&c=mayparker&fit=uni_dB&move=shimmy"`: 댄스(뒤에서 보임)
- 실제 주소로 찍으려면 스크립트 안 주소를 https://cityarcade21.com/ 으로 바꿈
