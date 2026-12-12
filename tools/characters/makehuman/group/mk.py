import json,sys,os
G=os.path.dirname(os.path.abspath(__file__));MH=sys.argv[1]
H=open(MH+'/gallery/enh.js').read()+open(MH+'/gallery/yoga.js').read()+open(G+'/scene.js').read()
shots=json.load(open(sys.argv[2]))
out=[]
for s in shots:
  js="(()=>{"+s.get('pre','')+";CIRCLE(%s,%s);"%(json.dumps(s.get('R',0.8)),json.dumps(s['angs']))+s.get('post0','')
  for rep in range(2):
    for i,o in enumerate(s['poses']): js+="POSE(%d,%s);"%(i,json.dumps(o))
  js+=s.get('post','')+";return SHOOT(%s,%s,%s)})()"%(json.dumps(s['cam']),json.dumps(s['tgt']),json.dumps(s.get('fov',30)))
  out.append(js)
json.dump({'helpers':H,'shots':out},open(sys.argv[3],'w'))
