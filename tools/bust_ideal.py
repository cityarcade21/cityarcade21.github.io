#!/usr/bin/env python3
"""가슴 모양을 성형외과 기준 쪽으로 옮기는 도구 (2026-12-18 몸표준화2). 기준은 .claude/skills/bust-shape/ideal.md.
쓰는 법:  python3 tools/bust_ideal.py <인물id> [--ratio 45] [--gap cm] [--suffix _cB | --write]
  --ratio  옆에서 꼭지 기준 위쪽 몫(%) 목표. 45면 위 45 : 아래 55 (ideal.md 2번). 꼭지와 봉우리를 덩어리 안에서 위로 미끄러뜨림.
  --gap    꼭지 사이 거리 목표(cm). 목 패임과 두 꼭지가 정삼각형이 되는 쪽(ideal.md 3번). 봉우리를 옆으로 미끄러뜨림.
  --suffix 시안용: chars/<인물>/<이름><suffix>_game.json, outfits/<이름><suffix>.json 임시 파일만 만듦(표준 사진 재료 파일만. 찍은 뒤 지울 것)
  --write  그 인물의 파일 전부(몸·살·옷·뼈)에 적용. BUSTIDEAL 기록을 남김. 적용 뒤 body_fit.py로 치수를 다시 맞출 것(가슴 둘레가 조금 바뀜).
방법: 꼭지 둘레(반지름 약 6cm×키 비율, 앞쪽 살만)를 가우스 무게로 위(dy)·옆(dx)으로 옮김. 덩어리 가장자리(밑주름·윗극)는 그대로라
     밑가슴·허리 치수는 안 바뀜. dy·dx는 body_size.py로 재며 목표에 맞을 때까지 고쳐 감. 한 번에 옮기는 양은 3.5cm까지(더 옮기면 면이 접힘).
     꼭지 그림(피부 그림)은 살과 함께 움직임. 옷·뼈도 같은 변형.
"""
import json, sys, os, shutil, tempfile, datetime
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import body_size as BS, body_fit as BF
sm = BF.sm


class Shift:
    def __init__(self, r0, scale):
        self.nip = r0['nip']; self.wz = r0['wall_z']; self.k = {'h': 1.}
        self.sg = .6 * (r0['y']['top'] - r0['y']['sole']) / 15.74
        self.dy = 0.; self.dx = 0.

    def __call__(self, P, armf=None):
        P = np.array(P, float).reshape(-1, 3).copy(); a = 1. if armf is None else 1 - armf
        nx, ny, nz = self.nip
        for s in (1, -1):
            # 가운데선을 넘어가지 않게 가운데 쪽은 무게를 줄임
            w = np.exp(-(((P[:, 0] - s * nx) ** 2 + (P[:, 1] - ny) ** 2) / self.sg ** 2)) * sm((P[:, 2] - (self.wz - .3)) / .5) * a * sm(s * P[:, 0] / .25)
            P[:, 1] += self.dy * w; P[:, 0] += s * self.dx * w
        return P


def run(cid, ratio=None, gap=None, suffix=None, write=False, log=print):
    model, skins, scale = BF.people_paths(cid)
    r0 = BS.measure(model, skins, scale, weight=False)
    bn = [b['name'] for b in json.load(open(model))['bones']]
    W = Shift(r0, scale); q = r0['ideal']; up0 = int(q['upper_lower'].split(':')[0])
    log('%s 지금 위:아래 %s, 꼭지 사이 %.1fcm, 목패임-꼭지 %.1fcm' % (cid, q['upper_lower'], q['nipple_nipple_cm'], q['notch_nipple_cm']))
    tmp = tempfile.mkdtemp(); tm = tmp + '/m.json'; ts = [(tmp + '/s%d.json' % i, ym) for i, (f, ym) in enumerate(skins)]
    LIM = .35 / scale
    try:
        r = r0
        for it in range(8):
            y = r['y']; raw_up = 100 * (r['ideal_raw']['top'] - y['nipple']) / (r['ideal_raw']['top'] - y['imf'])
            gp = r['ideal']['nipple_nipple_cm']; ok = True
            if ratio is not None and abs(raw_up - ratio) > 1:
                W.dy = float(np.clip(W.dy + .8 * (raw_up - ratio) / 100 * (r['ideal_raw']['top'] - y['imf']), -LIM, LIM)); ok = False
            if gap is not None and abs(gp - gap) > .2:
                W.dx = float(np.clip(W.dx + .8 * (gap - gp) / 2 / 10 / scale, -LIM, LIM)); ok = False
            if ok:
                break
            BF.apply_file(model, tm, W, bn)
            for (f, ym), (t, _) in zip(skins, ts):
                BF.apply_file(f, t, W, bn)
            r = BS.measure(tm, ts, scale, weight=False)
            log('   %d회 위:아래 %s 꼭지 사이 %.1f  dy %.3f dx %.3f' % (it, r['ideal']['upper_lower'], r['ideal']['nipple_nipple_cm'], W.dy, W.dx))
    finally:
        shutil.rmtree(tmp)
    note = dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d %H:%M'), ratio=ratio, gap=gap, dy=round(W.dy, 4), dx=round(W.dx, 4))
    if write:
        fs = BF.files_of(cid)
        for f in fs:
            d = json.load(open(f)); BF.apply_file(f, f, W, bn)
            d = json.load(open(f)); d.setdefault('BUSTIDEAL', []).append(note); json.dump(d, open(f, 'w'), separators=(',', ':'))
        log('   저장 %d개 파일' % len(fs))
    elif suffix:
        out = []
        for f in [model] + [f for f, ym in skins]:
            b, e = os.path.splitext(f); o = (b[:-5] + suffix + '_game' if b.endswith('_game') else b + suffix) + e
            BF.apply_file(f, o, W, bn)
            if not b.endswith('_game'):
                d = json.load(open(o)); d['shape'] = os.path.basename(b) + suffix; json.dump(d, open(o, 'w'), separators=(',', ':'))
            out.append(o)
        log('   시안 파일 ' + ' '.join(os.path.relpath(o, BS.C) for o in out))
    return r, note


if __name__ == '__main__':
    a = sys.argv[1:]; g = lambda k, t=float: t(a[a.index(k) + 1]) if k in a else None
    run(a[0], g('--ratio'), g('--gap'), g('--suffix', str), '--write' in a)
