# 가슴을 새 모양으로 빚기(작지만 넓고 낮고 봉긋하게, 벌어지지 않게): python3 -I dome.py <모델.json> <출력.json>
# 값(환경변수, 단위 약 10cm): TX 가운데로 모으기(0.15) TY 위로(0) RX 가로 반지름=넓이(0.85) RYU 위쪽 반지름(0.9) RYD 아래쪽 반지름(0.75) H 솟은 높이=낮을수록 납작(0.42)
#   FILL 안쪽 채우기(1=가슴 사이를 봉우리로 채워 맞닿게, 0=안 채움) MIDK 가운데 선 높이 비율(작을수록 골이 깊음, 0.45)
#   RO 봉긋한 정도 0~1(1이면 반쪽 공 모양 그대로, 0.85) UPK 위쪽을 완만하게 푸는 정도(0.5) DEPTH 원래 가슴 꼭대기에서 밑면까지 깊이(0.55) SMN 마무리 고르기 횟수(6)
# 방법: 가슴 밑면 중심(모은 자리)에서 가슴 살 점마다 바깥 방향은 그대로 두고 거리만 바꿔 납작한 반쪽 공(타원체) 표면에 올린다. 점이 제 방향을 지키므로 겹치거나 한곳에 몰리지 않는다.
#   해 보고 버린 것: 가슴 자리를 판으로 편 뒤 봉우리를 얹는 방식(MakeHuman 가슴은 점이 끝에 몰려 있어 봉우리가 뾰족한 뿔이 됨), K용 outfits/bust_shape.py를 S=1로(작고 뾰족하게 찌그러짐)
# 몸(body)에만 적용. 마네킹 처리(mannequin.py)는 이 도구보다 먼저 돌린다. 옷은 그 뒤에 다시 만들 것.
import sys,json,os,numpy as np
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); dst=sys.argv[2]
TX,TY,RX,RYU,RYD,H,RO,UPK,DEPTH=E('TX',.15),E('TY',0),E('RX',.85),E('RYU',.9),E('RYD',.75),E('H',.42),E('RO',.85),E('UPK',.5),E('DEPTH',.55)
names=[b['name'] for b in M['bones']]; out=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names])
B={b['name']:b['head'] for b in M['bones']}; bd=[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(bd['pos'],float).reshape(-1,3); I=np.array(bd['idx']).reshape(-1,3); sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
si=np.array(bd['skinIndex']).reshape(-1,4); sw=np.array(bd['skinWeight'],float).reshape(-1,4); trunk=(out[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)<0.05
u=np.abs(P[:,0]); sg=np.where(P[:,0]>=0,1.,-1.); y=P[:,1]; z=P[:,2]
ch=np.nonzero(trunk&(y>B['spine_03'][1])&(y<B['upperarm_l'][1])&(u>0.3)&(u<1.3))[0]; top=ch[z[ch]>z[ch].max()-0.3]
c=np.array([u[top].mean(),y[top].mean(),z[ch].max()-DEPTH]); cs=c+np.array([-TX,TY,0])
Q=np.stack([u,y,z],1); d=np.linalg.norm(Q-c,axis=1)
be=sm((1.25-d)/0.35)*sm((z-c[2]-0.03)/0.15)*trunk*sm((u-0.02)/0.1)      # 가슴 살인 정도
V=Q-cs; V[:,2]=np.maximum(V[:,2],1e-3); ry=np.where(V[:,1]>0,RYU,RYD); Vn=V/np.stack([np.full(len(V),RX),ry,np.full(len(V),H)],1); L=np.linalg.norm(Vn,axis=1)+1e-9
tgt=cs+V/L[:,None]; upw=sm(V[:,1]/np.maximum(np.linalg.norm(V,axis=1),1e-6)*1.5)
k=(RO*be*(1-UPK*upw*(1-sm(Vn[:,2]/L*1.6))))[:,None]; Q2=Q+k*(tgt-Q)
# 안쪽 채우기: 모은 봉우리의 밑면 안에 들어오는 가슴 사이 살(원래는 가슴이 아니던 곳)도 봉우리 높이까지 올려 두 가슴이 가운데에서 맞닿게 한다. 가운데 선은 MIDK만큼만 올려 골을 남긴다
rho=np.sqrt(((u-cs[0])/RX)**2+((y-cs[1])/np.where(y>cs[1],RYU,RYD))**2); zt=cs[2]+H*np.sqrt(np.clip(1-rho*rho,0,1))
fill=trunk*sm((cs[0]-u)/0.15+0.3)*sm((1-rho)/0.2)*sm((z-cs[2]+0.45)/0.2)*(E('MIDK',0.45)+(1-E('MIDK',0.45))*sm(u/E('MIDW',0.14)))*E('FILL',1)
Q2[:,2]=np.maximum(Q2[:,2],Q2[:,2]+fill*(zt-Q2[:,2]))
Q2[:,0]=np.maximum(Q2[:,0],np.minimum(u,0.03))    # 가운데 선을 넘지 않게
P2=np.stack([sg*Q2[:,0],Q2[:,1],Q2[:,2]],1)
g=np.unique(np.round(P,5),axis=0,return_inverse=True)[1].ravel(); F=g[I]; ed=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); ed=np.unique(np.sort(ed,1),axis=0); ed=ed[ed[:,0]!=ed[:,1]]
w=np.zeros(g.max()+1); np.maximum.at(w,g,np.maximum(sm((1.45-d)/0.3)*sm((z-c[2]+0.1)/0.15),fill)*trunk); w*=E('SMK',0.5)
for it in range(int(E('SMN',6))):
    G=np.zeros((g.max()+1,3)); G[g]=P2; acc=np.zeros_like(G); cnt=np.zeros(len(G)); np.add.at(acc,ed[:,0],G[ed[:,1]]); np.add.at(acc,ed[:,1],G[ed[:,0]]); np.add.at(cnt,ed[:,0],1); np.add.at(cnt,ed[:,1],1)
    G=G+(acc/np.maximum(cnt,1)[:,None]-G)*w[:,None]; mid=np.abs(P[:,0])<1e-4; P2=G[g]; P2[mid,0]=0
bd['pos']=P2.reshape(np.array(bd['pos']).shape).tolist(); json.dump(M,open(dst,'w'))
print('dome verts',int((be>0.01).sum()),'center',np.round(cs,2),'top z',round(float(P2[be>0.5][:,2].max()),2),'was',round(float(z[ch].max()),2))
