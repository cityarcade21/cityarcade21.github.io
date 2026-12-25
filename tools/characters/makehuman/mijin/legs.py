# 다리만 길게(짧게) 하고 키를 맞춤: python3 legs.py <입력.json> <저장.json> <다리 배수> <키 cm>
# 골반 관절 아래~발목만 세로로 늘임(발 모양·손은 그대로), 뼈도 같이 옮김. 그 뒤 온몸을 같은 비율로 키 cm에 맞춤
import sys,json,numpy as np
f,o,k,cm=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);d=json.load(open(f))
g=np.arange(-9,9,.01);sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
r=1+(k-1)*sm((.6-g)/1.)*sm((g+6.9)/.5);Y=np.concatenate([[0],np.cumsum((r[1:]+r[:-1])/2*.01)]);Y+=5-np.interp(5,g,Y)   # 위쪽은 그대로
def mv(P):P=np.array(P,float).reshape(-1,3);P[:,1]=np.interp(P[:,1],g,Y);return P
b=next(m for m in d['meshes'] if m['name']=='body');P=mv(b['pos']);s=cm/10/(P[:,1].max()-P[:,1].min())
for m in d['meshes']:
    m['pos']=np.round(mv(m['pos'])*s,5).tolist()
    for v in (m.get('morph') or {}).values():v['d']=np.round(np.array(v['d'],float)*s,6).tolist()
    m.pop('nrm',None)
for q in d['bones']:
    for t in('head','tail'):q[t]=(mv(q[t])[0]*s).tolist()
json.dump(d,open(o,'w'));print(o,'배율',round(s,4))
