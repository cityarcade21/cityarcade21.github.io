#!/bin/bash
# setup.sh nude|clothed|clean
cd /home/user/cityarcade21.github.io; S=/tmp/claude-0/s/076029968193/scratchpad
clean(){ python3 tools/body_shot/prep.py clean; rm -f chars/kay/_nude.json chars/ember/_nude.json chars/bess/_nude.json chars/yujin/_E.json chars/yujin/c0.jpg chars/yujin/c1.jpg chars/yujin/shoes.jpg chars/midori/_shoe.json; cp $S/idle.bak chars/idle.js; }
clean
[ "$1" = clean ] && exit
if [ "$1" = nude ]; then
python3 tools/body_shot/prep.py make; cp $S/yj/yujin_E.json chars/yujin/_E.json
python3 - <<'P'
import json
R='chars/'
for c,base,drop,btex in (('kay','hero_game.json',('tee','shorts','shoes'),None),('ember','bikini_game.json',('halter',),None),('bess','longtee_game.json',('longtee','heels','tiara'),'_bodynude.jpg')):
    M=json.load(open(R+c+'/'+base));O=json.load(open(R+c+'/outfits/_bare.json'));F=json.load(open(R+c+'/outfits/mh140.json'))
    M['meshes']=[m for m in M['meshes'] if m['name'] not in drop]
    b=[m for m in M['meshes'] if m['name']=='body'][0]
    if btex:b['tex']=btex
    H=F['hide'];n=len(b['idx'])//3;hd=[0]*n
    for i in range(0,len(H),2):
        for t in range(H[i],H[i]+H[i+1]):hd[t]=1
    b['idx']=[v for t in range(n) if not hd[t] for v in b['idx'][3*t:3*t+3]]
    for s in O['meshes']:
        s=dict(s);s['tex']=b['tex'];s['alpha']=False;s.pop('n',None);M['meshes'].append(s)
    json.dump(M,open(R+c+'/_nude.json','w'))
P
X="WHO.kay.file='_nude.json';WHO.ember.file='_nude.json';WHO.maypark.file='maybare_game.json';WHO.midori.file='midori_game.json';"; Y="WHO.bess.file='_nude.json';"
else
cp $S/yjc/yujin_E.json chars/yujin/_E.json; cp $S/yjc/c0.jpg $S/yjc/c1.jpg $S/yjc/shoes.jpg chars/yujin/; cp $S/midori_shoe.json chars/midori/_shoe.json; X="WHO.midori.file='_shoe.json';"; Y=""
fi
X="$X" Y="$Y" python3 - <<'P'
import os
p='chars/idle.js';L=open(p,encoding='utf8').read().split('\n')
i=[k for k,l in enumerate(L) if l.startswith('WHO.midori=')][0]
L.insert(i+1,"WHO.yujin=Object.assign({},WHO.midori,{file:'_E.json'});"+os.environ['X'])
s='\n'.join(L);b="for(const k in WHO)WHO[k].acts=";assert b in s
open(p,'w',encoding='utf8').write(s.replace(b,os.environ['Y']+b,1))
P
