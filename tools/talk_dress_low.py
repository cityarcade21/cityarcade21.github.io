#!/usr/bin/env python3
"""대화 페이지(talk/)용 미도리 칵테일 드레스: 윗선을 낮추고 몸에 붙임 + 흰색 천.
2026-12-27 사용자 "칵테일드레스 가슴많이파이게", 빨간 선 시안 C "1센티더높게 타이트하게딱붙게", "화이트컬러도추가".
  python3 tools/talk_dress_low.py   → chars/midori/outfits/cocktail_low.json, chars/kay/outfits/cocktail_12.jpg
원본 cocktail.json(댄스·카지노가 씀)은 건드리지 않는다. 1칸 = 10cm.
윗선: 앞은 가운데 YC, 옆·뒤는 YS(포물선). 그 위 천을 잘라 내고(삼각형을 선에서 쪼갬) 드러난 몸 면을 hide에서 뺀다.
붙임: 윗선에서 BAND 안의 천을 가장 가까운 몸 점에서 GAP만큼만 띄운다(가슴골처럼 원래 많이 뜬 곳은 그대로)."""
import json,numpy as np,os
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','chars')
YC,YS,HALF=4.38,4.72,1.5      # 윗선 높이(가운데·옆), 옆까지 반폭
BAND,GAP,FAR=1.6,.06,9      # 붙이는 띠 높이, 몸과의 틈(더 좁히면 천 면이 성겨 살이 톱니처럼 뚫고 나옴), 이보다 뜬 곳은 안 붙임
B=json.load(open(R+'/midori/midori_game.json'));bm=[m for m in B['meshes'] if m['name']=='body'][0]
BP=np.array(bm['pos']);BI=np.array(bm['idx']).reshape(-1,3);BC=BP[BI].mean(1)
J=json.load(open(R+'/midori/outfits/cocktail.json'));m=J['meshes'][0]
def line(x,z):      # 가운데에서 포물선으로 올라가다 옆(t>.7)에서 평평해져 옆 끝이 뾰족하지 않고 둥글게 이어진다. 옆·뒤 높이는 YC+(YS-YC)*.7
    t=min(1,abs(x)/HALF) if z>.2 else 1
    g=t*t if t<.7 else .49+1.4*(t-.7)-(1.4/.6)*(t-.7)**2
    u=min(1,max(0,(abs(x)-1.15)/.3))*max(0,1-abs(z-.1)/1.3)      # 겨드랑이는 더 낮춰 윗단이 팔 밑으로 둥글게 내려가게 한다
    return YC+(YS-YC)*g-.3*u*u*(3-2*u)
f=lambda x,y,z:line(x,z)-y      # <0이면 잘라냄
P=[list(p) for p in m['pos']];UV=[list(u) for u in m['uv']];C=list(m['col']);SI=list(m['skinIndex']);SW=list(m['skinWeight'])
F=[f(*p) for p in P];out=[];cache={}
def mid(a,b):
    k=(min(a,b),max(a,b))
    if k in cache:return cache[k]
    t=F[a]/(F[a]-F[b]);n=len(P)
    P.append([P[a][i]+(P[b][i]-P[a][i])*t for i in range(3)]);UV.append([UV[a][i]+(UV[b][i]-UV[a][i])*t for i in range(2)])
    C.append([C[a][i]+(C[b][i]-C[a][i])*t for i in range(len(C[a]))] if isinstance(C[a],list) else C[a])
    s=a if t<.5 else b;SI.extend(SI[4*s:4*s+4]);SW.extend(SW[4*s:4*s+4]);F.append(0.);cache[k]=n;return n
for a,b,c in np.array(m['idx']).reshape(-1,3).tolist():
    t=[a,b,c];ins=[F[v]<0 for v in t];n=sum(ins)
    if n==0:out+=t;continue
    if n==3:continue
    while not((n==1 and ins[0]) or (n==2 and not ins[0])):t=t[1:]+t[:1];ins=ins[1:]+ins[:1]
    a,b,c=t;ab=mid(a,b);ac=mid(a,c);out+=[ab,b,c,ab,c,ac] if n==1 else [a,ab,ac]
P=np.array(P)
TOR=np.where(np.abs(BC[:,0])<1.6)[0]      # 팔 면은 빼고 몸통에만 붙인다(겨드랑이에서 팔 쪽으로 끌려가면 뿔이 선다)
def near(p):      # 몸 겉면(삼각형)에서 가장 가까운 점 — 꼭짓점으로 붙이면 윗선이 톱니가 된다
    c=TOR[np.argsort(((BC[TOR]-p)**2).sum(1))[:40]];a,b,cc=BP[BI[c,0]],BP[BI[c,1]],BP[BI[c,2]]
    best=None
    for A,Bv,Cv in zip(a,b,cc):
        ab,ac,ap=Bv-A,Cv-A,p-A;d1,d2=ab@ap,ac@ap;bp=p-Bv;d3,d4=ab@bp,ac@bp;cp=p-Cv;d5,d6=ab@cp,ac@cp
        vc,vb,va=d1*d4-d3*d2,d5*d2-d1*d6,d3*d6-d5*d4
        if d1<=0 and d2<=0:q=A
        elif d3>=0 and d4<=d3:q=Bv
        elif vc<=0 and d1>=0 and d3<=0:q=A+ab*(d1/(d1-d3))
        elif d6>=0 and d5<=d6:q=Cv
        elif vb<=0 and d2>=0 and d6<=0:q=A+ac*(d2/(d2-d6))
        elif va<=0 and d4-d3>=0 and d5-d6>=0:q=Bv+(Cv-Bv)*((d4-d3)/((d4-d3)+(d5-d6)))
        else:dn=1/(va+vb+vc);q=A+ab*(vb*dn)+ac*(vc*dn)
        dd=((p-q)**2).sum()
        if best is None or dd<best[0]:best=(dd,q,np.cross(ab,ac))
    return best[1],best[2]/np.linalg.norm(best[2])
# 윗단 고르기: 원본 주름·접힌 면이 잘린 선에서 가시처럼 서므로, 띠 안의 꼭짓점을 이웃 평균으로 몇 번 고른다(윗선 점은 윗선 이웃끼리만, 높이는 선에 다시 맞춤)
key={};rep=np.array([key.setdefault(tuple(q),k) for k,q in enumerate(np.round(P,4).tolist())]);T3=rep[np.array(out).reshape(-1,3)]
nb={}
for a_,b_,c_ in T3.tolist():
    for u,v in((a_,b_),(b_,c_),(c_,a_)):nb.setdefault(u,set()).add(v);nb.setdefault(v,set()).add(u)
edge=set(rep[k] for k in range(len(P)) if abs(F[k])<1e-9)
bandv=[k for k in nb if line(P[k,0],P[k,2])-P[k,1]<BAND]
for it in range(8):
    Q=P.copy()
    for k in bandv:
        ns=[n for n in nb[k] if (n in edge)==(k in edge) or k not in edge]
        if k in edge:ns=[n for n in nb[k] if n in edge]
        if not ns:continue
        w=min(1,(BAND-(line(P[k,0],P[k,2])-P[k,1]))/.5)*.5
        Q[k]=P[k]+(P[ns].mean(0)-P[k])*w
        if k in edge:Q[k,1]=line(Q[k,0],Q[k,2])
    P=Q
P=P[rep]
for v in range(len(P)):
    below=line(P[v,0],P[v,2])-P[v,1]
    if below>BAND:continue
    q,n=near(P[v]);d=np.linalg.norm(P[v]-q)
    if (P[v]-q)@n<0:      # 천이 살 속에 있으면(원본은 숨긴 면 밑이라 괜찮았음) 겉으로 꺼낸다
        w=1-max(0,below)/BAND;w=min(1,w*3);P[v]=P[v]+((q+n*GAP)-P[v])*w;continue
    if d>FAR or d<1e-6:continue
    w=1-max(0,below)/BAND;w=w*w*(3-2*w);g=d+(min(d,GAP)-d)*w
    P[v]=q+(P[v]-q)*(g/d)
# 한 덩어리 가슴(2026-12-27 사용자 "가슴부분 두덩어리 아니고 한덩어리로"): 높이 띠마다 앞면 천의 (x,z) 위쪽 볼록 껍질까지 앞으로 당겨 가슴골·가슴 사이 꺼진 곳을 메운다
YB=2.9
for y0 in np.arange(YB,YS+.1,.06):
    sel=np.where((P[:,2]>.5)&(abs(P[:,1]-y0)<.09))[0]
    if len(sel)<6:continue
    pts=sorted(set((round(float(P[k,0]),3),float(P[k,2])) for k in sel));hull=[]
    for q in pts:
        while len(hull)>1 and (hull[-1][0]-hull[-2][0])*(q[1]-hull[-2][1])-(hull[-1][1]-hull[-2][1])*(q[0]-hull[-2][0])>=0:hull.pop()
        hull.append(q)
    hx=[h[0] for h in hull];hz=[h[1] for h in hull]
    for k in sel:
        if abs(P[k,1]-y0)>.03:continue
        w=min(1,(P[k,1]-YB)/.5);w=max(0,w);z=float(np.interp(P[k,0],hx,hz))
        if z>P[k,2]:P[k,2]+=(z-P[k,2])*w
for it in range(10):      # 메운 자리(가슴 아래)에 남는 잔주름을 편다
    Q=P.copy()
    for k in nb:
        if k in edge or P[k,2]<.3 or not 2.7<P[k,1]<line(P[k,0],P[k,2])-.05:continue
        w=min(1,(P[k,1]-2.7)/.3,(P[k,2]-.3)/.4)*.5
        Q[k]=P[k]+(P[list(nb[k])].mean(0)-P[k])*w
    P=Q
for it in range(6):      # 가운데 윗단에 남는 매듭 같은 턱을 고른다
    Q=P.copy()
    for k in bandv:
        if abs(P[k,0])>.6 or line(P[k,0],P[k,2])-P[k,1]>.4 or P[k,2]<.5:continue
        ns=[n for n in nb[k] if n in edge] if k in edge else list(nb[k])
        if ns:Q[k]=P[k]+(P[ns].mean(0)-P[k])*.5
        if k in edge:Q[k,1]=line(Q[k,0],Q[k,2])
    P=Q
P=P[rep]
# 겨드랑이 윗단이 팔 뼈를 따라 들려 거칠게 서지 않게, 윗부분 천은 팔·쇄골 뼈 무게를 빼고 몸통만 따르게 한다
ARM=[k for k,b in enumerate(B['bones']) if b['name'].split('_')[0] in('upperarm','clavicle','lowerarm')]
for v in range(len(P)):
    if P[v,1]<3.9:continue
    w=[0 if SI[4*v+j] in ARM else SW[4*v+j] for j in range(4)];t=sum(w)
    if t>1e-6:SW[4*v:4*v+4]=[x/t for x in w]
m['pos']=P.round(5).tolist();m['uv']=UV;m['col']=C;m['skinIndex']=SI;m['skinWeight']=SW;m['idx']=out
hd=np.zeros(len(BI),bool);H=J['hide']
for k in range(0,len(H),2):hd[H[k]:H[k]+H[k+1]]=True
for k in np.where(hd)[0]:
    if min(f(*BP[v]) for v in BI[k])<.02:hd[k]=False      # 꼭짓점 하나라도 윗선 위면 보이게(가운데 점으로만 보면 선에 걸친 면이 숨어 살에 톱니 구멍이 남)
for k in range(len(BI)):      # 꼭지처럼 튀어나온 면은 원본에서 안 숨겨져 붙은 천을 뚫는다 — 윗선 아래 가슴 앞면은 모두 숨김
    x,y,z=BC[k]
    if z>.6 and abs(x)<1.5 and 3.6<y and min(f(*BP[v]) for v in BI[k])>.03:hd[k]=True
H=[];k=0
while k<len(hd):
    if hd[k]:
        j=k
        while j<len(hd) and hd[j]:j+=1
        H+=[k,j-k];k=j
    else:k+=1
J['hide']=H;J['shape']='cocktail_low';J['noCover']=True;      # 몸에 붙는 옷이라 숨긴 몸 면을 다시 그리면 살이 천을 뚫는다(dance.js noCover)
json.dump(J,open(R+'/midori/outfits/cocktail_low.json','w'),separators=(',',':'))
a=np.asarray(Image.open(R+'/kay/outfits/cocktail_06.jpg').convert('L')).astype(float);a=a/np.percentile(a,90)*252;a=np.clip(236+(a-236)*.4,0,255)      # 더 밝은 흰색(2026-12-27 사용자)
Image.merge('RGB',[Image.fromarray(np.clip(a*k,0,255).astype('uint8')) for k in (1,1,.995)]).save(R+'/kay/outfits/cocktail_12.jpg',quality=90)
print('면',len(out)//3,'숨긴 몸 면',int(hd.sum()))
