// 페이지 안에서 도는 장면 시간표. window.__SC(t) 를 부르면 그 시각의 모습으로 만들고 그린다
window.__initScene=async(VO)=>{const G=__G,T=THREE,DEG=Math.PI/180,X=new T.Vector3(1,0,0),Y=new T.Vector3(0,1,0),Z=new T.Vector3(0,0,1),q=new T.Quaternion(),q2=new T.Quaternion();
 const es=G.DEDGES.filter(e=>e.name==='W 44 ST');es.forEach(e=>e.d=Math.hypot(e.mid.x-G.TSQ.x,e.mid.z-G.TSQ.z));
 const e=es.filter(e=>e.d>70).sort((a,b)=>a.d-b.d)[0],pt=G.edgeAt(e,e.len*.62),o=G.pedOffset(e,1);
 const S={x:pt.x-pt.dz*o,z:pt.z+pt.dx*o,dx:pt.dx,dz:pt.dz,n:[-pt.dz,pt.dx]},yaw0=Math.atan2(S.dx,S.dz);window.__S=S;
 const W=(f,s,y=0)=>new T.Vector3(S.x+S.dx*f+S.n[0]*s,y,S.z+S.dz*f+S.n[1]*s);
 const FITS={kay:'offknit_04',jack:'suit_02',ember:'coat',bess:'dress'};
 const IDS=['kay','jack','ember','pixie','blackred','bess','navis','deepdark','oak'],C={};
 for(const id of IDS)C[id]=await __load(id,FITS[id]);window.__C=C;
 // 목소리 → 입 모양
 const ac=new OfflineAudioContext(1,44100,44100);
 for(const v of VO){const buf=await ac.decodeAudioData(await (await fetch(v.url)).arrayBuffer());v.tr=Mouth.track(Mouth.feats(buf.getChannelData(0),buf.sampleRate,60),60,.8);v.d=buf.duration}
 const sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
 // 키프레임 보간: [[t,값...],...] → 값(부드럽게)
 const KF=(A,t)=>{if(t<=A[0][0])return A[0].slice(1);for(let i=1;i<A.length;i++)if(t<A[i][0]){const a=A[i-1],b=A[i],k=sm((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>v+(b[j+1]-v)*k)}return A[A.length-1].slice(1)};
 const LIN=(A,t)=>{if(t<=A[0][0])return A[0].slice(1);for(let i=1;i<A.length;i++)if(t<A[i][0]){const a=A[i-1],b=A[i],k=(t-a[0])/(b[0]-a[0]);return a.slice(1).map((v,j)=>v+(b[j+1]-v)*k)}return A[A.length-1].slice(1)};
 const E=Math.PI;   // 뒤로 돌기(−f 쪽)
 // 인물 계획: p 자리 [t,f,s] (직선 보간=걸음 일정), y 몸 방향 [t,각도(0=+f)], h 머리 [t,돌림,숙임,기울임](도), wv 손 흔들기 [시작,끝,팔 l|r,세기]
 const P=window.__PLAN;
 window.__SC=(t,dt,noR)=>{{const Sq=window.__S;for(const q of __G.peds){const rx=q.x-Sq.x,rz=q.z-Sq.z,f=rx*Sq.dx+rz*Sq.dz,sd=rx*Sq.n[0]+rz*Sq.n[1];if(f>-40&&f<60&&Math.abs(sd)<4.5){q.x+=Sq.dx*200;q.z+=Sq.dz*200}}}/*케이잭3: 주인공 보도 근처 행인 치우기*/for(const id of IDS){const I=C[id],pl=P.ch[id];if(!pl){I.root.visible=false;continue}I.root.visible=true;
   const [f,s]=LIN(pl.p,t),[f0,s0]=LIN(pl.p,t-.05);const [yw]=KF(pl.y,t),[yw0]=KF(pl.y,t-.05);const sp=Math.max(Math.hypot(f-f0,s-s0)/.05,Math.min(.5,Math.abs(yw-yw0)/.05*.003));/*케이잭3: 제자리 돌 때 발 떼기*/
   I.root.position.copy(W(f,s));I.root.rotation.y=yaw0+yw*DEG;G.kayModel.ch=I.ch;if(!I._ph0){I._ph0=1;I.K.ph=(I.K.ph||0)+({jack:2.3,kay:0}[id]??(id.length*1.7))}G.kayWalk(I.K,dt*(id==='jack'?.9:1),sp);/*케이잭3: 발 안 맞추기(잭 박자 다르게)*/if(id==='jack'&&P.JA){const [ax,dg]=P.JA,k=Math.min(1,sp/.8);const A=ax==='x'?X:ax==='y'?Y:Z;I.K.B.upperarm_l.quaternion.multiply(q.setFromAxisAngle(A,dg*k*DEG));I.K.B.upperarm_r.quaternion.multiply(q.setFromAxisAngle(A,-dg*k*DEG))}
   const B=I.K.B;const [hy,hp,hr]=pl.h?KF(pl.h,t):[0,0,0];
   // 말하기: 고개 살짝 끄덕
   let mo=0,rd=0;for(const v of VO)if(v.who===id&&t>=v.t&&t<v.t+v.d){const i=Math.floor((t-v.t)*60);mo=v.tr.open[i]||0;rd=v.tr.round[i]||0}
   if(I.mo)I.mo.set(mo,rd);
   B.neck_01.quaternion.multiply(q.setFromAxisAngle(Y,hy*.4*DEG)).multiply(q2.setFromAxisAngle(X,hp*.4*DEG));
   B.head.quaternion.multiply(q.setFromAxisAngle(Y,hy*.6*DEG)).multiply(q2.setFromAxisAngle(X,(hp*.6+mo*4)*DEG)).multiply(q.setFromAxisAngle(Z,hr*DEG));
   // 손 흔들기
   for(const w of (pl.wv||[])){const [a,b,sd]=w;if(t<a-.4||t>b+.5)continue;const k=Math.min(sm((t-a+.4)/.4),1-sm((t-b)/.5));I.root.updateMatrixWorld(true);__wave(I,'A',t-a,k,sd)}
  }
  // 카메라
  const c=__cam;let sh=null;for(const x of P.cam)if(t>=x.t0&&t<x.t1)sh=x;sh=sh||P.cam[P.cam.length-1];const k=(t-sh.t0)/(sh.t1-sh.t0),kk=sh.ease?sm(k):k;
  const L3=(a,b)=>a.map((v,i)=>v+(b[i]-v)*kk);
  if(sh.face){const I=C[sh.face];I.root.updateMatrixWorld(true);const hp=new T.Vector3();I.K.B.head.getWorldPosition(hp);hp.y+=sh.dy||0;
    const [d,a,u]=L3(sh.a,sh.b);const yw=I.root.rotation.y+(a||0)*DEG,base=window.__faceBase=window.__faceBase||{};const key=sh.t0;if(sh.lock){if(!base[key])base[key]=hp.clone();hp.copy(base[key])}
    c.position.set(hp.x+Math.sin(yw)*d,hp.y+u,hp.z+Math.cos(yw)*d);c.lookAt(hp.x,hp.y+(sh.ly||0),hp.z)}
  else{const a=L3(sh.a,sh.b),l=L3(sh.la,sh.lb);c.position.copy(W(a[0],a[1],a[2]));c.lookAt(W(l[0],l[1],l[2]))}
  c.fov=sh.fov||40;c.updateProjectionMatrix();
  // 손떨림 아주 약하게
  c.rotation.x+=Math.sin(t*1.3)*.0025;c.rotation.y+=Math.sin(t*.9+1)*.0025;
  if(!noR)__render()};
 return {yaw0,S}};
