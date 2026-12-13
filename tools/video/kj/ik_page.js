// 게임 인물 팔 IK: 손이 갈 자리(모델 좌표)를 주면 팔 값 {r,f,e,t}를 찾아 뼈 회전(quaternion)으로 돌려줌. group_photo.html target0·solveArm을 옮김
(()=>{const T=THREE,DEG=Math.PI/180,Y=new T.Vector3(0,1,0),Z=new T.Vector3(0,0,1),q=new T.Quaternion(),q2=new T.Quaternion();
const armQ=(I,s,a)=>{const sg=s==='l'?1:-1,R=I.K.arm[s],KA=(window.__KA[I.ch]||window.__KA.kay);
  return [new T.Quaternion().setFromAxisAngle(Y,-sg*a.f*DEG).multiply(q.setFromAxisAngle(Z,sg*a.r*DEG)).multiply(q2.setFromAxisAngle(R.U,sg*a.t*DEG)),
          new T.Quaternion().setFromAxisAngle(Z,sg*(KA.fz||0)*DEG).multiply(q.setFromAxisAngle(R.E,(a.e-39)*DEG))]};
const BDof=I=>{if(I.BD)return I.BD;I.BD={};for(const b of I.M.bones)I.BD[b.name]=b;return I.BD};
function target(I,s,g){const BD=BDof(I),sg=s==='l'?1:-1,h=n=>new T.Vector3().fromArray(BD[n].head),sh=h('upperarm_'+s),Lu=h('lowerarm_'+s).distanceTo(sh),Lf=h('hand_'+s).distanceTo(h('lowerarm_'+s)),HL=h('middle_01_'+s).distanceTo(h('hand_'+s)),V=(x,y,z)=>new T.Vector3(x,y,z);
  let rot=0;if(g.includes('@')){rot=+g.split('@')[1];g=g.split('@')[0]}
  let G;
  if(g==='wave'){const e=sh.clone().add(V(sg*.66*Lu,-.5*Lu,.48*Lu)),w=e.clone().add(V(sg*.08*Lf,.97*Lf,.1*Lf));   // 케이잭2: 위팔을 내리고 앞으로(어깨 높이 T자 → 팔꿈치가 가슴 옆)
 G={w,p:w.clone().add(V(sg*.1*HL,HL,0)),e,side:V(sg,0,0)}}
  if(g==='lift'){const e=sh.clone().add(V(sg*.3*Lu,-.93*Lu,.2*Lu)),w=e.clone().add(V(sg*.25*Lf,.45*Lf,.86*Lf));G={w,p:w.clone().add(V(sg*.15*HL,.5*HL,.85*HL)),e,side:V(sg,0,0)}}   // 케이잭2: 올리고 내릴 때 거치는 자세(팔꿈치 굽혀 손을 앞으로)
  if(g==='high'){const e=sh.clone().add(V(sg*.55*Lu,.75*Lu,.25*Lu)),w=e.clone().add(V(sg*.12*Lf,.98*Lf,.1*Lf));G={w,p:w.clone().add(V(sg*.05*HL,HL,0)),e,side:V(sg,0,0)}}
  if(g==='low'){const e=sh.clone().add(V(sg*.35*Lu,-.92*Lu,.15*Lu)),w=e.clone().add(V(sg*.12*Lf,.55*Lf,.8*Lf));G={w,p:w.clone().add(V(sg*.05*HL,.9*HL,.3*HL)),e,side:V(sg,0,0)}}
  if(g==='mid'){const e=sh.clone().add(V(sg*.5*Lu,-.75*Lu,.3*Lu)),w=e.clone().add(V(sg*.1*Lf,.9*Lf,.35*Lf));G={w,p:w.clone().add(V(sg*.05*HL,HL,.1*HL)),e,side:V(sg,0,0)}}
  if(rot&&G.e){const qq=new T.Quaternion().setFromAxisAngle(new T.Vector3(0,0,1),rot*DEG);for(const k of ['w','p']){G[k]=G[k].clone().sub(G.e).applyQuaternion(qq).add(G.e)}G.side=G.side.clone().applyQuaternion(qq)}
  return G}
window.__ik=(I,s,g)=>{I.ikc=I.ikc||{};const key=s+g;if(I.ikc[key])return I.ikc[key];const G=target(I,s,g),B=I.K.B,g2=I.K.g2,U=B['upperarm_'+s],L=B['lowerarm_'+s],u0=U.quaternion.clone(),l0=L.quaternion.clone(),v=new T.Vector3(),v2=new T.Vector3(),LIM={r:[-45,160],f:[-45,100],e:[0,145],t:[-110,110]};
  const loc=b=>{b.getWorldPosition(v);return g2.worldToLocal(v.clone())};
  const cost=a=>{const [qu,ql]=armQ(I,s,a);U.quaternion.copy(qu);L.quaternion.copy(ql);I.root.updateMatrixWorld(true);
    const hd=loc(B['hand_'+s]),md=loc(B['middle_01_'+s]),el=loc(L);let c=hd.distanceToSquared(G.w)+md.distanceToSquared(G.p)+.6*el.distanceToSquared(G.e);
    const pk=loc(B['pinky_01_'+s]),ix=loc(B['index_01_'+s]);c+=.6*(1-pk.sub(ix).normalize().dot(G.side));return c+a.t*a.t*2e-5};
  let best=null,bc=1e9;for(const r of [-40,-10,20,50,80,110,140])for(const f of [-30,0,30,60,90])for(const e of [0,35,70,105,140])for(const tw of [-90,-45,0,45,90]){const a={r,f,e,t:tw},c=cost(a);if(c<bc){bc=c;best=a}}
  for(const st of [24,12,6,3,1.5])for(let n=0,mv=true;mv&&n<12;n++){mv=false;for(const k of ['r','f','e','t'])for(const d of [st,-st]){const a={...best};a[k]=Math.min(LIM[k][1],Math.max(LIM[k][0],a[k]+d));const c=cost(a);if(c<bc-1e-6){bc=c;best=a;mv=true}}}
  const res=armQ(I,s,best);U.quaternion.copy(u0);L.quaternion.copy(l0);I.root.updateMatrixWorld(true);res.a=best;res.c=bc;I.ikc[key]=res;return res};
// 손 흔들기 스타일: 두 목표 사이를 오감
window.__WAVES={
 A:{s:'r',a:'wave@-20',b:'wave@20',hz:1.8},          // 옆으로 든 팔, 아래팔 좌우
 B:{s:'r',a:'high@-16',b:'high@16',hz:1.1},          // 머리 위로 크게
 C:{s:'r',a:'mid@-14',b:'mid@14',hz:2.0},            // 가슴 높이 작게 빠르게
 D:{s:'both',a:'wave@-22',b:'wave@22',hz:1.4}};      // 두 손
// I에 손 흔들기 적용(kayWalk 뒤에). k: 섞는 정도 0~1, ph: 박자 시각
window.__wave=(I,st,ph,k,side)=>{const W=__WAVES[st],B=I.K.B;for(const s of (W.s==='both'?['r','l']:[side||W.s])){const g=x=>s==='l'?x.replace(/@(-?)/,(m,n)=>'@'+(n?'':'-')):x;const A=__ik(I,s,g(W.a)),Bq=__ik(I,s,g(W.b)),w=.5+.5*Math.sin(ph*Math.PI*2*W.hz);
  const qu=A[0].clone().slerp(Bq[0],w),ql=A[1].clone().slerp(Bq[1],w),U=B['upperarm_'+s].quaternion,Lq=B['lowerarm_'+s].quaternion,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
  if(k>=1){U.copy(qu);Lq.copy(ql)}else{const M=__ik(I,s,'lift');if(k<.5){U.slerp(M[0],sm(k*2));Lq.slerp(M[1],sm(k*2))}else{U.copy(M[0]).slerp(qu,sm(k*2-1));Lq.copy(M[1]).slerp(ql,sm(k*2-1))}}
  // 흔드는 손은 손가락을 편다(걷기의 힘 뺀 굽힘 12~24도 → 3도)
  const sg=s==='l'?1:-1,DG=Math.PI/180;if(I.K.fk&&I.K.fk[s])['index','middle','ring','pinky'].forEach((f,i)=>{[['01',.9],['02',1.1],['03',.8]].forEach(([j,m])=>{const fb=B[f+'_'+j+'_'+s];if(fb)fb.quaternion.setFromAxisAngle(I.K.fk[s],sg*((12+4*i)*m*(1-k)+3*k)*DG)})})}
  // 흔드는 동안 고개를 흔드는 손 쪽으로 살짝 기울이고 아주 조금 끄덕(케이잭2)
  const s0=W.s==='both'?'r':(side||W.s),g0=s0==='l'?1:-1,D=Math.PI/180;B.head.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,0,1),(window.__HT??-6)*g0*k*D)).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1,0,0),(2+1.5*Math.sin(ph*Math.PI*2*W.hz))*k*D))};
})();
