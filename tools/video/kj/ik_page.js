// 게임 인물 팔 IK: 손이 갈 자리(모델 좌표)를 주면 팔 값 {r,f,e,t}를 찾아 뼈 회전(quaternion)으로 돌려줌. group_photo.html target0·solveArm을 옮김
(()=>{const T=THREE,DEG=Math.PI/180,Y=new T.Vector3(0,1,0),Z=new T.Vector3(0,0,1),q=new T.Quaternion(),q2=new T.Quaternion();
const armQ=(I,s,a)=>{const sg=s==='l'?1:-1,R=I.K.arm[s],KA=(window.__KA[I.ch]||window.__KA.kay);
  return [new T.Quaternion().setFromAxisAngle(Y,-sg*a.f*DEG).multiply(q.setFromAxisAngle(Z,sg*a.r*DEG)).multiply(q2.setFromAxisAngle(R.U,sg*a.t*DEG)),
          new T.Quaternion().setFromAxisAngle(Z,sg*(KA.fz||0)*DEG).multiply(q.setFromAxisAngle(R.E,(a.e-39)*DEG))]};
const BDof=I=>{if(I.BD)return I.BD;I.BD={};for(const b of I.M.bones)I.BD[b.name]=b;return I.BD};
function target(I,s,g){const BD=BDof(I),sg=s==='l'?1:-1,h=n=>new T.Vector3().fromArray(BD[n].head),sh=h('upperarm_'+s),Lu=h('lowerarm_'+s).distanceTo(sh),Lf=h('hand_'+s).distanceTo(h('lowerarm_'+s)),HL=h('middle_01_'+s).distanceTo(h('hand_'+s)),V=(x,y,z)=>new T.Vector3(x,y,z);
  let rot=0;if(g.includes('@')){rot=+g.split('@')[1];g=g.split('@')[0]}
  let G;
  if(g==='wave'){const e=sh.clone().add(V(sg*.9*Lu,-.18*Lu,.22*Lu)),w=e.clone().add(V(sg*.16*Lf,.96*Lf,.12*Lf));G={w,p:w.clone().add(V(sg*.1*HL,HL,0)),e,side:V(sg,0,0)}}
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
 A:{s:'r',a:'wave@-22',b:'wave@22',hz:1.3},          // 옆으로 든 팔, 아래팔 좌우
 B:{s:'r',a:'high@-16',b:'high@16',hz:1.1},          // 머리 위로 크게
 C:{s:'r',a:'mid@-14',b:'mid@14',hz:2.0},            // 가슴 높이 작게 빠르게
 D:{s:'both',a:'wave@-22',b:'wave@22',hz:1.4}};      // 두 손
// I에 손 흔들기 적용(kayWalk 뒤에). k: 섞는 정도 0~1, ph: 박자 시각
window.__wave=(I,st,ph,k,side)=>{const W=__WAVES[st],B=I.K.B;for(const s of (W.s==='both'?['r','l']:[side||W.s])){const g=x=>s==='l'?x.replace(/@(-?)/,(m,n)=>'@'+(n?'':'-')):x;const A=__ik(I,s,g(W.a)),Bq=__ik(I,s,g(W.b)),w=.5+.5*Math.sin(ph*Math.PI*2*W.hz);
  const qu=A[0].clone().slerp(Bq[0],w),ql=A[1].clone().slerp(Bq[1],w);B['upperarm_'+s].quaternion.slerp(qu,k);B['lowerarm_'+s].quaternion.slerp(ql,k)}};
})();
