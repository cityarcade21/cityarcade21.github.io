# room1009/outfits/mh/list.json 만들기. python3 -I mhlist.py <assets.json> <outdir>
# 이름표: clothlab.txt(옷 211벌 A01…), acclab.txt(신발·모자·장신구·보석·장갑, 자산4)
import json,os,sys
AJ,OUT=sys.argv[1],sys.argv[2];H=os.path.dirname(os.path.abspath(__file__))
cat={'Underwear':'속옷','Gown/Robe':'드레스','Shirt/T-shirt/Sweater':'상의','Uniform/Armor':'제복','Pants':'바지','Skirt':'치마',
     'Shoes/Boots/Socks':'신발','Hat/Helmet':'모자','Accessory':'장신구','Jewelry':'보석','Gloves':'장갑'}
A=json.load(open(AJ));A=A if isinstance(A,list) else list(A.values())
E={str(a['nid']):a for a in A if a.get('type')=='clothes'}
lab={}
for fn in ('clothlab.txt','acclab.txt'):
    p=os.path.join(H,fn)
    if os.path.exists(p):
        for l in open(p).read().split('\n'):
            t=l.split(' ')
            if len(t)>1:lab[t[1]]=t[0]
L=[]
for f in sorted(os.listdir(OUT)):
    n=f[:-5]
    if not n.isdigit():continue
    m=json.load(open(OUT+'/'+f))['meshes'][0]
    L.append(dict(id='mh'+n,shape='mh/'+n,name=f"{lab.get(n,'')} {cat[E[n]['category']]} {E[n]['title']}".strip(),tex={m['name']:'mh/'+m['tex']},noHeel=True))
L.sort(key=lambda x:int(x['id'][2:]))
json.dump(L,open(OUT+'/list.json','w'),ensure_ascii=False,separators=(',',':'));print(len(L))
