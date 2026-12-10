# BBQ 석촌점 남쪽 맞은편 블록 연립주택 시안 (잠실10, 2026-12-10)
# python3 tools/jamsil/mock_villa.py → docs/mockups/jamsil_villa.html
# 참조: 네이버 이미지 "석촌동 석촌호수로18길 연립주택"(석촌동·가락동 연립 사진: 붉은 벽돌 3~4층, 새 빌라는 1층 필로티 주차 + 석재 타일)
import os

def brick(x, w, floors, color='#9a4b36'):
    top = 710 - floors * 62 - 10
    s = f'<rect x="{x}" y="{top}" width="{w}" height="{710-top}" fill="{color}"/>'
    for yy in range(top + 4, 710, 6):
        s += f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="#7d3a29" stroke-width="1" opacity=".5"/>'
    s += f'<rect x="{x-4}" y="{top-6}" width="{w+8}" height="8" fill="#6d3123"/>'
    for f in range(floors):
        yy = top + 18 + f * 62
        for k in range(2):
            cx = x + 12 + k * (w - 24) / 2
            ww = (w - 36) / 2
            s += f'<rect x="{cx}" y="{yy}" width="{ww}" height="34" fill="#e8e4da"/><rect x="{cx+3}" y="{yy+3}" width="{ww-6}" height="28" fill="#7d9bb0"/><line x1="{cx+ww/2}" y1="{yy+3}" x2="{cx+ww/2}" y2="{yy+31}" stroke="#e8e4da" stroke-width="2"/>'
            s += f'<rect x="{cx-2}" y="{yy+34}" width="{ww+4}" height="10" fill="none" stroke="#555" stroke-width="1.5"/>'
            for i in range(int(ww // 8)):
                s += f'<line x1="{cx+i*8+4}" y1="{yy+34}" x2="{cx+i*8+4}" y2="{yy+44}" stroke="#555" stroke-width="1"/>'
    # 공동 현관
    s += f'<rect x="{x+w/2-14}" y="672" width="28" height="38" fill="#4a3b30"/><rect x="{x+w/2-18}" y="666" width="36" height="6" fill="#ccc"/>'
    return s

def villa(x, w, floors, wall='#cfc8bb'):
    top = 710 - 50 - (floors - 1) * 58 - 8
    s = f'<rect x="{x}" y="{top}" width="{w}" height="{660-top}" fill="{wall}"/>'
    for yy in range(top + 14, 660, 14):
        s += f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="#000" stroke-width=".8" opacity=".08"/>'
    s += f'<rect x="{x}" y="{top}" width="{w*0.3}" height="{660-top}" fill="#8b8f94"/>'   # 회색 띠 벽
    for f in range(floors - 1):
        yy = top + 14 + f * 58
        s += f'<rect x="{x+w*0.36}" y="{yy}" width="{w*0.58}" height="30" fill="#2f3a44"/><rect x="{x+w*0.36}" y="{yy+30}" width="{w*0.58}" height="4" fill="#ddd"/>'
        s += f'<rect x="{x+w*0.07}" y="{yy+6}" width="{w*0.16}" height="20" fill="#3c4954"/>'
    # 필로티 주차
    s += f'<rect x="{x}" y="660" width="{w}" height="50" fill="#3a3a3a"/>'
    for k in range(4):
        s += f'<rect x="{x+k*(w-10)/3}" y="660" width="10" height="50" fill="#bdbdbd"/>'
    s += f'<rect x="{x+18}" y="684" width="46" height="18" rx="6" fill="#e6e6e6"/><rect x="{x+w-70}" y="684" width="46" height="18" rx="6" fill="#4b5c78"/>'
    return s

def base():
    return ('<rect width="390" height="844" fill="#8fc3ff"/><rect y="300" width="390" height="400" fill="#e6f2ff" opacity=".6"/>'
            '<rect x="0" y="420" width="390" height="290" fill="#a9b1bf"/>')

def ground(extra=False):
    s = '<rect y="710" width="390" height="30" fill="#b9b3c9"/><rect y="740" width="390" height="104" fill="#55596a"/>'
    s += '<rect x="0" y="788" width="390" height="4" fill="#e7c34a"/>'
    if extra:
        for x in (10, 105, 200, 295):
            s += f'<rect x="{x}" y="700" width="85" height="10" fill="#a7a29a"/>'
        for x in (40, 230):
            s += f'<rect x="{x}" y="688" width="14" height="14" fill="#7a5a40"/><circle cx="{x+7}" cy="684" r="10" fill="#4f8f4a"/>'
        s += '<rect x="120" y="752" width="110" height="28" rx="9" fill="#f2f2f2"/><rect x="138" y="740" width="66" height="18" rx="7" fill="#dcdcdc"/><circle cx="140" cy="782" r="8" fill="#222"/><circle cx="210" cy="782" r="8" fill="#222"/>'
        s += '<rect x="276" y="752" width="100" height="28" rx="9" fill="#3a4a64"/><circle cx="294" cy="782" r="8" fill="#222"/><circle cx="358" cy="782" r="8" fill="#222"/>'
    return s

def phone(svg, num, title, desc):
    return ('<div class="opt"><svg width="390" height="844" viewBox="0 0 390 844" xmlns="http://www.w3.org/2000/svg">'
            f'{svg}<rect x="0" y="0" width="390" height="92" fill="#000" opacity=".55"/>'
            f'<text x="18" y="38" font-size="22" font-weight="700" fill="#fff" font-family="sans-serif">{num}. {title}</text>'
            f'<text x="18" y="70" font-size="15" fill="#eee" font-family="sans-serif">{desc}</text></svg></div>')

o1 = base() + brick(5, 120, 4) + brick(132, 120, 3, '#a65a3f') + brick(259, 126, 4, '#8f4632') + ground()
o2 = base() + villa(5, 120, 5) + villa(132, 120, 4, '#d8d2c4') + villa(259, 126, 5, '#c4bfb6') + ground()
o3 = base() + brick(5, 120, 4) + villa(132, 120, 5) + brick(259, 126, 3, '#a65a3f') + ground()
o4 = base() + brick(5, 120, 4) + villa(132, 120, 5) + brick(259, 126, 3, '#a65a3f') + ground(True)
opts = [
    phone(o1, 1, '붉은 벽돌 연립', '옛 연립 3~4층, 쇠 난간 창, 1층 현관'),
    phone(o2, 2, '새 빌라(필로티)', '1층 기둥 주차장 + 위 석재 타일'),
    phone(o3, 3, '벽돌 연립 + 새 빌라 섞기', '석촌동 실제 골목처럼 섞어서'),
    phone(o4, 4, '3 + 골목 살림', '낮은 담장·화분·길가 주차 차'),
]
html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><title>BBQ 남쪽 맞은편 연립주택 시안</title>'
        '<style>body{margin:0;background:#222;font-family:sans-serif;color:#fff}h1{font-size:22px;padding:16px 20px 0}'
        'p{padding:0 20px;color:#ccc}.row{display:flex;gap:24px;padding:20px;flex-wrap:nowrap}svg{border-radius:28px;border:6px solid #111}</style></head><body>'
        '<h1>BBQ치킨 석촌점 남쪽 맞은편 블록 → 연립주택 시안</h1>'
        '<p>대상: 석촌호수로18길 건너 블록 11동(bld1226~1236, 3~5층). 지금은 1층 상점·간판 달린 벽돌 상가 → 상점·간판을 모두 없애고 주택으로</p>'
        '<div class="row">' + ''.join(opts) + '</div></body></html>')
out = os.path.join(os.path.dirname(__file__), '../../docs/mockups/jamsil_villa.html')
open(out, 'w').write(html)
print('ok')
