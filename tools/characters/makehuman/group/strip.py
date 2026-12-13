import json,sys
src,dst,drop=sys.argv[1],sys.argv[2],sys.argv[3].split(',') if len(sys.argv)>3 else []
d=json.load(open(src))
k='meshes' if 'meshes' in d else None
if not k: print(list(d)); sys.exit()
print([m.get('name') for m in d[k]], {m.get('name'):m.get('tex') for m in d[k] if m.get('name')=='body'})
if dst!='-':
  d[k]=[m for m in d[k] if m.get('name') not in drop]
  if len(sys.argv)>4:
    for m in d[k]:
      if m.get('name')=='body': m['tex']=sys.argv[4]
  json.dump(d,open(dst,'w')); print('->',[m.get('name') for m in d[k]])
