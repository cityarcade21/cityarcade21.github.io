/* 댄스경연대회 전용 옷 처리(clothfix.js는 Room1009에서 도구로 옮겨 오는 파일이라 여기에 따로 둠). 옷 속 살 파일은 tools/dance_under_skin.py */
(function(){
/* 따로 떨어진 소매가 있는 옷(오프숄더 니트, 2026-12-13 어려운 일 20): 팔을 머리 뒤로 들면 소매 윗단이 톱니처럼 찢기고 몸판 옆이 뾰족하게 끌려 올라감.
   게임용 케이 몸에는 윗몸 살이 없어(옷에 딸린 skin 조각이 대신함) kayClothW가 팔 살을 따라가므로 이 옷에는 쓰지 않고 원래 무게에서 고침.
   소매: 팔 축을 따라 같은 높이의 점은 같은 무게(고리 평균) → 윗단 고리가 통째로 움직여 곧은 단이 됨 / 몸판: 팔·쇄골 무게를 윗가슴으로 옮김 → 튜브톱처럼 윗단이 제자리 */
function sleeveFix(M,O){const nm=M.bones.map(b=>b.name),bi=n=>nm.indexOf(n),nb=nm.length;let did=0;
 for(const m of O.meshes){if(/^(skin|heels)$/.test(m.name)||!m.skinIndex)continue;const P=m.pos,n=P.length,SI=m.skinIndex,SW=m.skinWeight,km={},g=new Int32Array(n);let G=0;
  for(let i=0;i<n;i++){const k=Math.round(P[i][0]*1e4)+','+Math.round(P[i][1]*1e4)+','+Math.round(P[i][2]*1e4);g[i]=k in km?km[k]:(km[k]=G++)}
  const par=Int32Array.from({length:G},(_,i)=>i),f=x=>{while(par[x]!==x)x=par[x]=par[par[x]];return x},I=m.idx;for(let t=0;t<I.length;t+=3){par[f(g[I[t]])]=f(g[I[t+1]]);par[f(g[I[t+1]])]=f(g[I[t+2]])}
  const cs={};for(let i=0;i<n;i++)(cs[f(g[i])]=cs[f(g[i])]||[]).push(i);const L=Object.values(cs);if(L.length<2)continue;
  const sum=(vs,set)=>{let a=0,t=0;for(const i of vs)for(let j=0;j<4;j++){const w=SW[i*4+j];t+=w;if(set.includes(SI[i*4+j]))a+=w}return a/Math.max(t,1e-9)};
  const put=(i,acc)=>{const top=Object.entries(acc).sort((x,y)=>y[1]-x[1]).slice(0,4),t=top.reduce((a,x)=>a+x[1],0);for(let k=0;k<4;k++){SI[i*4+k]=top[k]?+top[k][0]:0;SW[i*4+k]=top[k]?top[k][1]/t:0}};
  const sides=['l','r'].map(s=>({s,arm:['upperarm_','lowerarm_','hand_'].map(x=>bi(x+s)),up:[bi('upperarm_'+s),bi('clavicle_'+s)]})),slv=[];
  for(const vs of L)for(const sd of sides)if(sum(vs,sd.arm)>.7)slv.push([vs,sd]);if(!slv.length)continue;did++;
  for(const [vs,sd] of slv){const A=M.bones[sd.arm[0]].head,B=M.bones[sd.arm[1]].head,ax=[B[0]-A[0],B[1]-A[1],B[2]-A[2]],Ln=Math.hypot(...ax),NB=14,T0=1.15,bw=T0/NB,W=new Float64Array((NB+1)*nb),C=new Float64Array(NB+1);
   const tt=i=>((P[i][0]-A[0])*ax[0]+(P[i][1]-A[1])*ax[1]+(P[i][2]-A[2])*ax[2])/(Ln*Ln);
   for(const i of vs){const x=Math.min(NB,Math.max(0,tt(i)/bw)),k=Math.min(NB-1,Math.floor(x)),fr=x-k;for(const [kk,ww] of [[k,1-fr],[k+1,fr]]){C[kk]+=ww;for(let j=0;j<4;j++)W[kk*nb+SI[i*4+j]]+=SW[i*4+j]*ww}}
   for(const i of vs){const t=tt(i);if(t>=T0)continue;const x=Math.max(0,t/bw),k=Math.min(NB-1,Math.floor(x)),fr=Math.min(1,x-k),acc={};
    for(const [kk,ww] of [[k,1-fr],[k+1,fr]])if(C[kk]>0)for(let b=0;b<nb;b++){const v=W[kk*nb+b]/C[kk]*ww;if(v>1e-4)acc[b]=(acc[b]||0)+v}
    put(i,acc)}
   let t0=1e9,rm=0;for(const i of vs){const t=tt(i);t0=Math.min(t0,t);if(t<.8)rm=Math.max(rm,Math.hypot(P[i][0]-A[0]-t*ax[0],P[i][1]-A[1]-t*ax[1],P[i][2]-A[2]-t*ax[2]))}
   slv[slv.findIndex(x=>x[0]===vs)].push(A,ax,Ln,W,C,bw,NB,t0,rm)}
  const sv=new Set(slv.flatMap(x=>x[0])),s3=bi('spine_03'),mv=sides.flatMap(sd=>sd.up),sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
  for(let i=0;i<n;i++){if(sv.has(i))continue;const acc={};let ch=0;for(let j=0;j<4;j++){const w=SW[i*4+j];if(!(w>0))continue;let b=SI[i*4+j];if(mv.includes(b)){b=s3;ch=1}acc[b]=(acc[b]||0)+w}if(ch)put(i,acc)}
  // 옷에 딸린 살 조각(skin): 소매 속 살은 소매와 같은 고리 무게(소매를 뚫고 나오지 않게), 몸판 윗단 아래 살은 팔 무게를 빼 제자리(살 조각 밑단이 끌려 올라가 구멍이 나지 않게)
  const NA=48,ye=new Float64Array(NA).fill(-1e9),re=new Float64Array(NA);let zc=0,cn=0,ty=-1e9;for(let i=0;i<n;i++)if(!sv.has(i))ty=Math.max(ty,P[i][1]);
  for(let i=0;i<n;i++)if(!sv.has(i)&&P[i][1]>ty-.6){zc+=P[i][2];cn++}zc/=Math.max(cn,1);const ab=p=>((Math.atan2(p[2]-zc,p[0])/(2*Math.PI)+1.5)%1*NA)|0;
  for(let i=0;i<n;i++)if(!sv.has(i)){const k=ab(P[i]);if(P[i][1]>ye[k]){ye[k]=P[i][1];re[k]=Math.hypot(P[i][0],P[i][2]-zc)}}
  for(let r=0;r<NA;r++)for(let k=0;k<NA;k++)if(ye[k]<-1e8){const q=ye[(k+1)%NA]>-1e8?(k+1)%NA:(k+NA-1)%NA;if(ye[q]>-1e8){ye[k]=ye[q];re[k]=re[q]}}
  for(const sk of O.meshes){if(sk.name!=='skin')continue;const Q=sk.pos,KI=sk.skinIndex,KW=sk.skinWeight;
   const putK=(i,acc)=>{const top=Object.entries(acc).sort((x,y)=>y[1]-x[1]).slice(0,4),t=top.reduce((a,x)=>a+x[1],0);for(let k=0;k<4;k++){KI[i*4+k]=top[k]?+top[k][0]:0;KW[i*4+k]=top[k]?top[k][1]/t:0}};
   for(let i=0;i<Q.length;i++){const own={};let done=0;for(let j=0;j<4;j++)if(KW[i*4+j]>0)own[KI[i*4+j]]=(own[KI[i*4+j]]||0)+KW[i*4+j];
    for(const [vs,sd,A,ax,Ln,W,C,bw,NB,t0,rm] of slv){const q=[Q[i][0]-A[0],Q[i][1]-A[1],Q[i][2]-A[2]],t=(q[0]*ax[0]+q[1]*ax[1]+q[2]*ax[2])/(Ln*Ln);if(t<t0-.2||t>1.05)continue;
     const rr=Math.hypot(q[0]-t*ax[0],q[1]-t*ax[1],q[2]-t*ax[2]);if(rr>rm*1.1)continue;let as=0;for(const b of sd.arm)as+=own[b]||0;
     const bl=sm((t-(t0-.2))/.2)*sm((as-.2)/.3);if(bl<=0)continue;if(t>t0){const sh=1-.18*sm((t-t0)/.06);for(let c=0;c<3;c++)Q[i][c]=A[c]+t*ax[c]+(q[c]-t*ax[c])*sh}   /* 소매 속 살은 조금 가늘게 */
     const x=Math.min(NB,Math.max(0,t/bw)),k=Math.min(NB-1,Math.floor(x)),fr=x-k,acc={};for(const b in own)acc[b]=own[b]*(1-bl);
     for(const [kk,ww] of [[k,1-fr],[k+1,fr]])if(C[kk]>0)for(let b=0;b<nb;b++){const v=W[kk*nb+b]/C[kk]*ww*bl;if(v>1e-4)acc[b]=(acc[b]||0)+v}
     putK(i,acc);done=1;break}
    if(done)continue;const k=ab(Q[i]);{let as=0;for(const sd of sides)for(const b of sd.arm)as+=own[b]||0;if(as>.5||Math.abs(Q[i][0])>re[k]+.6)continue}const f=sm((ye[k]-Q[i][1])/.3);if(f<=0)continue;{const g=1-.1*sm((ye[k]-Q[i][1]-.08)/.3);Q[i][0]*=g;Q[i][2]=zc+(Q[i][2]-zc)*g}   /* 몸판 속 살은 조금 안쪽으로(몸판을 뚫지 않게) */
    const acc={};let ch=0;for(const b in own){if(mv.includes(+b)){acc[s3]=(acc[s3]||0)+own[b]*f;acc[b]=(acc[b]||0)+own[b]*(1-f);ch=1}else acc[b]=(acc[b]||0)+own[b]}if(ch)putK(i,acc)}}}
 return did}
window.SleeveFix=sleeveFix;
/* 소매가 몸판과 한 조각인 옷(후드티·목폴라·군복·롱드레스·승무원 유니폼, 2026-12-13 세리나비키니3): 팔을 들면 어깨·겨드랑이 둘레가 톱니처럼 찢김.
   원인은 이웃한 옷 점끼리 팔·몸통 무게가 들쭉날쭉한 것 → 어깨 관절에서 R 안쪽 점의 무게를 옷 면을 따라 이웃 평균으로 여러 번 폄(관절에 가까울수록 많이) */
function sleeveSmooth(M,O,IT,R,opt){IT=IT||8;R=R||1.4;opt=opt||{};const nm=M.bones.map(b=>b.name),A=['l','r'].map(s=>M.bones[nm.indexOf('upperarm_'+s)].head),E=['l','r'].map(s=>M.bones[nm.indexOf('lowerarm_'+s)].head),TM=opt.tm||9,
  tf=p=>{let f=1;for(let s=0;s<2;s++){const a=A[s],e=E[s],ax=[e[0]-a[0],e[1]-a[1],e[2]-a[2]],t=((p[0]-a[0])*ax[0]+(p[1]-a[1])*ax[1]+(p[2]-a[2])*ax[2])/(ax[0]*ax[0]+ax[1]*ax[1]+ax[2]*ax[2]);if(p[0]*a[0]>0){const x=Math.min(1,Math.max(0,(TM-t)/.15));f=x*x*(3-2*x)}}return f};   /* tm: 팔 축을 따라 이 자리(0 어깨~1 팔꿈치)보다 먼 소매 끝은 그대로 둠(짧은 소매 끝이 팔에서 뜨지 않게) */
 for(const m of O.meshes){if(/^(skin|heels)$/.test(m.name)||!m.skinIndex)continue;const P=m.pos,n=P.length,SI=m.skinIndex,SW=m.skinWeight,km={},g=new Int32Array(n);let G=0;
  for(let i=0;i<n;i++){const k=Math.round(P[i][0]*500)+','+Math.round(P[i][1]*500)+','+Math.round(P[i][2]*500);g[i]=k in km?km[k]:(km[k]=G++)}
  const f=new Float32Array(G),rep=new Int32Array(G).fill(-1);for(let i=0;i<n;i++){if(rep[g[i]]<0)rep[g[i]]=i;let d=1e9;for(const a of A)d=Math.min(d,Math.hypot(P[i][0]-a[0],P[i][1]-a[1],P[i][2]-a[2]));const x=Math.min(1,Math.max(0,(R-d)/(R*.4)));f[g[i]]=x*x*(3-2*x)*tf(P[i])}
  const nb=Array.from({length:G},()=>new Set()),I=m.idx;for(let t=0;t<I.length;t+=3)for(let k=0;k<3;k++){const a=g[I[t+k]],b=g[I[t+(k+1)%3]];if(a!==b&&(f[a]>0||f[b]>0)){nb[a].add(b);nb[b].add(a)}}
  let W=Array.from({length:G},(_,q)=>{const o={},i=rep[q];for(let j=0;j<4;j++)if(SW[i*4+j]>0)o[SI[i*4+j]]=(o[SI[i*4+j]]||0)+SW[i*4+j];return o});
  for(let it=0;it<IT;it++){const N=W.slice();for(let q=0;q<G;q++){if(!(f[q]>0)||!nb[q].size)continue;const o={},c=f[q]*.6/nb[q].size;for(const b in W[q])o[b]=W[q][b]*(1-f[q]*.6);for(const r of nb[q])for(const b in W[r])o[b]=(o[b]||0)+W[r][b]*c;N[q]=o}W=N}
  for(let i=0;i<n;i++){const q=g[i];if(!(f[q]>0))continue;const top=Object.entries(W[q]).sort((x,y)=>y[1]-x[1]).slice(0,4),t=top.reduce((a,x)=>a+x[1],0);for(let k=0;k<4;k++){SI[i*4+k]=top[k]?+top[k][0]:0;SW[i*4+k]=top[k]?top[k][1]/t:0}}
  // 옷 속 살(skin 조각): 관절 둘레에서는 가장 가까운 옷 점의 편 무게를 섞어 받음(옷과 같이 움직여 옷을 뚫고 나오지 않게). 옷에서 0.5보다 먼 맨살은 그대로
  for(const sk of O.meshes.concat(opt.body?M.meshes.filter(x=>x.name==='body'):[])){if(sk.name!=='skin'&&sk.name!=='body')continue;const Q=sk.pos,KI=sk.skinIndex,KW=sk.skinWeight,cl=[];for(let q=0;q<G;q++)if(f[q]>0)cl.push(q);
   for(let i=0;i<Q.length;i++){let d=1e9;for(const a of A)d=Math.min(d,Math.hypot(Q[i][0]-a[0],Q[i][1]-a[1],Q[i][2]-a[2]));const x=Math.min(1,Math.max(0,(R-d)/(R*.4)))*tf(Q[i]);if(!(x>0))continue;
    let bq=-1,bd=.5*.5;for(const q of cl){const r=rep[q],e=(P[r][0]-Q[i][0])**2+(P[r][1]-Q[i][1])**2+(P[r][2]-Q[i][2])**2;if(e<bd){bd=e;bq=q}}if(bq<0)continue;
    const fb=x*x*(3-2*x),o={};for(let j=0;j<4;j++)if(KW[i*4+j]>0)o[KI[i*4+j]]=(o[KI[i*4+j]]||0)+KW[i*4+j]*(1-fb);for(const b in W[bq])o[b]=(o[b]||0)+W[bq][b]*fb;
    const top=Object.entries(o).sort((x,y)=>y[1]-x[1]).slice(0,4),t=top.reduce((a,x)=>a+x[1],0);for(let k=0;k<4;k++){KI[i*4+k]=top[k]?+top[k][0]:0;KW[i*4+k]=top[k]?top[k][1]/t:0}}}}}
window.SleeveSmooth=sleeveSmooth;
/* 목깃(목폴라·롱드레스, 2026-12-13 세리나비키니4): 팔을 들면 목 옆 살이 깃을 뚫고 세로로 비침. 깃 점은 옷 원래 무게, 목 살은 몸 무게라 따로 움직이는 것이 원인
   → 높이 y0 위의 옷 점은 가까운 몸 점 6개의 무게를 받음(y0~y1 사이는 섞음) */
function collarFollow(M,O,y0,y1,xm){const body=M.meshes.find(m=>m.name==='body');if(!body)return;const BP=body.pos,BI=body.skinIndex,BW=body.skinWeight,ci=[];xm=xm||1.6;for(let j=0;j<BP.length;j++)if(BP[j][1]>y0-.6&&Math.abs(BP[j][0])<xm+.6)ci.push(j);
 for(const m of O.meshes){if(/^(skin|heels)$/.test(m.name)||!m.skinIndex)continue;const P=m.pos,SI=m.skinIndex,SW=m.skinWeight;
  for(let i=0;i<P.length;i++){const q=P[i];if(q[1]<=y0||Math.abs(q[0])>xm)continue;const x=Math.min(1,(q[1]-y0)/(y1-y0)),xx=Math.min(1,(xm-Math.abs(q[0]))/.3),k=x*x*(3-2*x)*xx,nb=[];
   for(const j of ci){const a=BP[j],dd=(a[0]-q[0])**2+(a[1]-q[1])**2+(a[2]-q[2])**2;if(nb.length<6||dd<nb[5][0]){nb.push([dd,j]);nb.sort((u,v)=>u[0]-v[0]);if(nb.length>6)nb.pop()}}
   if(!nb.length)continue;const acc={};let ws=0;for(const [dd,j] of nb)ws+=1/(Math.sqrt(dd)+.02);for(const [dd,j] of nb){const w=1/(Math.sqrt(dd)+.02)/ws*k;for(let c=0;c<4;c++){const v=BW[j*4+c]*w;if(v>0)acc[BI[j*4+c]]=(acc[BI[j*4+c]]||0)+v}}
   for(let c=0;c<4;c++){const v=SW[i*4+c]*(1-k);if(v>0)acc[SI[i*4+c]]=(acc[SI[i*4+c]]||0)+v}
   const top=Object.entries(acc).sort((u,v)=>v[1]-u[1]).slice(0,4),t=top.reduce((a,u)=>a+u[1],0);for(let c=0;c<4;c++){SI[i*4+c]=top[c]?+top[c][0]:0;SW[i*4+c]=top[c]?top[c][1]/t:0}}}}
window.CollarFollow=collarFollow;
/* 목깃 속 목 살 숨기기: 게임 몸(body)의 목 삼각형이 깃 속에 그대로 있어 팔을 들면 깃을 뚫고 비침 → 깃 윗단(목 둘레 48칸마다 가장 높은 옷 점)보다 mg 넘게 아래에 있는 목 삼각형은 안 그림 */
function neckHide(M,O,body,idx,mg){const nk=M.bones.find(b=>b.name==='neck_01').head,NA=48,ye=new Float64Array(NA).fill(-1e9),ab=p=>((Math.atan2(p[2]-nk[2],p[0])/(2*Math.PI)+1.5)%1*NA)|0,RX=1.5,Y0=nk[1]-1;mg=mg==null?.12:mg;
 for(const m of O.meshes){if(/^(skin|heels|necklace)$/.test(m.name))continue;for(const p of m.pos)if(p[1]>Y0&&Math.hypot(p[0],p[2]-nk[2])<RX){const k=ab(p);if(p[1]>ye[k])ye[k]=p[1]}}
 for(let r=0;r<NA;r++)for(let k=0;k<NA;k++)if(ye[k]<-1e8){const q=ye[(k+1)%NA]>-1e8?(k+1)%NA:(k+NA-1)%NA;if(ye[q]>-1e8)ye[k]=ye[q]}
 const P=body.pos,ok=v=>{const p=P[v];return p[1]>Y0&&Math.hypot(p[0],p[2]-nk[2])<RX&&p[1]<ye[ab(p)]-mg},out=[];
 for(let t=0;t<idx.length;t+=3){const a=idx[t],b=idx[t+1],c=idx[t+2];if(!(ok(a)&&ok(b)&&ok(c)))out.push(a,b,c)}
 for(let v=0;v<P.length;v++)if(ok(v)){const p=P[v],x=Math.min(1,(ye[ab(p)]-mg-p[1])/.2),g=1-(window.NKS||.18)*x*x*(3-2*x);p[0]*=g;p[2]=nk[2]+(p[2]-nk[2])*g}   /* 길쭉한 목 삼각형은 깃 위아래에 걸쳐 있어 못 숨김 → 깃 속 점을 목 안쪽으로 조금 당김 */
 return out}
window.NeckHide=neckHide;

})();
