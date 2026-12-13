# python3 run.py <출력 접두어> <시각들> <사람들> <방향들> [종류=5]   (env CRO, EXPO)
import sys, os, json
G = os.path.dirname(os.path.abspath(__file__))
out, ts, ps, ds = sys.argv[1], [float(x) for x in sys.argv[2].split(',')], [int(x) for x in sys.argv[3].split(',')], [int(x) for x in sys.argv[4].split(',')]
kind = int(sys.argv[5]) if len(sys.argv) > 5 else 5
os.chdir(G); sys.path.insert(0, G); sys.argv = ['x', '..', out, 'render']
import stand_talk as V
fr = []; idx = []
for p in ps:
    for d in ds:
        for t in ts:
            c = kind * 1000 + (10 * p + d if kind != 6 else d); fr.append(V.frame(t, c, 0, 1)); idx.append([p, d, t])
json.dump(idx, open(out + '.idx.json', 'w')); print(V.M.build('..', out, fr))
