import json,sys
from PIL import Image
S,R=sys.argv[1],sys.argv[2]   # scratch go dir, repo outfits dir
def save(d,p):json.dump(d,open(p,'w'),separators=(',',':'))
# 목폴라: 목걸이를 니트 그림 맨 아래 줄 금색으로
d=json.load(open(S+'/turtleneck.json'))
gold=Image.open(R+'/necklace.jpg').convert('RGB').resize((1,1)).getpixel((0,0))
for m in d['meshes']:
  if m['name']=='necklace':m['uv']=[[0.5,0.005] for _ in m['uv']]
save(d,S+'/turtleneck.json')
for i in range(1,5):
  im=Image.open(R+'/turtleneck_%02d.jpg'%i).convert('RGB');w,h=im.size
  im.paste(gold,(0,h-14,w,h));im.save(S+'/turtleneck_%02d.jpg'%i,quality=88)
# 군복: 512칸 4개짜리 1024 그림(재킷 왼쪽 위, 셔츠 오른쪽 위, 바지 왼쪽 아래)
d=json.load(open(S+'/officer.json'));off={'offjk':(0,.5),'offsh':(.5,.5),'offpt':(0,0)}
for m in d['meshes']:
  if m['name'] in off:o=off[m['name']];m['uv']=[[round(u*.5+o[0],4),round(v*.5+o[1],4)] for u,v in m['uv']]
save(d,S+'/officer.json')
for i in (1,2):
  A=Image.new('RGB',(1024,1024),(40,40,40))
  for n,(x,y) in [('offjk',(0,0)),('offsh',(512,0)),('offpt',(0,512))]:
    A.paste(Image.open(R+'/%s_%02d.jpg'%(n,i)).convert('RGB').resize((512,512),Image.LANCZOS),(x,y))
  A.save(S+'/officer_%02d.jpg'%i,quality=88)
