# BBQ치킨 석촌점(석촌호수로18길 11 1층) 시안 만들기 (잠실10, 2026-12-10)
# python3 tools/jamsil/mock_bbq.py → docs/mockups/jamsil_bbq.html
# 실제 사진: 흰 타일 4층 모서리 건물, 1층 짙은 회색 간판띠에 빨간 테두리 bb·q 상자 + 흰 "OLIVE CHICKEN",
# 모서리에 회색 경사 차양(bb·q), 하늘색 기둥, 유리 안 빨간 네온, 오른쪽 창에 치킨 포스터
import os

RED = '#d2232a'

def tiles(x, y, w, h):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e9e9e6"/>'
    for yy in range(int(y) + 6, int(y + h), 7):
        s += f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="#cfcfcb" stroke-width="1"/>'
    return s

def bbq_box(x, y, w, h, lit=False):
    glow = f'<rect x="{x-4}" y="{y-4}" width="{w+8}" height="{h+8}" rx="8" fill="{RED}" opacity=".35"/>' if lit else ''
    fs = h * 0.62
    return (glow + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#fff" stroke="{RED}" stroke-width="{max(2,h*0.12):.1f}"/>'
            f'<text x="{x+w/2}" y="{y+h*0.72}" font-family="Arial Black,Arial" font-weight="900" font-size="{fs:.1f}" fill="{RED}" text-anchor="middle">bb·q</text>')

def building(night=False, roof_sign=False, terrace=False):
    s = ''
    if night:
        s += '<rect width="390" height="844" fill="#1d2340"/><rect y="250" width="390" height="420" fill="#3c3560" opacity=".7"/>'
    else:
        s += '<rect width="390" height="844" fill="#8fc3ff"/><rect y="300" width="390" height="400" fill="#e6f2ff" opacity=".6"/>'
    # 뒤 건물
    bc = ('#353b58', '#30364f') if night else ('#9aa3b5', '#8e98ab')
    s += f'<rect x="0" y="330" width="40" height="380" fill="{bc[0]}"/><rect x="355" y="360" width="35" height="350" fill="{bc[1]}"/>'
    # 본 건물 (모서리: 왼쪽 옆면 좁게, 앞면 넓게)
    top = 250
    s += tiles(40, top + 10, 70, 450)            # 옆면
    s += '<rect x="40" y="260" width="70" height="450" fill="#000" opacity=".10"/>'
    s += tiles(110, top, 245, 460)               # 앞면
    s += f'<rect x="110" y="{top-6}" width="245" height="8" fill="#d8d8d4"/><rect x="40" y="{top+4}" width="70" height="8" fill="#cacac6"/>'
    # 위층 창 3층
    for r in range(3):
        yy = top + 25 + r * 105
        for cx in (125, 205, 285):
            lit = night and (r + cx // 80) % 2 == 0
            s += f'<rect x="{cx}" y="{yy}" width="58" height="66" fill="#fff" /><rect x="{cx+4}" y="{yy+4}" width="24" height="58" fill="{"#f3d58a" if lit else "#6f9a96"}"/><rect x="{cx+30}" y="{yy+4}" width="24" height="58" fill="{"#e8c574" if lit else "#7ba7a2"}"/>'
        s += f'<rect x="55" y="{yy+4}" width="40" height="60" fill="#fff"/><rect x="59" y="{yy+8}" width="32" height="52" fill="{"#d9b968" if night and r==1 else "#6a918d"}"/>'
    # 1층 간판띠
    band_y = 572
    s += f'<rect x="110" y="{band_y}" width="245" height="40" fill="#5b5f66"/><rect x="110" y="{band_y+40}" width="245" height="6" fill="#2b2d31"/>'
    s += bbq_box(150, band_y + 7, 58, 26, lit=night)
    glow = ' filter="url(#gl)"' if night else ''
    s += f'<text x="285" y="{band_y+28}" font-family="Georgia,serif" font-weight="700" font-size="17" fill="#f4f1e8" text-anchor="middle"{glow}>OLIVE CHICKEN</text>'
    # 1층 유리·기둥
    gy = band_y + 46
    glass = '#5a3a32' if night else '#2f3a44'
    s += f'<rect x="110" y="{gy}" width="245" height="{710-gy}" fill="{glass}"/>'
    if night:
        s += f'<rect x="150" y="{gy+10}" width="90" height="70" fill="#ffb36b" opacity=".55"/>'
    s += f'<rect x="130" y="{gy}" width="20" height="{710-gy}" fill="#bfe0e2"/><rect x="245" y="{gy}" width="14" height="{710-gy}" fill="#bfe0e2"/>'
    # 오른쪽 창 치킨 포스터
    s += f'<rect x="262" y="{gy+4}" width="88" height="{706-gy-4}" fill="#1b1b1b"/><circle cx="318" cy="{gy+45}" r="26" fill="#e3a23b"/><circle cx="305" cy="{gy+52}" r="14" fill="#c98426"/>'
    s += f'<text x="290" y="{gy+70}" font-family="Brush Script MT,cursive" font-size="14" fill="{RED}" transform="rotate(-12 290 {gy+70})">Delicious</text>'
    # 유리 안 빨간 네온
    s += f'<text x="198" y="{gy+38}" font-family="Brush Script MT,cursive" font-size="16" fill="#ff4a3d" text-anchor="middle"{glow}>The Best Recipe</text>'
    # 모서리 경사 차양
    s += f'<polygon points="36,560 112,560 122,606 26,606" fill="#8a8d93"/><rect x="26" y="606" width="96" height="6" fill="#2b2d31"/>'
    s += bbq_box(44, 572, 46, 22, lit=night)
    s += f'<rect x="40" y="612" width="70" height="98" fill="{glass}"/><rect x="72" y="612" width="4" height="98" fill="#999"/>'
    # 옥상 간판
    if roof_sign:
        s += '<rect x="170" y="200" width="6" height="46" fill="#777"/><rect x="290" y="200" width="6" height="46" fill="#777"/>'
        s += bbq_box(150, 150, 165, 58, lit=night)
    # 테라스
    if terrace:
        for tx in (150, 300):
            s += (f'<rect x="{tx-1}" y="652" width="3" height="58" fill="#ddd"/>'
                  f'<path d="M{tx-38} 660 Q{tx} 628 {tx+40} 660 Z" fill="{RED}"/><path d="M{tx-38} 660 Q{tx-18} 650 {tx} 660 Q{tx+20} 650 {tx+40} 660" fill="#fff" opacity=".5"/>'
                  f'<rect x="{tx-20}" y="686" width="42" height="5" fill="#f2f2f2"/><rect x="{tx-17}" y="691" width="3" height="19" fill="#ccc"/><rect x="{tx+15}" y="691" width="3" height="19" fill="#ccc"/>'
                  f'<rect x="{tx-34}" y="694" width="12" height="16" fill="#e8e8e8"/><rect x="{tx+24}" y="694" width="12" height="16" fill="#e8e8e8"/>')
    # 보도·차도
    sw, rd = ('#6d6880', '#2c2e3a') if night else ('#b9b3c9', '#55596a')
    s += f'<rect y="710" width="390" height="40" fill="{sw}"/><rect y="750" width="390" height="94" fill="{rd}"/>'
    for x in (20, 160, 300):
        s += f'<rect x="{x}" y="795" width="60" height="6" fill="#eee"/>'
    # 흰 차 (사진처럼)
    s += '<rect x="250" y="762" width="120" height="30" rx="10" fill="#f4f4f4"/><rect x="270" y="748" width="72" height="20" rx="8" fill="#e6e6e6"/><circle cx="275" cy="794" r="9" fill="#222"/><circle cx="348" cy="794" r="9" fill="#222"/>'
    return s

def phone(svg, num, title, desc):
    return (f'<div class="opt"><div class="num">{num}</div>'
            '<svg width="390" height="844" viewBox="0 0 390 844" xmlns="http://www.w3.org/2000/svg">'
            '<defs><filter id="gl"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
            f'{svg}<rect x="0" y="0" width="390" height="92" fill="#000" opacity=".55"/>'
            f'<text x="18" y="38" font-size="22" font-weight="700" fill="#fff" font-family="sans-serif">{num}. {title}</text>'
            f'<text x="18" y="70" font-size="15" fill="#eee" font-family="sans-serif">{desc}</text></svg></div>')

opts = [
    phone(building(), 1, '실제 사진 그대로', '흰 타일 4층 + 1층 회색 간판띠'),
    phone(building(roof_sign=True), 2, '1 + 옥상 bb·q 간판', '멀리·하늘에서도 보임'),
    phone(building(terrace=True), 3, '1 + 가게 앞 테라스', '빨간 파라솔 2개·테이블'),
    phone(building(night=True, roof_sign=True), 4, '2 + 밤 불빛', '간판·네온이 밤에 빛남'),
]
html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><title>BBQ치킨 석촌점 시안</title>'
        '<style>body{margin:0;background:#222;font-family:sans-serif;color:#fff}h1{font-size:22px;padding:16px 20px 0}'
        'p{padding:0 20px;color:#ccc}.row{display:flex;gap:24px;padding:20px;flex-wrap:nowrap}.opt{position:relative}'
        '.num{display:none}svg{border-radius:28px;border:6px solid #111}</style></head><body>'
        '<h1>BBQ치킨 석촌점 (석촌호수로18길 11 1층) 시안</h1>'
        '<p>게임 자리: 건물 bld1223 (중심 -195, 389 · 17×16m · 4층, 호텔 레이크 남쪽 약 100m)</p>'
        '<div class="row">' + ''.join(opts) + '</div></body></html>')
out = os.path.join(os.path.dirname(__file__), '../../docs/mockups/jamsil_bbq.html')
open(out, 'w').write(html)
print('ok', out)
