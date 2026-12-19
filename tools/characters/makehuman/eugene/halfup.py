# 반묶음 매듭(2026-12-18 사용자 "반묶음"): 긴 생머리 위 뒤통수에 작은 묶음(타원 덩이 + 고무줄)을 머리뼈에 붙임
# python3 -I halfup.py <모델.json> <폴더> <R,G,B>
import sys,json,numpy as np
from PIL import Image
MJ,OD,C=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')]
d=json.load(open(MJ));ms={m['name']:m for m in d['meshes']};bn=[b['name'] for b in d['bones']];HI=bn.index('head')
H=np.array(ms['hair']['pos']).reshape(-1,3);E=np.array(ms['eyes']['pos']).reshape(-1,3);ey=E[:,1].mean()
top=H[:,1].max();hu=top-ey
cy=ey+.55*hu;band=H[np.abs(H[:,1]-cy)<.08*hu];zb=band[:,2].min()
def ell(c,r,nu=18,nv=12,v0=0):
    P=[];UV=[];I=[]
    for i in range(nv+1):
        t=np.pi*i/nv
        for j in range(nu+1):
            p=2*np.pi*j/nu;P.append([c[0]+r[0]*np.sin(t)*np.cos(p),c[1]+r[1]*np.cos(t),c[2]+r[2]*np.sin(t)*np.sin(p)]);UV.append([j/nu,v0+(1-i/nv)*.5])
    for i in range(nv):
        for j in range(nu):
            a=v0*0+len(UV)*0;k=i*(nu+1)+j;I+=[k,k+nu+1,k+1,k+1,k+nu+1,k+nu+2]
    return P,UV,I
P1,U1,I1=ell([0,cy,zb-.1*hu],[.17*hu,.15*hu,.14*hu])
P2,U2,I2=ell([0,cy,zb+.02*hu],[.09*hu,.09*hu,.05*hu],v0=.5)
P=P1+P2;U=U1+U2;I=I1+[i+len(P1) for i in I2]
N=128;yy,xx=np.mgrid[0:N,0:N];st=.75+.35*np.sin(xx*.9+np.sin(yy*.2)*2)
img=np.zeros((N,N,3));img[:N//2]=np.array(C)*st[:N//2,...,None]*1.1;img[N//2:]=np.array([230,170,180])   # 아래 절반: 고무줄(연분홍)
Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(OD+'/knot.png')
d['meshes'].append(dict(name='knot',pos=np.round(P,5).tolist(),uv=U,idx=I,tex='knot.png',alpha=False,order=0,skinIndex=[HI,0,0,0]*len(P),skinWeight=[1,0,0,0]*len(P)))
json.dump(d,open(MJ,'w'),separators=(',',':'));print('묶음 더함',len(P))
