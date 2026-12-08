import json,sys,math
from PIL import Image,ImageDraw,ImageFont
d=json.load(open(sys.argv[1])); out=sys.argv[2]
F='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
f1=ImageFont.truetype(F,34);f2=ImageFont.truetype(F,24);f3=ImageFont.truetype(F,20)
VX0,VY0,VX1,VY1=-157.846,21.249,-157.793,21.296
W=780;H=int(W*(VY1-VY0)*111.2/((VX1-VX0)*103.8))
def P(lon,lat): return ((lon-VX0)/(VX1-VX0)*W,(VY1-lat)/(VY1-VY0)*H)
canal=[e for e in d['elements'] if e.get('tags',{}).get('name')=='Ala Wai Canal'][0]['geometry']
cpts=sorted((p['lon'],p['lat']) for p in canal)
def canal_lat(x):
    ys=[y for X,y in cpts if abs(X-x)<0.0008]; return max(ys) if ys else None
def beyond(x,y):
    if x>-157.8169: return y>21.2745 and x<-157.809 and y>21.2745+(x+157.8169)*0 
    c=canal_lat(x)
    return c is not None and y>c-0.0003 and x>-157.8412
B=[];R=[];WAT=[];PARK=[];COAST=[]
MAJ={'motorway':4,'trunk':4,'primary':4,'secondary':3,'tertiary':2.5,'unclassified':1.5,'residential':1.5,'living_street':1.2}
for e in d['elements']:
    if e['type']!='way' or 'geometry' not in e: continue
    t=e.get('tags',{});g=[(p['lon'],p['lat']) for p in e['geometry']]
    if 'building' in t:
        cx=sum(p[0] for p in g)/len(g);cy=sum(p[1] for p in g)/len(g);B.append((g,cx,cy))
    elif t.get('highway') in MAJ: R.append((g,MAJ[t['highway']],t['highway']))
    elif t.get('natural')=='water': WAT.append(g)
    elif t.get('natural')=='coastline': COAST.append(g)
    elif t.get('leisure') in('park','garden') or t.get('landuse') in('grass','recreation_ground','village_green','forest','meadow') or t.get('natural') in('wood','scrub','heath'): PARK.append(g)
def base():
    im=Image.new('RGB',(W,H),(236,230,214));dr=ImageDraw.Draw(im)
    for g in COAST: dr.line([P(*p) for p in g],fill=(10,10,10),width=3)
    ImageDraw.floodfill(im,P(-157.845,21.250),(120,180,215),thresh=40)
    for g in PARK:
        if len(g)>2: dr.polygon([P(*p) for p in g],fill=(170,205,150))
    for g in WAT:
        if len(g)>2: dr.polygon([P(*p) for p in g],fill=(120,180,215))
    for g in COAST: dr.line([P(*p) for p in g],fill=(120,180,215),width=3)
    return im,dr
boxes=[
 ('①','넓게',(-157.843,21.252,-157.796,21.291),False,(220,60,60)),
 ('②','가운데',(-157.842,21.253,-157.803,21.290),False,(230,140,20)),
 ('③','가운데 + 운하 바깥 주택가 건물 빼기',(-157.842,21.253,-157.803,21.290),True,(40,120,220)),
]
panels=[]
for num,name,(x0,y0,x1,y1),cut,col in boxes:
    im,dr=base()
    inb=lambda x,y:x0<=x<=x1 and y0<=y<=y1
    nb=0
    for g,cx,cy in B:
        if not inb(cx,cy): c=(205,198,184)
        elif cut and beyond(cx,cy): c=(205,198,184)
        else: c=(120,110,100);nb+=1
        if len(g)>2: dr.polygon([P(*p) for p in g],fill=c)
    nr=0
    for g,w,h in R:
        mx=sum(p[0] for p in g)/len(g);my=sum(p[1] for p in g)/len(g)
        ok=inb(mx,my); nr+=ok
        dr.line([P(*p) for p in g],fill=(255,255,255) if ok else (232,226,214),width=int(w))
    # dim outside
    ov=Image.new('RGBA',(W,H),(0,0,0,0));od=ImageDraw.Draw(ov)
    a=P(x0,y1);b=P(x1,y0)
    od.rectangle([0,0,W,a[1]],fill=(255,255,255,120));od.rectangle([0,b[1],W,H],fill=(255,255,255,120))
    od.rectangle([0,a[1],a[0],b[1]],fill=(255,255,255,120));od.rectangle([b[0],a[1],W,b[1]],fill=(255,255,255,120))
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB');dr=ImageDraw.Draw(im)
    dr.rectangle([a,b],outline=col,width=5)
    for txt,lon,lat in [('알라와이 운하',-157.833,21.2915),('해변',-157.8335,21.2765),('카피올라니 공원',-157.8225,21.2655),('다이아몬드 헤드',-157.8135,21.2615),('해안 도로',-157.8115,21.2535),('바다',-157.842,21.262)]:
        x,y=P(lon,lat);dr.text((x,y),txt,font=f3,fill=(20,40,70),stroke_width=3,stroke_fill=(255,255,255))
    km=f'{(x1-x0)*103.8:.1f}×{(y1-y0)*111.2:.1f}km'
    head=Image.new('RGB',(W,96),(255,255,255));hd=ImageDraw.Draw(head)
    hd.text((16,8),f'{num} {name}',font=f1,fill=col)
    hd.text((16,56),f'{km} · 건물 {nb:,}채 · 차도 {nr:,}줄',font=f2,fill=(30,30,30))
    pan=Image.new('RGB',(W,96+H+20),(255,255,255));pan.paste(head,(0,0));pan.paste(im,(0,96))
    panels.append(pan);print(num,name,km,nb,nr)
tot=Image.new('RGB',(W,sum(p.height for p in panels)+70),(255,255,255))
td=ImageDraw.Draw(tot);td.text((16,14),'호놀룰루 범위 후보 (참고: 서울 약 4,950채, 잠실 2,081채)',font=f2,fill=(0,0,0))
y=70
for p in panels: tot.paste(p,(0,y));y+=p.height
tot.save(out);print(tot.size)
