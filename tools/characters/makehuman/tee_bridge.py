"""케이 티셔츠 한 덩어리로(2026-12-17 케이 13, 사용자 요청 '티셔츠는 이전대로 한 덩어리').
12-16 가슴 F 반영 뒤 티셔츠가 가슴 사이·밑으로 파고들어 두 덩어리로 보였다. 가슴 앞판(Y0~Y1 높이, 앞쪽) 점을
'이웃 평균보다 들어가 있으면 평균까지 밀어내기'를 ITER번 되풀이한다. 바깥으로만 밀어 몸을 뚫지 않고, 골·가슴 밑 오목한 곳만 메워진다.
사용: ITER=20 python3 tools/characters/makehuman/tee_bridge.py 파일.json [출력.json]  (한 번만, 표시 TEEBRIDGE가 있으면 건너뜀)"""
import json,sys,os,math
src=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else src
IT=int(os.environ.get('ITER',20));Y0=float(os.environ.get('Y0',3.2));Y1=float(os.environ.get('Y1',4.9));NAME=os.environ.get('MESH','tee')
M=json.load(open(src))
if M.get('TEEBRIDGE') and out==src:print('이미 적용됨, 건너뜀');sys.exit()
t=[m for m in M['meshes'] if m['name']==NAME][0];P=t['pos'];n=len(P);I=t['idx']
key=lambda p:(round(p[0],4),round(p[1],4),round(p[2],4))
G={};gid=[0]*n
for i in range(n):gid[i]=G.setdefault(key(P[i]),len(G))
Q=[None]*len(G)
for i in range(n):Q[gid[i]]=list(P[i])
nb=[set() for _ in Q]
for k in range(0,len(I),3):
  a,b,c=gid[I[k]],gid[I[k+1]],gid[I[k+2]]
  for u,v in ((a,b),(b,c),(c,a)):nb[u].add(v);nb[v].add(u)
fr=[g for g in range(len(Q)) if Y0<Q[g][1]<Y1 and Q[g][2]>0.9 and abs(Q[g][0])<1.25]
for _ in range(IT):
  Z=[q[2] for q in Q]
  for g in fr:
    if not nb[g]:continue
    m=sum(Z[h] for h in nb[g])/len(nb[g])
    w=min(1,(Q[g][1]-Y0)/.3,(Y1-Q[g][1])/.3)   # 위아래 끝은 살살
    if m>Z[g]:Q[g][2]=Z[g]+w*(m-Z[g])
moved=0
for i in range(n):
  z=round(Q[gid[i]][2],5)
  if z!=P[i][2]:moved+=1;P[i]=[P[i][0],P[i][1],z]
if 'n' in t:
  acc=[[0,0,0] for _ in Q]
  for k in range(0,len(I),3):
    a,b,c=P[I[k]],P[I[k+1]],P[I[k+2]];u=[b[q]-a[q] for q in range(3)];v=[c[q]-a[q] for q in range(3)]
    f=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
    for q in (I[k],I[k+1],I[k+2]):s=acc[gid[q]];s[0]+=f[0];s[1]+=f[1];s[2]+=f[2]
  fs=set(fr);N=t['n']
  for i in range(n):
    g=gid[i]
    if g in fs or any(h in fs for h in nb[g]):
      s=acc[g];l=math.sqrt(sum(c*c for c in s))
      if l>0:N[i*3:i*3+3]=[round(c/l,4) for c in s]
M['TEEBRIDGE']={'ITER':IT,'Y0':Y0,'Y1':Y1}
json.dump(M,open(out,'w'),separators=(',',':'))
print('옮긴 점',moved,'/',n)
