# 얼굴 10종 K~T(차이를 크게, 눈썹 그림도 바꿈). python3 looks3/gen.py → looks3/faceK~T.json. 바탕은 witch.json(얼굴 A)
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__)); base = json.load(open(H + '/../witch.json'))
OPP = [('incr', 'decr'), ('up', 'down'), ('in', 'out'), ('forward', 'backward')]
def put(t, k, v):
    for a, b in OPP:
        for x, y in ((a, b), (b, a)):
            if k.endswith('-' + x): t.pop(k[:-len(x)] + y, None)
    if v: t[k] = v
    else: t.pop(k, None)
def face(brow, **kw):
    c = copy.deepcopy(base); t = c['targets']
    for k, v in kw.items():
        k = k.replace('__', '/').replace('_', '-')
        if k.startswith('LR/'):
            for s in 'lr': put(t, k[3:].split('/')[0] + '/' + s + '-' + k.split('/')[-1], v)
        else: put(t, k, v)
    for p in c['parts']:
        if p['name'] == 'brows': p['dir'] = 'eyebrows/' + brow
    c['brow'] = brow; return c
F = {
 'K': face('eyebrow006', **{'LR/eyes__eye_corner2_up': 1.0, 'LR/eyes__eye_eyefold_down': 0.8, 'LR/cheek__cheek_bones_incr': 0.6, 'LR/cheek__cheek_volume_decr': 0.7, 'chin__chin_triangle': 1.0, 'eyebrows__eyebrows_angle_up': 0.8, 'nose__nose_scale_vert_incr': 0.3}),
 'L': face('eyebrow005', **{'macrodetails__caucasian-female-young': 0.5, 'macrodetails__asian-female-young': 0.5, 'LR/eyes__eye_corner2_up': 0.6, 'LR/eyes__eye_scale_incr': 0.2, 'mouth__mouth_upperlip_volume_incr': 0.3, 'mouth__mouth_lowerlip_volume_incr': 0.4, 'eyebrows__eyebrows_angle_up': 0.0}),
 'M': face('eyebrow001', **{'LR/eyes__eye_scale_incr': 1.0, 'LR/eyes__eye_corner2_up': 0.3, 'LR/eyes__eye_eyefold_down': 0.0, 'head__head_age_decr': 0.5, 'nose__nose_scale_horiz_decr': 0.8, 'nose__nose_scale_vert_decr': 0.5, 'mouth__mouth_scale_horiz_decr': 0.6, 'eyebrows__eyebrows_angle_up': 0.0}),
 'N': face('eyebrow003', **{'LR/eyes__eye_corner2_up': 1.0, 'LR/eyes__eye_corner1_down': 0.6, 'LR/eyes__eye_eyefold_angle_up': 0.8, 'LR/eyes__eye_trans_out': 0.3, 'nose__nose_point_up': 0.7, 'mouth__mouth_upperlip_volume_incr': 1.0, 'mouth__mouth_lowerlip_volume_incr': 1.0, 'eyebrows__eyebrows_angle_up': 0.6}),
 'O': face('eyebrow008', **{'LR/eyes__eye_eyefold_down': 1.0, 'LR/eyes__eye_height1_decr': 0.6, 'LR/eyes__eye_corner2_up': 0.4, 'mouth__mouth_upperlip_volume_incr': 1.0, 'mouth__mouth_lowerlip_volume_incr': 1.0, 'mouth__mouth_scale_horiz_decr': 0.0, 'mouth__mouth_scale_horiz_incr': 0.2, 'eyebrows__eyebrows_angle_up': 0.0, 'eyebrows__eyebrows_trans_down': 0.4}),
 'P': face('eyebrow002', **{'LR/cheek__cheek_bones_incr': 0.9, 'LR/cheek__cheek_trans_up': 0.6, 'LR/cheek__cheek_volume_decr': 1.0, 'head__head_invertedtriangular': 0.8, 'eyebrows__eyebrows_trans_forward': 0.6, 'eyebrows__eyebrows_trans_down': 0.3, 'LR/eyes__eye_push1_in': 0.4, 'chin__chin_prominent_incr': 0.2}),
 'Q': face('eyebrow007', **{'head__head_scale_vert_incr': 0.4, 'chin__chin_height_incr': 0.5, 'nose__nose_scale_vert_incr': 0.6, 'nose__nose_greek_incr': 0.6, 'LR/eyes__eye_height2_decr': 0.5, 'LR/eyes__eye_scale_decr': 0.0, 'LR/eyes__eye_scale_incr': 0.1, 'mouth__mouth_upperlip_volume_incr': 0.2, 'mouth__mouth_lowerlip_volume_incr': 0.4, 'eyebrows__eyebrows_angle_up': 0.0}),
 'R': face('eyebrow006', **{'nose__nose_hump_incr': 0.55, 'nose__nose_point_down': 0.4, 'nose__nose_point_up': 0.0, 'nose__nose_scale_vert_incr': 0.5, 'nose__nose_scale_depth_incr': 0.4, 'mouth__mouth_upperlip_volume_incr': 0.0, 'mouth__mouth_lowerlip_volume_incr': 0.0, 'mouth__mouth_upperlip_volume_decr': 0.4, 'mouth__mouth_lowerlip_volume_decr': 0.3, 'chin__chin_prominent_incr': 0.8, 'eyebrows__eyebrows_angle_up': 1.0, 'LR/eyes__eye_corner2_up': 0.8}),
 'S': face('eyebrow001', **{'head__head_age_decr': 0.8, 'chin__chin_height_decr': 0.4, 'LR/eyes__eye_scale_incr': 0.7, 'LR/eyes__eye_corner2_up': 0.0, 'LR/eyes__eye_corner2_down': 0.4, 'LR/eyes__eye_eyefold_down': 0.2, 'mouth__mouth_upperlip_volume_incr': 0.6, 'mouth__mouth_lowerlip_volume_incr': 0.9, 'eyebrows__eyebrows_angle_up': 0.0, 'eyebrows__eyebrows_angle_down': 0.4}),
 'T': face('eyebrow011', **{'LR/eyes__eye_trans_out': 0.6, 'LR/eyes__eye_height2_decr': 0.6, 'LR/eyes__eye_corner2_up': 0.2, 'eyebrows__eyebrows_trans_down': 0.7, 'eyebrows__eyebrows_angle_up': 0.0, 'eyebrows__eyebrows_angle_down': 0.3, 'forehead__forehead_scale_vert_decr': 0.0, 'forehead__forehead_scale_vert_incr': 0.6, 'mouth__mouth_upperlip_volume_incr': 0.0, 'mouth__mouth_lowerlip_volume_incr': 0.2, 'mouth__mouth_scale_horiz_decr': 0.6}),
}
for k, c in F.items(): json.dump(c, open(f'{H}/face{k}.json', 'w'), indent=1)
print(' '.join(F))
