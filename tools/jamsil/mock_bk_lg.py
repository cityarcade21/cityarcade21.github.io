# 송파대로 472 버거킹 / 476 LG베스트샵 시안 만들기 (잠실5, 2026-12-08)
# python3 tools/jamsil/mock_bk_lg.py → docs/mockups/jamsil_bk_lg.html
import os

def win_grid(x, y, w, h, cols, rows, fill, gap=6, lit=None):
    s = ''
    cw = (w - gap * (cols + 1)) / cols
    rh = (h - gap * (rows + 1)) / rows
    for r in range(rows):
        for c in range(cols):
            f = fill
            if lit and (r * 7 + c * 3) % 5 in (0, 2):
                f = lit
            s += f'<rect x="{x+gap+c*(cw+gap):.1f}" y="{y+gap+r*(rh+gap):.1f}" width="{cw:.1f}" height="{rh:.1f}" fill="{f}"/>'
    return s

def base(night=False):
    if night:
        sky = '<rect width="390" height="844" fill="#232a4a"/><rect y="250" width="390" height="400" fill="#4a3f6b" opacity=".7"/>'
    else:
        sky = '<rect width="390" height="844" fill="#8fc3ff"/><rect y="300" width="390" height="400" fill="#e6f2ff" opacity=".6"/>'
    # 뒤 건물, 보도, 차도
    back = ('<rect x="0" y="380" width="70" height="330" fill="#9aa3b5"/>'
            '<rect x="320" y="330" width="70" height="380" fill="#8e98ab"/>')
    if night:
        back = back.replace('#9aa3b5', '#3b4260').replace('#8e98ab', '#353c58')
    ground = ('<rect y="710" width="390" height="40" fill="#b9b3c9"/>'
              '<rect y="750" width="390" height="94" fill="#55596a"/>'
              '<rect x="20" y="795" width="60" height="6" fill="#eee"/><rect x="160" y="795" width="60" height="6" fill="#eee"/><rect x="300" y="795" width="60" height="6" fill="#eee"/>')
    if night:
        ground = ground.replace('#b9b3c9', '#6d6880').replace('#55596a', '#2c2e3a')
    return sky + back + ground

def tree(x, y=710):
    return f'<rect x="{x-3}" y="{y-40}" width="6" height="40" fill="#6b4a2f"/><circle cx="{x}" cy="{y-52}" r="22" fill="#4f8f4a"/>'

def person(x, y=712, c='#3a5f9a'):
    return f'<circle cx="{x}" cy="{y-30}" r="5" fill="#e8c4a0"/><rect x="{x-5}" y="{y-25}" width="10" height="16" rx="3" fill="{c}"/><rect x="{x-4}" y="{y-9}" width="3" height="9" fill="#333"/><rect x="{x+1}" y="{y-9}" width="3" height="9" fill="#333"/>'

def phone(svg, title, desc):
    return (f'<div class="ph"><svg width="390" height="844" viewBox="0 0 390 844">{svg}</svg>'
            f'<div class="cap"><b>{title}</b><br>{desc}</div></div>')

# ---------------- 버거킹 (bld1672, 높이 27m, 폭 26m) ----------------
# 화면: 건물 x 70~320 (250px ≈ 26m → 9.6px/m), 높이 27m ≈ 260px → y 450~710
BX, BW, BT, BB = 70, 250, 450, 710
def bk_body(wall='#d9d2c4', glass='#7d8ea6', night=False):
    s = f'<rect x="{BX}" y="{BT}" width="{BW}" height="{BB-BT}" fill="{wall}"/>'
    s += win_grid(BX + 6, BT + 8, BW - 12, 190, 5, 6, glass, lit='#ffd98a' if night else None)
    return s

def bk_name(x, y, size, anchor='middle', fill='#fff'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="900" fill="{fill}" text-anchor="{anchor}" '
            f'font-family="Arial Black,system-ui,sans-serif">BURGER KING</text>')

def bk1():
    s = base() + bk_body()
    # 1층 매장: 유리 + 빨간 차양 + 가로 간판
    s += f'<rect x="{BX}" y="650" width="{BW}" height="60" fill="#3b2a22"/>'
    s += win_grid(BX + 4, 652, BW - 8, 56, 4, 1, '#f2b86a', gap=5)
    s += f'<rect x="{BX+105}" y="660" width="40" height="50" fill="#6a3b22"/>'
    s += f'<rect x="{BX}" y="612" width="{BW}" height="34" fill="#d62300"/>'
    s += bk_name(195, 637, 24)
    # 차양 줄무늬
    for i in range(10):
        s += f'<polygon points="{BX+i*25},646 {BX+i*25+25},646 {BX+i*25+20},660 {BX+i*25+5},660" fill="{"#f5ebdc" if i%2 else "#d62300"}"/>'
    s += tree(40) + tree(350) + person(130) + person(250, c='#a0442f')
    return phone(s, '① 빨간 띠 간판 + 줄무늬 차양',
                 '1층 위 건물 폭 가득 빨간 간판, 그 밑 빨강·크림 줄무늬 차양. 위층은 그대로. 가장 수수함')

def bk2():
    s = base() + bk_body()
    # 1·2층 통유리, 주황 불빛, 탁자
    s += f'<rect x="{BX}" y="600" width="{BW}" height="110" fill="#5a3320"/>'
    s += win_grid(BX + 4, 602, BW - 8, 106, 5, 2, '#f7c47a', gap=4)
    for i in range(5):
        s += f'<rect x="{BX+20+i*46}" y="690" width="22" height="4" fill="#7b4a2a"/>'
    # 모서리 세로 간판
    s += f'<rect x="{BX+BW-6}" y="462" width="30" height="232" rx="4" fill="#d62300"/>'
    for i, ch in enumerate('BURGER'):
        s += f'<text x="{BX+BW+9}" y="{484+i*20}" font-size="17" font-weight="900" fill="#fff" text-anchor="middle" font-family="Arial Black,sans-serif">{ch}</text>'
    for i, ch in enumerate('KING'):
        s += f'<text x="{BX+BW+9}" y="{612+i*20}" font-size="17" font-weight="900" fill="#ffc72c" text-anchor="middle" font-family="Arial Black,sans-serif">{ch}</text>'
    # 옥상 큰 버거 모형
    cx, cy = 180, 418
    s += f'<rect x="{cx-6}" y="{cy+22}" width="12" height="12" fill="#777"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+18}" rx="58" ry="10" fill="#d99a4a"/>'
    s += f'<rect x="{cx-60}" y="{cy+4}" width="120" height="12" rx="6" fill="#5a2e1a"/>'
    s += f'<path d="M{cx-62},{cy+4} q15,-8 30,0 q15,-8 30,0 q15,-8 30,0 q15,-8 32,0" fill="#5fae3d"/>'
    s += f'<rect x="{cx-58}" y="{cy-6}" width="116" height="7" fill="#ffc72c"/>'
    s += f'<path d="M{cx-58},{cy-6} a58,40 0 0 1 116,0 z" fill="#e8a24c"/>'
    for dx, dy in ((-30, -24), (-5, -32), (20, -26), (38, -16), (-42, -14)):
        s += f'<ellipse cx="{cx+dx}" cy="{cy+dy}" rx="3" ry="2" fill="#fff3d6"/>'
    s += tree(40) + person(110) + person(200, c='#a0442f') + person(280, c='#4a7a3a')
    return phone(s, '② 통유리 2층 + 세로 간판 + 옥상 큰 버거',
                 '1·2층 주황 불빛 통유리(안에 탁자), 모서리에 세로 간판, 옥상에 지름 약 12m 햄버거 모형. 멀리서도 눈에 띔')

def bk3():
    s = base(night=True) + bk_body(wall='#5b5566', glass='#2c3550', night=True)
    s += f'<rect x="{BX}" y="640" width="{BW}" height="70" fill="#2a1a14"/>'
    s += win_grid(BX + 4, 642, BW - 8, 66, 4, 1, '#ffcf80', gap=5)
    # 네온 간판 (빛 번짐)
    s += f'<rect x="{BX+20}" y="590" width="{BW-40}" height="42" rx="21" fill="#d62300" opacity=".35"/>'
    s += f'<rect x="{BX+26}" y="594" width="{BW-52}" height="34" rx="17" fill="#d62300" stroke="#ffc72c" stroke-width="3"/>'
    s += bk_name(195, 620, 22, fill='#fff6d8')
    # 보도 야외 파라솔 2개
    for px in (110, 280):
        s += f'<rect x="{px-1}" y="672" width="3" height="40" fill="#ddd"/><path d="M{px-30},676 q30,-26 62,0 z" fill="#d62300"/>'
        s += f'<rect x="{px-14}" y="694" width="30" height="4" fill="#ccc"/>'
    s += person(150, c='#c9a24a') + person(240, c='#8a5fbf')
    return phone(s, '③ 밤 네온 간판 + 보도 파라솔',
                 '둥근 네온 간판(노란 테두리, 밤에 빛 번짐), 1층 불빛 창, 보도에 빨간 파라솔 탁자 2개. 밤에 가장 예쁨')

# ---------------- LG 베스트샵 (bld474, 높이 23.8m, 폭 27×35m) ----------------
LX, LW, LT, LB = 60, 270, 480, 710
def lg_name(x, y, size, fill='#a50034', anchor='middle'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{fill}" text-anchor="{anchor}" '
            f'font-family="system-ui,sans-serif">LG 베스트샵</text>')

def lg_showroom(y=640):
    s = f'<rect x="{LX}" y="{y}" width="{LW}" height="{710-y}" fill="#dfe7ef"/>'
    s += f'<rect x="{LX+4}" y="{y+4}" width="{LW-8}" height="{710-y-4}" fill="#eef4fa" stroke="#9fb0c2" stroke-width="2"/>'
    # TV, 냉장고, 세탁기
    s += f'<rect x="{LX+20}" y="{y+14}" width="70" height="40" fill="#1b1f2a"/><rect x="{LX+24}" y="{y+18}" width="62" height="32" fill="#3a7bd5"/><rect x="{LX+52}" y="{y+54}" width="6" height="8" fill="#555"/>'
    s += f'<rect x="{LX+110}" y="{y+10}" width="34" height="60" rx="3" fill="#c9ced6"/><line x1="{LX+127}" y1="{y+10}" x2="{LX+127}" y2="{y+70}" stroke="#9aa" />'
    s += f'<rect x="{LX+160}" y="{y+34}" width="34" height="36" rx="3" fill="#f4f6f8" stroke="#aab"/><circle cx="{LX+177}" cy="{y+54}" r="11" fill="#7f9bb5"/>'
    s += f'<rect x="{LX+210}" y="{y+14}" width="44" height="28" fill="#1b1f2a"/><rect x="{LX+213}" y="{y+17}" width="38" height="22" fill="#e0569b"/>'
    return s

def lg1():
    s = base()
    s += f'<rect x="{LX}" y="{LT}" width="{LW}" height="{LB-LT}" fill="#e4e2de"/>'
    s += win_grid(LX + 6, LT + 40, LW - 12, 112, 6, 3, '#7d8ea6')
    # 옥상 위 가로 간판 (흰 바탕)
    s += f'<rect x="{LX+30}" y="{LT-46}" width="{LW-60}" height="44" rx="4" fill="#fff" stroke="#a50034" stroke-width="3"/>'
    s += f'<rect x="{LX+60}" y="{LT-2}" width="6" height="4" fill="#888"/><rect x="{LX+LW-66}" y="{LT-2}" width="6" height="4" fill="#888"/>'
    s += lg_name(195, LT - 14, 28)
    # 1층 위 작은 띠 간판
    s += f'<rect x="{LX}" y="612" width="{LW}" height="26" fill="#a50034"/>'
    s += lg_name(195, 631, 17, fill='#fff')
    s += lg_showroom()
    s += tree(30) + person(140) + person(260, c='#666')
    return phone(s, '① 옥상 흰 간판 + 1층 쇼룸',
                 '옥상 위에 흰 바탕 빨간 글씨 큰 간판, 1층 위 와인색 띠 간판, 1층 통유리 안에 TV·냉장고·세탁기. 실제 모습에 가장 가까움')

def lg2():
    s = base()
    # 앞면 전체 와인색 외장 + 가는 세로 창
    s += f'<rect x="{LX}" y="{LT}" width="{LW}" height="{LB-LT}" fill="#8e1238"/>'
    for i in range(9):
        s += f'<rect x="{LX+80+i*20}" y="{LT+14}" width="8" height="130" fill="#c95a7a"/>'
    # 왼쪽 세로 큰 글씨 판
    s += f'<rect x="{LX+14}" y="{LT+6}" width="52" height="120" rx="4" fill="#fff"/>'
    s += f'<text x="{LX+40}" y="{LT+44}" font-size="30" font-weight="900" fill="#a50034" text-anchor="middle" font-family="system-ui">LG</text>'
    for i, ch in enumerate('베스트샵'):
        s += f'<text x="{LX+40}" y="{LT+66+i*15}" font-size="13" font-weight="800" fill="#a50034" text-anchor="middle" font-family="system-ui">{ch}</text>'
    s += f'<rect x="{LX}" y="612" width="{LW}" height="26" fill="#5e0b25"/>'
    s += lg_name(195, 631, 17, fill='#fff')
    s += lg_showroom()
    s += tree(30) + person(150) + person(250, c='#444')
    return phone(s, '② 건물 전체 와인색 + 세로 큰 간판',
                 '앞면 전체를 회사 색(와인색)으로 덮고 가는 세로 창, 왼쪽에 흰 세로 간판 "LG 베스트샵", 1층 쇼룸. 건물 전체가 하나의 간판')

def lg3():
    s = base(night=True)
    s += f'<rect x="{LX}" y="{LT}" width="{LW}" height="{LB-LT}" fill="#3c3a46"/>'
    # 위층 앞면 LED 화면(색 띠)
    s += f'<rect x="{LX+12}" y="{LT+30}" width="{LW-24}" height="120" fill="#111"/>'
    s += f'<defs><linearGradient id="led" x1="0" x2="1"><stop offset="0" stop-color="#ff4d8d"/><stop offset=".5" stop-color="#7a5cff"/><stop offset="1" stop-color="#22c3ff"/></linearGradient></defs>'
    s += f'<rect x="{LX+16}" y="{LT+34}" width="{LW-32}" height="112" fill="url(#led)"/>'
    s += f'<text x="195" y="{LT+100}" font-size="26" font-weight="900" fill="#fff" text-anchor="middle" font-family="system-ui">NEW OLED TV</text>'
    s += f'<text x="195" y="{LT+126}" font-size="13" fill="#fff" text-anchor="middle" font-family="system-ui">(화면 색이 천천히 바뀜)</text>'
    # 꼭대기 작은 불빛 간판
    s += f'<rect x="{LX+70}" y="{LT+4}" width="{LW-140}" height="22" rx="3" fill="#a50034"/>'
    s += lg_name(195, LT + 21, 16, fill='#fff')
    s += f'<rect x="{LX}" y="612" width="{LW}" height="26" fill="#a50034"/>'
    s += lg_name(195, 631, 17, fill='#fff')
    s += lg_showroom()
    s += person(150, c='#c9a24a') + person(250, c='#8a5fbf')
    return phone(s, '③ 앞면 큰 LED 화면 + 1층 쇼룸',
                 '위층 앞면에 큰 LED 화면(TV 광고, 색이 천천히 바뀜), 꼭대기와 1층 위 작은 간판, 1층 쇼룸. 밤에 가장 화려함(백화점 LED와 비슷해짐)')

html = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>버거킹·LG베스트샵 시안</title><style>body{margin:0;background:#1d1b26;font-family:system-ui,sans-serif;color:#eee}'
        '.row{display:flex;gap:18px;padding:12px 18px 28px;flex-wrap:wrap;justify-content:center}'
        '.ph{width:390px;height:844px;background:#000;border-radius:28px;overflow:hidden;position:relative;box-shadow:0 0 0 3px #444}'
        '.cap{position:absolute;left:0;right:0;bottom:0;padding:10px 16px;background:rgba(0,0,0,.8);font-size:14px;line-height:1.5}'
        '.cap b{font-size:17px;color:#ffd77a}h2{font-size:20px;text-align:center;margin:22px 0 0}svg{display:block}</style></head><body>'
        '<section id="bk"><h2>질문 1. 송파대로 472 버거킹 (동물병원 474 바로 남쪽, 높이 27m 건물)</h2><div class="row">'
        + bk1() + bk2() + bk3() + '</div></section>'
        '<section id="lg"><h2>질문 2. 송파대로 476 LG 베스트샵 (1층 매장 + 건물 전체, 높이 24m)</h2><div class="row">'
        + lg1() + lg2() + lg3() + '</div></section></body></html>')

out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'mockups', 'jamsil_bk_lg.html')
open(out, 'w').write(html)
print('ok', os.path.abspath(out))
