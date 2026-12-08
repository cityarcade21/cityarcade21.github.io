# 게임 옷 하이힐을 실제 펌프스 모양으로 새로 만들기(2026-12-09 어려운 일 12, 사용자 선택: 뾰족 코 + 가는 굽).
# 신은 자세(발 foot 뼈 +40도, 발끝 ball 뼈 -40도 = 발 앞쪽이 바닥에 평평)에서 모양을 만들고, 뼈 무게로 되돌려 기본 자세 점으로 저장한다.
#  - heels 조각: 구두 몸통 + 굽을 통째로 바꿈(그림 좌표는 예전 heels의 한 점 값 = 한 가지 색)
#  - skin 조각: 발목 둘레에서 구두 윗단 안쪽까지 잇는 발등 살을 덧붙임(게임 몸은 발목 아래가 없음)
#  - heel: {foot 40, toe 40(발끝 뼈 되꺾기), lift}  lift는 운동화 바닥(-8.11) 기준으로 계산
# python3 game_heels_pump.py chars/kay/hero_game.json 옷.json [출력.json] [신은자세_보기.json]
# 다시 돌려도 됨(heels는 통째로 바꾸고, skin에 붙인 발등 살은 footN 표시로 지우고 다시 붙임)
import json,sys,os,numpy as np
def sm(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def lerp(a,b,u):return a+(b-a)*u
ROOM=os.environ.get('MODE')=='room'   # MODE=room: Room1009용(몸에 진짜 발이 있음 → 발등 살을 만들지 않고, 발을 구두 속으로 밀어 넣는 footMorph를 만든다)
ZB=1.25;H=0.93;M=40;WH,WW,WB=(0.30,0.33,0.45) if ROOM else (0.24,0.25,0.40);XH=float(os.environ.get('XH',0.10))   # WH 뒤꿈치·WW 허리·WB 앞볼 반폭, XH 뒤꿈치를 바깥으로
UVD=float(os.environ.get('UVD',0.045))
C=dict(ext=float(os.environ.get('EXT',0.42)),p=1.2,q=0.95,ab=0.22 if ROOM else 0.2,cut=float(os.environ.get('CUT',110)),zth=float(os.environ.get('ZTH',1.40 if ROOM else 1.08)),r0=0.19,rt=0.038,he=3.4)
FOOT=40.;BACK=float(os.environ.get('BACK',98));ZR=float(os.environ.get('ZR',1.13))   # BACK 뒤꿈치 윗단 각도(클수록 낮음), ZR 뒤꿈치 뒤~발끝 관절 길이
def shape(c):
    zt=ZB+0.62+c['ext']
    def ys(z):
        u=min(z/ZB,1);y=H*(0.3*(1-u)+0.7*(2*u**3-3*u*u+1))
        return y+(0.03*((z-ZB)/(zt-ZB))**2 if z>ZB else 0)
    def w(z):
        if z<0.3:return 0.02+(WH-0.02)*np.sqrt(1-(1-z/0.3)**2)
        if z<0.75:return lerp(WH,WW,sm((z-0.3)/0.45))
        if z<ZB+0.05:return lerp(WW,WB,sm((z-0.75)/(ZB+0.05-0.75)))
        u=(z-ZB-0.05)/(zt-ZB-0.05);return WB*max(1-u**c['p'],0)**c['q']+0.012
    def a(z):
        if z<0.45:return 0.5
        if z<ZB:return lerp(0.5,c['ab'],sm((z-0.45)/(ZB-0.45))**0.6)
        return lerp(c['ab'],0.035,sm((z-ZB)/(zt-ZB)))
    def th(z):
        if z<0.6:return np.radians(lerp(BACK,c['cut'],sm(z/0.6)))
        if z>=c['zth']:return 0.
        return np.radians(c['cut'])*np.sqrt(1-((z-0.6)/(c['zth']-0.6))**2)
    def pt(z,t):
        o=th(z);ang=o+t*(2*np.pi-2*o);s,cc=np.sin(ang),np.cos(ang);W=w(z);A=a(z);e=2/2.3 if cc>0 else 2/3.4
        return [W*np.sign(s)*abs(s)**(2/2.4)+cx(z), ys(z)+A+A*np.sign(cc)*abs(cc)**e, z]
    def cx(z):return -0.07*sm((z-ZB)/(zt-ZB))**1.5 if z>ZB else XH*(1-z/ZB)
    def clamp(q,mg=0.03):       # 구두 좌표의 점이 구두 밖(덮인 쪽)으로 나가 있으면 안쪽 면으로 당김
        x,y,z=q
        if z<0.01 or z>zt-0.01:z=min(max(z,0.01),zt-0.01)
        W=w(z)-mg;A=a(z)-mg;nx=(x-cx(z))/W;ny=(y-(ys(z)+A+mg))/A;e=2.3 if ny>0 else 3.4
        ang=abs(np.arctan2(nx,ny));cov=sm((ang-(th(z)-0.4))/0.35) if z==q[2] else 1.     # 윗단 가까이는 서서히(가장자리가 물결치지 않게)
        if cov<=0:return None
        f=abs(nx)**2.4+abs(ny)**e
        if f<=1 and z==q[2]:return None
        lo,hi=0.,1.
        for _ in range(30):
            k=(lo+hi)/2
            if abs(k*nx)**2.4+abs(k*ny)**e>1:hi=k
            else:lo=k
        k=min(lo,1.) if f>1 else 1.
        r=np.array([cx(z)+k*nx*W,ys(z)+A+mg+k*ny*A,z]);return np.array(q)+cov*(r-np.array(q))
    zs=list(np.linspace(0.004,0.3,9))+list(np.linspace(0.36,0.6,5))+list(0.6+(c['zth']-0.6)*np.sin(np.linspace(0.1,1,14)*np.pi/2))+list(c['zth']+(zt-0.004-c['zth'])*np.sin(np.linspace(0.08,1,16)*np.pi/2))
    P=[];I=[];rim=[]
    for z in zs:
        closed=th(z)==0
        for j in range(M):P.append(pt(z,j/(M-1)))
        if not closed:rim.append((len(P)-M,len(P)-1))
    for i in range(len(zs)-1):
        for j in range(M-1):
            p=i*M+j;I+=[[p,p+M,p+M+1],[p,p+M+1,p+1]]
    nb=len(P)
    n=16;K=14;zc=0.19;yt=ys(zc)+0.05
    for k in range(K+1):
        t=k/K;r=c['rt']+(c['r0']-c['rt'])*(1-t)**c['he'];y=yt*(1-t);zz=zc-0.035*t-(c['r0']-r)*0.45
        for j in range(n):g=j/n*2*np.pi;P.append([cx(zc)+r*1.15*np.cos(g),y,zz+r*np.sin(g)])
    for k in range(K):
        for j in range(n):
            p=nb+k*n+j;q=nb+k*n+(j+1)%n;I+=[[p,q+n,p+n],[p,q,q+n]]
    P.append([cx(zc),0,zc-0.035-(c['r0']-c['rt'])*0.45])
    for j in range(n):I.append([nb+K*n+j,nb+K*n+(j+1)%n,len(P)-1])
    P=np.array(P);rimL=[P[a_] for a_,b_ in rim];rimR=[P[b_] for a_,b_ in rim]
    apex=pt(c['zth'],0.)
    loop=np.array(rimL+[apex]+rimR[::-1])      # 윗단 한 바퀴(안쪽 옆 → 앞 끝 → 바깥 옆)
    return P,np.array(I),loop,clamp
def rx(deg):
    t=np.radians(deg);c,s=np.cos(t),np.sin(t);return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def tr(v):
    m=np.eye(4);m[:3,3]=v;return m
def main():
    hero,src=sys.argv[1],sys.argv[2];out=sys.argv[3] if len(sys.argv)>3 else src;dbg=sys.argv[4] if len(sys.argv)>4 else None
    Hh=json.load(open(hero));BN=[b['name'] for b in Hh['bones']];BH={b['name']:np.array(b['head']) for b in Hh['bones']}
    body=Hh['meshes'][0];BP=np.array(body['pos'],float).reshape(-1,3);BUV=np.array(body['uv'],float).reshape(-1,2)
    BSI=np.array(body['skinIndex']).reshape(-1,4);BSW=np.array(body['skinWeight'],float).reshape(-1,4)
    mn=min(np.array(m_['pos'],float).reshape(-1,3)[:,1].min() for m_ in Hh['meshes'])
    O=json.load(open(src));hm=next(x for x in O['meshes'] if x['name']=='heels');sk=next((x for x in O['meshes'] if x['name']=='skin'),None)
    huv=np.array(hm['uv'],float).reshape(-1,2);huv=huv[len(huv)//2].round(4).tolist()
    from PIL import Image
    TEX=None if ROOM else np.array(Image.open(os.path.join(os.path.dirname(hero),'body.jpg')).convert('RGB'))
    SP,SI_,loop,clampf=shape(C)
    hP=[];hI=[];hSI=[];hSW=[];fP=[];fUV=[];fI=[];fSI=[];fSW=[];D={'shoe':[[],[]],'sock':[[],[]],'leg':[[],[]]}
    hideT=set();FM=[]
    for s,sg in (('l',1.),('r',-1.)):
        fi,bi,ci=BN.index('foot_'+s),BN.index('ball_'+s),BN.index('calf_'+s)
        A=BH['foot_'+s]*[sg,1,1];Bh=BH['ball_'+s]*[sg,1,1]      # 왼발(+x) 기준으로 만들고 오른발은 뒤집음
        Mf=tr(A)@rx(FOOT)@tr(-A);Mb=Mf@tr(Bh)@rx(-FOOT)@tr(-Bh)
        bp=(Mf@np.append(Bh,1))[:3]                        # 신은 자세의 발끝 관절
        yg=bp[1]-(BH['ball_'+s][1]-mn)                     # 바닥: 발끝 관절 아래로 운동화 바닥만큼
        yaw=np.arctan2(Bh[0]-A[0],Bh[2]-A[2]);cy,sy=np.cos(yaw),np.sin(yaw)
        def toabs(q):                                      # 구두 좌표 → 몸 좌표(신은 자세)
            x,y,z=q[...,0],q[...,1],np.where(q[...,2]<ZB,(q[...,2]-ZB)*ZR/ZB,q[...,2]-ZB);return np.stack([bp[0]+x*cy+z*sy,yg+y,bp[2]-x*sy+z*cy],-1)
        def tomy(p_):                                      # 몸 좌표(신은 자세) → 구두 좌표
            dx,dz=p_[0]-bp[0],p_[2]-bp[2];x=dx*cy-dz*sy;z=dx*sy+dz*cy;return np.array([x,p_[1]-yg,z*ZB/ZR+ZB if z<0 else z+ZB])
        def unpose(Q,wf,wb,wc=None):
            R=[]
            for i,q in enumerate(Q):
                Mx=wf[i]*Mf+wb[i]*Mb+((wc[i]*np.eye(4)) if wc is not None else 0);R.append((np.linalg.inv(Mx)@np.append(q,1))[:3])
            return np.array(R)
        Q=toabs(SP);wb=sm((SP[:,2]-(ZB-0.1))/0.2);wf=1-wb
        Rp=unpose(Q,wf,wb)*[sg,1,1];b0=len(hP)
        hP+=Rp.tolist();hSI+=[[fi,bi,0,0]]*len(Q);hSW+=[[float(a_),float(b_),0,0] for a_,b_ in zip(wf,wb)]
        hI+=[[b0+t[0],b0+t[1],b0+t[2]] if sg>0 else [b0+t[0],b0+t[2],b0+t[1]] for t in SI_]
        if ROOM:
            # 진짜 발을 구두 속으로: 신은 자세에서 구두 밖으로 나온 발 점을 안쪽 면으로 당기고, 그 차이를 기본 자세로 되돌려 footMorph에 적는다
            BNr=np.array(body['n'],float).reshape(-1,3)
            for v in np.where((BP[:,0]*sg>0)&(BP[:,1]<-6.9))[0]:
                Mx=np.zeros((4,4))
                for i_,w_ in zip(BSI[v],BSW[v]):
                    if w_>0:Mx+=w_*(Mf if i_==fi else Mb if i_==bi else np.eye(4))
                q0=BP[v]*[sg,1,1];pq=(Mx@np.append(q0,1))[:3];c_=clampf(tomy(pq))
                if c_ is None:continue
                dlt=np.linalg.inv(Mx[:3,:3])@(toabs(c_)-pq)
                if np.linalg.norm(dlt)<0.003:continue
                FM.extend([int(v)]+[round(float(x_),4) for x_ in dlt*[sg,1,1]]+[round(float(x_),3) for x_ in BNr[v]])
            mo={FM[k_]:np.array(FM[k_+1:k_+4]) for k_ in range(0,len(FM),7)}
            BT=np.array(body['idx']).reshape(-1,3);idx=np.where((BP[:,0]*sg>0)&(BP[:,1]<-5))[0];mp={v:i for i,v in enumerate(idx)};b3=len(D['leg'][0])
            for v in idx:
                Mx=np.zeros((4,4))
                for i_,w_ in zip(BSI[v],BSW[v]):
                    if w_>0:Mx+=w_*(Mf if i_==fi else Mb if i_==bi else np.eye(4))
                D['leg'][0].append(((Mx@np.append((BP[v]+mo.get(int(v),0))*[sg,1,1],1))[:3]*[sg,1,1]).tolist())
            for t in BT:
                if t[0] in mp and t[1] in mp and t[2] in mp:D['leg'][1].append([b3+mp[v] for v in t])
            lift=(mn-yg)/10
            b2=len(D['shoe'][0]);D['shoe'][0]+=(Q*[sg,1,1]).tolist();D['shoe'][1]+=[[b2+v for v in t] for t in SI_.tolist()]
            continue
        # 발등 살: 몸의 발목 아래쪽 삼각형을 숨기고, 그 잘린 가장자리에서 구두 윗단 안쪽까지 잇는다(이음매 없이)
        BT=np.array(body['idx']).reshape(-1,3);Y0=float(os.environ.get('Y0',-7.15))
        low=(BP[:,0]*sg>0)&(BP[:,1]<Y0);hid=low[BT].any(1);hideT.update(np.where(hid)[0].tolist())
        def wts(v):
            d={}
            for i_,w_ in zip(BSI[v],BSW[v]):
                if w_>0:d[int(i_)]=d.get(int(i_),0)+float(w_)
            return d
        def posed(q,d):
            Mx=np.zeros((4,4))
            for i_,w_ in d.items():Mx+=w_*(Mf if i_==fi else Mb if i_==bi else np.eye(4))
            return (Mx@np.append(q,1))[:3]
        def addv(q,d,uv):      # q: 왼발 기준 기본 자세 점
            wf_=d.get(fi,0);fP.append((q*[sg,1,1]).tolist());fUV.append(np.round(uv,4).tolist());fSI.append([ci,fi,0,0]);fSW.append([float(1-wf_),float(wf_),0,0])
            D['sock'][0].append((posed(q,d)*[sg,1,1]).tolist());return len(fP)-1
        # 숨긴 삼각형 가운데 Y0 위쪽 부분은 그대로 베껴 넣고(몸과 틈 없이), 잘린 선이 발등 살의 맨 윗줄이 된다
        vm={};cm={};top=[]
        def kv(v):
            if v not in vm:vm[v]=addv(BP[v]*[sg,1,1],wts(v),BUV[v])
            return vm[v]
        def cv(a_,b_):
            k_=(min(a_,b_),max(a_,b_))
            if k_ not in cm:
                u=(Y0-BP[a_,1])/(BP[b_,1]-BP[a_,1]);wa,wb_=wts(a_),wts(b_);d={kk:wa.get(kk,0)*(1-u)+wb_.get(kk,0)*u for kk in set(wa)|set(wb_)}
                q=(BP[a_]*(1-u)+BP[b_]*u)*[sg,1,1];uv=BUV[a_]*(1-u)+BUV[b_]*u;cm[k_]=addv(q,d,uv);top.append((q,d,uv,cm[k_]))
            return cm[k_]
        for t in BT[hid]:
            ins=[BP[v,1]>=Y0 for v in t]
            if not any(ins):continue
            poly=[]
            for i in range(3):
                a_,b_=t[i],t[(i+1)%3]
                if ins[i]:poly.append(kv(a_))
                if ins[i]!=ins[(i+1)%3]:poly.append(cv(a_,b_))
            for i in range(1,len(poly)-1):
                fI.append([poly[0],poly[i],poly[i+1]]);D['sock'][1].append([poly[0],poly[i],poly[i+1]])
        c0=np.mean([q for q,_,_,_ in top],0);top.sort(key=lambda r_:np.arctan2(r_[0][0]-c0[0],r_[0][2]-c0[2]))
        tp=np.array([posed(q,d) for q,d,_,_ in top]);cen=tp.mean(0);NA=len(top)
        lp=toabs(loop);ang=np.arctan2(lp[:,0]-cen[0],lp[:,2]-cen[2])%(2*np.pi);o=np.argsort(ang);ang=ang[o];lp2=lp[o];x=np.concatenate([ang-2*np.pi,ang,ang+2*np.pi])
        # 아래 줄은 한 가지 살색(줄무늬 방지): 잘린 선 둘레 색의 평균에 가장 가까운 점의 그림 좌표를 쓴다. 맨 윗줄은 같은 자리에 한 번 더 만들어 색이 번지지 않게 한다
        cols=np.array([TEX[int((1-r_[2][1])*(TEX.shape[0]-1)),int(r_[2][0]*(TEX.shape[1]-1))] for r_ in top],float);uvm=top[int(np.argmin(((cols-np.median(cols,0))**2).sum(1)))][2]
        NR=8;rows=[[addv(r_[0],r_[1],uvm) for r_ in top]]
        for i in range(1,NR):
            t=i/(NR-1);e=sm(t);row=[]
            for k in range(NA):
                q0,d,uv,_=top[k];tpk=tp[k]
                g=np.arctan2(tpk[0]-cen[0],tpk[2]-cen[2])%(2*np.pi);bot=np.array([np.interp(g,x,np.tile(lp2[:,j],3)) for j in range(3)])
                bot[[0,2]]=cen[[0,2]]+(bot[[0,2]]-cen[[0,2]])*0.96;bot[1]-=0.07       # 윗단보다 조금 안쪽·아래
                q=np.array([lerp(tpk[0],bot[0],e**1.4),lerp(tpk[1],bot[1],t),lerp(tpk[2],bot[2],e**1.4)])
                wf_=1-(1-d.get(fi,0))*(1-e);r=unpose([q],[wf_],[0.],[1-wf_])[0];row.append(addv(r,{ci:1-wf_,fi:wf_},uvm))
            rows.append(row)
        SKP=np.array(D['sock'][0]);axc=SKP[[v for r_ in rows for v in r_]].mean(0)
        for ra,rb in zip(rows[:-1],rows[1:]):
            for k in range(NA):
                k2=(k+1)%NA
                for t_ in ([ra[k],ra[k2],rb[k2]],[ra[k],rb[k2],rb[k]]):
                    nrm=np.cross(SKP[t_[1]]-SKP[t_[0]],SKP[t_[2]]-SKP[t_[0]]);v=SKP[t_].mean(0)-axc;v[1]=0
                    if nrm@v<0:t_=[t_[0],t_[2],t_[1]]
                    fI.append(t_);D['sock'][1].append(t_)
        b2=len(D['shoe'][0]);D['shoe'][0]+=(Q*[sg,1,1]).tolist();D['shoe'][1]+=[[b2+v for v in t] for t in SI_.tolist()]
        selL=(BP[:,0]*sg>0)&(BP[:,1]<-3.5);idx=np.where(selL)[0];mp={v:i for i,v in enumerate(idx)};b3=len(D['leg'][0])
        D['leg'][0]+=[(posed(BP[v]*[sg,1,1],wts(v))*[sg,1,1]).tolist() for v in idx]
        for ti,t in enumerate(BT):
            if all(v in mp for v in t) and ti not in hideT:D['leg'][1].append([b3+mp[v] for v in t])
        lift=(mn-yg)/10
    hm['pos']=[[round(v,5) for v in q] for q in hP];hm['uv']=[huv]*len(hP);hm['idx']=[int(v) for t in hI for v in t]
    hm['skinIndex']=[int(v) for q in hSI for v in q];hm['skinWeight']=[round(v,4) for q in hSW for v in q];hm['double']=True
    if ROOM:
        O['footMorph']=FM;hm.pop('n',None)
    else:
        # skin 조각에 발등 살 붙이기(예전에 붙인 것은 지우고)
        n0=sk.get('footN');sp=np.array(sk['pos'],float).reshape(-1,3).tolist();suv=np.array(sk['uv'],float).reshape(-1,2).tolist();sidx=list(sk['idx']);ssi=list(sk['skinIndex']);ssw=list(sk['skinWeight'])
        if n0 is not None:sp=sp[:n0[0]];suv=suv[:n0[0]];sidx=sidx[:n0[1]];ssi=ssi[:n0[0]*4];ssw=ssw[:n0[0]*4]
        sk['footN']=[len(sp),len(sidx)];b=len(sp)
        sk['pos']=[[round(v,5) for v in q] for q in sp+fP];sk['uv']=suv+fUV;sk['idx']=sidx+[int(b+v) for t in fI for v in t]
        sk['skinIndex']=ssi+[int(v) for q in fSI for v in q];sk['skinWeight']=ssw+[round(v,4) for q in fSW for v in q]
        if 'col' in sk:sk['col']=list(sk['col'])[:b]+[1]*len(fP)
        if True:
            H0=O.get('hide',[]);base=O.get('hide0');base=H0 if base is None else base;O['hide0']=base     # hide0: 이 도구가 손대기 전 목록
            hs=set(hideT)
            for i in range(0,len(base),2):hs.update(range(base[i],base[i]+base[i+1]))
            hl=sorted(hs);rg=[]
            for t in hl:
                if rg and rg[-1][0]+rg[-1][1]==t:rg[-1][1]+=1
                else:rg.append([t,1])
            O['hide']=[v for r_ in rg for v in r_]
    O['heel']={'foot':FOOT,'toe':FOOT,'lift':round(float(lift),4)}
    json.dump(O,open(out,'w'),separators=(',',':'))
    print('heels 점',len(hP),'발등 살 점',len(fP),'footMorph 점',len(FM)//7,'lift',O['heel']['lift'],'바닥 y',round(float(yg),3))
    if dbg:json.dump({k:[[round(float(x),4) for q in v[0] for x in q],[int(x) for t in v[1] for x in t]] for k,v in D.items()},open(dbg,'w'))
if __name__=='__main__':main()
