# 요정 원피스(케이가 뺏어 입는 옷) 꽃잎 단·주름 넣기: python3 pixie_petal.py <slip.py로 짠 옷.json> <출력.json>
# 먼저 `NAME=pixie STRAPS=0 HEM=-1.45 HEMVIS=0.47 OFF=0.04 FLARE=0.03 COWL=0 TOPC=4.4 TOPS=4.5 TOPB=4.35 HEMEASE=0.22 python3 slip.py base.json pixie.json`
# 아랫단은 뾰족한 꽃잎(NP장, 사이를 DEP만큼 올림), 윗단은 둥근 꽃잎(TN장, TA 높이), 세로 주름은 불규칙하게(RIP 세기, 밑단으로 갈수록 큼. 살을 뚫지 않게 바깥쪽으로만 부풀림). 맨발(noBase slippers).
import sys,json,os,numpy as np
E=lambda k,d: float(os.environ.get(k,d))
NP=int(E('NP',12)); DEP=E('DEP',0.42); TN=int(E('TN',12)); TA=E('TA',0.13); RIP=E('RIP',0.022)
M=json.load(open(sys.argv[1])); m=M['meshes'][0]
p=np.array(m['pos'],float); uv=np.array(m['uv'],float); u=uv[:,0]; v=(uv[:,1]-uv[:,1].min())/np.ptp(uv[:,1])
c=np.array([0.0,p[:,2].mean()]); d=p[:,[0,2]]-c; n=d/np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-6)
tri=np.abs(((u*NP+0.5)%1)-0.5)*2                      # 0 꽃잎 끝, 1 꽃잎 사이
p[:,1]+=np.clip((v-0.72)/0.28,0,1)**2*DEP*tri**0.9
p[:,1]+=np.clip((0.12-v)/0.12,0,1)**1.5*TA*np.abs(np.sin(u*TN*np.pi))
a=2*np.pi*u; rip=(np.sin(7*a+1.3)+0.7*np.sin(11*a+0.4+2*v)+0.5*np.sin(17*a+2.1-3*v)+0.35*np.sin(23*a+5*v))/2.55
p[:,[0,2]]+=n*(RIP*(rip+1)*np.clip((v-0.12)/0.5,0.15,1)**1.2)[:,None]
F=np.array(m['idx']).reshape(-1,3); fn=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]); N=np.zeros_like(p)
for k in range(3): np.add.at(N,F[:,k],fn)
N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
flat=not isinstance(m['n'][0],list)
m['pos']=p.round(4).tolist(); m['n']=(N.round(3).ravel().tolist() if flat else N.round(3).tolist())
M['noBase']=['slippers']; json.dump(M,open(sys.argv[2],'w'),separators=(',',':')); print('pixie petal verts',len(p))
