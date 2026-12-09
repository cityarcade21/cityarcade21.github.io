# 제네바 후보 지역 그림: python3 tools/geneva/range_map.py 받은파일.json 저장.png
import json,sys
from PIL import Image,ImageDraw,ImageFont
d=json.load(open(sys.argv[1])); out=sys.argv[2]
F='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
f1=ImageFont.truetype(F,30);f2=ImageFont.truetype(F,21);f3=ImageFont.truetype(F,17)
VX0,VY0,VX1,VY1=6.125,46.188,6.170,46.232
KX=111.32*0.692;KY=111.2
W=640;H=int(W*(VY1-VY0)*KY/((VX1-VX0)*KX))
def P(lon,lat): return ((lon-VX0)/(VX1-VX0)*W,(VY1-lat)/(VY1-VY0)*H)
def rings(members):
    segs=[[(p['lon'],p['lat']) for p in m['geometry']] for m in members if m.get('role')=='outer' and m.get('geometry')]
    R=[]
    while segs:
        r=segs.pop(0);ch=True
        while ch and r[0]!=r[-1]:
            ch=False
            for i,s in enumerate(segs):
                if s[0]==r[-1]: r+=s[1:];segs.pop(i);ch=True;break
                if s[-1]==r[-1]: r+=s[::-1][1:];segs.pop(i);ch=True;break
        R.append(r)
    return R
B=[];R=[];WAT=[];PARK=[]
MAJ={'motorway':4,'trunk':4,'primary':4,'secondary':3,'tertiary':2.5,'unclassified':1.5,'residential':1.5,'living_street':1.2,'pedestrian':1}
for e in d['elements']:
    t=e.get('tags',{})
    if e['type']=='relation':
        if t.get('natural')=='water': WAT+=rings(e.get('members',[]))
        elif t.get('leisure')=='park': PARK+=rings(e.get('members',[]))
        continue
    if 'geometry' not in e: continue
    g=[(p['lon'],p['lat']) for p in e['geometry']]
    if 'building' in t:
        B.append((g,sum(p[0] for p in g)/len(g),sum(p[1] for p in g)/len(g)))
    elif t.get('highway') in MAJ: R.append((g,MAJ[t['highway']]))
    elif t.get('natural')=='water' or t.get('waterway')=='riverbank': WAT.append(g)
    elif t.get('leisure') in('park','garden') or t.get('landuse') in('grass','recreation_ground','village_green','forest','meadow') or t.get('natural')=='wood': PARK.append(g)
SPOTS=[('제도 분수',6.1557,46.2073),('구시가지·대성당',6.1485,46.2011),('몽블랑 다리',6.1497,46.2066),('코르나뱅 역',6.1423,46.2102),('꽃시계',6.1504,46.2041),('종교개혁 기념비',6.1459,46.2001),('UN 본부·부러진 의자',6.1405,46.2226),('플랭팔레',6.1425,46.1955),('카루주',6.1395,46.1847)]
boxes=[('①','호수 양안 + 구시가지',(6.139,46.197,6.163,46.214),(220,60,60)),
       ('②','①에 UN 본부까지 북쪽으로',(6.135,46.197,6.163,46.228),(230,140,20)),
       ('③','구시가지 + 플랭팔레 (남쪽)',(6.136,46.190,6.160,46.208),(40,120,220))]
def km(x0,y0,x1,y1): return (x1-x0)*KX,(y1-y0)*KY
panels=[]
for num,name,(x0,y0,x1,y1),col in boxes:
    im=Image.new('RGB',(W,H),(236,230,214));dr=ImageDraw.Draw(im)
    for g in PARK:
        if len(g)>2: dr.polygon([P(*p) for p in g],fill=(170,205,150))
    for g in WAT:
        if len(g)>2: dr.polygon([P(*p) for p in g],fill=(120,180,215))
    inb=lambda x,y:x0<=x<=x1 and y0<=y<=y1
    nb=0
    for g,cx,cy in B:
        ok=inb(cx,cy);nb+=ok
        if len(g)>2: dr.polygon([P(*p) for p in g],fill=(120,110,100) if ok else (205,198,184))
    nr=0
    for g,w in R:
        mx=sum(p[0] for p in g)/len(g);my=sum(p[1] for p in g)/len(g);ok=inb(mx,my);nr+=ok
        dr.line([P(*p) for p in g],fill=(255,255,255) if ok else (232,226,214),width=int(w))
    a=P(x0,y1);b=P(x1,y0)
    dr.rectangle([a,b],outline=col,width=5)
    for n,lx,ly in SPOTS:
        x,y=P(lx,ly);dr.ellipse([x-6,y-6,x+6,y+6],fill=(200,30,60),outline='white',width=2)
        dr.text((x+9,y-10),n,font=f3,fill=(20,20,20),stroke_width=3,stroke_fill='white')
    w_,h_=km(x0,y0,x1,y1)
    top=Image.new('RGB',(W,96),'white');td=ImageDraw.Draw(top)
    td.text((14,8),f'{num} {name}',font=f1,fill=col)
    td.text((14,54),f'{w_:.1f}×{h_:.1f}km · 건물 {nb:,}채 · 차도 {nr:,}줄',font=f2,fill=(40,40,40))
    p=Image.new('RGB',(W,H+96),'white');p.paste(top,(0,0));p.paste(im,(0,96));panels.append(p)
    print(num,name,round(w_,1),round(h_,1),nb,nr)
o=Image.new('RGB',(W*3+40,H+96),'white')
for i,p in enumerate(panels): o.paste(p,(i*(W+20),0))
o.save(out)
