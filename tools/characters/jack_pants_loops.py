# 잭 바지에 가로 줄(점) 넣기(2026-12-09 어려운 일 12).
# 잭 suit 조각은 다리 한쪽이 삼각형 112개뿐이고 허벅지에서 발목까지 한 번에 가는 긴 삼각형이 있어,
# 달릴 때 무릎을 굽히면 엉덩이~무릎~발목 사이가 천막처럼 펴졌다. 다리를 가로 평면 여러 장으로 썰어 점을 넣고,
# 새 점은 높이에 따라 허벅지(thigh)·종아리(calf) 무게를 준다(끝점 가까이는 끝점 무게를 따름). 모양(기본 자세)은 그대로.
# python3 tools/characters/jack_pants_loops.py chars/jack/jack_game.json   (jack_shoulder_morph.py 뒤에 돌림. 다시 돌려도 더 썰리지 않음)
import json,sys,numpy as np
p=sys.argv[1];J=json.load(open(p));m=next(x for x in J['meshes'] if x['name']=='suit')
BN=[b['name'] for b in J['bones']];BH={b['name']:b['head'] for b in J['bones']};KY=BH['calf_l'][1]
P=[list(map(float,q)) for q in m['pos']];UV=[list(map(float,q)) for q in m['uv']];n0=len(P)
SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight'],float).reshape(-1,4)
W=[{int(i):float(w) for i,w in zip(a,b) if w>0} for a,b in zip(SI,SW)];T=np.array(m['idx']).reshape(-1,3).tolist()
def sm(u):u=min(max(u,0.),1.);return u*u*(3-2*u)
def neww(a,b,u,q):
    lin={k:W[a].get(k,0)*(1-u)+W[b].get(k,0)*u for k in set(W[a])|set(W[b])}
    s='l' if q[0]>0 else 'r';ti,ci,fi=BN.index('thigh_'+s),BN.index('calf_'+s),BN.index('foot_'+s)
    if q[1]>0.8 or abs(P[a][1]-P[b][1])<1.2:
        if q[1]>KY+0.6:                      # 무릎 위 점에 종아리·발 무게가 섞여 들어오면 허벅지로 돌림(허리~발목 긴 모서리)
            mv=lin.pop(ci,0)+lin.pop(fi,0);lin[ti]=lin.get(ti,0)+mv
        return lin
    wc=sm((KY+0.45-q[1])/0.9);rule={ti:1-wc,ci:wc}
    da,db=abs(q[1]-P[a][1]),abs(q[1]-P[b][1]);e,d=(a,da) if da<db else (b,db);g=sm(1-d/0.5)
    return {k:rule.get(k,0)*(1-g)+W[e].get(k,0)*g for k in set(rule)|set(W[e])}
for Y in (1.2,0.4,-0.4,-1.2,round(KY+0.5,3),round(KY,3),round(KY-0.5,3),-3.5,-4.3,-5.2,-6.0):
    cache={};NT=[]
    def cut(a,b):
        k=(min(a,b),max(a,b))
        if k not in cache:
            u=(Y-P[a][1])/(P[b][1]-P[a][1]);q=[P[a][i]+u*(P[b][i]-P[a][i]) for i in range(3)];q[1]=Y
            P.append(q);UV.append([UV[a][i]+u*(UV[b][i]-UV[a][i]) for i in range(2)]);W.append(neww(a,b,u,q));cache[k]=len(P)-1
        return cache[k]
    for t in T:
        ys=[P[v][1] for v in t]
        if min(ys)>=Y-1e-3 or max(ys)<=Y+1e-3:NT.append(t);continue   # 평면에 걸친 삼각형은 모두 자름(한쪽만 자르면 틈이 생김)
        up=[];dn=[]
        for i in range(3):
            a,b=t[i],t[(i+1)%3];ya,yb=P[a][1]-Y,P[b][1]-Y;oa,ob=abs(ya)<1e-3,abs(yb)<1e-3;sa,sb=ya>=0,yb>=0
            if oa:up.append(a);dn.append(a)      # 평면 위의 점은 양쪽에 다 넣음
            else:(up if sa else dn).append(a)
            if sa!=sb and not oa and not ob:c=cut(a,b);up.append(c);dn.append(c)
        for poly in (up,dn):
            for i in range(1,len(poly)-1):
                if len({poly[0],poly[i],poly[i+1]})==3:NT.append([poly[0],poly[i],poly[i+1]])
    T=NT
m['pos']=[[round(v,5) for v in q] for q in P];m['uv']=[[round(v,5) for v in q] for q in UV];m['idx']=[int(v) for t in T for v in t]
si=[];sw=[]
for d in W:
    it=sorted(d.items(),key=lambda r:-r[1])[:4];s=sum(w for _,w in it) or 1;it+=[(0,0.)]*(4-len(it))
    si+=[int(i) for i,_ in it];sw+=[round(w/s,4) for _,w in it]
m['skinIndex']=si;m['skinWeight']=sw
print('suit 점',n0,'→',len(P),'삼각형',len(T))
json.dump(J,open(p,'w'),separators=(',',':'))
