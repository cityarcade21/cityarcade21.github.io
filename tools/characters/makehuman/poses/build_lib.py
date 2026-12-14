#!/usr/bin/env python3
# 고른 포즈(list.json)를 변환해 tools/characters/pose_mh.js 를 만든다: python3 build_lib.py <BVH 폴더(<번호>.bvh)> [assets.json] > ../../pose_mh.js
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bvh2pose as B
D=sys.argv[1];L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'list.json')))
T={}
if len(sys.argv)>2:T={str(i['nid']):i for i in json.load(open(sys.argv[2])).values()}
print('// MakeHuman 사용자 자료실 포즈(CC0)를 우리 인물 뼈대 값으로 옮긴 것. 손으로 고치지 않는다: tools/characters/makehuman/poses/README.md')
print('// 쓰는 법: pose_shot.js·pose100.js 에서 이름 mh_… 로 고른다. p.mh = {q: 뼈마다 세계 돌림, a: 뼈가 가리킬 방향}(group_photo.html poseMH)')
print('const MH={')
for r in L:
    key,nid,ko,cat,cam=r[:5];ex=r[5] if len(r)>5 else {}
    c=B.convert(os.path.join(D,'%d.bvh'%nid));t=T.get(str(nid),{})
    o={'ko':ko,'cat':cat,'cam':cam,'src':nid,'en':t.get('title',''),'by':t.get('username','')};o.update(ex);c['q']=[round(x,3) for x in c['q']];c['a']={k:[round(x,3) for x in v] for k,v in c['a'].items()};o['p']={'mh':c};o['p'].update(r[6] if len(r)>6 else {})
    print('mh_%s:%s,'%(key,json.dumps(o,ensure_ascii=False,separators=(',',':'))))
print('};')
print('const BONES=%s;'%json.dumps(B.BONES,separators=(',',':')))
print('''// 좌우 뒤집기(거울): 왼쪽·오른쪽 뼈를 맞바꾸고 돌림·방향을 x축으로 뒤집는다
function mirrorMH(m){const q=m.q.slice(),a={},sw=n=>n.endsWith('_l')?n.slice(0,-1)+'r':n.endsWith('_r')?n.slice(0,-1)+'l':n;
  BONES.forEach((n,i)=>{const j=BONES.indexOf(sw(n)),s=m.q[4*i]===9?[9,9,9,9]:[m.q[4*i],-m.q[4*i+1],-m.q[4*i+2],m.q[4*i+3]];for(let k=0;k<4;k++)q[4*j+k]=s[k]});
  for(const n in m.a)a[sw(n)]=[-m.a[n][0],m.a[n][1],m.a[n][2]];return {q,a}}
module.exports={MH,BONES,mirrorMH};''')
