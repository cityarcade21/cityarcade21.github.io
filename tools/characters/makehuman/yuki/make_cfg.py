# 유키 설정 만들기: 케이 설정(hero_v2.json)에서 출발해 얼굴형·체형·머리·눈만 바꾼다.
# python3 make_cfg.py <케이 hero_v2.json> <출력 폴더>  -> yuki_A.json, yuki_B.json, yuki_C.json
# 2026-12-05 사용자 선택: 얼굴형은 케이와 다르게, 몸은 케이와 비슷하게(작고 가냘프게 약 158cm),
# 검은 단발(앞머리 없음), 케이와 같은 피부 + 갈색 눈, 옷은 케이와 같은 흰 티 + 핑크 반바지
import json, sys, copy

kay = json.load(open(sys.argv[1])); OUT = sys.argv[2]

# 케이 얼굴에만 쓴 값들(얼굴을 새로 잡으려고 뺀다). 몸·옷 관련 값은 그대로 둔다
FACE_PREFIX = ('head/', 'chin/', 'cheek/', 'eyes/', 'eyebrows/', 'mouth/', 'nose/', 'forehead/')

BODY = {  # 더 가냘프게(체중을 조금 덜고 어깨·허리 조금 더 좁게). 키는 조립 뒤 SC로 줄인다
    "macrodetails/universal-female-young-averagemuscle-averageweight": 0.6,
    "macrodetails/universal-female-young-averagemuscle-minweight": 0.4,
}

FACES = {
    # A: 둥근 동안형. 볼이 통통하고 턱이 짧고 눈이 크고 둥글다
    "A": {
        "head/head-round": 0.55, "head/head-age-decr": 0.45, "head/head-scale-vert-decr": 0.2,
        "cheek/l-cheek-volume-incr": 0.35, "cheek/r-cheek-volume-incr": 0.35,
        "chin/chin-height-decr": 0.45, "chin/chin-width-decr": 0.25, "chin/chin-prominent-decr": 0.2,
        "eyes/l-eye-scale-incr": 0.6, "eyes/r-eye-scale-incr": 0.6,
        "eyes/l-eye-height2-incr": 0.45, "eyes/r-eye-height2-incr": 0.45,
        "nose/nose-scale-vert-decr": 0.4, "nose/nose-volume-decr": 0.5, "nose/nose-scale-horiz-decr": 0.3,
        "mouth/mouth-scale-horiz-decr": 0.3, "mouth/mouth-upperlip-volume-incr": 0.3,
        "mouth/mouth-lowerlip-volume-incr": 0.45, "mouth/mouth-cupidsbow-incr": 0.4,
        "nose/nose-point-up": 0.1, "mouth/mouth-angles-up": 0.3,
        "forehead/forehead-scale-vert-incr": 0.2,
    },
    # B: 동양 얼굴형 섞기(얼굴 뼈대만 60%, 피부 그림은 케이 것). 갸름한 턱, 낮은 코, 눈꼬리 살짝 올라감
    "B": {
        "macrodetails/caucasian-female-young": 0.4, "macrodetails/asian-female-young": 0.6,
        "head/head-age-decr": 0.3, "head/head-oval": 0.4,
        "chin/chin-width-decr": 0.35, "chin/chin-height-decr": 0.2,
        "eyes/l-eye-scale-incr": 0.35, "eyes/r-eye-scale-incr": 0.35,
        "eyes/l-eye-corner2-up": 0.2, "eyes/r-eye-corner2-up": 0.2,
        "nose/nose-volume-decr": 0.3, "nose/nose-width2-decr": 0.25,
        "mouth/mouth-scale-horiz-decr": 0.2, "mouth/mouth-lowerlip-volume-incr": 0.3,
        "mouth/mouth-cupidsbow-incr": 0.3, "mouth/mouth-angles-up": 0.3,
    },
    # C: 날렵한 고양이상. 역삼각형 얼굴, 광대 살짝, 눈꼬리 위로, 뾰족한 턱
    "C": {
        "head/head-invertedtriangular": 0.55, "head/head-age-decr": 0.25, "head/head-fat-decr": 0.3,
        "chin/chin-triangle": 0.5, "chin/chin-prominent-incr": 0.3, "chin/chin-width-decr": 0.4,
        "cheek/l-cheek-bones-incr": 0.3, "cheek/r-cheek-bones-incr": 0.3,
        "eyes/l-eye-corner2-up": 0.5, "eyes/r-eye-corner2-up": 0.5,
        "eyes/l-eye-corner1-down": 0.2, "eyes/r-eye-corner1-down": 0.2,
        "eyes/l-eye-scale-incr": 0.4, "eyes/r-eye-scale-incr": 0.4,
        "eyebrows/eyebrows-angle-up": 0.2,
        "nose/nose-scale-horiz-decr": 0.4, "nose/nose-point-up": 0.3, "nose/nose-volume-decr": 0.35,
        "mouth/mouth-scale-horiz-decr": 0.25, "mouth/mouth-upperlip-volume-incr": 0.35,
        "mouth/mouth-lowerlip-volume-incr": 0.3, "mouth/mouth-angles-up": 0.3,
    },
}

# D: 참고 사진 쪽(2026-12-05 사용자 "전부 다 하기"): B(동양형)에 A(둥근 동안형)를 35% 섞고 눈꼬리를 살짝 내림
D = {k: v for k, v in FACES["B"].items() if not k.startswith("eyes/l-eye-corner") and not k.startswith("eyes/r-eye-corner")}
import os as _os
AMIX = float(_os.environ.get('AMIX', '0.35'))       # 둥근 동안형을 섞는 비율(2026-12-05 3차 뒤 사용자: 덜 통통하게 -> 0.2)
EYE_ADD = float(_os.environ.get('EYE_ADD', '0'))    # 눈 크기 더하기(같은 때: 눈 조금 크게 -> 0.15)
for k, v in FACES["A"].items():
    if not k.startswith("macrodetails"): D[k] = round(D.get(k, 0) * (1 - AMIX) + v * AMIX, 3)
for k in ("eyes/l-eye-scale-incr", "eyes/r-eye-scale-incr"): D[k] = round(D[k] + EYE_ADD, 3)
D.update({"eyes/l-eye-corner2-down": 0.2, "eyes/r-eye-corner2-down": 0.2})
D.update(json.loads(_os.environ.get('FACE_EXTRA', '{}')))   # FACE_EXTRA: 얼굴 값 덧쓰기(JSON). 2026-12-05 14차: 볼·턱·입술·눈썹·눈꼬리
FACES["D"] = D

# 세 얼굴 공통(1차 시안에서 눈썹이 낮고 진해 화나 보였음): 눈썹을 올리고 눈을 조금 키운다
COMMON = {"eyebrows/eyebrows-trans-up": 0.35}

import os
HAIR = os.environ.get('HAIR', '1669')   # 머리 자료 번호(1669 일자 단발, 1681/1685/1689 앞머리 있는 단발)
CURVY = os.environ.get('CURVY') == '1'  # D부터: 케이 체중 그대로, 허리만 더 가늘게(가슴·엉덩이는 조립 뒤 size.py로)
if CURVY: BODY = {"torso/measure-waist-circ-decr": 0.75}

for key, face in FACES.items():
    if os.environ.get('ONLY') and key not in os.environ['ONLY']: continue
    face = {**face, **COMMON}
    c = copy.deepcopy(kay)
    t = {k: v for k, v in c['targets'].items() if not k.startswith(FACE_PREFIX)}
    t.update(BODY)
    if 'macrodetails/asian-female-young' in face:
        t.pop('macrodetails/caucasian-female-young', None)
    t.update(face)
    c['targets'] = t
    for p in c['parts']:
        if p['name'] == 'eyes': p['tex'] = 'eye_brown.png'
        if p['name'] == 'brows': p['tex'] = 'brow_y.png'   # brows.py로 연하게 한 brow010
        if p['name'] == 'shorts': p['tex'] = 'sport_ns.jpg'
        if p['name'] == 'hair': p['dir'] = 'comm/h' + HAIR; p['tex'] = 'hn_y' + HAIR + '.png'
    json.dump(c, open(f'{OUT}/yuki_{key}_{HAIR}.json', 'w'), indent=1, ensure_ascii=False)
    print('cfg', key, len(t))
