# 잭·케이 근접 스파링 스샷(2026-12-15 잭복싱2, 사용자 "서로 밀착해서 치고 피하고 막고", "좌우 회전 움직이고 위빙")
# 쓰는 법(서버 8802): python3 tools/characters/spar_close.py <폴더>  → 장면마다 맨해튼 배경판(city_plate.js)을 찍고 scene_photo.js로 1080×1920 스샷
# 두 사람 간격 ±3.3(약 65cm). ROT: 두 사람 짝을 가운데를 축으로 돌림(좌우로 돌며 움직임). 근접 팔 목표 hook·bhook·upper·shortp·block은 group_photo.html
import json,sys,os,math,subprocess,shutil
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PL=os.path.join(ROOT,'t_spar_plates');os.makedirs(PL,exist_ok=True)   # 배경판 임시 폴더(끝나면 지움, 커밋 안 함)
AX,AZ,D=-6,0,3.3
STJ={'l':[18,6,20,0],'r':[-14,8,18,0]};STK={'l':[12,6,22,0],'r':[-8,8,22,0]};DK={'l':[30,6,60,0],'r':[-4,8,58,0]}
def per(id,ik,spine=(8,0,0),head=(6,0,0),legs=None):return dict(id=id,ik=ik,spine=list(spine),head=list(head),legs=legs or (STJ if id=='jack' else STK))
G={'l':'guard','r':'guard'};B2={'l':'block','r':'block'}
# [이름, 짝 돌림(도), 카메라{x,y,z,lx,ly,lz,fov}, 잭, 케이]
side=lambda z=30,x=0,y=11,ly=9.5,fov=40:dict(x=x,y=y,z=z,lx=0,ly=ly,lz=0,fov=fov)
SC=[('c01_close',0,side(),per('jack',G),per('kay',G)),
 ('c02_jhook_kblock',-20,dict(x=10,y=12,z=24,lx=0,ly=11,lz=0,fov=40),per('jack',{'l':'hook','r':'guard'},(4,-22,0)),per('kay',{'l':'guard','r':'block'},(8,0,-8),(6,0,-6))),
 ('c03_kupper_jcover',15,dict(x=-4,y=4,z=24,lx=0,ly=11,lz=0,fov=50),per('jack',B2,(14,0,0),(10,0,0)),per('kay',{'l':'guard','r':'upper'},(10,16,0),(4,0,0))),
 ('c04_jbody_kelbow',0,side(26,ly=8.5),per('jack',{'l':'guard','r':'bhook'},(20,22,0),(-6,0,0),DK),per('kay',G,(16,0,0),(10,0,0))),
 ('c05_khook_jweave',30,side(28,x=4),per('jack',G,(26,0,16),(-12,0,10),DK),per('kay',{'l':'hook','r':'guard'},(4,22,0))),
 ('c06_jupper_kback',-30,side(28,x=-4),per('jack',{'l':'guard','r':'upper'},(8,-16,0)),per('kay',G,(-14,0,0),(-8,0,0))),
 ('c07_trade_hooks',50,dict(x=6,y=12,z=26,lx=0,ly=10,lz=0,fov=42),per('jack',{'l':'hook','r':'guard'},(4,-20,0)),per('kay',{'l':'hook','r':'guard'},(4,20,0))),
 ('c08_kjab_jslip',-50,dict(x=-6,y=12,z=26,lx=0,ly=10,lz=0,fov=42),per('jack',G,(10,0,-16),(6,0,-12)),per('kay',{'l':'shortp','r':'guard'},(6,12,0))),
 ('c09_jweave_under',80,side(28),per('jack',G,(26,0,-16),(-12,0,-10),DK),per('kay',{'l':'guard','r':'hook'},(4,-22,0))),
 ('c10_kweave',-80,side(28),per('jack',{'l':'hook','r':'guard'},(4,-22,0)),per('kay',G,(28,0,14),(-12,0,10),{'l':[30,6,62,0],'r':[-4,8,60,0]})),
 ('c11_over_kay',0,dict(x=11,y=14,z=10,lx=-3,ly=12,lz=0,fov=38),per('jack',{'l':'shortp','r':'guard'},(6,-12,0)),per('kay',B2,(12,0,0),(8,0,0))),
 ('c12_top_circle',35,dict(x=0,y=32,z=14,lx=0,ly=6,lz=0,fov=44),per('jack',G),per('kay',{'l':'hook','r':'guard'},(4,22,0)))]
def place(p,x,rot):
  r=math.radians(rot);o=dict(p,x=round(x*math.cos(r),3),z=round(-x*math.sin(r),3),yaw=(65 if p['id']=='jack' else -65)+rot,flat=1,hand={'l':'fist','r':'fist'},w={'fin':7,'fins':None});return o
toCity=lambda x,y,z:[AX-z/10,AZ+x/10,y/10]
only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
scenes=[]
for n,rot,c,j,k in SC:
  if only and n not in only:continue
  pf=os.path.join(PL,n+'.png')
  if not os.path.exists(pf):
    a=toCity(c['x'],c['y'],c['z']);b=toCity(c['lx'],c['ly'],c['lz'])
    subprocess.run(['node',os.path.join(ROOT,'tools/characters/city_plate.js'),pf,'manhattan','14','t'+','.join(map(str,a)),'t'+','.join(map(str,b)),str(c['fov'])],env=dict(os.environ,VW='540',VH='960'),check=True,stdout=subprocess.DEVNULL)
  scenes.append({'name':n,'stage':'plate','plate':'t_spar_plates/'+n+'.png','cam':c,'people':[place(j,-D,rot),place(k,D,rot)]})
sj=os.path.join(OUT,'scenes.json');json.dump(scenes,open(sj,'w'))
subprocess.run(['node',os.path.join(ROOT,'tools/characters/scene_photo.js'),sj,OUT],env=dict(os.environ,W='1080',H='1920'),check=True)
if not os.environ.get('KEEP'):shutil.rmtree(PL)
