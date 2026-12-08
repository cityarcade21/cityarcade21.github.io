# 하이힐(펌프스) 모양 만들기 — 신은 자세(뒤꿈치 올림) 좌표. 바닥 y=0, 뒤꿈치 뒤 z=0, 앞 +z
import json,sys,numpy as np
def sm(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def lerp(a,b,u):return a+(b-a)*u
ZB=1.25
def make(c):
    zt=ZB+0.62+c['ext'];H=0.93;M=40
    def ys(z):
        u=min(z/ZB,1);y=H*(0.3*(1-u)+0.7*(2*u**3-3*u*u+1))
        return y+(0.03*((z-ZB)/(zt-ZB))**2 if z>ZB else 0)
    def w(z):
        if z<0.3:return 0.02+0.31*np.sqrt(1-(1-z/0.3)**2)
        if z<0.75:return lerp(0.33,0.31,sm((z-0.3)/0.45))
        if z<ZB+0.05:return lerp(0.31,0.45,sm((z-0.75)/(ZB+0.05-0.75)))
        u=(z-ZB-0.05)/(zt-ZB-0.05);return 0.45*max(1-u**c['p'],0)**c['q']+0.012
    def a(z):
        if z<0.45:return 0.5
        if z<ZB:return lerp(0.5,c['ab'],sm((z-0.45)/(ZB-0.45))**0.6)
        return lerp(c['ab'],0.035,sm((z-ZB)/(zt-ZB)))
    def th(z):
        if z<0.6:return np.radians(lerp(78,c['cut'],sm(z/0.6)))
        if z>=c['zth']:return 0.
        return np.radians(c['cut'])*np.sqrt(1-((z-0.6)/(c['zth']-0.6))**2)
    def pt(z,t,off=0.,full=False):
        o=0 if full else th(z);ang=o+t*(2*np.pi-2*o);s,cc=np.sin(ang),np.cos(ang)
        W=w(z)-off;A=a(z)-off;e=2/2.3 if cc>0 else 2/3.4
        tx=0.07*sm((z-ZB)/(zt-ZB))**1.5 if z>ZB else 0     # 발끝은 엄지 쪽으로 살짝
        return [W*np.sign(s)*abs(s)**(2/2.4)-tx, ys(z)+A+A*np.sign(cc)*abs(cc)**e, z]
    def loft(zs,off=0.,full=False):
        P=[];I=[]
        for z in zs:
            for j in range(M):P.append(pt(z,j/(M-1),off,full))
        for i in range(len(zs)-1):
            for j in range(M-1):
                p=i*M+j;I+= [p,p+M,p+M+1,p,p+M+1,p+1]
        return P,I
    zs=list(np.linspace(0.004,0.3,9))+list(np.linspace(0.36,0.6,5))+list(0.6+(c['zth']-0.6)*np.sin(np.linspace(0.1,1,14)*np.pi/2))+list(c['zth']+(zt-0.004-c['zth'])*np.sin(np.linspace(0.08,1,16)*np.pi/2))
    shoe=loft(zs)
    fz=list(np.linspace(0.03,ZB+0.25,26));foot=loft(fz,0.018,True)
    # 굽
    hp=[];hi=[];n=16;K=14;zc=0.19;yt=ys(zc)+0.05
    for k in range(K+1):
        t=k/K;r=c['rt']+(c['r0']-c['rt'])*(1-t)**c['he'];y=yt*(1-t);zz=zc-0.035*t+ (c['r0']-r)*-0.45
        for j in range(n):
            g=j/n*2*np.pi;hp.append([r*1.15*np.cos(g),y,zz+r*np.sin(g)])
    for k in range(K):
        for j in range(n):
            p=k*n+j;q=k*n+(j+1)%n;hi+=[p,p+n,q+n,p,q+n,q]
    hp.append([0,0,zc-0.035+(c['r0']-c['rt'])*-0.45]);
    for j in range(n):hi+=[K*n+j,len(hp)-1,K*n+(j+1)%n]
    # 다리(발목 위)
    lp=[];li=[];az,ay=0.74,1.2
    for k in range(9):
        t=k/8;y=lerp(ys(0.6)+0.25,3.2,t);r=lerp(0.27,0.42,t**1.2);zz=0.6+0.12*t
        for j in range(n):
            g=j/n*2*np.pi;lp.append([r*0.92*np.cos(g),y,zz+r*1.05*np.sin(g)])
    for k in range(8):
        for j in range(n):
            p=k*n+j;q=k*n+(j+1)%n;li+=[p,p+n,q+n,p,q+n,q]
    R=lambda P:[round(float(v),4) for q in P for v in q]
    return {'shoe':[R(shoe[0]),shoe[1]],'foot':[R(foot[0]),foot[1]],'heel':[R(hp),hi],'leg':[R(lp),li],'zt':zt}
C=[dict(ext=0.22,p=1.6,q=0.75,ab=0.21,cut=100,zth=1.02,r0=0.2,rt=0.045,he=3),      # 1 아몬드 코
   dict(ext=0.42,p=1.2,q=0.95,ab=0.2,cut=110,zth=1.08,r0=0.19,rt=0.038,he=3.4),    # 2 뾰족 코·낮은 옆선
   dict(ext=0.08,p=2.2,q=0.62,ab=0.23,cut=92,zth=0.96,r0=0.21,rt=0.05,he=2.8),      # 3 둥근 코·높은 옆선
   dict(ext=0.22,p=1.6,q=0.75,ab=0.21,cut=100,zth=1.02,r0=0.24,rt=0.13,he=1.6)]    # 4 아몬드 코·굵은 굽
if __name__=='__main__':json.dump([make(c) for c in C],open(sys.argv[1],'w'))
