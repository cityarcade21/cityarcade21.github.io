# 자막 조각 나누기·그리기(2026-12-13 단셀7, 스킬 subtitle-rules). lf_motion_mix.py 등에서 import
import re
from PIL import Image, ImageDraw, ImageFont
def NONAME(x): return re.sub(r'^[^:：]{1,14}[:：]\s*', '', x)   # 말하는 사람 이름 빼기
CONJ = r'\s(?=(?:and|but|so|because|or|if|when|then|before|after|with|without)\b)'
def _best(x, mid):   # 자를 자리: 쉼표·대시 뒤 > 접속사 앞 > 띄어쓰기, 가운데에 가까운 곳
    for pat, pen in ((r'[,，;—]\s*', 0), (CONJ, 6), (r'\s', 12)):
        c = [m.end() for m in re.finditer(pat, x) if 8 <= m.end() <= len(x) - 8]
        if c: return min(c, key=lambda q: abs(q - mid) + pen)
    return None
def cut_en(t, mx=55):   # 한 줄(약 55자)에 들어가면 나누지 않음. 문장 끝 먼저, 긴 문장은 가운데 가까운 쉼표·접속사에서
    t = t.strip()
    if len(t) <= mx: return [t]
    sents = [x for x in re.split(r'(?<=[.!?…])\s+', t) if x]; out = []
    for x in sents:
        if out and len(out[-1]) + 1 + len(x) <= mx: out[-1] += ' ' + x
        else: out.append(x)
    res = []
    for x in out:
        while len(x) > mx:
            k = _best(x, len(x) / 2)
            if not k: break
            res += cut_en(x[:k].strip(), mx); x = x[k:].strip()
        res.append(x)
    return res
def split_ko(t, E):   # 영어 조각 길이 비율에 맞춰 한국어를 나눔(문장 끝 > 쉼표 > 띄어쓰기)
    n = len(E); t = t.strip()
    if n <= 1: return [t]
    tot = sum(len(e) for e in E); fr = [sum(len(e) for e in E[:i + 1]) / tot for i in range(n - 1)]
    cand = [(m.end(), 0) for m in re.finditer(r'[.!?…]\s+', t)] + [(m.end(), 1) for m in re.finditer(r'[,，]\s+', t)] + [(m.end(), 2) for m in re.finditer(r'\s', t)]
    cuts, last = [], 0
    for f in fr:
        c = [(p, s) for p, s in cand if p > last + 1 and p < len(t) - 1]
        if not c: return [t] if not cuts else None
        p = min(c, key=lambda q: abs(q[0] / len(t) - f) + 0.12 * q[1])[0]; cuts.append(p); last = p
    b = [0] + cuts + [len(t)]; return [t[b[i]:b[i + 1]].strip() for i in range(n)]
def build(subs, vox, mx=55):   # 대본 줄 → 자막 조각 [t0, t1, en, ko] (목소리 나올 때만)
    S = []
    for i, (t0, t1, en, ko) in enumerate(subs):
        v0, v1 = (vox[i][0], vox[i][1]) if i < len(vox) else (t0, t1)
        en, ko = NONAME(en), NONAME(ko); E = cut_en(en, mx); K = split_ko(ko, E)
        if not K or len(K) != len(E): E, K = [en], [ko]
        tot = sum(len(x) for x in E); a = v0 - 0.05
        for e_, k_ in zip(E, K):
            d = (v1 - v0) * len(e_) / tot; S.append([a, a + d, e_, k_]); a += d
        S[-1][1] = max(S[-1][1] + 0.3, S[-1][0] + 1.0)
    for j in range(len(S) - 1): S[j][1] = min(S[j][1], S[j + 1][0])
    return S
def draw(im, en, ko, EF, KF, sz=40, alpha=0.5, bottom=1040, cx=None, maxw=None):   # 그림 위 반투명 검은 상자(진하기 50%, 2026-12-13 사용자 선택) + 글자 두 줄. cx 가운데, maxw 넘으면 글자 줄임(릴스 안전 영역, 단셀10)
    d = ImageDraw.Draw(im)
    while True:
        fe, fk = ImageFont.truetype(EF, sz), ImageFont.truetype(KF, sz)
        we = d.textlength(en, font=fe) if en else 0; wk = d.textlength(ko, font=fk) if ko else 0; w = max(we, wk) + 56
        if not maxw or w <= maxw or sz <= 26: break
        sz -= 2
    cx = im.width / 2 if cx is None else cx
    lh = sz + 14; h = lh * (bool(en) + bool(ko)) + 22; x0 = cx - w / 2; y0 = bottom - h
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle((x0, y0, x0 + w, bottom), 14, fill=(0, 0, 0, int(255 * alpha)))
    im.paste(Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')); d = ImageDraw.Draw(im); y = y0 + 11 + lh / 2
    if en: d.text((cx, y), en, font=fe, fill='white', anchor='mm'); y += lh
    if ko: d.text((cx, y), ko, font=fk, fill=(255, 236, 170), anchor='mm')
    return (x0, y0, x0 + w, bottom)
