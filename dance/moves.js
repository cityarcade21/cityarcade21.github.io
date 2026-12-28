/* 댄스게임 새 춤(2026-12-16 새로운춤웨이브1, 사용자 선택: 몸 웨이브 + 골반 돌리기·어깨 털기·스텝 터치·헤어 플립 "전부 다 하기").
   Moves.pose(K, t초, P, kind, v): kind 'wave'|'circle'|'shimmy'|'step'|'flip', v 후보 'A'~'D'. P.speed = 엉덩이 춤과 같은 박자 기준(박 = 1/(1.1×speed)초).
   발은 바닥 제자리(또는 정한 자리)에 두고 골반을 움직이면 다리를 거꾸로 풂(legs), 허리·가슴·목은 마디 자리(앞뒤 z·옆 x)를 정하면 각도를 거꾸로 찾음(torso).
   dance.js(Dance.build·aim·stand)가 먼저 있어야 한다 */
(function(){
const T=THREE,D=Math.PI/180,X=new T.Vector3(1,0,0),Y=new T.Vector3(0,1,0),Z=new T.Vector3(0,0,1);
const qa=new T.Quaternion(),qb=new T.Quaternion(),qc=new T.Quaternion(),qd=new T.Quaternion(),va=new T.Vector3(),vb=new T.Vector3(),vc=new T.Vector3();
/* 두 손 위(up2) 쇄골 자동 올림: 엉덩이 춤 손 UP·BOTH UP과 같은 값(hips.js, 감독11·신체오류수정1 AUTOCL). 빠지면 팔을 들 때 어깨가 처지고 겨드랑이가 꺼짐(2026-12-19 미도리댄스게임1, 어깨털기 F) */
function clUp(K,e){if(window.AUTOCL===0||!K.B.clavicle_l)return;const AC=window.AUTOCL||K.acl||[-30,.35,28],el=Math.asin(.9/Math.hypot(.3,.9,.15))/D,cc=Math.max(0,Math.min(AC[2],(el-AC[0])*AC[1]))*e*(window.CLS??1)*D;
  K.B.clavicle_l.quaternion.multiply(qd.setFromAxisAngle(Z,cc));K.B.clavicle_r.quaternion.multiply(qd.setFromAxisAngle(Z,-cc));K.root.updateMatrixWorld(true)}
const sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),cl=(v,a,b)=>v<a?a:v>b?b:v,S=Math.sin,C=Math.cos,PI2=Math.PI*2;
function rest(K){if(K.mv)return K.mv;const B=K.B,m={pz:B.pelvis.position.z,A:{}},L=n=>B[n].position.length();
  for(const s of ['l','r'])m.A[s]=new T.Vector3(K.px,K.py,m.pz).add(B['thigh_'+s].position).add(B['calf_'+s].position).add(B['foot_'+s].position);
  m.L=[L('spine_01')+L('spine_02'),L('spine_03'),L('neck_01'),L('head')];   // 골반→허리, 허리→가슴, 가슴→목, 목→머리
  return K.mv=m}
function reset(K){K.root.traverse(o=>{if(o.isBone)o.quaternion.identity()});const m=rest(K);K.B.pelvis.position.set(K.px,K.py,m.pz);if(K.B.breast_l)for(const s of ['l','r']){const b=K.B['breast_'+s];if(b.r0)b.position.copy(b.r0)}}
// 다리 거꾸로 풀기: 골반을 놓은 뒤 발목을 rest 자리(+off)에, 발바닥은 바닥과 나란히(lift>0이면 발끝으로)
function legs(K,off){const B=K.B,m=rest(K),P=B.pelvis;for(const s of ['l','r']){const Th=B['thigh_'+s],Ca=B['calf_'+s],F=B['foot_'+s],o=off&&off[s];
  const H=va.copy(Th.position).applyQuaternion(P.quaternion).add(P.position),v=vb.copy(m.A[s]);if(o){v.x+=o[0]||0;v.y+=o[1]||0;v.z+=o[2]||0}v.sub(H);const Dd=v.length();
  const len=b=>vc.copy(F.position).applyQuaternion(qa.setFromAxisAngle(X,b)).add(Ca.position).length();let b=0;
  if(Dd<len(0)){let lo=0,hi=2.6;for(let i=0;i<24;i++){const mid=(lo+hi)/2;if(len(mid)>Dd)lo=mid;else hi=mid}b=(lo+hi)/2}
  Ca.quaternion.setFromAxisAngle(X,b);const c=vc.copy(F.position).applyQuaternion(Ca.quaternion).add(Ca.position).normalize();
  const W=qb.setFromUnitVectors(c,v.normalize());Th.quaternion.copy(qc.copy(P.quaternion).invert()).multiply(W);F.quaternion.copy(qd.copy(W).multiply(Ca.quaternion)).invert();
  const tip=o&&o[3]||0;if(tip)F.quaternion.multiply(qa.setFromAxisAngle(X,tip*D));
  if(K.heel){F.quaternion.multiply(qa.setFromAxisAngle(X,K.heel.foot*D));if(B['ball_'+s])B['ball_'+s].quaternion.setFromAxisAngle(X,-(K.heel.toe||K.heel.foot)*D)}}}
/* 몸통: p = {x,y,z 골반 옮김, pt 골반 앞뒤(-: 엉덩이 뒤로), rl 골반 옆 기울기, tw 비틀기(라디안)}, n = [허리, 가슴, 목, 머리] 마디의 {x,z} 자리(서 있을 때 기준 옮김),
   hd = {p,y,r} 머리 끄덕·돌림·갸웃(따로 주면 마디 대신 이 값, 없으면 얼굴은 앞을 봄), ch = {y} 가슴 비틀기 */
function torso(K,p,n,hd,ch){const B=K.B,m=rest(K);B.pelvis.position.set(K.px+(p.x||0),K.py+(p.y||0),m.pz+(p.z||0));
  const Q=[];B.pelvis.quaternion.setFromAxisAngle(Y,p.tw||0).multiply(qa.setFromAxisAngle(Z,p.rl||0)).multiply(qb.setFromAxisAngle(X,p.pt||0));Q.push(B.pelvis.quaternion.clone());
  let px=p.x||0,pz=p.z||0;const bones=['spine_01','spine_02','neck_01','head'];   // spine_01이 골반→허리를 맡고 spine_02 → 허리→가슴, spine_03은 가슴 둘레(비틀기), 목·머리
  const ab=[];for(let i=0;i<4;i++){const nx=n[i].x||0,nz=n[i].z||0,L=m.L[i];const pit=Math.atan2(nz-pz,L),rol=-Math.atan2(nx-px,L);ab.push(new T.Quaternion().setFromAxisAngle(Z,rol).multiply(qa.setFromAxisAngle(X,pit)));px=nx;pz=nz}
  if(ch&&ch.y)ab[1].multiply(qa.setFromAxisAngle(Y,ch.y));
  // 머리: 마지막 마디는 얼굴 방향으로 바꿈(앞을 봄 + 끄덕·돌림·갸웃)
  ab[3]=new T.Quaternion().setFromAxisAngle(Y,(hd&&hd.y)||0).multiply(qa.setFromAxisAngle(X,(hd&&hd.p)||0)).multiply(qb.setFromAxisAngle(Z,(hd&&hd.r)||0));
  const set=(bn,abs,par)=>{B[bn].quaternion.copy(qc.copy(par).invert()).multiply(abs)};
  set('spine_01',ab[0],Q[0]);set('spine_02',ab[1],ab[0]);B.spine_03.quaternion.identity();
  // 목은 가슴→목 마디, 머리는 얼굴 방향
  set('neck_01',ab[2],ab[1]);set('head',ab[3],ab[2])}
const A=(K,s,u,l,w)=>{Dance.aim(K,'upperarm_'+s,'lowerarm_'+s,u,w==null?1:w);Dance.aim(K,'lowerarm_'+s,'hand_'+s,l,w==null?1:w)};
const relax=(K,k)=>{for(const s of ['l','r']){const g=s==='l'?1:-1;A(K,s,[.22*g,-1,.06+(k||0)],[.12*g,-1,.22+(k||0)])}};
const curl=(K,sd,deg)=>{const B=K.B;if(!B['pinky_01_'+sd])return;const ax=va.copy(B['pinky_01_'+sd].position).sub(B['index_01_'+sd].position).normalize(),g=sd==='l'?1:-1;
  for(const f of ['index','middle','ring','pinky'])for(const j of ['01','02','03']){const fb=B[f+'_'+j+'_'+sd];if(fb)fb.quaternion.setFromAxisAngle(ax,g*deg*D)}};

/* 손을 골반에 대기(골반 기준 자리라 골반을 따라 움직임): h = {t:[옆,위,앞] 골반 뼈 기준 모델 단위(왼손 기준, 오른손은 옆을 뒤집음), p:[팔꿈치 방향], f:[손끝 방향(몸 기준)], cu 손가락 굽힘(도)} */
const _S=new T.Vector3(),_E=new T.Vector3(),_H=new T.Vector3(),_T=new T.Vector3(),_N=new T.Vector3(),_P=new T.Vector3(),_ri=new T.Quaternion();
function handTo(K,sd,h,e){const B=K.B,g=sd==='l'?1:-1;K.root.updateMatrixWorld(true);B['upperarm_'+sd].getWorldPosition(_S);B['lowerarm_'+sd].getWorldPosition(_E);B['hand_'+sd].getWorldPosition(_H);
  const L1=_S.distanceTo(_E),L2=_E.distanceTo(_H);B.pelvis.localToWorld(_T.set(g*h.t[0],h.t[1],h.t[2]));
  _N.subVectors(_T,_S);const Dd=Math.min(_N.length(),(L1+L2)*.999);_N.normalize();const a=(L1*L1-L2*L2+Dd*Dd)/(2*Dd),hh=Math.sqrt(Math.max(0,L1*L1-a*a));
  const rq=K.root.getWorldQuaternion(new T.Quaternion());_P.set(g*h.p[0],h.p[1],h.p[2]).applyQuaternion(rq);_P.addScaledVector(_N,-_P.dot(_N)).normalize();
  _E.copy(_S).addScaledVector(_N,a).addScaledVector(_P,hh);_T.copy(_S).addScaledVector(_N,Dd);_ri.copy(rq).invert();
  const d1=_H.subVectors(_E,_S).applyQuaternion(_ri),u1=[d1.x,d1.y,d1.z];const d2=_H.subVectors(_T,_E).applyQuaternion(_ri),u2=[d2.x,d2.y,d2.z];
  Dance.aim(K,'upperarm_'+sd,'lowerarm_'+sd,u1,e);Dance.aim(K,'lowerarm_'+sd,'hand_'+sd,u2,e);
  if(h.f&&B['middle_01_'+sd])Dance.aim(K,'hand_'+sd,'middle_01_'+sd,[g*h.f[0],h.f[1],h.f[2]],e);curl(K,sd,h.cu==null?12:h.cu)}
/* ── 몸 웨이브: 머리→가슴→허리→골반→무릎 차례로 앞으로 밀었다 들어가는 물결. dl 마디 사이 늦음(박 비율), per 한 번에 드는 박 수, amp 크기, kn 무릎 굽힘, up 거꾸로(아래→위) */
/* A = 2026-12-16 사용자 선택: 아랫몸 크게(D값) + 윗몸 20%(처음 50%에서 다시 줄임, 윗몸은 골반을 따라가 덜 기울어짐) + 손 엉덩이 뒤(C) + 무릎 굽힘 60% */
const WAVE={A:{per:2,amp:.9,dl:.11,kn:2,hip:1.5,tl:.7,upk:.2,dk:.6,hand:{t:[1.35,.5,-1],p:[1,0,.3],f:[-.3,-.8,-.4]}},B:{per:4,amp:1.05,dl:.1,kn:1.6,hip:1},C:{per:1,amp:.55,dl:.13,kn:.6,hip:.6},D:{per:2,amp:.75,dl:.11,kn:.9,hip:.75,up:1}};
function wave(K,t,P,v,e){const c=WAVE[v]||WAVE.A,beat=1/(1.1*(P.speed||1.55)),ph=t/(c.per*beat)*PI2,dir=c.up?-1:1;
  const z=i=>c.amp*S(ph-dir*i*c.dl*PI2*(c.up?1:1)+(c.up?Math.PI:0)),aw=[.35,.9,1,.8,.55];   // 마디: 0 머리 1 가슴 2 허리 3 골반 4 무릎
  const u=c.upk==null?1:c.upk,zP=z(3)*aw[3]*c.hip*e,fo=c.upk==null?0:1-u,zH=z(0)*aw[0]*u*e+zP*fo,zC=z(1)*aw[1]*u*e+zP*fo,zW=z(2)*aw[2]*u*e+zP*fo,kq=.5+.5*S(ph-dir*4*c.dl*PI2+(c.up?Math.PI:0));
  const sway=.12*S(ph/2)*e,drop=-(.25+c.kn*.55*kq)*(c.dk||1)*e;
  torso(K,{x:sway,y:drop,z:zP,pt:-(c.tl||.35)*zP},[{x:sway*.6,z:zW},{x:sway*.3,z:zC},{x:0,z:zC*.6+zH*.4},{}],{p:-.25*(zC-zW),y:0,r:.04*S(ph/2)*e});
  legs(K);if(c.hand){for(const sd of ['l','r'])handTo(K,sd,c.hand,e)}else relax(K,.04*S(ph-dir*1.5*c.dl*PI2))}
/* ── 골반 돌리기: 골반으로 원(8자)을 그리고 가슴은 거의 제자리. r 옆 폭, f 앞뒤 폭, per 한 바퀴 박 수, sq 무릎, eight 8자, arms 'hip'|'up2'|'relax' */
/* 6개 값(2026-12-16 사용자 "골반 돌리기도 같은 방식"): speed 빠르기 · bounce 원 한 바퀴에 네 번 탁 치는 정도 + 박마다 몸 통통 · sway 원 옆 폭 · drop 무릎 굽힘 ·
   twist 골반 비틀기(원 따라 허리를 돌림) · flow .5 아래 둥근 원, 위로 갈수록 8자. 모양(팔): A 손 허리 옆 · B 두 손 위로 · C 손 엉덩이 뒤 · D 팔 벌리고 */
const CIRC={A:{per:2,hand:{t:[1.75,.9,.15],p:[1,0,-.6],f:[-.2,-.45,.85]}},B:{per:2,arms:'up2'},C:{per:2,hand:{t:[1.35,.5,-1],p:[1,0,.3],f:[-.3,-.8,-.4]}},D:{per:2,arms:'open'}};
function circle(K,t,P,v,e){const c=CIRC[v]||CIRC.A,q=k=>P[k]==null?.5:P[k],lp=(a,b,x)=>a+(b-a)*x,beat=1/(1.1*(P.speed||1.55)),u=t/(c.per*beat);
  const kk=q('bounce'),w=u*PI2,ph=w+kk*.55*S(4*w)/4*4*.25;   // 박마다 탁: 각도를 네 번 앞당겼다 머묾
  const R=lp(.3,.85,q('sway'))*e,F=R*.75,fl=q('flow'),ei=fl<.5?0:(fl-.5)*2;
  const x=R*S(ph),z=F*((1-ei)*C(ph)+ei*S(2*ph)*.8);
  const bob=lp(0,.35,kk)*Math.abs(S(u*c.per*Math.PI))*e,sq=lp(.2,1.8,q('drop'))*e,tw=lp(0,.18,q('twist'))*S(ph+.6)*e;
  torso(K,{x,y:-(sq+bob),z,pt:-.5*z,rl:-.12*x,tw},[{x:x*.45,z:z*.4},{x:x*.12,z:z*.08},{x:0,z:0},{}],{p:0,y:-tw*.5,r:.05*x},{y:-tw*.8});legs(K);
  if(c.arms==='up2'){clUp(K,e);for(const s of ['l','r']){const g=s==='l'?1:-1;A(K,s,[.3*g,.9,.15],[-.55*g,.95,.2],e);curl(K,s,20)}}
  else if(c.arms==='open'){for(const s of ['l','r']){const g=s==='l'?1:-1;A(K,s,[.95*g,-.25,.25],[.75*g,.35,.55],e);curl(K,s,25)}}
  else if(c.hand){for(const sd of ['l','r'])handTo(K,sd,c.hand,e)}else relax(K,.05)}
/* ── 어깨 털기: 어깨(가슴)를 앞뒤로 번갈아 빠르게. n 박마다 털기 수, a 세기, ln 숙임, dip 내려갔다 올라옴(박 수), open 팔 벌림 */
/* 2026-12-16 사용자 "어깨털기부터 6개항목다르게": A 서서 · B 팔 벌리고 · C 상체 숙여 · D 손 허리 옆 · E 내려갔다 올라오며 팔 벌림 · F 두 손 머리 위 */
const SHIM={A:{n:2,a:9,ln:0},B:{n:2,a:9,ln:0,open:1},C:{n:2,a:11,ln:28},D:{n:2,a:10,ln:8,hand:{t:[1.75,.9,.15],p:[1,0,-.6],f:[-.2,-.45,.85]}},E:{n:2,a:9,ln:6,dip:8,open:1},F:{n:2,a:9,ln:-4,up2:1}};
/* 6개 값(2026-12-16 사용자 "bcd로 6개항목값이 다르게", 게임 화면 SPEED·BOUNCE·SWAY·DROP·TWIST·FLOW, 모두 0~1 무작위·speed 1.4~1.7):
   speed 털기 빠르기 · bounce 털기가 탁탁 끊기는 정도 + 박마다 몸 통통 · sway 좌우로 몸 옮기기 · drop 무릎 굽힘 · twist 털기 세기(어깨 돌림) · flow .5 아래 계속 털기, 위는 털다 멈추기(박 단위) */
function shimmy(K,t,P,v,e){const c=SHIM[v]||SHIM.A,q=k=>P[k]==null?.5:P[k],lp=(a,b,x)=>a+(b-a)*x,sp=P.speed||1.55,beat=1/(1.1*sp),u=t/beat;
  const ph=u*PI2*c.n/2,kk=lp(1.2,4,q('bounce')),s0=Math.tanh(kk*S(ph))/Math.tanh(kk);
  const fl=q('flow'),gate=fl<.5?1:(()=>{const f=u%2,on=f<1?1:0,w=lp(1,.15,(fl-.5)*2);return on?sm(Math.min(1,f/.12))*sm(Math.min(1,(1-f)/.12))+(1-sm(Math.min(1,f/.12))*sm(Math.min(1,(1-f)/.12)))*w:w})();
  const y=lp(5,16,q('twist'))*D*s0*gate*e*(c.a/9);
  const bob=lp(0,.4,q('bounce'))*Math.abs(S(u*Math.PI))*e,sx=lp(0,.7,q('sway'))*S(u*Math.PI/2)*e,drop=lp(.15,1.7,q('drop'))*e;
  const dp=c.dip?(.5-.5*C(t/(c.dip*beat)*PI2))*1.6*e:0,ln=c.ln*D*e,Lc=rest(K).L;
  /* 반동(2026-12-16 댄스게임12 사용자 "어깨털기할 때 반동 때문에 엉덩이도 좀 흔들려야"): 어깨와 반대로 골반이 조금 늦게 돌고(rtw) 옆으로 툭 밀리며(rx) 기울어짐(rrl). rc 세기(0 = 예전) */
  const rc=P.rc??c.rc??0,s1=Math.tanh(kk*S(ph-.45))/Math.tanh(kk),yb=lp(5,16,q('twist'))*D*s1*gate*e*(c.a/9),RC=window.__RC||[.55,.06,3];
  const rtw=-yb*RC[0]*rc,rx=RC[1]*rc*s1*gate*e,rrl=RC[2]*D*rc*s1*gate*e;
  torso(K,{x:sx+rx,y:-(drop+dp+bob),z:0,pt:0,rl:-.05*sx+rrl,tw:rtw},[{x:sx*.8,z:Math.tan(ln*.4)*Lc[0]},{x:sx*.7,z:Math.tan(ln*.4)*Lc[0]+Math.tan(ln)*Lc[1]},{x:sx*.65,z:Math.tan(ln*.4)*Lc[0]+Math.tan(ln)*(Lc[1]+Lc[2])},{}],{p:-ln*.6,y:-y*.35,r:.05*sx},{y});legs(K);
  for(const s of ['l','r']){const g=s==='l'?1:-1;K.B['clavicle_'+s].quaternion.setFromAxisAngle(Y,g*y*.9)}
  if(c.open){const k=P.op??.5,mx=(a0,a1,a2)=>a0.map((x,i)=>k<.5?x+(a1[i]-x)*k*2:a1[i]+(a2[i]-a1[i])*(k-.5)*2);   // op 0 팔 내려 살짝 벌림 · .5 예전(어깨 아래로 벌림) · 1 어깨 높이로 활짝(2026-12-16 댄스게임12 사용자 "팔오픈정도도 랜덤")
    for(const s of ['l','r']){const g=s==='l'?1:-1;A(K,s,mx([.45*g,-.85,.3],[.95*g,-.25,.25],[.97*g,.12,.2]),mx([.2*g,-.45,.85],[.75*g,.35,.55],[.85*g,.5,.15]),e);curl(K,s,25)}}
  else if(c.hand){for(const sd of ['l','r'])handTo(K,sd,c.hand,e)}
  else if(c.up2){clUp(K,e);for(const s of ['l','r']){const g=s==='l'?1:-1;A(K,s,[.3*g,.9,.15],[-.55*g,.95,.2],e);curl(K,s,20)}}
  else relax(K,.15)}
/* ── 스텝 터치: 옆으로 한 발 디디고 다른 발을 붙임(두 박에 한 쪽). w 걸음 폭, arms 'clap'|'swing'|'point'|'relax', bo 무릎 튕김 */
const STEP={A:{w:1.1,arms:'clap',bo:.35},B:{w:1.2,arms:'swing',bo:.35},C:{w:1.1,arms:'point',bo:.35},D:{w:.9,arms:'relax',bo:.8}};
function step(K,t,P,v,e){const c=STEP[v]||STEP.A,beat=1/(1.1*(P.speed||1.55)),u=t/beat,k=Math.floor(u/2),f=(u/2)%1,side=k%2?-1:1;
  /* 한 걸음(두 박): 앞 박 = 디딤발이 옆으로 옮김, 뒷 박 = 다른 발이 따라와 붙음. 골반 중심 = 두 발 가운데 */
  const W=c.w*e,mv=sm(cl(f/.5,0,1)),fol=sm(cl((f-.5)/.5,0,1)),start=-side*W/2;   // 발 자리: 걸음 시작 때 두 발은 start 쪽에 모여 있음
  const lead=side>0?'l':'r',foll=side>0?'r':'l';   // 왼쪽(+x)으로 갈 땐 왼발이 먼저
  const lx=start+side*W*mv,fx=start+side*W*fol,lift=s=>.45*S(Math.PI*s)*e;
  const off={};off[lead]=[lx,lift(mv),0,-8*S(Math.PI*mv)];off[foll]=[fx,lift(fol)*.7,0,-12*S(Math.PI*fol)];
  const cx=(lx+fx)/2,bnc=c.bo*(.5-.5*C(u*PI2))*e;
  torso(K,{x:cx,y:-(.35+bnc)*e,z:0,rl:-.04*side*S(Math.PI*f)},[{x:cx*.9,z:0},{x:cx*.85,z:0},{x:cx*.85,z:0},{}],{p:.04*S(u*PI2),y:.12*side*e,r:-.06*side*S(Math.PI*f)});legs(K,off);
  if(c.arms==='clap'){const cl2=.5+.5*C(u*PI2);for(const s of ['l','r']){const g=s==='l'?1:-1;A(K,s,[.35*g,-.55,.75],[-.55*g*cl2-.1*g,.45,.75],e);curl(K,s,8)}}
  else if(c.arms==='swing'){for(const s of ['l','r']){const g=s==='l'?1:-1,sw=S(u*Math.PI)*g;A(K,s,[.35*g,-.85,.35*sw],[.2*g,-.4,.8+.3*sw],e);curl(K,s,35)}}
  else if(c.arms==='point'){const up=side>0?'l':'r';for(const s of ['l','r']){const g=s==='l'?1:-1;if(s===up){const k2=S(Math.PI*f);A(K,s,[.45*g,.2+.7*k2,.3],[.25*g,.4+.6*k2,.25],e)}else A(K,s,[.3*g,-.7,.4],[-.3*g,.2,.85],e);curl(K,s,60)}}
  else relax(K,.1)}
/* ── 헤어 플립: 엉덩이를 옆으로 내밀며 손으로 머리를 쓸어 올리고 고개를 젖힘. per 한 번 박 수, alt 좌우 번갈아, both 두 손, pop 엉덩이 내밂 */
const FLIP={A:{per:2,pop:.6},B:{per:2,pop:.6,alt:1},C:{per:2,pop:.5,both:1},D:{per:4,pop:.9}};
function flip(K,t,P,v,e){const c=FLIP[v]||FLIP.A,beat=1/(1.1*(P.speed||1.55)),u=t/(c.per*beat),k=Math.floor(u),f=u%1,side=c.alt&&k%2?-1:1;
  /* 한 번: 0~.35 손이 이마 앞으로 올라감, .35~.65 머리 위를 쓸며 뒤로 + 고개 젖힘, .65~1 손 내림 */
  const up=sm(cl(f/.35,0,1)),sw=sm(cl((f-.3)/.35,0,1)),dn=sm(cl((f-.65)/.35,0,1)),arm=up*(1-dn),tilt=sw*(1-dn);
  const hp=c.pop*side*(.5+.5*S(f*PI2-Math.PI/2))*e,x=hp;
  torso(K,{x,y:-.35*e,z:0,rl:-.18*x,tw:-.08*side*tilt},[{x:x*.4,z:0},{x:x*.1,z:-.1*tilt},{x:-.05*side*tilt,z:-.25*tilt},{}],{p:-.5*tilt*e,y:.2*side*tilt*e,r:.12*side*tilt*e});legs(K);
  const hand=s=>{const g=s==='l'?1:-1;   // 팔 길: 아래 → 이마 앞 → 머리 위·뒤
    const u0=[.22*g,-1,.06],u1=[.25*g,.55,.75],u2=[.35*g,.95,-.15],l0=[.12*g,-1,.22],l1=[-.6*g,.6,.3],l2=[-.7*g,.4,-.55],mix=(a,b,w)=>a.map((x,i)=>x+(b[i]-x)*w);
    const U=mix(mix(u0,u1,up),u2,sw),L=mix(mix(l0,l1,up),l2,sw);A(K,s,mix(U,u0,dn),mix(L,l0,dn),e);curl(K,s,15*arm)};
  const sd=side>0?'r':'l';for(const s of ['l','r'])if(c.both||s===sd)hand(s);else{const g=s==='l'?1:-1;A(K,s,[.25*g,-1,.02],[.1*g,-1,.2],e)}}
const F={wave,circle,shimmy,step,flip};
function pose(K,t,P,kind,v,dur){reset(K);Dance.stand(K,0);const e=sm(Math.min(1,t/.8))*(dur?sm(Math.min(1,(dur-t)/.6)):1);(F[kind]||wave)(K,t,P,v||'A',e);K.root.position.y=(K.y0||0)+(K.heel?K.heel.lift/.11:0);K.root.updateMatrixWorld(true);if(Dance.tube)Dance.tube(K)}
window.Moves={pose,KINDS:Object.keys(F),V:{wave:WAVE,circle:CIRC,shimmy:SHIM,step:STEP,flip:FLIP}};
})();
