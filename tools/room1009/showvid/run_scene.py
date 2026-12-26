import json,sys,subprocess,urllib.parse
import os;C=os.path.dirname(os.path.abspath(__file__));S=os.getcwd();L={c['id']:c for c in json.load(open(C+'/scenes.json'))}
ids=sys.argv[1:];ps=[]
for i in ids:
  c=L[i];g="nboob" if c["type"]=="nboob" else "bshow";q=f"char={c['char']}&{c['q']}&kind=word&g={g}&sv=_v/{i}.mp3&say="+urllib.parse.quote(c['line'])
  ps.append(subprocess.Popen(['timeout','900','node',C+'/rv.js',f'{S}/s_{i}.mp4',q,'http://127.0.0.1:8811/room1009/_pd.html'],stdout=open(f'{S}/s_{i}.log','w'),stderr=subprocess.STDOUT))
for p in ps:p.wait()
for i in ids:print(i,[l.strip() for l in open(f'{S}/s_{i}.log') if 'saved' in l or 'ERR' in l][:3])
