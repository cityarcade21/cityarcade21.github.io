# 롱드레스 다리 꼬기용 속 몸(엉덩이~무릎 피부) 만들기 — 옆트임이 벌어질 때 속이 비어 보이지 않게(2026-12-12)
# 사용: python3 tools/casino/cross/make_under.py   → chars/kay/outfits/longtee_cross.json (카지노 kay.js만 불러 쓰고, 다리 꼬고 앉았을 때만 보임)
import json
B=json.load(open('room1009/outfits/base.json'));G=json.load(open('chars/kay/hero_game.json'))
gi={b['name']:i for i,b in enumerate(G['bones'])};bn=[b['name'] for b in B['bones']]
m=[x for x in B['meshes'] if x['name']=='body'][0];P=m['pos'];Y0,Y1=-3.7,1.0;IN=0.16   # IN: 옷 밖으로 비치지 않게 안쪽으로 줄이는 두께(몸 단위)
N=m['n']
keep=[Y0<p[1]<Y1 and abs(p[0])<3.2 for p in P];idx=m['idx'];tri=[]
for t in range(0,len(idx),3):
    a,b,c=idx[t:t+3]
    if keep[a] and keep[b] and keep[c]:tri+= [a,b,c]
used=sorted(set(tri));re={v:i for i,v in enumerate(used)}
si,sw=m['skinIndex'],m['skinWeight'];SI=[];SW=[]
for v in used:
    for k in range(4):
        j=si[v*4+k];w=sw[v*4+k];n=bn[j]
        if n not in gi:n='pelvis'
        SI.append(gi[n]);SW.append(round(w,4))
r=lambda a:[round(x,4) for x in a]
out={'name':'crossSkin','pos':[r([P[v][k]-N[v*3+k]*IN for k in range(3)]) for v in used],'uv':[r(m['uv'][v]) for v in used],'idx':[re[v] for v in tri],'skinIndex':SI,'skinWeight':SW,'order':0}
json.dump({'meshes':[out]},open('chars/kay/outfits/longtee_cross.json','w'),separators=(',',':'))
print(len(used),'verts',len(tri)//3,'tris')
