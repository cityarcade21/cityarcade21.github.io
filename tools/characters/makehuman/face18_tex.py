#!/usr/bin/env python3
"""얼굴 18가지 그림(2026-12-20 페이블36, 스킬 face-new): 후보마다 피부톤·입술·볼·눈화장·주근깨·속눈썹·눈썹·눈동자를 다르게.
까닭: 골격만 바꾸고 그림(피부·화장·눈썹·입술)이 모두 미도리 것이면 18명이 같은 사람처럼 보임(사용자 "미도리 얼굴인데?").
쓰는 법: python3 -I tools/characters/makehuman/face18_tex.py <번호 1~18> <저장 폴더>   → <저장 폴더>/body.jpg eyes.png brows.png lashes.png
  바탕 = chars/midori/ 그림(읽기만 함, 저장소 파일은 안 바꿈). 값 = face18.json 각 번호의 look
  look: skin 피부 곱(RGB) / lip·la 입술색·세기 / blush·ba 볼 / shadow·sa 눈두덩 색·세기 / liner 아이라인 세기 / lash·lc 속눈썹 진하기·색 / brow·bt 눈썹 색·굵기(±px) / freckle 주근깨 세기 / mole 점[x,y]
그림 자리(1024 기준, 얼굴은 옆으로 누움: 이마 왼쪽·턱 오른쪽): 눈 가운데 (860,492)·(860,568), 입술 (932,530), 볼 (915,455)·(915,605). 다시 잴 때는 몸 uv에서 눈 메시 둘레 점을 찾음
"""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'); M = R + '/chars/midori/'
NO, OUT = int(sys.argv[1]), sys.argv[2]; os.makedirs(OUT, exist_ok=True)
F = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/face18.json'))['list'][NO - 1]; L = F['look']
sm = lambda t: (lambda t: t * t * (3 - 2 * t))(np.clip(t, 0, 1))
a = np.asarray(Image.open(M + 'body.jpg').convert('RGB')).astype(np.float32); H, W = a.shape[:2]; s = W / 1024
k = np.asarray(Image.open(R + '/chars/kay/body.jpg').convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W] / s
blur = lambda m, r: np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r * s))).astype(np.float32) / 255
face = blur(sm(1 - np.hypot((xx - 905) / 120, (yy - 530) / 215)) ** .6, 6)
o = a.copy()
def paint(m, c, st): 
    global o; lum = np.clip(o.mean(2, keepdims=True) / 200, .55, 1.15); o = o * (1 - m[..., None] * st) + np.array(c, np.float32) * lum * m[..., None] * st
# 입술(케이 그림의 붉은 자리 = 같은 uv)
r_, g_ = k[..., 0], k[..., 1]; lipm = blur(sm(((r_ - g_) - 40) / 18) * sm((1 - np.hypot((xx - 932) / 24, (yy - 530) / 33)) * 3), .8)   # 문턱을 높여 입술 밖 번짐을 막음
paint(lipm, L['lip'], L['la'])
for cy in (455, 605): paint(np.exp(-(((xx - 915) / 38) ** 2 + ((yy - cy) / 32) ** 2)) * face, L['blush'], L['ba'] * .7)
for cy in (492, 568):
    hole = sm(1 - np.hypot((xx - 862) / 13, (yy - cy) / 21))                     # 눈구멍(칠하지 않음)
    if L.get('sa'): paint(np.exp(-(((xx - 849) / 8) ** 2 + ((yy - cy) / 23) ** 2)) * (1 - hole), L['shadow'], L['sa'] * .7)      # 눈두덩
    if L.get('liner'):
        ring = np.exp(-((np.hypot((xx - 861) / 15, (yy - cy) / 23) - 1) / .13) ** 2) * sm((866 - xx) / 8 + .5)                 # 윗눈꺼풀 선(아래쪽은 옅게)
        paint(blur(ring, .8), (25, 18, 16), min(1, L['liner']) * .85)
if L.get('freckle'):
    rs = np.random.RandomState(NO); fm = np.zeros((H, W), np.float32)
    for _ in range(240):
        x, y = rs.normal(893, 16), rs.normal(530, 62)
        if abs(y - 530) < 12 and x > 905: continue
        fm += np.exp(-(((xx - x) ** 2 + (yy - y) ** 2) / rs.uniform(.45, .95) ** 2)) * rs.uniform(.3, .8)
    paint(np.clip(fm, 0, 1) * face, (175, 120, 85), L['freckle'])
if L.get('mole'): paint(np.exp(-(((xx - L['mole'][0]) ** 2 + (yy - L['mole'][1]) ** 2) / 1.5 ** 2)), (60, 35, 28), .9)
o *= np.array(L.get('skin', [1, 1, 1]), np.float32)                              # 피부톤(몸 전체 — 목과 색이 이어지게)
Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(OUT + '/body.jpg', quality=92)
# 속눈썹: 색·진하기
Ls = np.asarray(Image.open(M + 'lashes.png').convert('RGBA')).astype(np.float32); Ls[..., :3] = L['lc']; Ls[..., 3] = np.clip(Ls[..., 3] * L['lash'] * 1.6, 0, 255)
Image.fromarray(Ls.astype(np.uint8)).save(OUT + '/lashes.png')
# 눈썹: 색·굵기(알파를 부풀리거나 깎음)
Bw = Image.open(M + 'brows.png').convert('RGBA'); al = Bw.getchannel('A').point(lambda v: 0 if v < 120 else v); bt   # 옅은 알파(네모 바탕)는 버리고 굵기를 바꿈 = int(L.get('bt', 0))
if bt > 0: al = al.filter(ImageFilter.GaussianBlur(.5 * bt)).point(lambda v: min(255, int(v * (1.5 + .7 * bt))))   # 굵게: 번지게 한 뒤 진하게(MaxFilter로 부풀리면 털 사이가 메워져 갈색 네모가 됨)
if bt < 0: al = al.filter(ImageFilter.MinFilter(2 * -bt + 1)).filter(ImageFilter.GaussianBlur(.5))
B2 = np.zeros((Bw.size[1], Bw.size[0], 4), np.float32); B2[..., :3] = L['brow']; B2[..., 3] = np.clip(np.asarray(al, np.float32) * L.get('ba2', 1.), 0, 255)
Image.fromarray(B2.astype(np.uint8)).save(OUT + '/brows.png')
# 눈동자: 채도 있는 갈색 점(홍채)만 새 색으로
E_ = np.asarray(Image.open(M + 'eyes.png').convert('RGBA')).astype(np.float32); e = E_[..., :3]
mx, mn = e.max(2), e.min(2); irs = sm(((mx - mn) / (mx + 1) - .15) / .1) * sm((mx - 30) / 20)
E_[..., :3] = e * (1 - irs[..., None]) + np.array(F['iris']) * np.clip(e.mean(2, keepdims=True) / 90, .4, 1.6) * irs[..., None]
Image.fromarray(np.clip(E_, 0, 255).astype(np.uint8)).save(OUT + '/eyes.png'); print('저장', NO, F['name'], OUT)
