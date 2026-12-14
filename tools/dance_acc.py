# 댄스경연대회 케이 소품(2026-12-14 댄스게임2, 사용자 시안 A "춤마다 소품 무작위"): 자산4가 Room1009 케이용으로 만든 MakeHuman 소품
# (room1009/outfits/mh/<번호>.json)을 댄스 게임 케이(chars/kay/hero_game.json) 뼈 번호로 바꿔 chars/kay/outfits/acc/에 넣는다.
# 두 모델은 좌표·뼈 자리가 같고, Room1009에만 있는 팔 비틀림 뼈(lowertwist*)는 부모 쪽 게임 뼈로 옮김. 몸 숨김(hide)은 Room1009 몸 기준이라 버림.
# 쓰는 법: 저장소 맨 위에서 python3 tools/dance_acc.py   (목록은 아래 ACC: 키, 게임 이름, 종류, Room1009 번호들)
import json,os,shutil
ACC=[('cap','NEWSBOY CAP','hat',[78],1.04),('cloche','CLOCHE HAT','hat',[582],1.1),('beanie','BEANIE','hat',[232]),('fez','FEZ','hat',[793],1,.1),
 ('bonnet','BONNET','hat',[79]),('santa','SANTA HAT','hat',[3608]),('horns','HORNS','hat',[1564]),
 ('pearls','PEARL NECKLACE','neck',[1028]),('choker','LACE CHOKER','neck',[792]),('scarf','SCARF','neck',[73]),('bow','SIDE BOW','hair',[1707]),
 ('hoops','HOOP EARRINGS','ear',[1242]),
 ('longgl','LONG GLOVES','glove',[1850]),('medgl','MEDIUM GLOVES','glove',[1851]),('handgl','HAND GLOVES','glove',[1852]),('watch','WRISTWATCH','wrist',[3522])]

def fill_holes(m):   # 모자 꼭대기 구멍 메우기: 경계 고리 중 가장 낮은 것(머리 들어가는 입구)만 두고 나머지는 가운데 점으로 부채꼴 채움
  import collections
  P=m['pos'];I=m['idx'];E=collections.Counter();D={}
  for t in range(0,len(I),3):
    for a,b in ((I[t],I[t+1]),(I[t+1],I[t+2]),(I[t+2],I[t])):E[(min(a,b),max(a,b))]+=1;D[(a,b)]=1
  key=lambda i:tuple(round(c,3) for c in P[i])
  # 같은 자리 점은 하나로 보고 경계 찾기
  rep={};
  for i in range(len(P)):rep.setdefault(key(i),i)
  E2=collections.Counter();DIR={}
  for t in range(0,len(I),3):
    for a,b in ((I[t],I[t+1]),(I[t+1],I[t+2]),(I[t+2],I[t])):
      A,B=rep[key(a)],rep[key(b)];E2[(min(A,B),max(A,B))]+=1;DIR[(A,B)]=1
  nxt={}
  for (a,b),n in E2.items():
    if n==1:
      if (a,b) in DIR:nxt[a]=b
      else:nxt[b]=a
  loops=[];seen=set()
  for v in list(nxt):
    if v in seen:continue
    L=[];x=v
    while x in nxt and x not in seen:seen.add(x);L.append(x);x=nxt[x]
    if len(L)>2:loops.append(L)
  if len(loops)<2:return 0
  loops.sort(key=lambda L:sum(P[i][1] for i in L)/len(L))
  for L in loops[1:]:
    c=[sum(P[i][k] for i in L)/len(L) for k in range(3)];ci=len(P);P.append(c)
    m['uv'].append(m['uv'][L[0]]);m['skinIndex']+=m['skinIndex'][4*L[0]:4*L[0]+4];m['skinWeight']+=m['skinWeight'][4*L[0]:4*L[0]+4]
    for j in range(len(L)):I+= [L[(j+1)%len(L)],L[j],ci]
  m.pop('n',None);return len(loops)-1
R=json.load(open('room1009/outfits/base.json'))['bones'];G=json.load(open('chars/kay/hero_game.json'))['bones']
gi={b['name']:i for i,b in enumerate(G)};rb={b['name']:b for b in R}
def to_game(n):
  while n not in gi:n=rb[n]['parent']
  return gi[n]
MAP=[to_game(b['name']) for b in R]
L=json.load(open('room1009/outfits/mh/list.json'));LT={o['id']:o for o in L}
out='chars/kay/outfits/acc';shutil.rmtree(out,ignore_errors=True);os.makedirs(out);lst=[]   # 뒷모습에서 머리카락에 가려 안 보이는 귀걸이(진주·다이아·번개)는 뺌;lst=[]
GR={}  # 머리카락이 뚫고 나오는 모자: 머리 가운데에서 키우기(배), 위로 올리기
HC=[0,next(b for b in G if b['name']=='head')['head'][1]+.55,.25]
for it in ACC:
  key,name,cat,nums=it[:4];gro=it[4] if len(it)>4 else 1;up=it[5] if len(it)>5 else 0
  meshes=[]
  for n in nums:
    d=json.load(open(f'room1009/outfits/mh/{n}.json'));tex=LT[f'mh{n}']['tex']
    for m in d['meshes']:
      SI=m['skinIndex'];SW=m['skinWeight'];NI=[];NW=[]
      for v in range(0,len(SI),4):   # 같은 게임 뼈로 모인 몫은 합침
        acc={}
        for j in range(4):
          if SW[v+j]>0:g=MAP[SI[v+j]];acc[g]=acc.get(g,0)+SW[v+j]
        it=sorted(acc.items(),key=lambda x:-x[1])[:4]+[(0,0)]*4
        NI+= [a for a,_ in it[:4]];NW+=[round(b,4) for _,b in it[:4]]
      m['skinIndex']=NI;m['skinWeight']=NW;m['pos']=[[round(HC[k]+(q[k]-HC[k])*gro+(up if k==1 else 0),4) for k in range(3)] for q in m['pos']];m['uv']=[[round(c,4) for c in q] for q in m['uv']]
      if 'n' in m:m['n']=[round(c,3) for c in m['n']]
      t=tex.get(m['name']) if isinstance(tex,dict) else tex
      if t:src='room1009/outfits/'+t;dst=os.path.basename(t);shutil.copy(src,os.path.join(out,dst));m['tex']=dst
      if cat=='hat' and key in('cap','cloche'):print(key,'holes filled',fill_holes(m))
      meshes.append(m)
  J={'meshes':meshes}
  if cat=='ear':J['noEar']=1   # 원래 귀걸이(금 고리)는 뺌
  if cat=='hat':J['squash']=[7.9,.55]   # 모자 쓸 때 머리카락 윗부분 눌러 줄임(뒤 정수리 머리카락이 모자를 뚫고 나옴)
  json.dump(J,open(f'{out}/{key}.json','w'),separators=(',',':'))
  lst.append({'id':key,'name':name,'cat':cat})
json.dump(lst,open(f'{out}/list.json','w'),ensure_ascii=False,indent=0)
print(len(lst),'items',sum(os.path.getsize(os.path.join(out,f)) for f in os.listdir(out))//1024,'KB')
