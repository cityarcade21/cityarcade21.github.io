# 롱폼 대본 판 만들기: python3 docs/longform/build.py → concrete_room_5min.md·10min·20min (+ 길이 어림)
# 어림: 대사 = 영어 단어 / 2.4초 + 0.7초, 지문 = 단어 / 3 + 2초(동작 시간)
import os, re
D = os.path.dirname(os.path.abspath(__file__))
TITLE = {5: 'The Concrete Room — Short Cut', 10: 'The Concrete Room', 20: "The Concrete Room — Extended Cut"}
KO = {5: '콘크리트 방 — 짧은 판(5분)', 10: '콘크리트 방(10분)', 20: '콘크리트 방 — 확장판(20분)'}
CAST = {'K': 'K (29)', 'BESS': 'Bess (27)', 'SERENA': 'Serena (28)', 'PIXIE': 'Pixie', 'DEEPDARK': 'Deepdark', 'JACK': 'Jack (31)',
        'BLACKRAY': 'Blackray (32)', 'NAVIS': 'Navis', 'OAK': 'Oak', 'MAN': 'Man in a black glove'}
scenes = []
for ln in open(D + '/concrete_room_master.txt', encoding='utf-8'):
    ln = ln.rstrip('\n')
    if not ln.strip() or ln.startswith('#'): continue
    if ln.startswith('@'):
        v, en, ko = [x.strip() for x in ln[1:].split('|')]; scenes.append({'v': {int(x) for x in v.split(',')}, 'en': en, 'ko': ko, 'ls': []}); continue
    m = re.match(r'\[([\d,]+)\]\s*(.*)', ln); vv = None
    if m: vv = {int(x) for x in m.group(1).split(',')}; ln = m.group(2)
    scenes[-1]['ls'].append((vv, ln))
def secs(kind, en):
    w = len(en.split()); return w / 3 + 2 if kind == 'act' else w / 2.4 + 0.7
for V in (5, 10, 20):
    out = [f'# {TITLE[V]}', '', f'*{KO[V]}*', '', '- Language: English. Subtitles: English on top, Korean below.', '- 언어: 영어. 자막: 위 영어, 아래 한국어.', '']
    body = []; tot = 0; who = set(); n = 0
    for sc in scenes:
        if V not in sc['v']: continue
        n += 1; body += [f'## Scene {n}. {sc["en"]}', f'*{sc["ko"]}*', '']; st = 0
        for vv, ln in sc['ls']:
            if vv and V not in vv: continue
            if ln.startswith('>'):
                en, ko = [x.strip() for x in ln[1:].split('//')]; st += secs('act', en); body += [f'*({en})*', f'*({ko})*', '']
            else:
                nm, rest = ln.split(':', 1); en, ko = [x.strip() for x in rest.split('//')]; who.add(nm.strip())
                st += secs('line', en); body += [f'**{CAST[nm.strip()].split(" (")[0].upper()}:** {en}', f'↳ {ko}', '']
        tot += st
    out += ['- Cast: ' + ', '.join(CAST[k] for k in CAST if k in who), f'- Scenes: {n}', f'- Estimated runtime: about {tot / 60:.1f} min', '', '---', ''] + body
    open(f'{D}/concrete_room_{V}min.md', 'w', encoding='utf-8').write('\n'.join(out))
    print(V, 'min version:', n, 'scenes, about', round(tot / 60, 1), 'min')
