# 미도리 팔꿈치 둥글게(2026-12-17 어려운 일 27, 팔 들면 팔꿈치가 뾰족하던 것)
# python3 tools/midori_elbow.py 입력.json 출력.json   W=0.18(섞는 폭, 위팔 길이 배) BU=0(팔꿈치 바깥 부풀림)
# 팔꿈치 둘레 점의 위팔·아래팔 무게를 팔 축 자리에 따라 부드럽게 다시 나눔(두 무게 합은 그대로, 다른 뼈 무게는 안 건드림).
# 파일 안 모든 메시(몸·옷)에 같은 규칙. 뼈 자리는 파일 안 bones(없으면 BONES=몸.json)
import json,os,sys,numpy as np
W=float(os.environ.get('W',0.18)); BU=float(os.environ.get('BU',0))
M=json.load(open(sys.argv[1])); BM=json.load(open(os.environ['BONES'])) if os.environ.get('BONES') else M
B={b['name']:b for b in BM['bones']}; nb=[b['name'] for b in BM['bones']]
def sm(t): t=np.clip(t,0,1); return t*t*(3-2*t)
tot=0
for m in M['meshes']:
    if 'skinIndex' not in m: continue
    flat=not isinstance(m['pos'][0],list); P=np.array(m['pos'],float).reshape(-1,3)
    SI=np.array(m['skinIndex']).reshape(-1,4); SW=np.array(m['skinWeight'],float).reshape(-1,4); D=np.zeros_like(P); ch=0
    for s in ('l','r'):
        if 'upperarm_'+s not in B: continue
        iu=nb.index('upperarm_'+s); il=nb.index('lowerarm_'+s)
        h=np.array(B['upperarm_'+s]['head']); e=np.array(B['lowerarm_'+s]['head']); ax=e-h; L=np.linalg.norm(ax); ax/=L
        mu=SI==iu; ml=SI==il; wu=(SW*mu).sum(1); wl=(SW*ml).sum(1); tw=wu+wl
        rel=P-e; d=rel@ax; rad=rel-np.outer(d,ax); r=np.linalg.norm(rad,axis=1)
        sel=(tw>0.02)&(np.abs(d)<W*L*1.2)&(r<L*0.4)
        f=sm((d+W*L)/(2*W*L))               # 0=위팔 쪽, 1=아래팔 쪽
        for i in np.where(sel)[0]:
            ju=list(np.where(mu[i])[0]); jl=list(np.where(ml[i])[0])
            for J,bi in ((ju,iu),(jl,il)):   # 칸이 없으면 빈(가장 작은) 칸을 씀
                if J: continue
                k=int(np.argmin(np.where(mu[i]|ml[i],9,SW[i])))
                if SW[i,k]>0.02: break
                SI[i,k]=bi; SW[i,k]=0; J.append(k); mu[i]=SI[i]==iu; ml[i]=SI[i]==il
            if not ju or not jl: continue
            SW[i,ju[0]]=tw[i]*(1-f[i]); SW[i,jl[0]]=tw[i]*f[i]
            for j in list(ju[1:])+list(jl[1:]): SW[i,j]=0
            ch+=1
        if BU>0:                             # 팔꿈치 둘레만 바깥으로 조금
            g=np.exp(-(d/(0.12*L))**2); s2=(r>1e-6)&(r<L*0.4)&(tw>0.3)
            D[s2]+=(BU*g[s2])[:,None]*rad[s2]
    if ch:
        m['skinIndex']=SI.ravel().tolist() if not isinstance(m['skinIndex'][0],list) else SI.tolist()
        m['skinWeight']=np.round(SW,4).ravel().tolist() if not isinstance(m['skinWeight'][0],list) else np.round(SW,4).tolist(); tot+=ch
    if np.abs(D).max()>0:
        P2=P+D; m['pos']=np.round(P2,5).ravel().tolist() if flat else np.round(P2,5).tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':')); print(os.path.basename(sys.argv[2]),'reweighted',tot)
