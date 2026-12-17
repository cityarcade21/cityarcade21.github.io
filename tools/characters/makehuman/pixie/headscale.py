# 머리 크기를 모델에 굽기: python3 -I headscale.py <입력 m.json> <출력.json> <배율, 예 0.93>
# head 뼈에 붙은 만큼(가중치)만 head 뼈 시작점을 중심으로 줄인다. 표정 변형 값도 같은 비율로 줄인다.
import sys,json
src,dst,s=sys.argv[1],sys.argv[2],float(sys.argv[3]); M=json.load(open(src))
hi=[b['name'] for b in M['bones']].index('head'); hb=M['bones'][hi]; p=hb['head']
hb['tail']=[p[k]+(hb['tail'][k]-p[k])*s for k in range(3)]
for m in M['meshes']:
    si,sw=m['skinIndex'],m['skinWeight']; n=len(m['pos']); f=[]
    for v in range(n):
        w=sum(sw[4*v+j] for j in range(4) if si[4*v+j]==hi); t=sum(sw[4*v:4*v+4]) or 1; f.append(1+(w/t)*(s-1))
    m['pos']=[[p[k]+(q[k]-p[k])*f[v] for k in range(3)] for v,q in enumerate(m['pos'])]
    for mo in m.get('morph',{}).values():
        d=mo['d']
        for a,v in enumerate(mo['i']):
            for k in range(3): d[3*a+k]*=f[v]
json.dump(M,open(dst,'w')); print('head scaled',s)
