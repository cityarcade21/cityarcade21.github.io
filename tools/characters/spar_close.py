# 잭·케이 근접 스파링 스샷(2026-12-15 잭복싱2 → 어려운 일 24 고침, 사용자 "서로 밀착해서 치고 피하고 막고", "좌우 회전 움직이고 위빙")
# 쓰는 법(서버 8802): python3 tools/characters/spar_close.py <폴더>  → 장면마다 맨해튼 배경판(city_plate.js)을 찍고 scene_photo.js로 1080×1920 스샷
# 두 사람 간격 ±D(약 65cm). ROT: 두 사람 짝을 가운데를 축으로 돌림(좌우로 돌며 움직임). 카메라는 짝 기준 방위 a로 함께 돈다(배경이 바뀌어 도는 느낌, 한 사람이 가려지지 않음)
# 치는 팔은 aim(group_photo.html aimT): 상대 머리·턱·옆구리를 세계 좌표로 겨눔. 막는 팔은 block(머리 감싸기)·elbow(옆구리)·guard
import json,sys,os,math,subprocess,shutil
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PL=os.path.join(ROOT,'t_spar_plates');os.makedirs(PL,exist_ok=True)   # 배경판 임시 폴더(끝나면 지움, 커밋 안 함)
AX,AZ,D=-6,0,3.3
STJ={'l':[18,6,20,0],'r':[-14,8,18,0]};STK={'l':[12,6,22,0],'r':[-8,8,22,0]}
WV={'l':[44,14,78,0],'r':[32,14,70,0]}   # 위빙·더킹: 두 무릎을 같이 굽혀 앉듯 낮춤(예전 값은 한 다리만 굽어 런지처럼 보였음)
def per(id,ik,spine=(8,0,0),head=(6,0,0),legs=None,aim=None,step=None):   # step: 상대 쪽으로 들어선 거리(0.1m). 훅·어퍼컷은 팔을 굽혀 치므로 반 발 들어가야 팔이 다 펴지지 않음
  if step is None:step=.9 if aim and any(a['k'] in ('hook','bhook','upper') for a in aim.values()) else 0
  return dict(id=id,ik=ik,spine=list(spine),head=list(head),legs=legs or (STJ if id=='jack' else STK),aim=aim,step=step)
G={'l':'guard','r':'guard'};B2={'l':'block','r':'block'}
def A(k,at='head',d=(0,0,0),reach=1):return dict(k=k,at=at,d=list(d),reach=reach)
def cam(a=0,dist=30,y=11,ly=9.5,fov=40):return dict(a=a,dist=dist,y=y,ly=ly,fov=fov)
# 몸통 돌림(spine 둘째 값): 오른손으로 칠 때 +, 왼손으로 칠 때 -(치는 어깨가 앞으로 나옴)
J=lambda s,k,**o:{s:dict(A(k,**o),who=1)};K=lambda s,k,**o:{s:dict(A(k,**o),who=0)}
# [이름, 짝 돌림(도), 카메라(짝 기준 방위 a: 0 앞, + 케이 쪽에서 잭 얼굴, - 잭 쪽에서 케이 얼굴, 180 뒤쪽), 잭, 케이]
# 치는 팔은 카메라 쪽 팔로: a가 0 근처면 잭 오른손·케이 왼손, 180 근처면 잭 왼손·케이 오른손(먼 쪽 팔은 머리·몸에 가려짐)
SC=[('c01_close',0,cam(),per('jack',G),per('kay',G)),
 ('c02_jhook_kblock',-20,cam(15,24,12,11),per('jack',{'l':'guard'},(4,24,0),aim=J('r','hook')),per('kay',{'l':'block','r':'guard'},(8,0,8),(6,0,6))),
 ('c03_kupper_jcover',-15,cam(-30,24,6,10,46),per('jack',B2,(14,0,0),(10,0,0)),per('kay',{'r':'guard'},(10,-16,0),(4,0,0),aim=K('l','upper',at='chin'))),
 ('c04_jbody_kelbow',0,cam(15,26,11,8.5),per('jack',{'l':'guard'},(18,22,0),(-6,0,0),{'l':[26,10,48,0],'r':[-4,10,40,0]},aim=J('r','bhook',at='body',d=(0,1.0,0))),per('kay',{'l':'elbow','r':'guard'},(16,0,0),(10,0,0))),
 ('c05_khook_jweave',30,cam(-15,28),per('jack',G,(26,0,16),(-14,0,10),WV),per('kay',{'r':'guard'},(4,-22,0),aim=K('l','hook',d=(-1.5,1.6,0)))),
 ('c06_jupper_kback',-30,cam(30,28),per('jack',{'l':'guard'},(12,20,0),aim=J('r','upper',at='chin'),step=1.7),per('kay',G,(-5,0,0),(-6,0,0))),
 ('c07_trade_hooks',50,cam(0,26,12,10,42),per('jack',{'l':'guard'},(4,20,0),aim=J('r','hook')),per('kay',{'r':'guard'},(10,-18,0),aim=K('l','bhook',at='body'))),
 ('c08_kjab_jslip',-50,cam(-8,26,12,10,42),per('jack',G,(10,0,-16),(6,0,-12)),per('kay',{'r':'guard'},(6,-12,0),aim=K('l','straight',d=(1.3,0,0)))),
 ('c09_jweave_under',65,cam(195,28),per('jack',G,(26,0,-16),(-14,0,-10),WV),per('kay',{'l':'guard'},(4,22,0),aim=K('r','hook',d=(-1.5,1.6,0)))),
 ('c10_kweave',-65,cam(165,28),per('jack',{'r':'guard'},(4,-22,0),aim=J('l','hook',d=(-1.5,1.4,0))),per('kay',G,(28,0,14),(-14,0,10),WV)),
 ('c11_over_kay',0,cam(58,22,13,11,40),per('jack',{'l':'guard'},(6,14,0),aim=J('r','straight',reach=.95)),per('kay',B2,(12,0,0),(8,0,0))),
 ('c12_high_circle',35,cam(10,30,20,7,42),per('jack',{'l':'guard','r':'block'}),per('kay',{'r':'guard'},(4,-22,0),aim=K('l','hook')))]
YAW=72
def place(p,x,rot):
  x=x+(p['step'] if x<0 else -p['step']);r=math.radians(rot);o=dict(p,x=round(x*math.cos(r),3),z=round(-x*math.sin(r),3),yaw=(YAW if p['id']=='jack' else -YAW)+rot,flat=1,hand={'l':'fist','r':'fist'},w={'fin':7,'fins':None})
  if not o['aim']:o.pop('aim')
  o.pop('step')
  return o
def camw(c,rot):
  t=math.radians(rot+c['a']);return dict(x=round(c['dist']*math.sin(t),3),y=c['y'],z=round(c['dist']*math.cos(t),3),lx=0,ly=c['ly'],lz=0,fov=c['fov'])
toCity=lambda x,y,z:[AX-z/10,AZ+x/10,y/10]
only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
scenes=[]
for n,rot,c0,j,k in SC:
  if only and n not in only:continue
  c=camw(c0,rot);pf=os.path.join(PL,n+'.png')
  if not os.path.exists(pf):
    a=toCity(c['x'],c['y'],c['z']);b=toCity(c['lx'],c['ly'],c['lz'])
    subprocess.run(['node',os.path.join(ROOT,'tools/characters/city_plate.js'),pf,'manhattan','14','t'+','.join(map(str,a)),'t'+','.join(map(str,b)),str(c['fov'])],env=dict(os.environ,VW='540',VH='960'),check=True,stdout=subprocess.DEVNULL)
  scenes.append({'name':n,'stage':'plate','plate':'t_spar_plates/'+n+'.png','cam':c,'people':[place(j,-D,rot),place(k,D,rot)]})
sj=os.path.join(OUT,'scenes.json');json.dump(scenes,open(sj,'w'))
subprocess.run(['node',os.path.join(ROOT,'tools/characters/scene_photo.js'),sj,OUT],env=dict(os.environ,W='1080',H='1920',DSF=os.environ.get('DSF','2')),check=True)
if not os.environ.get('KEEP'):shutil.rmtree(PL)
