# 가슴 쪽 몸 면만 한 번 더 잘게 나눠 둥글게: python3 bust_dense.py <입력.json> <저장.json> [반경 1.25] [둥글기 .75] [횟수 1]
# 꼭지 둘레 반경 안의 모서리마다 가운데 점을 하나 넣고(면 1개 → 최대 4개), 새 점을 양 끝 점의 겉면 기울기에 맞춰 바깥으로 올려 둥근 선 위에 놓음. 원래 점은 그대로(표정·치수 그대로)
# 반경 밖과 맞닿는 면은 2·3개로만 갈라 틈이 없게 함. 점 수가 바뀌므로 kmorph·legs·shoulder를 모두 마친 뒤 맨 끝에 돌릴 것(kmorph는 점 14,517개 몸만 받음)
import sys,json,os,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'));import body_size as B
f,o=sys.argv[1],sys.argv[2];rad=float(sys.argv[3]) if len(sys.argv)>3 else 1.25;al=float(sys.argv[4]) if len(sys.argv)>4 else .75;rep=int(sys.argv[5]) if len(sys.argv)>5 else 1
d=json.load(open(f));m=next(x for x in d['meshes'] if x['name']=='body');NP=[np.array(p,float) for p in B.nipples([(f,'body')])]
P=np.array(m['pos'],float).reshape(-1,3);UV=np.array(m['uv'],float).reshape(-1,2);SI=np.array(m['skinIndex']).reshape(len(P),-1);SW=np.array(m['skinWeight'],float).reshape(len(P),-1);I=np.array(m['idx']).reshape(-1,3);n0=len(I)
for _ in range(rep):
    u,inv=np.unique(np.round(P,4),axis=0,return_inverse=True);inv=inv.ravel()
    fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);Nw=np.zeros((len(u),3))
    for k in range(3):np.add.at(Nw,inv[I[:,k]],fn)
    Nw/=np.linalg.norm(Nw,axis=1,keepdims=True)+1e-12;Nv=Nw[inv]
    r=np.min([np.linalg.norm(P-p,axis=1) for p in NP],axis=0);inn=(r<rad)&(P[:,2]>NP[0][2]-1.4)
    new={};Pn=[];UVn=[];SIn=[];SWn=[]
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in new:
            c=(P[a]+P[b])/2;q=sum(c-np.dot(c-P[x],Nv[x])*Nv[x] for x in(a,b))/2;w={}
            for x in(a,b):
                for bi,bw in zip(SI[x],SW[x]):w[bi]=w.get(bi,0)+bw/2
            t=sorted(w.items(),key=lambda z:-z[1])[:SI.shape[1]];t+=[(0,0.)]*(SI.shape[1]-len(t));s=sum(z[1] for z in t)
            new[k]=len(P)+len(Pn);Pn.append(c+al*(q-c));UVn.append((UV[a]+UV[b])/2);SIn.append([z[0] for z in t]);SWn.append([z[1]/s for z in t])
        return new[k]
    out=[]
    for a,b,c in I.tolist():
        e=[inn[a]&inn[b],inn[b]&inn[c],inn[c]&inn[a]];s=sum(e)
        if s==0:out.append((a,b,c));continue
        v=[a,b,c]
        if s==3:
            x,y,z=mid(a,b),mid(b,c),mid(c,a);out+=[(a,x,z),(x,b,y),(z,y,c),(x,y,z)]
        elif s==1:
            i=e.index(True);p,q,t=v[i],v[(i+1)%3],v[(i+2)%3];x=mid(p,q);out+=[(p,x,t),(x,q,t)]
        else:
            i=e.index(False);p,q,t=v[i],v[(i+1)%3],v[(i+2)%3];x,y=mid(q,t),mid(t,p);out+=[(p,q,x),(p,x,y),(y,x,t)]   # p-q 모서리만 안 나눔
    P=np.vstack([P,Pn]);UV=np.vstack([UV,UVn]);SI=np.vstack([SI,SIn]);SW=np.vstack([SW,SWn]);I=np.array(out)
L=isinstance(m['pos'][0],list)
m['pos']=np.round(P,5).tolist() if L else np.round(P,5).ravel().tolist();m['uv']=np.round(UV,5).tolist() if isinstance(m['uv'][0],list) else np.round(UV,5).ravel().tolist()
m['idx']=I.ravel().tolist();m['skinIndex']=SI.astype(int).ravel().tolist();m['skinWeight']=np.round(SW,4).ravel().tolist();m.pop('nrm',None);m.pop('n',None)
json.dump(d,open(o,'w'));print(o,'점',len(P),'면',n0,'→',len(I))
