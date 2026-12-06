# Room1009 K 고해상도 몸 시안 도구 (어려운 일 4, 2026-12-06, 아직 적용 전)

- 몸 만들기: claude/kay-11의 tools/characters/makehuman 폴더에 claude/kay-hard3의 outfits/ 폴더를 복사하고 make_base_hi.sh를 outfits/에 둔 뒤
  `HI=1 bash outfits/make_base_hi.sh <mpfb/data> <기본재료> <작업폴더> <출력폴더>` (재료 주소는 makehuman/README.md 1번, scipy 필요). 줄이기(decimate)를 건너뛰고 영상용 순서(reweight·palmfill·corrective·armtwist·glute·thigh·calf·handtone)를 거친, 발·몸통 속까지 있는 몸(body 14,517점)
- 옷 옮기기: `PEAK='[0.49,0.935,-0.985]' NOMORPH=1 [GLUTE=뒤로cm WIDE=한쪽옆cm] python3 r9hi.py room1009/outfits <새 base.json> <출력 폴더>`
  옷 모양 파일은 그대로 두고, 몸 차이를 옷 점에 옮기고 hide(몸 면 번호)·morph(몸 점 번호)를 새 몸 번호로 바꾼다
- 찍기: vshot.js(view.html, 폴더별 비교), pshot.js(실제 페이지에 outfits 폴더만 바꿔 끼워 찍고 프레임 수 재기)
- 시안: docs/mockups/r1009_hi_model.jpg(1 지금, 2 고해상도), r1009_hi_hips.jpg(0 그대로, 1 조금, 2 보통, 3 많이 / 위부터 앞·옆·뒤)
