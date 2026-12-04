# 21번(넓게 서서 숙이기)을 여러 각도·근접으로 20장 (2026-12-04 사용자 요청)
# python3 yoga21_shots.py 폴더  (폴더/yoga.json 이 있어야 함, yoga_poses.py가 만든다) → 폴더/y21.json
import json, sys
S = sys.argv[1]
a = json.load(open(S + '/yoga.json'))[20]; post = a['o']['post']
def s(yaw, up=0.25, mood='day', focus=None):
    o = dict(a['o']); o['yaw'] = yaw; o['up'] = up
    if focus: o['post'] = post + ';focus(o,%s,%s,%s)' % (json.dumps(focus[0]), focus[1], focus[2])
    return {'P': a['P'], 'mood': mood, 'o': o}
L = [s(0), s(0, -0.3), s(35), s(72, 0.6), s(145, 0.5, mood='sunset'), s(180, 0.4), s(-145, 0.5), s(-72, 0.6, mood='sunset'), s(-35), s(0, 1.5), s(90, 1.8), s(30, 2.5), s(60, -0.25, mood='sunset'),
     s(180, focus=('head', 0.8, 0.05)), s(150, focus=('head', 0.7, 0.1)), s(20, focus=('hand_l', 1.1, 0.3)), s(160, focus=('neck_01', 1.6, 0.0)),
     s(-40, focus=('head', 1.5, 0.3), mood='sunset'), s(180, focus=('head', 1.7, 0.05)), s(-30, focus=('foot_r', 1.0, 0.25))]
json.dump(L, open(S + '/y21.json', 'w'))
