/* 말할 때 입 벌리기(2026-12-12 "입벌림개선1"). 게임용 인물 모델(chars/<id>/*_game.json) 9명 모두에 쓴다.
   게임 모델에는 얼굴 뼈·표정이 없어서, 몸(body) 점을 직접 옮긴다. 아홉 명 모두 같은 그림 좌표(UV)를 쓰므로 입 자리를 UV로 찾는다:
   입 안쪽 면 = uv[1]<0.05 & 0.76<uv[0]<0.92와 이어진 덩어리, 입술 선 = 그 면과 바깥 얼굴이 만나는 고리(38칸). 고리를 양쪽 입꼬리에서 둘로 잘라 윗입술 줄·아랫입술 줄로 나눈다.
   쓰는 법: const mo=Mouth.setup(M, bodyGeometry, headBone, {id}); mo.set(open 0~1, round -1(옆으로 넓게)~1(오므림));
   headBone을 주면 입 속(어두운 통)과 윗니를 머리뼈에 붙인다. 블랙레이(파일 이름 blackred, 복면)는 검은 입 속+이, 턱 끝 고정(2026-12-12 사용자 선택 C). sealed:1이면 입술을 떼지 않고 입 둘레만 움직인다(지금 쓰는 인물 없음). */
(function(){
const sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)},lerp=(a,b,t)=>a+(b-a)*t;
/* gap: 가장 크게 벌렸을 때 입술 사이 틈(입 반폭의 배수), corner: 입꼬리가 턱을 따라 내려가는 비율, lift: 윗입술 들림 */
const DEF={gap:.62,corner:.3,lift:.07,teeth:1,teethLen:.07,tooth:0xcfc6ba,tongue:1,tong:0x8c3c44,purse:.24,wide:.12,push:.16,narrow:.4,hinge:.24,oval:2,sealed:0,dark:0x4a1416,srgb:0,tz:.26,tW:.72,back:.25,lteeth:0,lteethLen:.05,ltz:.3,tongS:1,tongY:0};   // tz·tW: 윗니 깊이·폭, back: 입 속 안쪽 어둡기, lteeth: 아랫니(아랫입술 따라 움직임), tongS·tongY: 혀 높이 배율·올림(미도리 입안1, 2026-12-19)
const WHO={blackred:{chin:1,gap:.82,teeth:1,tongue:0,dark:0x141418,rim:0x26262b},oak:{teeth:0,tongue:0,gap:.85,dark:0x0a0604,flat:1,rim:0x0a0604},navis:{dark:0x0c1020,tong:0x2c3f78,tooth:0xaebbd6},deepdark:{gap:.74},midori:{dark:0x8a3a28,back:.6,tz:.16,teethLen:.12,tongS:1.5,tongY:.03}};   // 미도리 입 안 B(2026-12-19 사용자 선택: 밝은 입 안·윗니 키움·혀, 아랫니 없음)
function setup(M,geo,head,opt){
  const o=Object.assign({},DEF,WHO[(opt&&opt.id)||'']||{},opt||{}),T=THREE,m=M.meshes.find(q=>q.name==='body'),P=m.pos,U=m.uv,n=P.length;
  // 입 안쪽 면: 그림 좌표가 입 속 칸(uv[1]<0.05, 0.76<uv[0]<0.92)에 있는 점과 삼각형으로 이어진 덩어리 전체(목구멍 쪽까지)
  const par=new Int32Array(n).map((_,i)=>i),find=x=>{while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x};
  for(let t=0;t<m.idx.length;t+=3){const a=find(m.idx[t]);par[find(m.idx[t+1])]=a;par[find(m.idx[t+2])]=a}
  const rc={};let root=-1;for(let i=0;i<n;i++)if(U[i][1]<.05&&U[i][0]>.76&&U[i][0]<.92){const r=find(i);rc[r]=(rc[r]||0)+1;if(root<0||rc[r]>rc[root])root=r}
  if(root<0)return null;const inn=new Uint8Array(n);for(let i=0;i<n;i++)if(find(i)===root)inn[i]=1;
  const key=p=>Math.round(p[0]*5e3)+','+Math.round(p[1]*5e3)+','+Math.round(p[2]*5e3),at={};
  for(let i=0;i<n;i++)(at[key(P[i])]||(at[key(P[i])]=[])).push(i);
  const rep=i=>at[key(P[i])].find(j=>inn[j]),isSeam=i=>at[key(P[i])].some(j=>!inn[j]);   // rep: 같은 자리 안쪽 점 가운데 대표
  // 안쪽 면 삼각형, 대표 점끼리 이웃, 입술 선 고리(삼각형이 하나만 붙은 변 가운데 두 끝이 모두 바깥과 닿은 것)
  const ni={},ec={},E=[];
  for(let t=0;t<m.idx.length;t+=3){const q=[m.idx[t],m.idx[t+1],m.idx[t+2]];if(!(inn[q[0]]&&inn[q[1]]&&inn[q[2]]))continue;const r3=q.map(rep);
    for(let k=0;k<3;k++){const a=r3[k],b=r3[(k+1)%3];(ni[a]||(ni[a]=[])).push(b);(ni[b]||(ni[b]=[])).push(a);const kk=Math.min(a,b)+'_'+Math.max(a,b);if(!ec[kk]){ec[kk]=0;E.push([a,b,kk])}ec[kk]++}}
  const ed=E.filter(e=>ec[e[2]]===1&&isSeam(e[0])&&isSeam(e[1])),sa={};for(const [a,b] of ed){(sa[a]||(sa[a]=[])).push(b);(sa[b]||(sa[b]=[])).push(a)}
  const sv=Object.keys(sa).map(Number);if(sv.length<6)return null;
  let cl=sv[0],cr=sv[0];for(const i of sv){if(P[i][0]<P[cl][0])cl=i;if(P[i][0]>P[cr][0])cr=i}
  const walk=first=>{const ch=[cl];let pv=cl,cu=first;while(cu!==undefined&&cu!==cl&&ch.length<200){ch.push(cu);if(cu===cr)break;const nx=sa[cu].find(j=>j!==pv);pv=cu;cu=nx}return ch};
  let c1=walk(sa[cl][0]),c2=walk(sa[cl][1]);const my=c=>c.reduce((a,i)=>a+P[i][1],0)/c.length;const near=Math.abs(my(c1)-my(c2))<.02*(P[cr][0]-P[cl][0])/2&&c1.length!==c2.length;if(near?c1.length<c2.length:my(c1)<my(c2))[c1,c2]=[c2,c1];   /* near(2026-12-26 미진): 입술이 꼭 맞닿으면 높이로는 위아래가 뒤바뀜 → 점이 많은 줄(윗입술 25칸, 아랫입술 15칸)을 위로 */   // c1 윗입술 줄, c2 아랫입술 줄(왼쪽 입꼬리 → 오른쪽 입꼬리)
  const hw=(P[cr][0]-P[cl][0])/2,line=ch=>{const q=ch.map(i=>[P[i][0],P[i][1]]).sort((a,b)=>a[0]-b[0]);return x=>{if(x<=q[0][0])return q[0][1];for(let k=1;k<q.length;k++)if(x<=q[k][0]){const a=q[k-1],b=q[k];return b[0]-a[0]<1e-6?b[1]:lerp(a[1],b[1],(x-a[0])/(b[0]-a[0]))}return q[q.length-1][1]}};
  const yU=line(c1),yLo=line(c2),yL=(yU(0)+yLo(0))/2;let zF=-1e9;for(const i of sv)zF=Math.max(zF,P[i][2]);
  // 위(1)·아래(-1): 면을 따라 잰 거리로 윗입술 줄과 아랫입술 줄 가운데 가까운 쪽. 높이로 나누면 안 된다(윗입술 아랫면이 입술 선보다 낮게 말려 들어가 있어 아랫입술로 잘못 묶이고, 벌릴 때 입술끼리 붙은 채 늘어난다)
  const up=new Int8Array(n),us=new Float32Array(n),nid={},nd=[];for(let i=0;i<n;i++){if(P[i][1]<yL-1.3*(M.bones.find(b=>b.name==='head').tail[1]-M.bones.find(b=>b.name==='head').head[1]))continue;const k=key(P[i]);if(nid[k]===undefined){nid[k]=nd.length;nd.push(i)}}
  {const N=nd.length,dU=new Float32Array(N).fill(1e9),dLw=new Float32Array(N).fill(1e9),eg=[],seen={};
    for(let t=0;t<m.idx.length;t+=3){const q=[m.idx[t],m.idx[t+1],m.idx[t+2]].map(i=>nid[key(P[i])]);if(q.some(v=>v===undefined))continue;
      for(let k=0;k<3;k++){const a=q[k],b=q[(k+1)%3];if(a===b)continue;const kk=a<b?a*65536+b:b*65536+a;if(seen[kk])continue;seen[kk]=1;const pa=P[nd[a]],pb=P[nd[b]];eg.push(a,b,Math.hypot(pa[0]-pb[0],pa[1]-pb[1],pa[2]-pb[2]))}}
    for(const i of c1)if(i!==cl&&i!==cr)dU[nid[key(P[i])]]=0;for(const i of c2)if(i!==cl&&i!==cr)dLw[nid[key(P[i])]]=0;
    for(const d of [dU,dLw])for(let it=0,ch=1;ch&&it<400;it++){ch=0;for(let e=0;e<eg.length;e+=3){const a=eg[e],b=eg[e+1],l=eg[e+2];if(d[a]+l<d[b]){d[b]=d[a]+l;ch=1}else if(d[b]+l<d[a]){d[a]=d[b]+l;ch=1}}}
    for(let i=0;i<n;i++){const k=nid[key(P[i])];up[i]=k!==undefined&&dU[k]<dLw[k]?1:-1;us[i]=k===undefined?0:sm(-.2*hw,.2*hw,dLw[k]-dU[k])}}   // us: 1 윗입술 … 0 아랫입술, 입꼬리 둘레는 섞는다(들쭉날쭉 방지)
  // 머리뼈에 붙은 정도(목·어깨는 안 움직이게)
  const hi=M.bones.findIndex(b=>b.name==='head'),hb=M.bones[hi],hwt=i=>{let w=0;for(let k=0;k<4;k++)if(m.skinIndex[i*4+k]===hi)w+=m.skinWeight[i*4+k];return w};
  const L=hb.tail[1]-hb.head[1],pz=hb.head[2]+.05*L,py=yL+o.hinge*L,r=zF-pz,th=o.gap*hw/r;   // 턱 관절(귀 앞) 자리, 가장 크게 벌릴 때 각도
  const c=o.corner,D=[],R=[],AX=[];   // D: 벌리기 이동량 [점, dx,dy,dz], R: 오므리기·넓히기 [점, 가로 세기(부호 포함), 앞으로 세기]
  for(let i=0;i<n;i++){const p=P[i];if(p[1]<yL-1.25*L||p[1]>yL+.5*L||p[2]<pz)continue;const h=inn[i]?1:Math.min(1,hwt(i)*2.5);if(h<.02)continue;   /* 턱 끝은 목뼈에도 걸려 있어 그대로 곱하면 입술만 내려가 턱 살을 덮는다 */
    const dx=Math.abs(p[0])/hw,vu=(p[1]-yU(p[0]))/hw,vl=(p[1]-yLo(p[0]))/hw,out=c*(1-sm(1,2.6,dx)),u=lerp(us[i]*(1-sm(.15,.3,-vl)),1,sm(.15,.3,vu));let w;   // 입술 선보다 분명히 아래는 아래쪽, 분명히 위는 위쪽
    if(o.sealed)w=sm(1.5,-1.1,(p[1]-yL)/hw)*(1-sm(1.2,3,dx));   // 복면(입술을 떼지 않음): 입술 선에서 끊기지 않게 코 밑에서 턱까지 이어서
    else{const wu=(dx<=1?c*sm(.5,1,dx):out)*(1-sm(0,1.3,vu)),a=dx<=1?lerp(c,1,Math.sqrt(Math.max(0,1-Math.pow(dx,2.4)))):out,b=1-sm(1.2,3,dx),wl=lerp(a,b,sm(0,.9,-vl));w=lerp(wl,wu,u)}
    if(o.chin)w*=sm(-2.4,-1.4,(p[1]-yL)/hw);   // 턱 끝은 그대로 둔다(블랙레드: 턱이 복면 목 부분을 뚫고 나옴)
    w*=sm(pz,pz+.3*r,p[2])*h;let ay=0,az=0;
    if(w>1e-4){const a=th*w,y=p[1]-py,z=p[2]-pz,cs=Math.cos(a),sn=Math.sin(a);ay+=y*cs-z*sn-y;az+=y*sn+z*cs-z}   // 턱 관절을 축으로 아래·뒤로 돈다
    if(!o.sealed&&u>0)ay+=o.lift*hw*(1-sm(.2,1,dx))*(1-sm(0,.8,vu))*h*u;   // 윗입술은 조금 들린다
    if(ay||az){D.push(i,0,ay,az);AX.push(u,vu,vl)}
    const vv=(p[1]-yL)/hw,hz=(dx<=1?sm(0,1,dx):1-sm(1,2.6,dx))*Math.exp(-(vv/1.3)*(vv/1.3))*h*sm(pz,pz+.3*r,p[2]),fz=(1-sm(0,1.5,dx))*Math.exp(-(vv/1.1)*(vv/1.1))*h;
    if(hz>1e-3||fz>1e-3)R.push(i,-Math.sign(p[0])*hz*hw,fz*hw)}
  /* 둥글게(2026-12-12 입벌림개선2): 가장 크게 벌렸을 때 입술 선(벌어진 입 둘레)을 타원 목표에 맞춘다. 그냥 돌리면 윗선은 가운데가 평평하고 어깨에서 꺾이며, 아랫선은 가운데가 V로 처져 마름모·육각형처럼 보인다.
     입술 선 점마다 목표와의 차이를 재고, 가로 자리로 이어 붙여 입술 살 전체에 옮긴다(입술 선에서 멀어질수록 줄임). 벌림 크기(가운데 위·아래 끝)는 그대로 둔다 */
  if(o.oval&&!o.sealed){const di=new Map();for(let j=0;j<D.length;j+=4)di.set(D[j],j);
    const y1=i=>{const j=di.get(i);return P[i][1]+(j===undefined?0:D[j+2])},xa=(Math.abs(P[cl][0])+Math.abs(P[cr][0]))/2*(o.ovalX||1),yc=(y1(cl)+y1(cr))/2,pe=o.oval,ell=x=>{const t=Math.min(1,Math.abs(x)/xa);return Math.pow(1-Math.pow(t,pe),1/pe)};
    const mid=ch=>ch.reduce((a,i)=>Math.abs(P[i][0])<Math.abs(P[a][0])?i:a,ch[0]),bL=yc-y1(mid(c2)),bU=y1(mid(c1))-yc;
    const cor=(ch,sg,b,on)=>{const q=[];for(const i of ch){if(i===cl||i===cr)continue;q.push([P[i][0],on?yc+sg*b*ell(P[i][0])-y1(i):0])}q.push([P[cl][0],0],[P[cr][0],0]);q.sort((a,b)=>a[0]-b[0]);
      return x=>{if(x<=q[0][0]||x>=q[q.length-1][0])return 0;for(let k=1;k<q.length;k++)if(x<=q[k][0]){const a=q[k-1],b=q[k];return b[0]-a[0]<1e-6?b[1]:lerp(a[1],b[1],(x-a[0])/(b[0]-a[0]))}return 0}};
    const fL=cor(c2,-1,bL,1),fU=cor(c1,1,bU,o.ovalU!==0),fw=o.ovalF||.6;
    for(let j=0,k=0;j<D.length;j+=4,k+=3){const i=D[j],x=P[i][0],u=AX[k],vu=AX[k+1],vl=AX[k+2],h=inn[i]?1:Math.min(1,hwt(i)*2.5),gl=Math.exp(-Math.pow(Math.min(0,vl)/fw,2)),gu=Math.exp(-Math.pow(Math.max(0,vu)/fw,2));
      D[j+2]+=lerp(fL(x)*gl,fU(x)*gu,u)*h}}
  const A=geo.attributes.position,o0=Float32Array.from(A.array),mo={A,o0,D,R,o,yL,zF,hw,L,py,pz,c:[0,yL,zF],open:0,round:0,c1,c2};
  // 입 속: 입술 선에서 뒤로 들어가는 어두운 통 + 뒷면(모델의 입 안쪽 면은 뒤가 뚫려 있어 벌리면 머리 속·배경이 보인다). 윗니는 윗입술 뒤 얇은 띠
  const PT={},part=(k,me)=>{PT[k]=[me];if(head)head.add(me)};mo.PT=PT;
  if(head!==false){const hp=hb.head,ix=new Map(),ids=[];for(const i of sv){ix.set(i,ids.length);ids.push(i)}
    const ns=ids.length,pa=new Float32Array((ns*2+1)*3),ca=new Float32Array((ns*2+1)*3),fc=new T.Color(o.dark),bc=new T.Color(o.dark).multiplyScalar(o.flat?1:o.back),ti=[];if(o.srgb){fc.convertSRGBToLinear();bc.convertSRGBToLinear()}
    for(let k=0;k<ns;k++){ca.set([fc.r,fc.g,fc.b],k*3);ca.set([bc.r,bc.g,bc.b],(ns+k)*3)}ca.set([bc.r,bc.g,bc.b],ns*6);
    for(const [a,b] of ed){const i=ix.get(a),j=ix.get(b);ti.push(i,j,ns+i,j,ns+j,ns+i,ns+i,ns+j,ns*2)}
    const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pa,3));g.setAttribute('color',new T.BufferAttribute(ca,3));g.setIndex(ti);
    const im=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}));im.frustumCulled=false;im.visible=false;part('im',im);mo.inner={im,ids,pa,hp,ns};
    if(o.rim!=null){const rt=[],rm=new Map(),rid=[];for(let t=0;t<m.idx.length;t+=3){const q=[m.idx[t],m.idx[t+1],m.idx[t+2]];if(q.every(i=>inn[i])&&q.some(i=>isSeam(i)))for(const i of q){if(!rm.has(i)){rm.set(i,rid.length);rid.push(i)}rt.push(rm.get(i))}}   // 입술 안쪽 테두리 색 바꾸기(블랙레드: 복면 속 빨간 입술 안쪽이 보이지 않게)
      const rg=new T.BufferGeometry(),rp=new Float32Array(rid.length*3),rc=new T.Color(o.rim);if(o.srgb)rc.convertSRGBToLinear();rg.setAttribute('position',new T.BufferAttribute(rp,3));rg.setIndex(rt);
      const rmesh=new T.Mesh(rg,new T.MeshBasicMaterial({color:rc,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2}));rmesh.frustumCulled=false;rmesh.visible=false;part('rim',rmesh);mo.rim={rmesh,rid,rp}}
    if(o.teeth){const N=12,tw=o.tW*hw,tp=new Float32Array((N+1)*2*3),tc=new Float32Array((N+1)*2*3),ti2=[],c0=new T.Color(o.tooth),c1t=new T.Color(o.tooth).multiplyScalar(.45);if(o.srgb){c0.convertSRGBToLinear();c1t.convertSRGBToLinear()}
      for(let k=0;k<=N;k++){const u=k/N*2-1,x=u*tw,z=zF-o.tz*hw-.5*hw*u*u-hp[2],y0=yU(x)+.1*hw-hp[1],y1=yU(x)-o.teethLen*hw*(1-.25*u*u)-hp[1],sh=1-.6*u*u;tp.set([x,y0,z,x,y1,z],k*6);tc.set([c1t.r*sh,c1t.g*sh,c1t.b*sh,c0.r*sh,c0.g*sh,c0.b*sh],k*6);if(k<N){const q=k*2;ti2.push(q,q+1,q+2,q+1,q+3,q+2)}}
      const tg=new T.BufferGeometry();tg.setAttribute('position',new T.BufferAttribute(tp,3));tg.setAttribute('color',new T.BufferAttribute(tc,3));tg.setIndex(ti2);
      const tm=new T.Mesh(tg,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}));tm.frustumCulled=false;tm.visible=false;part('teeth',tm);mo.teeth=tm}
    if(o.lteeth){const N=12,tw=o.tW*.9*hw,tp=new Float32Array((N+1)*2*3),tc=new Float32Array((N+1)*2*3),ti2=[],c0=new T.Color(o.tooth),c1t=new T.Color(o.tooth).multiplyScalar(.45);if(o.srgb){c0.convertSRGBToLinear();c1t.convertSRGBToLinear()}   // 아랫니: 아랫입술 뒤 띠, set에서 아랫입술 가운데 점을 따라 내려감
      for(let k=0;k<=N;k++){const u=k/N*2-1,x=u*tw,z=zF-o.ltz*hw-.5*hw*u*u-hp[2],y0=yLo(x)-.1*hw-hp[1],y1=yLo(x)+o.lteethLen*hw*(1-.25*u*u)-hp[1],sh=1-.6*u*u;tp.set([x,y0,z,x,y1,z],k*6);tc.set([c1t.r*sh,c1t.g*sh,c1t.b*sh,c0.r*sh,c0.g*sh,c0.b*sh],k*6);if(k<N){const q=k*2;ti2.push(q,q+1,q+2,q+1,q+3,q+2)}}
      const tg=new T.BufferGeometry();tg.setAttribute('position',new T.BufferAttribute(tp,3));tg.setAttribute('color',new T.BufferAttribute(tc,3));tg.setIndex(ti2);
      const tm=new T.Mesh(tg,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}));tm.frustumCulled=false;tm.visible=false;part('lteeth',tm);mo.lci=c2.reduce((a,i)=>Math.abs(P[i][0])<Math.abs(P[a][0])?i:a,c2[0])}
    if(o.tongue){const NX=10,NZ=6,tp=new Float32Array((NX+1)*(NZ+1)*3),tc=new Float32Array((NX+1)*(NZ+1)*3),ti3=[],c0=new T.Color(o.tong),c1g=new T.Color(o.tong).multiplyScalar(.28);if(o.srgb){c0.convertSRGBToLinear();c1g.convertSRGBToLinear()}   // 혀: 아랫입술 바로 뒤에서 시작하는 둥근 둔덕(앞 끝이 둥글고 뒤로 갈수록 어둡다). 턱을 따라 내려가고, 크게 벌릴수록 솟는다(set에서 scale.y)
      for(let a=0;a<=NZ;a++)for(let b=0;b<=NX;b++){const u=b/NX*2-1,d=a/NZ,k=a*(NX+1)+b,sh=(1-.45*u*u)*(1-.8*d);tp.set([u*.8*hw,(Math.sin(Math.min(1,d*1.25)*Math.PI*.9)-.75*u*u)*hw,lerp(-.1-.5*u*u,-1.05,d)*hw],k*3);tc.set([lerp(c1g.r,c0.r,sh),lerp(c1g.g,c0.g,sh),lerp(c1g.b,c0.b,sh)],k*3);
        if(a<NZ&&b<NX)ti3.push(k,k+1,k+NX+1,k+1,k+NX+2,k+NX+1)}
      const gg=new T.BufferGeometry();gg.setAttribute('position',new T.BufferAttribute(tp,3));gg.setAttribute('color',new T.BufferAttribute(tc,3));gg.setIndex(ti3);
      const tn=new T.Mesh(gg,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}));tn.frustumCulled=false;tn.visible=false;part('tongue',tn);mo.tongue=tn;mo.lc=c2.reduce((a,i)=>Math.abs(P[i][0])<Math.abs(P[a][0])?i:a,c2[0])}}
  const V=(k,v)=>{if(PT[k])for(const me of PT[k])me.visible=v};
  /* cover()(2026-12-18 페이블, 유진 눈 안 감김): 표정 값을 mo.o0에 더하고 mo.set을 부르는 쪽(댄스 Face, 표정 시트 도구)이 한 번 부른다.
     mo.set은 입 둘레(D·R) 점만 o0에서 가져오는데, 그 범위가 입 너비(hw)에 비례해 입이 좁은 얼굴(유진)은 눈꺼풀까지 닿지 않아 눈 감는 표정이 반만 걸렸다.
     몸 표정(morph) 점 가운데 D·R 밖의 점을 mo.ext에 모아 set 때 같이 가져온다. 표정을 몸 점에 직접 더하는 쪽(Room1009·운전 게임)은 부르지 않는다 */
  mo.cover=()=>{const s=new Set();for(const k in m.morph||{})for(const i of m.morph[k].i)s.add(i);for(let j=0;j<D.length;j+=4)s.delete(D[j]);for(let j=0;j<R.length;j+=3)s.delete(R[j]);mo.ext=Int32Array.from(s);return mo};
  mo.set=(open,round)=>{open=Math.min(1,Math.max(0,open||0));round=Math.min(1,Math.max(-1,round||0));mo.open=open;mo.round=round;
    const a=A.array;for(let j=0;j<D.length;j+=4){const k=D[j]*3;a[k]=o0[k];a[k+1]=o0[k+1];a[k+2]=o0[k+2]}for(let j=0;j<R.length;j+=3){const k=R[j]*3;a[k]=o0[k];a[k+1]=o0[k+1];a[k+2]=o0[k+2]}if(mo.ext)for(let j=0;j<mo.ext.length;j++){const k=mo.ext[j]*3;a[k]=o0[k];a[k+1]=o0[k+1];a[k+2]=o0[k+2]}   /* cover(): 입 둘레 밖 표정 점(눈꺼풀·눈썹 자리)도 o0에서 가져옴 */
    for(let j=0;j<D.length;j+=4){const k=D[j]*3;a[k+1]+=D[j+2]*open;a[k+2]+=D[j+3]*open}
    {const hx=(round>0?o.purse*round:o.wide*round)+o.purse*o.narrow*open*open,fz=round>0?o.push*round:.03*round;for(let j=0;j<R.length;j+=3){const k=R[j]*3;a[k]+=R[j+1]*hx;a[k+2]+=R[j+2]*fz}}
    A.needsUpdate=true;
    if(mo.inner){const {im,ids,pa,hp,ns}=mo.inner;V('im',open>.02&&!o.sealed);if(im.visible){let cy=0;for(const i of ids)cy+=a[i*3+1];cy/=ns;
      ids.forEach((i,k)=>{const x=a[i*3],y=a[i*3+1],z=a[i*3+2];pa.set([x-hp[0],y-hp[1],z-hp[2]],k*3);pa.set([x*.45-hp[0],cy+(y-cy)*.6-hp[1],z-.6*hw-hp[2]],(ns+k)*3)});pa.set([-hp[0],cy-hp[1],zF-.9*hw-hp[2]],ns*6);im.geometry.attributes.position.needsUpdate=true}}
    if(mo.rim){const {rmesh,rid,rp}=mo.rim,hp=mo.inner.hp;V('rim',open>.02&&!o.sealed);if(rmesh.visible){rid.forEach((i,k)=>{rp[k*3]=a[i*3]-hp[0];rp[k*3+1]=a[i*3+1]-hp[1];rp[k*3+2]=a[i*3+2]-hp[2]});rmesh.geometry.attributes.position.needsUpdate=true}}
    V('teeth',open>.06&&!o.sealed);
    if(PT.lteeth){V('lteeth',open>.06&&!o.sealed);const i=mo.lci;for(const tm of PT.lteeth)tm.position.set(0,A.array[i*3+1]-o0[i*3+1],A.array[i*3+2]-o0[i*3+2])}
    if(mo.tongue){V('tongue',open>.12&&!o.sealed);const hp=mo.inner.hp,i=mo.lc;for(const tn of PT.tongue){tn.scale.y=(.1+.12*sm(.15,.9,open))*o.tongS;tn.position.set(-hp[0],a[i*3+1]+(.07*open-.05+o.tongY)*hw-hp[1],a[i*3+2]-hp[2])}}};
  /* 같은 몸 geometry를 쓰는 다른 인물(게임의 걷는 인물·운전석 인물)의 머리뼈에도 입 속을 붙인다. 모양(geometry)은 함께 써서 한 번 set하면 모두 바뀐다. 장면에서 빠진 것은 지운다 */
  mo.attach=h=>{for(const k in PT){PT[k]=PT[k].filter((c,j)=>{if(!j)return true;let q=c;while(q.parent)q=q.parent;return q.isScene});const c=PT[k][0].clone();c.visible=PT[k][0].visible;h.add(c);PT[k].push(c)}return mo};
  return mo}
/* 소리 → 입 모양. F: 프레임마다 다섯 띠 세기 [150~500, 500~900, 900~1800, 1800~3200, 3200~7500Hz], fps: 초당 프레임, peak: 가장 큰 음절에서 벌리는 정도.
   돌려주는 것 {open[], round[]}. 세기는 데시벨로 눌러서 약한 음절도 조금은 벌어지게, 음절마다 열렸다 닫히게(느린 평균을 뺌), 빨리 열리고 천천히 닫힘.
   턱: 500~1800Hz가 센 '아·애'는 크게, 낮은 소리뿐인 '우·이'는 작게. 입술: 위 띠가 모두 약하면 오므림('오·우·음'), 1800~3200이 세면 옆으로('이·에'), 높은 소리뿐인 'ㅅ·ㅊ'은 거의 다물고 옆으로 */
function track(F,fps,peak){const n=F.length,open=new Float32Array(n),round=new Float32Array(n),x=new Float32Array(n),win=Math.round(fps*.3),dB=v=>10*Math.log10(v+1e-12);peak=peak||.8;
  const tot=F.map(f=>f[0]+f[1]+f[2]+f[3]),q=tot.slice().sort((a,b)=>a-b),mx=q[Math.floor(n*.95)]||1e-9;for(let i=0;i<n;i++)x[i]=Math.min(1.1,Math.max(0,1+dB(tot[i]/mx)/30));
  let so=0,sr=0;
  for(let i=0;i<n;i++){let a=0,c=0;for(let k=Math.max(0,i-win);k<=Math.min(n-1,i+win);k++){a+=x[k];c++}a/=c;const f=F[i],lo=f[0]+f[1],sib=sm(-6,4,dB(f[4]/(tot[i]+1e-12))),
      jaw=lerp(.6,1,sm(-22,-6,dB((f[1]+f[2])/(f[0]+1e-12)))),m1=dB(f[2]/(lo+1e-12)),m2=dB(f[3]/(lo+1e-12)),syl=Math.max(0,x[i]-.75*a);
    let t=Math.min(1,.62*x[i]+1.1*syl)*jaw*peak*(1-.6*sib);if(x[i]<.04)t=0;so+=(t-so)*(t>so?.6:.35);open[i]=so;
    const r=x[i]<.04?0:.8*sm(-30,-40,m2)*sm(-24,-32,m1)-.7*sm(-26,-16,m2)*sm(-8,-20,m1)-.5*sib;sr+=(r-sr)*.25;round[i]=sr}
  return {open,round}}
/* 목소리 소리(한 채널 Float32Array, 표본율 sr) → 프레임마다 다섯 띠 세기(track에 넣는 F). 창 길이는 약 0.03초(16kHz에서 512점과 같은 길이)를 2의 거듭제곱으로 */
function feats(x,sr,fps){fps=fps||60;const dn=Math.max(1,Math.floor(sr/16000));if(dn>1){const y=new Float32Array(Math.floor(x.length/dn));for(let i=0;i<y.length;i++){let v=0;for(let k=0;k<dn;k++)v+=x[i*dn+k];y[i]=v/dn}x=y;sr/=dn}   // 16kHz 가까이로 줄여서 계산(휴대폰에서 가볍게)
  const N=1<<Math.round(Math.log2(sr*.032)),hop=sr/fps,F=[],re=new Float64Array(N),im=new Float64Array(N),w=new Float64Array(N);for(let i=0;i<N;i++)w[i]=.5-.5*Math.cos(2*Math.PI*i/N);const tc=new Float64Array(N/2),ts=new Float64Array(N/2);for(let k=0;k<N/2;k++){tc[k]=Math.cos(-2*Math.PI*k/N);ts[k]=Math.sin(-2*Math.PI*k/N)}
  const bin=new Int8Array(N/2);for(let k=1;k<N/2;k++){const f=k*sr/N;bin[k]=f<150||f>=7500?-1:f<500?0:f<900?1:f<1800?2:f<3200?3:4}
  for(let p=0;p<x.length;p+=hop){const s0=Math.round(p)-N/2;for(let i=0;i<N;i++){re[i]=(x[s0+i]||0)*w[i];im[i]=0}
    for(let i=1,j=0;i<N;i++){let b=N>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
    for(let len=2;len<=N;len<<=1){const h=len>>1,st=N/len;for(let i=0;i<N;i+=len)for(let k=0;k<h;k++){const c=tc[k*st],sn=ts[k*st],a=i+k,b=a+h,xr=re[b]*c-im[b]*sn,xi=re[b]*sn+im[b]*c;re[b]=re[a]-xr;im[b]=im[a]-xi;re[a]+=xr;im[a]+=xi}}
    const B=[0,0,0,0,0];for(let k=1;k<N/2;k++)if(bin[k]>=0)B[bin[k]]+=re[k]*re[k]+im[k]*im[k];F.push(B)}
  return F}
window.Mouth={setup,track,feats,WHO,DEF};
})();
