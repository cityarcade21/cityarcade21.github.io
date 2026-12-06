# 영상용 케이(make_reel_hi.sh 결과)에 새 가슴 넣기 (2026-12-06 K 복싱 영상).
# 영상용 몸은 티셔츠 속 몸통이 없어서 bust_shape를 직접 못 돌린다. Room1009 몸(같은 좌표)의
# "옛 가슴 → 새 가슴" 이동량을 bust_outfit_move.py로 티셔츠와 남은 몸 피부에 옮기고, breast_l·r 뼈를 붙인다.
# python3 bust_reel_move.py 옛base.json 나눈몸.json 새몸(jig).json sub_extra.json 영상용/hero_game.json [출력.json]
# 옛base = git show 4753f4a^:room1009/outfits/base.json, 나눈몸·새몸·sub_extra = bust_subdiv → bust_shape → bust_jiggle_rig 결과
# 뼈 번호: 영상용 59개 뒤에 breast 둘을 붙이면 Room1009 몸(59, 60)과 같아야 한다(다르면 멈춤). 한 번만 돌릴 것
import json,os,subprocess,sys,tempfile
old,sub,new,extra,path=sys.argv[1:6]; dst=sys.argv[6] if len(sys.argv)>6 else path
M=json.load(open(path)); N=json.load(open(new))
names=[b['name'] for b in M['bones']]; assert 'breast_l' not in names,'이미 넣었음'
add=[b for b in N['bones'] if b['name'].startswith('breast_')]
for b in add:
    assert [x['name'] for x in N['bones']].index(b['name'])==len(M['bones']),'뼈 번호가 Room1009 몸과 다름'
    M['bones'].append(b)
part=[m for m in M['meshes'] if m['name'] in ('tee','body')]
t=tempfile.mkdtemp(); json.dump({'meshes':part},open(t+'/i.json','w'))
subprocess.check_call([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'bust_outfit_move.py'),old,sub,new,extra,t+'/i.json',t+'/o.json'],env=dict(os.environ,PUSH=os.environ.get('PUSH','0')))
R={m['name']:m for m in json.load(open(t+'/o.json'))['meshes']}
M['meshes']=[R.get(m['name'],m) for m in M['meshes']]
json.dump(M,open(dst,'w'),separators=(',',':'))
