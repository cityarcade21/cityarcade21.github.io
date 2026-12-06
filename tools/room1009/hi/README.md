# Room1009 K 고해상도 몸 도구 (어려운 일 4·5, 2026-12-06 적용: 사용자 선택 고해상도+표정·이·혀, 엉덩이·골반 1번)

- 몸 만들기: claude/kay-11의 tools/characters/makehuman 폴더에 claude/kay-hard3의 outfits/ 폴더를 복사하고 make_base_hi.sh를 outfits/에 둔 뒤
  `HI=1 bash outfits/make_base_hi.sh <mpfb/data> <기본재료> <작업폴더> <출력폴더>` (재료 주소는 makehuman/README.md 1번, scipy 필요). 줄이기(decimate)를 건너뛰고 영상용 순서(reweight·palmfill·corrective·armtwist·glute·thigh·calf·handtone)를 거친, 발·몸통 속까지 있는 몸(body 14,517점)
- 옷 옮기기: `PEAK='[0.49,0.935,-0.985]' NOMORPH=1 [GLUTE=뒤로cm WIDE=한쪽옆cm] python3 r9hi.py room1009/outfits <새 base.json> <출력 폴더>`
  옷 모양 파일은 그대로 두고, 몸 차이를 옷 점에 옮기고 hide(몸 면 번호)·morph(몸 점 번호)를 새 몸 번호로 바꾼다
- 찍기: vshot.js(view.html, 폴더별 비교), pshot.js(실제 페이지에 outfits 폴더만 바꿔 끼워 찍고 프레임 수 재기)
- 시안: docs/mockups/r1009_hi_model.jpg(1 지금, 2 고해상도), r1009_hi_hips.jpg(0 그대로, 1 조금, 2 보통, 3 많이 / 위부터 앞·옆·뒤)

## 적용한 값 (2026-12-06 어려운 일 5)

- `CLR=0.08 PEAK='[0.49,0.935,-0.985]' GLUTE=1 WIDE=0.5 python3 r9hi.py room1009/outfits <새 base.json> <출력>` (NOMORPH 없이 → 몸·눈썹·속눈썹·이·혀에 표정 morph 37개가 들어 있음. 페이지에는 아직 표정을 쓰는 코드가 없음)
- r9hi.py에 더한 것: 옮긴 뒤 새 몸에 파묻힌 옷 점을 밖으로 민다(CLR, 옛 몸에서 떠 있던 만큼까지). 몸을 줄이는 morph가 있는 옷(knitwide)은 줄인 몸 기준
- 주의: r9hi.py는 **옛 몸(5,539점) 기준 옷**을 새 몸으로 옮기는 도구다. 이미 옮긴 room1009/outfits에 다시 돌리면 안 된다. 새 옷은 outfits/*.py를 새 base.json으로 바로 돌려 만든다(엉덩이·골반 변형이 base.json에 이미 들어 있음)
- room1009/index.html의 getJ 주소 끝 `?v=hi1`: 몸과 옷 파일을 한꺼번에 바꿀 때 올린다
- 확인: 옷 모양 8가지 앞·옆·뒤(vshot), 실제 페이지 문 열기(pshot) 오류 없음. knitwide 바지 엉덩이 옆에 아주 작은 살 점이 남음(옛 몸에서도 있던 정도)
- 숨김 보정(0.195 뒤): `GARMENT=<outfits/garment.py 폴더> python3 hidefix.py room1009/outfits` — 그 자리 밑단보다 0.08(약 0.8cm) 위부터 허리(YMAX 1.5)까지의 다리·엉덩이 면을 모두 숨긴다. 골반을 기울이고 허리에 손 얹는 자세에서 슬립 치마 앞으로 허벅지 살 조각이 뚫려 보이던 것을 고침. 새 옷을 새 몸으로 만든 뒤에도 치마·바지 속 살이 비치면 이걸 돌린다(다리 트임이 있는 옷은 제외)
- 지퍼 니트 가슴골 피부 얼룩(2026-12-06 어려운 일 6): 원인은 r9hi.py가 옛 몸용 몸 변형(morph)을 가까운 점 4개 평균으로 옮겨 가슴 살 표면이 울퉁불퉁해진 것. knitwide.py를 새 base.json으로 다시 돌린 결과에서 **morph만** 가져와 바꿈(`remorph.py`, 옷 모양·hide는 그대로. 옷까지 새로 만든 것을 쓰면 목선·어깨가 깨짐). getJ `?v=hi3`. 전후 `docs/mockups/kay_knitwide_blotch_fix.jpg`(왼쪽 전, 오른쪽 후 / 위 실제 화면, 아래 view.html). morph가 있는 다른 옷을 r9hi로 옮긴 경우에도 같은 방법을 쓸 것
