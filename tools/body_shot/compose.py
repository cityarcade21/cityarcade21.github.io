#!/usr/bin/env python3
"""shot.js가 찍은 v_front/oblique/side/back.png + sizes.jsonl → 키·몸무게·치수를 적은 한 장(줄=방향, 칸=인물). prep.py 머리말 참고.
python3 tools/body_shot/compose.py <폴더>   (한글 글꼴: wqy-zenhei)"""
import json, sys, numpy as np, datetime
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', n)
R = {r['id']: r for r in map(json.loads, open(D + '/sizes.jsonl'))}
R = [R[k] for k in ('kay', 'ember', 'bess', 'yujin', 'maypark', 'midori')]   # shot.js의 L과 같은 순서(2026-12-18 사용자 "유진 순서를 베스 우측으로")
NM = {'kay': '케이', 'ember': '세리나', 'bess': '베스', 'maypark': '메이', 'midori': '미도리', 'yujin': '유진'}
views = [('front', '정면'), ('oblique', '비스듬히'), ('side', '옆'), ('back', '뒤')]
s = .5; cw = 520; y0, y1 = 60, 2000; BASE = 1960; PAD = 300
cellw = int(cw * s); cellh = int((y1 - y0) * s); hd = 210; lab = 44
W = cellw * len(R); H = hd + 4 * (cellh + lab)
out = Image.new('RGB', (W, H), (48, 48, 52)); d = ImageDraw.Draw(out)
for i, r in enumerate(R):
    cx = i * cellw + cellw // 2
    d.text((cx, 12), f"{i+1}. {NM.get(r['id'], r['id'])}", font=F(34), fill='white', anchor='ma')
    d.text((cx, 58), f"{r['height_cm']:.0f}cm · 약 {r['weight_kg']:.0f}kg", font=F(24), fill=(255, 230, 150), anchor='ma')
    d.text((cx, 92), f"{r['bust_in']}-{r['underbust_in']}", font=F(24), fill='white', anchor='ma')
    d.text((cx, 122), f"-{r['waist_in']}-{r['hip_in']}인치", font=F(24), fill='white', anchor='ma')
    d.text((cx, 156), "가슴-밑가슴-허리-엉덩이", font=F(16), fill=(190, 190, 190), anchor='ma')
    d.text((cx, 180), f"꼭지 위:아래 {r['ideal']['upper_lower']}", font=F(16), fill=(190, 190, 190), anchor='ma')
for j, (v, vn) in enumerate(views):
    im0 = Image.open(f'{D}/v_{v}.png').convert('RGB'); im = Image.new('RGB', (im0.width, im0.height + 2 * PAD), (48, 48, 52)); im.paste(im0, (0, PAD))
    A = np.array(im0).astype(int); yy = hd + j * (cellh + lab)
    d.rectangle([0, yy, W, yy + lab - 4], fill=(30, 30, 34)); d.text((12, yy + 6), vn, font=F(28), fill='white')
    for i in range(len(R)):
        diff = np.abs(A[:, i * cw:(i + 1) * cw] - np.array([48, 48, 52])).sum(2) > 30
        sh = BASE - np.where(diff.any(1))[0].max()   # 발바닥을 같은 바닥선에
        out.paste(im.crop((i * cw, y0 - sh + PAD, (i + 1) * cw, y1 - sh + PAD)).resize((cellw, cellh)), (i * cellw, yy + lab))
n = D + '/body_std_nude_' + datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y%m%d_%H%M%S') + '.jpg'
out.save(n, quality=90); print(n)
