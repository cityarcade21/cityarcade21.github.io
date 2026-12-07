"""호수 안 모든 섬(물 다각형의 안쪽 고리) 위 건물을 map.js에서 뺀다. 2026-12-05 캐슬아일랜드 성 섬 위에 남은 OSM 건물(보라색 십자 상자)이 성과 겹쳐서.
build_osm_map.py도 같은 규칙(가장 큰 섬 → 모든 섬)으로 고쳤다. 쓰는 법: python3 tools/jamsil/drop_island_bld.py cities/jamsil/map.js"""
import json,sys
P=sys.argv[1];s=open(P,encoding='utf-8').read();head,body=s.split('window.CITY_MAP=',1);D=json.loads(body.rstrip().rstrip(';'))
def inside(p,r):
    c=False;j=len(r)-1
    for i in range(len(r)):
        a,b=r[i],r[j]
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<a[0]+(p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1]):c=not c
        j=i
    return c
holes=[[(h[i],h[i+1]) for i in range(0,len(h),2)] for w in D['water'] for h in w[1:]]
keep=[i for i,b in enumerate(D['bld']) if not any(inside((sum(b[1::2])/len(b[1::2]),sum(b[2::2])/len(b[2::2])),H) for H in holes)]
print('bld on islands',len(D['bld'])-len(keep))
D['bld']=[D['bld'][i] for i in keep]
if 'bcode' in D and len(D['bcode'])>=len(keep):D['bcode']=[D['bcode'][i] for i in keep] if isinstance(D['bcode'],list) else D['bcode']
open(P,'w',encoding='utf-8').write(head+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
