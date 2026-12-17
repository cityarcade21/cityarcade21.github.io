# 장면 사진 100장 목록 만들기(2026-12-12 "단체3", 사용자 요청: 9명이 다양한 장소에서 앉기·점프·뛰기·먹기·댄스·요가·복싱 100장,
# 한 장 구성 섞기(9명 같은 활동 / 9명 각자 / 1~3명), 장소는 3D 무대 + 게임 도시 배경, 1080×1350).
# python3 scene_gen100.py <배경폴더(도시_번호.png)> <저장.json> [씨앗]   → node tools/characters/scene_photo.js <저장.json> <출력폴더>
# 배경 이름: <도시>_1.png(제목 중심 90m 앞에서 바라봄, 위로 2.8도), <도시>_2.png(옆 80m, 2.4도), *_0.png(수평)
import json,random,sys,os,math
PL,OUT=sys.argv[1],sys.argv[2];R=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 21)
IDS=['kay','pixie','bess','jack','blackred','oak','navis','deepdark','ember']
TALL={'oak','blackred','deepdark'}
SIT={"l":[90,6,90,0],"r":[90,6,90,0]};FS={"l":[88,8,4,-10],"r":[88,8,4,-10]}
FOOD=['cone','burger','cone','burger','cup','bowl']
def sw(d):return {('r' if k=='l' else 'l'):v for k,v in d.items()}
def pose(id,act):
    m=R.random()<.5;o={}
    def H(h):return h if not m else ('hand_r' if h=='hand_l' else 'hand_l')
    if act=='eat':f=R.choice(['cone','burger']);o['ik']={'r':'mouth','l':R.choice(['hip','down',None])};o['prop']=[{'b':'hand_r','k':f}]
    elif act=='drink':o['ik']={'r':R.choice(['mouth','hold']),'l':R.choice(['hip',None])};o['prop']=[{'b':'hand_r','k':'cup'}]
    elif act=='bowl':o['ik']={'r':'hold','l':'mouth'};o['prop']=[{'b':'hand_r','k':'bowl'},{'b':'hand_l','k':'cone','s':.6}]
    elif act=='sit':o['legs']=dict(SIT);o['seat']=1
    elif act=='sit_eat':o['legs']=dict(SIT);o['seat']=1;o['ik']={'l':'knee','r':'mouth'};o['prop']=[{'b':'hand_r','k':R.choice(['cone','burger','cup'])}]
    elif act=='sit_rest':o['legs']=dict(SIT);o['seat']=1;o['ik']={'l':'knee','r':'knee'}
    elif act=='floor':o['legs']=dict(FS);o['spine']=[-6,0,0];o['ik']={'l':'floor','r':'floor'}
    elif act=='floor_eat':o['legs']=dict(FS);o['spine']=[-4,0,0];o['ik']={'l':'floor','r':'mouth'};o['prop']=[{'b':'hand_r','k':R.choice(FOOD[:3])}]
    elif act=='jump':o['legs']={"l":[10,25,10,20],"r":[10,25,10,20]};o['ik']={'l':'tada','r':'tada'};o['air']=5
    elif act=='tuck':o['legs']={"l":[65,10,105,20],"r":[65,10,105,20]};o['ik']={'l':'up','r':'up'};o['air']=6
    elif act=='run':o['legs']={"l":[50,0,70,10],"r":[-25,0,80,-20]};o['spine']=[8,0,0];o['ik']={'l':'runb','r':'runf'};o['air']=1
    elif act=='dance1':o['legs']={"l":[30,25,45,0]};o['pel']=[0,0,8];o['ik']={'l':'tada','r':'hip'}
    elif act=='dance2':o['legs']={"l":[10,6,25,0],"r":[10,6,25,0]};o['pel']=[0,0,R.choice([-8,8])];o['ik']={'l':'up','r':R.choice(['up','hip'])}
    elif act=='dance3':o['legs']={"l":[55,0,75,10]};o['spine']=[0,0,6];o['ik']={'l':'hip','r':'tada'}
    elif act=='tree':o['legs']={"r":[40,40,150,30,50]};o['ik']={'l':'heart','r':'heart'}
    elif act=='warrior':o['legs']={"l":[35,35,45,0],"r":[0,25,0,0]};o['ik']={'l':'tee','r':'tee'}
    elif act=='box':o['legs']={"l":[18,6,20,0],"r":[-14,8,18,0]};o['ik']={'l':'guard','r':'punch'};o['glove']=1
    elif act=='guard':o['legs']={"l":[18,6,20,0],"r":[-14,8,18,0]};o['ik']={'l':'guard','r':'guard'};o['glove']=1
    elif act=='cheer':o['ik']={'l':'up','r':'up'};o['air']=R.choice([0,0,2])
    elif act=='wave':o['ik']={'r':'wave','l':R.choice(['hip',None])}
    elif act=='armsup':o['ik']={'l':'tada','r':'tada'}
    if m:   # 좌우 뒤집기
        for k in ('legs','ik'):
            if k in o:o[k]=sw(o[k])
        for q in o.get('prop',[]):q['b']=H(q['b'])
    if 'ik' in o:o['ik']={k:v for k,v in o['ik'].items() if v}
    if id=='pixie':   # 요술봉 쥔 오른팔은 그대로
        if 'ik' in o:o['ik'].pop('r',None)
        for q in o.get('prop',[]):q['b']='hand_l'
        if act in('box','guard'):o.pop('glove',None);o['ik']={'l':'tada'}
    if o.pop('glove',0):
        c=R.choice([0xd92b2b,0x2b5fd9,0x222222,0xf0c020]);o['w']={'fin':34,'fins':None};o['prop']=[{'b':'hand_l','k':'glove','s':.8,'c':c},{'b':'hand_r','k':'glove','s':.8,'c':c}]
    return o
LEGGY={'sit','sit_eat','sit_rest','floor','floor_eat','jump','tuck','run','dance1','dance3','tree','warrior','box','guard'}
def ok(id,act):return not(id=='bess' and act in LEGGY)
BESS_ALT=['eat','drink','cheer','wave','armsup','bowl','dance2']
STAGES={'park':['eat','sit_eat','floor','run','jump','cheer','tree','wave','tuck','floor_eat'],
 'picnic':['floor_eat','floor','eat','drink','wave','bowl'],
 'beach':['run','jump','tuck','tree','warrior','dance1','floor','eat','drink','cheer','box'],
 'gym':['box','guard','run','jump','tuck','cheer','warrior'],
 'studio':['tree','warrior','floor','dance2','dance1','armsup'],
 'club':['dance1','dance2','dance3','jump','cheer','drink'],
 'cafe':['sit_eat','sit_rest','drink','eat','bowl'],
 'street':['run','dance1','dance3','eat','jump','wave','drink'],
 'rooftop':['dance2','drink','eat','cheer','sit_rest','wave','dance1'],
 'plate':['run','jump','tuck','dance1','dance3','eat','cheer','wave','box','drink']}
SAME={'park':['eat','run','jump','cheer','floor_eat'],'picnic':['floor_eat'],'beach':['run','jump','tree','warrior','cheer'],'gym':['guard','jump','run','cheer'],
 'studio':['tree','warrior','floor','dance2'],'club':['dance1','dance2','jump'],'cafe':['sit_eat','drink'],'street':['run','dance1','jump'],'rooftop':['dance2','drink','cheer'],'plate':['run','jump','cheer','dance1']}
plates=sorted(f for f in os.listdir(PL) if f.endswith('.png'))
def pitch(f):return 0 if f.endswith('_0.png') else (2.8 if f.endswith('_1.png') else 2.4)
def seat(stage,p):
    if stage=='cafe':return [{'k':'stool','x':p['x'],'z':p['z']-.6,'h':4.9},{'k':'table','x':p['x']+(5 if p['x']<=0 else -5),'z':p['z']+3,'r':2.6,'h':7}]
    return [{'k':'bench','x':p['x'],'z':p['z']-.6,'w':7,'h':4.8}]
def make(i,kind,stage,plate=None):
    sc={'name':f'scene_{i:03d}','stage':stage,'people':[],'props':[]}
    if plate:sc['plate']=plate
    if kind=='few':ids=R.sample(IDS,R.choice([1,2,2,3,3]))
    else:ids=IDS[:];R.shuffle(ids)
    same=R.choice(SAME[stage]) if kind=='same' else None
    acts=[]
    for id in ids:
        a=same or R.choice(STAGES[stage])
        if not ok(id,a):a=R.choice(BESS_ALT)
        acts.append(a)
    n=len(ids)
    # 자리
    if n<=3:
        xs={1:[0],2:[-5.5,5.5],3:[-10,0,10]}[n];zs=[R.choice([0,-3]) for _ in ids]
        if kind=='few' and stage in('gym','beach','plate') and n==2 and R.random()<.6 and all(ok(x,'box') for x in ids) and 'pixie' not in ids:
            acts=['box','guard'];zs=[0,0];xs=[-5,5]
        pos=list(zip(xs,zs))
        if plate:cam={'y':16,'z':32+7*n,'ly':16+1000*math.tan(math.radians(pitch(plate))),'lz':-1000,'fov':40}
        else:cam={'y':R.uniform(10,13),'z':30+8*n,'ly':8.5,'lz':-1,'fov':34}
    else:
        if plate:
            order=sorted(range(n),key=lambda k:(acts[k] in('floor','floor_eat','sit','sit_eat','sit_rest'),ids[k] not in TALL))
            slots=[(-20,-14),(-10,-14),(0,-14),(10,-14),(20,-14),(-15,0),(-5,0),(5,0),(15,0)]
            cam={'y':16,'z':72,'ly':16+1000*math.tan(math.radians(pitch(plate))),'lz':-1000,'fov':40}
        else:
            order=sorted(range(n),key=lambda k:(acts[k] in('floor','floor_eat','sit','sit_eat','sit_rest'),ids[k] not in TALL))
            slots=[(-12,-24),(0,-24),(12,-24),(-17,-12),(-5.5,-12),(6,-12),(-11,0),(0.5,0),(12,0)]
            cam={'y':R.uniform(15,18),'z':R.uniform(70,76),'ly':7.5,'lz':-12,'fov':34}
        pos=[None]*n
        for s,k in zip(slots,order):pos[k]=(s[0]+R.uniform(-1.2,1.2),s[1]+R.uniform(-1,1))
    for id,a,(x,z) in zip(ids,acts,pos):
        p={'id':id,'x':round(x,2),'z':round(z,2)}
        o=pose(id,a);st=o.pop('seat',0);p.update(o)
        if a=='box':p['yaw']=65 if x<0 else -65
        elif a=='guard':p['yaw']=65 if x<0 else -65
        else:p['yaw']=round(-x*1.2+R.uniform(-8,8))
        if 'ik' in p and any(g in('face','chin','salute','head','heart') for g in p['ik'].values()):p['yaw']=0
        if st:sc['props']+=seat(stage,p)
        p['t']=round(R.uniform(0,6),2);sc['people'].append(p)
    sc['cam']={k:round(v,2) for k,v in cam.items()}
    if stage=='gym' and n<=3:sc['cam'].update(lz=-1,ly=9)
    return sc
# 100장 배분: 9명 같은 활동 30, 9명 각자 30, 1~3명 40. 배경은 무대 70 + 게임 도시 30
kinds=['same']*30+['mix']*30+['few']*40;R.shuffle(kinds)
st3=['park','picnic','beach','gym','studio','club','cafe','street','rooftop']
out=[];pl_i=0
for i,k in enumerate(kinds):
    if plates and i%10 in(2,5,8):
        f=plates[pl_i%len(plates)];pl_i+=1;out.append(make(i+1,k,'plate',os.path.join('tmpplate',f)))
    else:out.append(make(i+1,k,st3[i%len(st3)]))
json.dump(out,open(OUT,'w'))
print(len(out),'장', sum(1 for s in out if s['stage']=='plate'),'도시 배경')
