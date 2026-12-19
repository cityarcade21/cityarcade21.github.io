#!/usr/bin/env python3
"""유진 게임 모델에 기본 표정 굳히기(2026-12-18, 사용자 "유진표정개선"·"표정도").
표정 = 유진 세션이 사진에 쓴 것: faces_pure.json E(가장 부드럽게) + 입 다묾(mouth-compression .4, mouth-corner-puller .3).
python3 -I tools/eugene_face_bake.py chars/eugene/eugene_game.json [더 굳힐 모델…]
모델 안 morph(점 번호 i, 움직임 d)를 쉬는 자세 점에 더한다. 파일에 FACEBAKE 표시가 있으면 건너뜀(두 번 더하지 않음)."""
import json, sys
FACE = {'mouth-corner-puller': .3, 'mouth-elevation': .1, 'eyebrows-left-inner-up': 1.0, 'eyebrows-right-inner-up': 1.0,
        'eyebrows-left-up': .5, 'eyebrows-right-up': .5, 'eye-left-slit': .1, 'eye-right-slit': .1, 'mouth-compression': .4}
for fn in sys.argv[1:]:
    M = json.load(open(fn))
    if M.get('FACEBAKE'): print(fn, '이미 굳힘'); continue
    for m in M['meshes']:
        mo = m.get('morph') or {}; P = m['pos']; flat = not isinstance(P[0], list)
        for k, w in FACE.items():
            t = mo.get(k)
            if not t: continue
            I, D = t['i'], t['d']
            for n, v in enumerate(I):
                for a in range(3):
                    if flat: P[3 * v + a] += w * D[3 * n + a]
                    else: P[v][a] += w * D[3 * n + a]
    M['FACEBAKE'] = FACE
    json.dump(M, open(fn, 'w'), separators=(',', ':')); print(fn, '표정 굳힘')
