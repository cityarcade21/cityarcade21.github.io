# 미도리 한 벌 모델 만들기(2026-12-16 어려운 일 25): 바탕(under_game.json) + 케이 옷을 옮긴 옷(outfits/<모양>.json)을 한 파일로 합침.
# Room1009·카드 사진처럼 옷을 갈아입히지 않는 곳에서 씀(세리나 officer_game.json과 같은 쓰임)
# python3 bake_fit.py <옷 id(dance_list.json)> <출력 이름>   예) python3 bake_fit.py turtleneck_01 turtleneck_game.json   (저장소 뿌리에서)
import json,sys,random
ID,OUT=sys.argv[1:3];D='chars/midori/'
L=json.load(open(D+'outfits/dance_list.json'));it=next(o for o in L if o['id']==ID)
M=json.load(open(D+'under_game.json'));O=json.load(open(D+'outfits/'+it['shape']+'.json'))
H=set();h=O.get('hide',[])
for k in range(0,len(h),2):H.update(range(h[k],h[k]+h[k+1]))
ms=[]
for m in M['meshes']:
  if m['name'] in O.get('noBase',[]):continue
  if m['name']=='body':
    I=m['idx'];m=dict(m);m['idx']=[I[3*t+j] for t in range(len(I)//3) if t not in H for j in range(3)]
  ms.append(m)
tex=it.get('tex');heels=(it.get('heels') or [None])[int(sys.argv[3]) if len(sys.argv)>3 else 0]
for m in O['meshes']:
  m=dict(m)
  if m['name']=='skin':m['tex']='body.jpg'
  elif m['name']=='heels':m['tex']='outfits/'+(heels or m.get('tex'))
  else:m['tex']='outfits/'+(tex[m['name']] if isinstance(tex,dict) else tex)
  if m.get('double'):m['double']=1
  ms.append(m)
M['meshes']=ms;M['heel']=O.get('heel')
json.dump(M,open(D+OUT,'w'),separators=(',',':'))
print(OUT,len(ms),'meshes')
