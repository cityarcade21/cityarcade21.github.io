import json,math,random,sys
d=json.load(open(sys.argv[1])); lab=json.load(open(sys.argv[1]+'.lab')); rnd=random.Random(int(sys.argv[2]))
def cam(th,D,h): t=math.radians(th); return [D*math.sin(t),h,D*math.cos(t)]
for i,s in enumerate(d):
  L=lab[i]
  if L.startswith('yoga') and '-med' in L:
    s['cam']=cam(rnd.choice([20,70,160,200,250,340]),4.6,rnd.uniform(1.6,2.4)); s['tgt']=[0,0.75,0]; s['fov']=30; lab[i]=L.replace('med','wide')
  if L.startswith('jump-med') and s['tgt'][1]<1.5:
    s['tgt'][1]+=0.45; s['cam'][1]+=0.3; s['fov']*=1.45
  if L.startswith('face'):
    angs=s['angs']; R=0.62; pp=[[R*math.sin(math.radians(a)),R*math.cos(math.radians(a))] for a in angs]
    hero=min(range(4),key=lambda k:(pp[k][0]-s['tgt'][0])**2+(pp[k][1]-s['tgt'][2])**2)
    for k,o in enumerate(s['poses']):
      if k!=hero: o.pop('w',None); o.pop('arms',None); o['hl']=o['hr']='relax'
  if L.startswith('walk'):
    for o in s['poses']:
      y=o['yoga']; sd=1 if y['thigh_l'][2]>0 else -1
      y['thigh_l']=[0.08,-0.88,0.48*sd]; y['thigh_r']=[-0.08,-0.88,-0.42*sd]
      y['calf_l']=[0.02,-1,0.1] if sd>0 else [0.02,-0.85,-0.55]; y['calf_r']=[-0.02,-0.85,-0.55] if sd>0 else [-0.02,-1,0.1]
      y['upperarm_l']=[0.12,-0.93,-0.35*sd]; y['upperarm_r']=[-0.12,-0.93,0.35*sd]
    th=rnd.choice([70,-70,45,-45,90,-90,30,-30,110,-110]); s['cam']=cam(th,rnd.uniform(4.4,5.2),rnd.uniform(1.0,1.9)); s['fov']=30
    xs=[-1.05,-0.35,0.35,1.05]; rnd.shuffle(xs); zs=[round(rnd.uniform(-0.3,0.3),2) for _ in range(4)]; rots=[round(rnd.uniform(-0.25,0.25),3) for _ in range(4)]
    s['post0']="__S.MS.forEach((m,i)=>{m.g2.position.x=%s[i];m.g2.position.z=%s[i];m.g2.rotation.y=%s[i];});"%(json.dumps(xs),json.dumps(zs),json.dumps(rots)); s.pop('post',None)
json.dump(d,open(sys.argv[1],'w')); json.dump(lab,open(sys.argv[1]+'.lab','w'))
