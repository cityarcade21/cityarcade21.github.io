// 아래 가리는 손 찾기(2026-12-13 어려운 일 21): 값을 찍어 보지 않고, EXPO 두 점(pub·vul)에서 카메라로 가는 선이 손·팔·몸 삼각형에 막히는지 재서 COVER1 'crotch' 값을 찾는다
//  CROCOST(i,s,keys,o) → {cost,vis(진짜 공 0.012에서 보이는 선 수),vism(여유 공에서),pen(손이 몸에 묻힘·뜸),bend(손목 꺾임 도),miss}
//  CROFIT(i,s,keys,seeds,iters) → 가장 나은 o를 LOG crofit 줄로. 쓰는 법은 stand_cro.py
(()=>{
const CAMS=[[0,0.85,1],[45,0.85,1],[315,0.85,1],[22,0.85,0.5],[338,0.85,0.5],[0,0.3,0.4],[45,0.3,0.4],[315,0.3,0.4]];   // [방향 도, 골반 위 높이, 무게] 거리 2.6(stand_talk 5000 카메라)
const prep=(i,s)=>{const m=__S.MS[i];if(m.__cf&&m.__cf.s==s)return m.__cf;const {T}=__S;
  const me=m.g2.children.find(c=>c.isSkinnedMesh&&c.name=='body'),ga=me.geometry.attributes,sk=me.skeleton,ix=me.geometry.index.array,nv=ga.position.count,SI=ga.skinIndex.array,SW=ga.skinWeight.array,P=ga.position.array;
  const armB=new Set(),foreB=new Set();sk.bones.forEach((b,k)=>{if(b.name.endsWith('_'+s)){if(/^(upperarm|lowerarm|lowertwist|hand|thumb|index|middle|ring|pinky)/.test(b.name))armB.add(k);if(/^(lowerarm|lowertwist|hand|thumb|index|middle|ring|pinky)/.test(b.name))foreB.add(k)}});
  const isArm=new Uint8Array(nv),isFore=new Uint8Array(nv);for(let j=0;j<nv;j++){let w=0,f=0;for(let q=0;q<4;q++){if(armB.has(SI[4*j+q]))w+=SW[4*j+q];if(foreB.has(SI[4*j+q]))f+=SW[4*j+q]}isArm[j]=w>0.5?1:0;isFore[j]=f>0.5?1:0}
  const th=m.M.bones.find(x=>x.name==='thigh_l').head;let pub=-1,vul=-1,mid=-1,zp=-1e9,zv=-1e9,zm=-1e9;   // pub·vul은 EXPO와 같은 점. mid는 그 사이 가운데 줄 점(vul이 케이·베스는 허벅지 안쪽 살이라, 손이 몸에서 떠도 두 점만 가려지는 답을 막으려고 넣음)
  for(let j=0;j<nv;j++){const x=P[3*j],y=P[3*j+1],z=P[3*j+2];if(Math.abs(x)<0.3&&y>th[1]-0.9&&y<th[1]+0.1&&z>zp){zp=z;pub=j}if(Math.abs(x)<0.2&&y>th[1]-1.5&&y<th[1]-0.8&&z>zv){zv=z;vul=j}if(Math.abs(x)<0.12&&y>th[1]-0.7&&y<th[1]-0.4&&z>zm){zm=z;mid=j}}
  const c={s,me,sk,ga,P,SI,SW,nv,pub,vul,mid,isArm,isFore};
  // 지금 자세에서 두 점 둘레 0.4m 안 몸 삼각형 + 아래팔·손 삼각형만 쓴다
  const all=new Int32Array(nv);for(let j=0;j<nv;j++)all[j]=j;const W=skin(c,all);const mdp=[0,1,2].map(k=>(W[3*pub+k]+W[3*vul+k])/2);
  const vmap=new Int32Array(nv).fill(-1),vl=[],armT=[],bodT=[];const add=j=>{if(vmap[j]<0){vmap[j]=vl.length;vl.push(j)}return vmap[j]};
  for(let t=0;t<ix.length;t+=3){const a=ix[t],b=ix[t+1],d=ix[t+2];const na=isArm[a]+isArm[b]+isArm[d];
    if(na>0){if(isFore[a]+isFore[b]+isFore[d]>0)armT.push(add(a),add(b),add(d));continue}
    let ds=0;for(let k=0;k<3;k++){const q=(W[3*a+k]+W[3*b+k]+W[3*d+k])/3-mdp[k];ds+=q*q}if(ds<0.16)bodT.push(add(a),add(b),add(d))}
  c.vl=Int32Array.from(vl);c.armT=Int32Array.from(armT);c.bodT=Int32Array.from(bodT);c.ip=add(pub);c.iv=add(vul);c.im=add(mid);c.vl=Int32Array.from(vl);return m.__cf=c};
const skin=(c,vl)=>{const {T}=__S,{sk,me,P,SI,SW}=c;const E=sk.bones.map((b,k)=>new T.Matrix4().multiplyMatrices(b.matrixWorld,sk.boneInverses[k]).multiply(me.bindMatrix).elements);
  const out=new Float64Array(vl.length*3);for(let n=0;n<vl.length;n++){const j=vl[n],x=P[3*j],y=P[3*j+1],z=P[3*j+2];let X=0,Y=0,Z=0;
    for(let q=0;q<4;q++){const w=SW[4*j+q];if(!w)continue;const e=E[SI[4*j+q]];X+=w*(e[0]*x+e[4]*y+e[8]*z+e[12]);Y+=w*(e[1]*x+e[5]*y+e[9]*z+e[13]);Z+=w*(e[2]*x+e[6]*y+e[10]*z+e[14])}
    out[3*n]=X;out[3*n+1]=Y;out[3*n+2]=Z}return out};
// 선(o에서 d 방향, 길이 tm)이 삼각형 묶음에 처음 닿는 거리(any면 닿자마자 돌려줌)
const hit=(W,Tr,ox,oy,oz,dx,dy,dz,tm,any)=>{let best=Infinity;for(let t=0;t<Tr.length;t+=3){const a=3*Tr[t],b=3*Tr[t+1],c=3*Tr[t+2];
    const e1x=W[b]-W[a],e1y=W[b+1]-W[a+1],e1z=W[b+2]-W[a+2],e2x=W[c]-W[a],e2y=W[c+1]-W[a+1],e2z=W[c+2]-W[a+2];
    const px=dy*e2z-dz*e2y,py=dz*e2x-dx*e2z,pz=dx*e2y-dy*e2x,det=e1x*px+e1y*py+e1z*pz;if(det>-1e-12&&det<1e-12)continue;const inv=1/det;
    const tx=ox-W[a],ty=oy-W[a+1],tz=oz-W[a+2],u=(tx*px+ty*py+tz*pz)*inv;if(u<0||u>1)continue;
    const qx=ty*e1z-tz*e1y,qy=tz*e1x-tx*e1z,qz=tx*e1y-ty*e1x,v=(dx*qx+dy*qy+dz*qz)*inv;if(v<0||u+v>1)continue;
    const tt=(e2x*qx+e2y*qy+e2z*qz)*inv;if(tt>1e-4&&tt<tm&&tt<best){best=tt;if(any)return tt}}return best};
// 몸 앞면 높낮이 표(골반 기준 cm): 줄 = 높이, 칸 = 옆 자리
window.CROPROF=(i,s)=>{const c=prep(i,s),{T}=__S,m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const W=skin(c,c.vl);const gq=m.g2.getWorldQuaternion(new T.Quaternion()),pv=m.BB.pelvis.getWorldPosition(new T.Vector3());
  const f=new T.Vector3(0,0,1).applyQuaternion(gq);const [y0,y1,ys,x0,x1,xs]=window.CROPR||[6,-20,2,-10,10,2];for(let y=y0;y>=y1;y-=ys){let r='';for(let x=x0;x<=x1;x+=xs){const p=pv.clone().add(new T.Vector3(x/100,y/100,0.4).applyQuaternion(gq));const t=hit(W,c.bodT,p.x,p.y,p.z,-f.x,-f.y,-f.z,0.8,0);r+=(t==Infinity?'  -- ':((0.4-t)*100).toFixed(1).padStart(5))}console.log('LOG croprof '+String(y).padStart(4)+r)}};
window.CROCOST=(i,s,keys,o,cams)=>{const c=prep(i,s),{T}=__S,m=__S.MS[i];cams=cams||CAMS;const R={cost:0,vis:0,vism:0,pen:0,hov:0,bend:0,miss:0,guide:0};
  for(const key of keys){if(key){const L=[null,null,null];L[i]=[key,key,0,0];BLEND(L)}const sv=window.__LOG;COVER1(i,s,'crotch',o);window.__LOG=sv;m.g2.updateWorldMatrix(true,true);
    R.miss=Math.max(R.miss,window.__MISS*0.1);const W=skin(c,c.vl);const wp=n=>m.BB[n].getWorldPosition(new T.Vector3());
    const gq=m.g2.getWorldQuaternion(new T.Quaternion()),pv=wp('pelvis'),f=new T.Vector3(0,0,1).applyQuaternion(gq);
    // 손 뼈 줄(가까이 가게 끄는 값)
    const J={};for(const n of ['lowerarm','hand','index_01','index_02','index_03','middle_01','middle_02','middle_03','ring_01','ring_02','ring_03','pinky_01','pinky_02','pinky_03'])J[n]=wp(n+'_'+s);
    for(const fn of ['index','middle','ring','pinky'])J[fn+'_tip']=J[fn+'_03'].clone().add(J[fn+'_03'].clone().sub(J[fn+'_02']).multiplyScalar(0.9));
    const SP=[];for(const [a,b] of [['hand','middle_01'],['middle_01','middle_tip'],['index_01','index_tip'],['ring_01','ring_tip'],['pinky_01','pinky_tip']])for(let k=0;k<=6;k++)SP.push(J[a].clone().lerp(J[b],k/6));
    for(const [ang,hy,wt] of cams){const a=ang*Math.PI/180,cam=pv.clone().add(new T.Vector3(2.6*Math.sin(a),hy,2.6*Math.cos(a)).applyQuaternion(gq));
      for(const ip of [c.ip,c.iv,c.im]){const C=new T.Vector3(W[3*ip],W[3*ip+1],W[3*ip+2]),v=cam.clone().sub(C).normalize();
        const u=new T.Vector3().crossVectors(v,new T.Vector3(0,1,0)).normalize(),w=new T.Vector3().crossVectors(v,u);
        let dm=1e9;for(const p of SP){const q=p.clone().sub(C),t=Math.max(0,q.dot(v));dm=Math.min(dm,q.sub(v.clone().multiplyScalar(t)).length())}R.guide+=wt*Math.max(0,dm-0.008);
        const dn=window.CRODENSE;for(const [r,kk,nq] of [[0.012,'vis',dn?36:12],[0.026,'vism',6]])for(let q=-1;q<nq;q++){const S=C.clone();   // CRODENSE=1: 공 하나에 선 37개(손가락 사이 가는 틈까지)
          if(q<0)S.add(v.clone().multiplyScalar(r));else{const g=Math.floor(q/(nq>12?12:6)),ph=q*Math.PI/(nq>12?6:3)+g*0.5,sn=nq>12?[0.966,0.7,0.4][g]:(q>=6?0.55:0.966),cs=Math.sqrt(1-sn*sn);S.add(v.clone().multiplyScalar(r*cs)).add(u.clone().multiplyScalar(r*sn*Math.cos(ph))).add(w.clone().multiplyScalar(r*sn*Math.sin(ph)))}
          const d=cam.clone().sub(S),tm=d.length();d.normalize();
          if(hit(W,c.armT,S.x,S.y,S.z,d.x,d.y,d.z,tm,1)==Infinity&&hit(W,c.bodT,S.x,S.y,S.z,d.x,d.y,d.z,tm,1)==Infinity){R[kk]+=wt;if(window.CRODBG){const t=key+' '+ang+'/'+hy+' '+(ip==c.ip?'pub':ip==c.iv?'vul':'mid')+' '+kk;R.d=R.d||{};R.d[t]=(R.d[t]||0)+1}}}}}
    // 손·아래팔이 몸에 묻히거나 뜨지 않게: 뼈 자리에서 몸 앞면까지 거리(몸 앞 방향으로 잼)
    const gap=(p)=>{const t=hit(W,c.bodT,p.x+f.x*0.25,p.y+f.y*0.25,p.z+f.z*0.25,-f.x,-f.y,-f.z,0.6,0);return t==Infinity?null:t-0.25};let gk=1,gt=1;
    if(window.CRODBG==1)console.log('LOG crogap elbow      '+J.lowerarm.clone().sub(pv).applyQuaternion(gq.clone().invert()).toArray().map(x=>(x*100).toFixed(1).padStart(6)).join(''));for(const n in J){if(n=='lowerarm')continue;const g=gap(J[n]);if(window.CRODBG==1)console.log('LOG crogap '+n.padEnd(11)+J[n].clone().sub(pv).applyQuaternion(gq.clone().invert()).toArray().map(x=>(x*100).toFixed(1).padStart(6)).join('')+'  gap '+(g==null?'-':(g*100).toFixed(1)));if(g==null)continue;const tip=/_03|_tip/.test(n);R.pen+=Math.max(0,(n=='hand'?0.014:tip?0.004:0.008)-g);if(n=='hand')R.hov+=Math.max(0,g-0.03);else if(n=='middle_01')R.hov+=Math.max(0,g-0.02);else if(n=='ring_01'||n=='index_01')R.hov+=Math.max(0,g-0.028);if(/_01/.test(n))gk=Math.min(gk,g);else if(/_tip/.test(n))gt=Math.min(gt,g)}
    if(gk<1)R.hov+=Math.max(0,gk-0.025);if(gt<1)R.hov+=Math.max(0,gt-0.02);
    for(const k of [0,0.2,0.4,0.6,0.8]){const q=J.lowerarm.clone().lerp(J.hand,k),g=gap(q);if(window.CRODBG==1)console.log('LOG crogap fore'+k+'    '+q.clone().sub(pv).applyQuaternion(gq.clone().invert()).toArray().map(x=>(x*100).toFixed(1).padStart(6)).join('')+'  gap '+(g==null?'-':(g*100).toFixed(1)));if(g!=null)R.pen+=Math.max(0,0.028-g)}
    const fa=J.hand.clone().sub(J.lowerarm).normalize(),hdn=J.middle_01.clone().sub(J.hand).normalize();R.bend=Math.max(R.bend,Math.acos(Math.max(-1,Math.min(1,fa.dot(hdn))))*180/Math.PI)}
  R.cost=60*R.vis+12*R.vism+300*R.guide+3000*R.pen+1500*R.hov+1.2*Math.max(0,R.bend-(window.CROBEND??45))+2000*Math.max(0,R.miss-0.004);return R};
const NM=['dx','dy','dz','tx','tz','ux','c','pa','cl','cf','c4','sp'];
window.CROFIT=(i,s,keys,seeds,iters,seed)=>{const sa=s=='l'?1:-1;const lo=[sa*0.38-0.8,-0.6,-0.25,-0.7,-0.6,-0.5,-14,-20,-(window.CROCL??10),-12,-14,-26],hi=[sa*0.38+0.8,1.4,0.4,0.7,0.3,0.5,38,110,0,12,40,0];const cams=window.CROCAMS||CAMS.filter(c=>c[2]>=0.5);
  let a=(seed||1)*2654435761>>>0;const rnd=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};const gs=()=>{let u=0;for(let k=0;k<6;k++)u+=rnd();return (u-3)/0.707};
  const mk=x=>{const o={ax:1};NM.forEach((n,k)=>o[n]=+x[k].toFixed(3));return o};let best=null;
  for(const sd of seeds){let x=NM.map((n,k)=>Math.max(lo[k],Math.min(hi[k],sd[n]??(n=='c'?5:n=='c4'?(sd.c??5)+6:n=='sp'?-12:0)))),cx=CROCOST(i,s,keys,mk(x),cams).cost;
    for(let it=0;it<iters;it++){const sg=(window.CROSIG??0.14)*Math.pow(0.04,it/iters);const y=x.slice();const one=rnd()<0.5?Math.floor(rnd()*NM.length):-1;
      for(let k=0;k<NM.length;k++)if(one<0||one==k)y[k]=Math.max(lo[k],Math.min(hi[k],y[k]+gs()*sg*(hi[k]-lo[k])));
      const cy=CROCOST(i,s,keys,mk(y),cams).cost;if(cy<cx){x=y;cx=cy}}
    console.log('LOG croseed '+i+' '+cx.toFixed(2)+' '+JSON.stringify(mk(x)));if(!best||cx<best[0])best=[cx,x]}
  const o=mk(best[1]);console.log('LOG crofit '+i+' '+JSON.stringify(o)+' '+JSON.stringify(CROCOST(i,s,keys,o)));return o};
})();
// 치수 보기: CROGEO(i,s) — 두 점·어깨·팔 길이·손 길이·가운데 줄 몸 앞면(골반 기준, m)
window.CROGEO=(i,s)=>{const m=__S.MS[i],{T}=__S;use(i);m.g2.updateWorldMatrix(true,true);const me=m.g2.children.find(c=>c.isSkinnedMesh&&c.name=='body');
  const wp=n=>m.BB[n].getWorldPosition(new T.Vector3());const gq=m.g2.getWorldQuaternion(new T.Quaternion()).invert(),pv=wp('pelvis');const L=v=>v.clone().sub(pv).applyQuaternion(gq).toArray().map(x=>+x.toFixed(3));
  const P=me.geometry.attributes.position.array,th=m.M.bones.find(x=>x.name==='thigh_l').head;let pub=-1,vul=-1,zp=-1e9,zv=-1e9;const nv=P.length/3;
  for(let j=0;j<nv;j++){const x=P[3*j],y=P[3*j+1],z=P[3*j+2];if(Math.abs(x)<0.3&&y>th[1]-0.9&&y<th[1]+0.1&&z>zp){zp=z;pub=j}if(Math.abs(x)<0.2&&y>th[1]-1.5&&y<th[1]-0.8&&z>zv){zv=z;vul=j}}
  const sk=me.skeleton,ga=me.geometry.attributes;const sv=j=>{const p0=new T.Vector3().fromBufferAttribute(ga.position,j),v=new T.Vector3();for(let q=0;q<4;q++){const G=['getX','getY','getZ','getW'][q];const w=ga.skinWeight[G](j);if(!w)continue;const b=ga.skinIndex[G](j);v.add(p0.clone().applyMatrix4(new T.Matrix4().multiplyMatrices(sk.bones[b].matrixWorld,sk.boneInverses[b]).multiply(me.bindMatrix)).multiplyScalar(w))}return v};
  const o={pub:L(sv(pub)),vul:L(sv(vul)),sh:L(wp('upperarm_'+s)),el:L(wp('lowerarm_'+s)),wr:L(wp('hand_'+s)),ua:+wp('upperarm_'+s).distanceTo(wp('lowerarm_'+s)).toFixed(3),fa:+wp('lowerarm_'+s).distanceTo(wp('hand_'+s)).toFixed(3),
    palm:+wp('hand_'+s).distanceTo(wp('middle_01_'+s)).toFixed(3),fing:+(wp('middle_01_'+s).distanceTo(wp('middle_02_'+s))+wp('middle_02_'+s).distanceTo(wp('middle_03_'+s))*1.9).toFixed(3),wid:+wp('index_01_'+s).distanceTo(wp('pinky_01_'+s)).toFixed(3),
    thl:L(wp('thigh_l')),thr:L(wp('thigh_r')),cl:L(wp('clavicle_'+s))};console.log('LOG crogeo '+i+' '+JSON.stringify(o))};
window.CROWHO=(i,s)=>{const m=__S.MS[i],me=m.g2.children.find(c=>c.isSkinnedMesh&&c.name=='body'),sk=me.skeleton,ga=me.geometry.attributes,SI=ga.skinIndex.array,SW=ga.skinWeight.array,cnt={};
  for(let j=0;j<ga.position.count;j++){let b=0,w=0;for(let q=0;q<4;q++)if(SW[4*j+q]>w){w=SW[4*j+q];b=SI[4*j+q]}const n=sk.bones[b].name;if(/arm|hand|clav/.test(n))cnt[n]=(cnt[n]||0)+1}
  console.log('LOG crowho '+i+' '+JSON.stringify(cnt)+' bones '+sk.bones.filter(b=>/arm/.test(b.name)).map(b=>b.name).join(','))};
