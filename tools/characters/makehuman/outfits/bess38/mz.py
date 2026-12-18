import json,sys,numpy as np,runpy,os,io,contextlib
fs=sys.argv[1:];sys.argv=[sys.argv[0]];os.environ['TB']='36'
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path(os.path.dirname(os.path.abspath(__file__))+'/bsf.py')
for f in fs:
  M=json.load(open(f));x=[m for m in M['meshes'] if m['name']=='skin'][0];P=np.array(x['pos'],float).reshape(-1,3);I=np.array(x['idx']).reshape(-1,3)
  print(f.split('/')[-1],{a:round(float(v)*10/2.54,1) for a,v in g['meas'](P,I).items()})
