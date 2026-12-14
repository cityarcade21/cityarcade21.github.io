import json,os,sys
S,OUT=sys.argv[1],sys.argv[2]
cat={'Underwear':'속옷','Gown/Robe':'드레스','Shirt/T-shirt/Sweater':'상의','Uniform/Armor':'제복','Pants':'바지','Skirt':'치마'}
E={str(a['nid']):a for a in json.load(open(S+'/dl/cloth.json'))}
lab={l.split(' ')[1]:l.split(' ')[0] for l in open(S+'/clothlab.txt').read().split('\n')}
L=[]
for f in sorted(os.listdir(OUT)):
    n=f[:-5]
    if not n.isdigit():continue
    m=json.load(open(OUT+'/'+f))['meshes'][0]
    L.append(dict(id='mh'+n,shape='mh/'+n,name=f"{lab.get(n,'')} {cat[E[n]['category']]} {E[n]['title']}".strip(),tex={m['name']:'mh/'+m['tex']},noHeel=True))
L.sort(key=lambda x:int(x['id'][2:]))
json.dump(L,open(OUT+'/list.json','w'),ensure_ascii=False,separators=(',',':'));print(len(L))
