/* 옷 깨짐 처리(2026-12-13 사용자 "옷깨짐 패치 및 개선"): Room1009에서 팔을 머리 뒤로 들 때 쓰는 것을 그대로 옮김(python3 tools/dance_sync_clothfix.py로 다시 옮김).
   bessSmooth(모델): 어깨·겨드랑이 둘레 몸 무게를 펴서 날카로운 주름·찢김을 줄임(베스는 옷도) / kayClothW(편 몸, 옷 메시): 옷 점이 가까운 몸 점 8개의 편 무게를 받음 / bessArmFill(모델): 드레스 소매 밑 위팔 구멍 메움 */
(function(){
function kayClothW(BW,m){if(!m.skinIndex)return;const P=BW.P,mk=BW.mk,ci=[];let mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];for(let j=0;j<P.length;j++)if(mk[j]>0){ci.push(j);for(let c=0;c<3;c++){mn[c]=Math.min(mn[c],P[j][c]);mx[c]=Math.max(mx[c],P[j][c])}}
 const R=.4;for(let j=0;j<P.length;j++)if(!(mk[j]>0)){const q=P[j];if(q[0]>mn[0]-R&&q[0]<mx[0]+R&&q[1]>mn[1]-R&&q[1]<mx[1]+R&&q[2]>mn[2]-R&&q[2]<mx[2]+R)ci.push(j)}
 for(let i=0;i<m.pos.length;i++){const q=m.pos[i];if(!(q[0]>mn[0]-R&&q[0]<mx[0]+R&&q[1]>mn[1]-R&&q[1]<mx[1]+R&&q[2]>mn[2]-R&&q[2]<mx[2]+R))continue;const nb=[];
  for(const j of ci){const a=P[j],dd=(a[0]-q[0])**2+(a[1]-q[1])**2+(a[2]-q[2])**2;if(nb.length<8||dd<nb[7][0]){nb.push([dd,j]);nb.sort((x,y)=>x[0]-y[0]);if(nb.length>8)nb.pop()}}
  if(!nb.length||nb[0][0]>R*R)continue;let km=0,ws=0;const acc={};for(const [dd,j] of nb){const w=1/(Math.sqrt(dd)+.02);ws+=w;km+=mk[j]*w;for(let k=0;k<4;k++){const b=BW.SI[j*4+k],v=BW.SW[j*4+k]*w;if(v>0)acc[b]=(acc[b]||0)+v}}
  km/=ws;if(km<.01)continue;for(const b in acc)acc[b]*=km/ws;for(let k=0;k<4;k++){const b=m.skinIndex[i*4+k],v=m.skinWeight[i*4+k]*(1-km);if(v>0)acc[b]=(acc[b]||0)+v}   /* 몸 무게(km만큼) + 옷 원래 무게(나머지) */
  const top=Object.entries(acc).sort((x,y)=>y[1]-x[1]).slice(0,4),t=top.reduce((a,x)=>a+x[1],0);for(let k=0;k<4;k++){m.skinIndex[i*4+k]=top[k]?+top[k][0]:0;m.skinWeight[i*4+k]=top[k]?top[k][1]/t:0}}}
function bessSmooth(d,N=60,Kk=.6,R=4){const nm=d.bones.map(b=>b.name),bi={};nm.forEach((n,i)=>bi[n]=i);const SET=['spine_02','spine_03','clavicle_l','clavicle_r','upperarm_l','upperarm_r'].filter(n=>n in bi).map(n=>bi[n]),ARM=['upperarm_l','upperarm_r','clavicle_l','clavicle_r'].filter(n=>n in bi).map(n=>bi[n]),S=SET.length;
 for(const m of d.meshes)if(/^(jacket|gown|piping|longtee|sshirt)$/.test(m.name))m.wA=[m.skinIndex.slice(),m.skinWeight.slice()];   // 옷 원래 무게(엉덩이춤용, 2026-12-13 댄스2: 옷 펴기는 웨이브 춤에서만 씀 — 엉덩이춤에서는 셔츠가 구겨졌음)
 const MW=d._MW={};for(const m of d.meshes){if(!/^(body|jacket|gown|piping|longtee)$/.test(m.name))continue;const P=m.pos,n=P.length,SI=m.skinIndex,SW=m.skinWeight,km={},grp=new Int32Array(n);let G=0;
  for(let i=0;i<n;i++){const k=Math.round(P[i][0]*1e4)+','+Math.round(P[i][1]*1e4)+','+Math.round(P[i][2]*1e4);grp[i]=k in km?km[k]:(km[k]=G++)}
  const nb=nm.length,Wg=new Float64Array(G*nb),cnt=new Float64Array(G);
  for(let i=0;i<n;i++){cnt[grp[i]]++;for(let j=0;j<4;j++)Wg[grp[i]*nb+SI[i*4+j]]+=SW[i*4+j]}for(let g=0;g<G;g++)for(let b=0;b<nb;b++)Wg[g*nb+b]/=cnt[g];
  const es=new Set(),I=m.idx;for(let f=0;f<I.length;f+=3){const t=[grp[I[f]],grp[I[f+1]],grp[I[f+2]]];for(let e=0;e<3;e++){const a=t[e],b=t[(e+1)%3];if(a!=b){es.add(a*G+b);es.add(b*G+a)}}}
  const EA=[],EB=[];for(const e of es){EA.push(Math.floor(e/G));EB.push(e%G)}const deg=new Float64Array(G);for(const a of EA)deg[a]++;
  let mask=new Float64Array(G);for(let g=0;g<G;g++){let s=0;for(const b of ARM)s+=Wg[g*nb+b];mask[g]=s>.02&&s<.98?1:0}
  for(let r=0;r<R;r++){const q=new Float64Array(G);for(let e=0;e<EA.length;e++)q[EA[e]]=Math.max(q[EA[e]],mask[EB[e]]);for(let g=0;g<G;g++)mask[g]=Math.max(mask[g],q[g]*.7)}
  let sub=new Float64Array(G*S),tot=new Float64Array(G);for(let g=0;g<G;g++)for(let j=0;j<S;j++){sub[g*S+j]=Wg[g*nb+SET[j]];tot[g]+=sub[g*S+j]}
  for(let it=0;it<N;it++){const acc=new Float64Array(G*S);for(let e=0;e<EA.length;e++){const a=EA[e]*S,b=EB[e]*S;for(let j=0;j<S;j++)acc[a+j]+=sub[b+j]}
   for(let g=0;g<G;g++){const k=Kk*mask[g];if(!k)continue;const dg=Math.max(deg[g],1);let s=0;for(let j=0;j<S;j++){const v=sub[g*S+j];sub[g*S+j]=v+k*(acc[g*S+j]/dg-v);s+=sub[g*S+j]}const f=tot[g]/Math.max(s,1e-9);for(let j=0;j<S;j++)sub[g*S+j]*=f}}
  for(let g=0;g<G;g++)for(let j=0;j<S;j++)Wg[g*nb+SET[j]]=sub[g*S+j];
  for(let i=0;i<n;i++){const o=grp[i]*nb,ix=[];for(let b=0;b<nb;b++)if(Wg[o+b]>0)ix.push(b);ix.sort((x,y)=>Wg[o+y]-Wg[o+x]);let t=0;for(let j=0;j<4;j++)t+=ix[j]!=null?Wg[o+ix[j]]:0;
   for(let j=0;j<4;j++){SI[i*4+j]=ix[j]??0;SW[i*4+j]=ix[j]!=null?Wg[o+ix[j]]/Math.max(t,1e-9):0}}
  MW[m.name]={P,SI,SW,mk:Array.from(grp,g=>mask[g])}}
 // 셔츠(2026-12-13 댄스1, 안어색 수정): 셔츠 점마다 가까운 재킷 점 8개의 편 무게를 거리로 섞어 받음 → 셔츠가 재킷 깃과 함께 움직여 V자 사이가 구겨지거나 겨드랑이로 뚫고 나오지 않음
 //  (따로 펴면 가슴을 뚫고, 몸 점에서 받으면 소매가 날개처럼, 윗가슴으로만 옮기면 깃만 올라가 V자가 들쭉날쭉했음)
 const JW=MW.jacket,sh=d.meshes.find(m=>m.name=='sshirt');if(JW&&sh)for(let i=0;i<sh.pos.length;i++){const q=sh.pos[i],nb=[];if(q[1]>(window.BSHY||5.75))continue;   /* 목 둘레 깃은 원래 무게(재킷을 따라 올라가면 목에 회색 톱니) */
  for(let j=0;j<JW.P.length;j++){const a=JW.P[j],dd=(a[0]-q[0])**2+(a[1]-q[1])**2+(a[2]-q[2])**2;if(nb.length<8||dd<nb[7][0]){nb.push([dd,j]);nb.sort((x,y)=>x[0]-y[0]);if(nb.length>8)nb.pop()}}
  const acc={};for(const [dd,j] of nb){const w=1/(Math.sqrt(dd)+.02);for(let k=0;k<4;k++){const b=JW.SI[j*4+k],v=JW.SW[j*4+k]*w;if(v>0)acc[b]=(acc[b]||0)+v}}
  const top=Object.entries(acc).sort((x,y)=>y[1]-x[1]).slice(0,4),t=top.reduce((a,x)=>a+x[1],0);for(let k=0;k<4;k++){sh.skinIndex[i*4+k]=top[k]?+top[k][0]:0;sh.skinWeight[i*4+k]=top[k]?top[k][1]/t:0}}
 if(sh){const I=sh.idx,keep=[];for(let f=0;f<I.length;f+=3)if(!(sh.pos[I[f]][2]<-.1&&sh.pos[I[f+1]][2]<-.1&&sh.pos[I[f+2]][2]<-.1))keep.push(I[f],I[f+1],I[f+2]);sh.idx=keep}}   // 셔츠 뒤판은 늘 재킷 속 → 지움(엉덩이춤 뒤돌 때 목 뒤로 흰 조각이 뚫고 나옴)
function bessArmFill(d){const nm=d.bones.map(b=>b.name),body=d.meshes.find(m=>m.name=='body');if(!body)return;
 for(const s of ['l','r']){const bi=nm.indexOf('upperarm_'+s),A=d.bones[bi].head,B=d.bones[nm.indexOf('lowerarm_'+s)].head,ax=[B[0]-A[0],B[1]-A[1],B[2]-A[2]],Ln=Math.hypot(...ax),u=ax.map(v=>v/Ln);
  const bins=[...Array(12)].map(()=>[]);let uv=null,best=9;
  for(let i=0;i<body.pos.length;i++){let w=0;for(let j=0;j<4;j++)if(body.skinIndex[i*4+j]==bi)w+=body.skinWeight[i*4+j];if(w<.6)continue;const P=body.pos[i],q=[P[0]-A[0],P[1]-A[1],P[2]-A[2]],t=(q[0]*u[0]+q[1]*u[1]+q[2]*u[2])/Ln;if(t<0||t>=.6)continue;
   const r=Math.hypot(q[0]-t*Ln*u[0],q[1]-t*Ln*u[1],q[2]-t*Ln*u[2]);bins[Math.floor(t/.05)].push(r);if(Math.abs(t-.42)<best&&q[1]-t*Ln*u[1]<0){best=Math.abs(t-.42);uv=body.uv[i]}}
  const med=a=>a.length?a.sort((x,y)=>x-y)[a.length>>1]:null;let R0=null;const RS=bins.map(b=>med(b));for(const r of RS)if(r){R0=r;break}
  const e1=Math.abs(u[1])<.9?[0,1,0]:[1,0,0],c1=[u[1]*e1[2]-u[2]*e1[1],u[2]*e1[0]-u[0]*e1[2],u[0]*e1[1]-u[1]*e1[0]],n1=Math.hypot(...c1),v1=c1.map(x=>x/n1),v2=[u[1]*v1[2]-u[2]*v1[1],u[2]*v1[0]-u[0]*v1[2],u[0]*v1[1]-u[1]*v1[0]];
  const pos=[],nn=[],idx=[],SG=14,RG=12;let last=R0;
  for(let k=0;k<RG;k++){const t=.02+k*.045,r=(RS[Math.min(11,Math.floor(t/.05))]||last)*.97;last=r/.97;
   for(let j=0;j<SG;j++){const a=j/SG*Math.PI*2,c=Math.cos(a),sn=Math.sin(a),dv=[0,1,2].map(x=>c*v1[x]+sn*v2[x]);pos.push([0,1,2].map(x=>A[x]+u[x]*t*Ln+dv[x]*r));nn.push(...dv)}}
  for(let k=0;k<RG-1;k++)for(let j=0;j<SG;j++){const a=k*SG+j,b=k*SG+(j+1)%SG,c=a+SG,e=b+SG;idx.push(a,c,b,b,c,e)}
  d.meshes.push({name:'armfill_'+s,pos,uv:pos.map(()=>uv||[.5,.5]),idx,n:nn,tex:body.tex,order:body.order,skinIndex:pos.flatMap(()=>[bi,0,0,0]),skinWeight:pos.flatMap(()=>[1,0,0,0])})}}
window.ClothFix={kayClothW,bessSmooth,bessArmFill};
})();
