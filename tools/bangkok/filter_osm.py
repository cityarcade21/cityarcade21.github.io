"""방콕 OSM 자료에서 길 위에 걸친 건물(BTS 역 건물, 육교 지붕, 위층만 있는 건물)을 빼는 도구.
그대로 두면 엔진이 땅부터 세워 고가철도와 차도를 막는다. 고가철도·역은 cities/bangkok/extras.js가 따로 그린다.
사용(받기 -> 거르기 -> 만들기):
  BOX=13.7312,100.5501,13.7458,100.5659 bash tools/city/fetch_osm.sh /tmp/raw.json
  python3 tools/bangkok/filter_osm.py /tmp/raw.json /tmp/raw_f.json
  python3 tools/city/build_osm_city.py /tmp/raw_f.json cities/bangkok --box 100.5520,13.7330,100.5640,13.7440 --origin 100.5603,13.7370 --names name:en
"""
import json,sys
d=json.load(open(sys.argv[1]));out=[];drop=0;fixed=0
for e in d['elements']:
    t=e.get('tags',{});b=t.get('building')
    if b and (b=='train_station' or (b in('roof','carport') and t.get('layer','0') not in('0','-1')) or 'building:min_level' in t or 'min_level' in t):
        drop+=1;continue
    if b in('house','detached','residential') and 'height' in t:
        try:
            if float(t['height'])>30:del t['height'];fixed=fixed+1   # 높이가 잘못 적힌 집(119m 단독 주택)
        except ValueError:pass
    out.append(e)
d['elements']=out;json.dump(d,open(sys.argv[2],'w'));print('뺀 건물',drop,'높이 고친 집',fixed)
