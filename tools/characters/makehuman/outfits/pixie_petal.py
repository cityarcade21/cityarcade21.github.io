# 요정 원피스(케이가 뺏어 입는 옷) 꽃잎 단·주름 넣기: python3 pixie_petal.py <slip.py로 짠 옷.json> <출력.json>
# 먼저 `NAME=pixie STRAPS=0 HEM=-1.2 HEMVIS=0.47 OFF=0.015 TIGHT=1 FLARE=0 COWL=0 TOPC=4.4 TOPS=4.5 TOPB=4.35 HEMEASE=0.12 python3 slip.py base.json pixie.json`
# 아랫단은 뾰족한 꽃잎(NP장, 사이를 DEP만큼 올림), 윗단은 둥근 꽃잎(TN장, TA 높이), 세로 주름은 불규칙하게(RIP 세기, 밑단으로 갈수록 큼. 살을 뚫지 않게 바깥쪽으로만 부풀림). 맨발(noBase slippers).
# 2026-12-11 사용자: 작은 옷을 훔쳐 입은 것이라 조금 꽉 끼게 → OFF 0.015·TIGHT 1·길이 조금 짧게, 윗단 조임(CINCH)
import sys,json,os,numpy as np
E=lambda k,d: float(os.environ.get(k,d))
NP=int(E('NP',12)); DEP=E('DEP',0.42); TN=int(E('TN',12)); TA=E('TA',0.13); RIP=E('RIP',0.03); CINCH=E('CINCH',0.015)
M=json.load(open(sys.argv[1])); m=M['meshes'][0]
p=np.array(m['pos'],float); uv=np.array(m['uv'],float); u=uv[:,0]; v=(uv[:,1]-uv[:,1].min())/np.ptp(uv[:,1])
c=np.array([0.0,p[:,2].mean()]); d=p[:,[0,2]]-c; n=d/np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-6)
tri=np.abs(((u*NP+0.5)%1)-0.5)*2                      # 0 꽃잎 끝, 1 꽃잎 사이
p[:,1]+=np.clip((v-0.72)/0.28,0,1)**2*DEP*tri**0.9
p[:,1]+=np.clip((0.12-v)/0.12,0,1)**1.5*TA*np.abs(np.sin(u*TN*np.pi))*(0.25+0.75*np.clip(n[:,1]+0.3,0,1))   # 등 쪽 윗단은 꽃잎을 약하게(등 가운데가 튀어 보여서)
a=2*np.pi*u; rip=(np.sin(5*a+1.3)+0.8*np.sin(8*a+0.4+2*v)+0.45*np.sin(13*a+2.1-3*v))/2.25   # 굵은 주름 몇 줄(2026-12-11 사용자: 더 굵고 깊게)
p[:,[0,2]]+=n*(RIP*(rip+1)*np.clip((v-0.3)/0.45,0.12,1)**1.3)[:,None]   # 꽉 끼는 몸통은 약하게, 치마 쪽에서 깊게
p[:,[0,2]]+=n*(E('HEMOUT',0.06)*np.clip((v-0.72)/0.28,0,1))[:,None]   # 밑단은 살짝 띄움(꽉 끼게 하면 허벅지 살이 뚫고 나와서)
p[:,[0,2]]+=n*(E('BACKOUT',0.035)*np.clip((0.2-v)/0.2,0,1)*np.clip(-n[:,1]*2+0.6,0,1))[:,None]   # 등·옆 윗단은 살짝 띄움(꽉 끼게 하면 등 살이 윗선을 뚫음)
p[:,[0,2]]-=n*(CINCH*np.clip((0.1-v)/0.1,0,1)*np.clip(n[:,1]*2,0,1))[:,None]   # 윗단을 몸 쪽으로 조여 붙임(앞쪽만. 등 쪽까지 조이면 천이 살 밑으로 들어가 윗선이 계단처럼 깨짐)
F=np.array(m['idx']).reshape(-1,3); fn=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]); N=np.zeros_like(p)
for k in range(3): np.add.at(N,F[:,k],fn)
N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
flat=not isinstance(m['n'][0],list)
m['pos']=p.round(4).tolist(); m['n']=(N.round(3).ravel().tolist() if flat else N.round(3).tolist())
M['noBase']=['slippers']; json.dump(M,open(sys.argv[2],'w'),separators=(',',':')); print('pixie petal verts',len(p))
