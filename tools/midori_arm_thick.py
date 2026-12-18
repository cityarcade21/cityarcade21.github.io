# 미도리 위팔·어깨 굵게(2026-12-17 어려운 일 26, 팔 들면 위팔이 가늘고 팔꿈치가 뾰족하던 것)
# python3 tools/midori_arm_thick.py 입력.json 출력.json  K=0.15(굵기 비율)  — 파일 안 모든 메시(몸·옷·살 조각)에 같은 규칙
# 점마다 위팔 뼈 무게 w로, 위팔 뼈 축에서 바깥으로 K*거리*w*g(s) 민다. s = 어깨(0)~팔꿈치(1) 자리, g는 팔꿈치 쪽에서 줄어 팔꿈치는 덜 굵게.
# 뼈 자리는 파일 안 bones(없으면 BONES=몸.json에서)
import json,os,sys,numpy as np
K=float(os.environ.get('K',0.15)); EL=float(os.environ.get('EL',0.35))
M=json.load(open(sys.argv[1])); BM=json.load(open(os.environ['BONES'])) if os.environ.get('BONES') else M
B={b['name']:b for b in BM['bones']}; nb=[b['name'] for b in BM['bones']]
def sm(t): t=np.clip(t,0,1); return t*t*(3-2*t)
tot=0
for m in M['meshes']:
    if 'skinIndex' not in m: continue
    flat=not isinstance(m['pos'][0],list); P=np.array(m['pos'],float).reshape(-1,3)
    SI=np.array(m['skinIndex']).reshape(-1,4); SW=np.array(m['skinWeight'],float).reshape(-1,4); D=np.zeros_like(P)
    for s in ('l','r'):
        h=np.array(B['upperarm_'+s]['head']); t=np.array(B['lowerarm_'+s]['head']); ax=t-h; L=np.linalg.norm(ax); ax/=L
        ids=[nb.index(n) for n in nb if n.startswith('upperarm_'+s) or n.startswith('upperarm_twist') and n.endswith('_'+s)]
        w=(SW*np.isin(SI,ids)).sum(1)
        rel=P-h; sp=rel@ax; rad=rel-np.outer(sp,ax); r=np.linalg.norm(rad,axis=1)
        u=sp/L; g=1-(1-EL)*sm((u-0.55)/0.4)        # 팔꿈치 쪽은 EL배까지 줄임
        sel=(w>0.01)&(r>1e-6)&(r<L*0.7)
        D[sel]+=(K*w[sel]*g[sel])[:,None]*rad[sel]
    if np.abs(D).max()>0:
        P2=P+D; tot+=int((np.linalg.norm(D,axis=1)>1e-4).sum())
        m['pos']=np.round(P2,5).ravel().tolist() if flat else np.round(P2,5).tolist(); m.pop('n',None) if os.environ.get('DROPN') else None
        if 'n' in m:   # 움직인 점 법선 다시(저장 법선 + 새 계산 - 옛 계산)
            F=np.array(m['idx']).reshape(-1,3)
            def vn(Q):
                fn=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]); N=np.zeros_like(Q)
                for i in range(3): np.add.at(N,F[:,i],fn)
                g_=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g_.max()+1,3)); np.add.at(a,g_,N); N=a[g_]
                return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
            Nf=np.array(m['n'],float).reshape(-1,3); N2=Nf+(vn(P2)-vn(P)); N2/=np.linalg.norm(N2,axis=1)[:,None]+1e-12
            mv=np.linalg.norm(D,axis=1)>1e-5; Nf[mv]=N2[mv]; m['n']=np.round(Nf,3).ravel().tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':')); print(os.path.basename(sys.argv[2]),'moved',tot)
