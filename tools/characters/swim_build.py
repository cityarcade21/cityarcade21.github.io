# 단체사진용 비키니 모델 만들기(2026-12-13 비키니5, 사용자 "여자 전원 각자 다른 색 비키니 단체샷")
# 게임 모델(chars/<id>/)은 옷 아래 몸 면을 지워 둬서 옷만 빼면 구멍이 난다 → MakeHuman 고해상도 모델(옷 아래 몸이 온전함)에서 옷을 빼고
# 게임처럼 가볍게 줄인 뒤(decimate.py, 몸 숨김 없음) 몸 그림에 비키니를 칠한다(pixie/swimpaint.py).
# python3 -I tools/characters/swim_build.py <id> <고해상도 모델.json> <남길 조각 body,eyes,...> <색 r,g,b> [몸 그림 바꾸기 파일]
# NOPAINT=1: 몸에 비키니를 칠하지 않음(천 비키니는 그 뒤 swim_cloth.py로 입힘, 2026-12-13 비키니6)
# 결과: tools/characters/_swim/<id>/m.json + 그림(커밋 안 함, .git/info/exclude). group_photo.html에서 장면 json에 "swim":1 이면 이 모델을 씀
# 만들 고해상도 모델: 케이 room1009/outfits/base.json, 베스 KEEPBODY=1 princess/make_all.sh, 딥다크 witch/make_witch.sh(몸 그림 skin_base.jpg = 코르셋 칠 전),
#   네이비스 vega/make_vega.sh, 세리나 ember/make_ember.sh(ember.json, 코트 전), 픽시 pixie/make.sh + 귀·체형 후처리(README '전체 재현 순서')
import sys,json,os,subprocess,shutil,tempfile
id_,src,keep,col=sys.argv[1:5];btex=sys.argv[5] if len(sys.argv)>5 else None
R=os.path.dirname(os.path.abspath(__file__));MH=os.path.join(R,'makehuman');out=os.path.join(R,'_swim',id_)
shutil.rmtree(out,ignore_errors=True);os.makedirs(out)
sd=os.path.dirname(os.path.abspath(src));w=tempfile.mkdtemp()
for f in os.listdir(sd):
    if f.lower().endswith(('.jpg','.png')):os.symlink(os.path.join(sd,f),os.path.join(w,f))
M=json.load(open(src));K=set(keep.split(','))
M['meshes']=[m for m in M['meshes'] if m['name'] in K]
if btex:
    os.symlink(os.path.abspath(btex),os.path.join(w,'_skin'+os.path.splitext(btex)[1]));[m.update(tex='_skin'+os.path.splitext(btex)[1]) for m in M['meshes'] if m['name']=='body']
json.dump(M,open(os.path.join(w,'in.json'),'w'))
env=dict(os.environ,COVERS='none',HAIR_HIDE_OFF='1',TARGET=os.environ.get('TARGET','{"body":6000,"eyes":320,"brows":200,"lashes":160,"hair":1800,"earrings":400}'),LIPS='0',SHARP='0')
subprocess.check_call(['python3',os.path.join(MH,'decimate.py'),os.path.join(w,'in.json'),os.path.join(w,'g.json')],env=env,stdout=subprocess.DEVNULL)
subprocess.check_call(['python3','-I',os.path.join(MH,'textures_game.py'),os.path.join(w,'g.json'),out+'/'],env=env,stdout=subprocess.DEVNULL)
G=json.load(open(os.path.join(out,'hero_game.json')));os.remove(os.path.join(out,'hero_game.json'))
bd=[m for m in G['meshes'] if m['name']=='body'][0];bt=os.path.join(out,bd['tex'])
json.dump({'bones':G['bones'],'meshes':[bd]},open(os.path.join(w,'b.json'),'w'))
if not os.environ.get('NOPAINT'):subprocess.check_call(['python3','-I',os.path.join(MH,'pixie/swimpaint.py'),os.path.join(w,'b.json'),bt,bt,os.path.join(w,'p.json'),col],stdout=subprocess.DEVNULL)
pre='../../tools/characters/_swim/%s/'%id_   # 게임 load()는 chars/<id>/ 기준으로 파일을 찾음
for m in G['meshes']:m['tex']=pre+m['tex']
json.dump(G,open(os.path.join(out,'m.json'),'w'));shutil.rmtree(w)
print('ok',id_,col,[(m['name'],len(m['pos'])) for m in G['meshes']])
