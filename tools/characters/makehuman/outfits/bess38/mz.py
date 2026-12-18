# ※ 표준 치수는 tools/body_size.py(2026-12-18 몸표준화). 이 도구가 내는 둘레는 재는 높이·방법이 달라 표준과 다를 수 있음 → 사용자에게 말하는 수치는 body_size.py 값, 표는 docs/body_sizes.md
import json,sys,numpy as np,runpy,os,io,contextlib
fs=sys.argv[1:];sys.argv=[sys.argv[0]];os.environ['TB']='36'
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path(os.path.dirname(os.path.abspath(__file__))+'/bsf.py')
for f in fs:
  M=json.load(open(f));x=[m for m in M['meshes'] if m['name']=='skin'][0];P=np.array(x['pos'],float).reshape(-1,3);I=np.array(x['idx']).reshape(-1,3)
  print(f.split('/')[-1],{a:round(float(v)*10/2.54,1) for a,v in g['meas'](P,I).items()})
