/* 메인 게임 엉덩이 춤(index.html kayShake, 2026-12-13 "엉덩이춤2" 사용자 승인판)을 댄스경연대회에서 그대로 쓰려고 옮긴 것.
   2026-12-13 사용자 요청 "메인게임에 엉덩이춤 업데이트된거 패치". 아래 함수 몸통은 index.html에서 그대로 복사했다(python3 tools/dance_sync_hips.py로 다시 만들 수 있음).
   DanceHips.pose(K, t, P, dur): t 춤 시작 뒤 초, dur 춤 길이(초). P.speed(1.40~1.70) = 메인 게임 박자(HIPS.c.f)에 곱하는 배율의 기준 → f = .55 × speed
   (메인 게임 f .825 = .55의 1.5배), P.bounce(0~1) = 좌우 탄력(els 3의 k: 1 + 3 × bounce, 메인 게임 k 2.5 ≈ 0.5). 끝나기 직전 툭 치고 팔을 내리는 것도 메인 게임과 같다 */
(function(){
const THREE=window.THREE,clamp=(v,a,b)=>v<a?a:v>b?b:v,_kX=new THREE.Vector3(1,0,0),_kY=new THREE.Vector3(0,1,0),_kZ=new THREE.Vector3(0,0,1),DEG=Math.PI/180;
const _uv=new THREE.Vector3(),_uv2=new THREE.Vector3(),_uq=new THREE.Quaternion(),_uq2=new THREE.Quaternion(),_uq3=new THREE.Quaternion();let shake=0;
/*SYNC*/
function aimBone(K,bn,cn,d,wt){if(wt<=0)return;const b=K.B[bn],c=K.B[cn];K.root.updateMatrixWorld(true);
  b.getWorldPosition(_uv);c.getWorldPosition(_uv2);const cur=_uv2.sub(_uv).normalize(),tg=_uv.set(d[0],d[1],d[2]).normalize().applyQuaternion(K.root.quaternion);
  _uq.setFromUnitVectors(cur,tg);b.getWorldQuaternion(_uq2);_uq.multiply(_uq2);b.parent.getWorldQuaternion(_uq3).invert();_uq3.multiply(_uq);b.quaternion.slerp(_uq3,wt)}
/* 손바닥을 뒤통수에 대기(2026-12-13 사용자 '뒷통수에 양손바닥을 대는'): 손끝은 가운데·위로(hfx·hfy·hfz), 손바닥은 앞(머리 쪽), 엄지는 아래. 손가락은 거의 폄(hcu도) */
const _plm=new THREE.Matrix4(),_plm2=new THREE.Matrix4(),_plv=[0,1,2,3,4].map(()=>new THREE.Vector3()),_plq=new THREE.Quaternion();
function palmOn(K,sd,sg,c,wt){const B=K.B,h=B['hand_'+sd],[m,a,dW,nW,aW]=_plv;K.root.updateMatrixWorld(true);
  m.copy(B['middle_01_'+sd].position).normalize();a.copy(B['pinky_01_'+sd].position).sub(B['index_01_'+sd].position);a.addScaledVector(m,-a.dot(m)).normalize();
  const rq=K.root.getWorldQuaternion(_plq);dW.set(-sg*(c.hfx??.8),c.hfy??.6,c.hfz??.15).normalize().applyQuaternion(rq);(c.hn?nW.set(c.hn[0],c.hn[1],c.hn[2]):nW.set(0,0,1)).applyQuaternion(rq);
  aW.crossVectors(dW,nW).multiplyScalar(sg*(c.hp??1)).normalize();nW.crossVectors(dW,aW);
  _plm.makeBasis(dW,aW,nW);_plm2.makeBasis(m,a,_plv[3].set(0,0,0).crossVectors(m,a));_plm.multiply(_plm2.transpose());
  _uq.setFromRotationMatrix(_plm);h.parent.getWorldQuaternion(_uq3).invert();_uq3.multiply(_uq);h.quaternion.slerp(_uq3,wt);
  const cu=(c.hcu??6)*DEG;['index','middle','ring','pinky'].forEach(f=>{for(const j of ['01','02','03']){const fb=B[f+'_'+j+'_'+sd];if(fb)fb.quaternion.setFromAxisAngle(K.fk[sd],sg*cu)}})}
const HIPS=window.__HS={dur:6,r:30,n:12,c:{iso:1,up:0.85,f:0.825,els:3,k:2.5,rl:15,sw:0.08,tw:6,cs:1,pbs:0,ft:3,fin:0.12,pc:0,bb:0,fb:0,sq:35,ln:5,hl:1,hand:'head',hit:0.9,ha:1.8,hd:1,ob:2,palm:1,hx:0.13,hy:0.0,hz:0.12,hfx:0.9,hfy:0.35,hfz:0.1,rel:0.75,rm:2},cd:{iso:1,up:0.85,f:0.825,els:3,k:2.5,rl:24,sw:0.08,tw:6,cs:1,pbs:0,ft:3,fin:0.12,pc:0,bb:0,fb:0,sq:35,ln:5,hl:1,hand:'head',hit:0.9,ha:1.3,hd:1,ob:2,palm:1,hx:0.13,hy:0.0,hz:0.12,hfx:0.9,hfy:0.35,hfz:0.1,rel:0.75,rm:2}};   // 2026-12-13 엉덩이춤2 사용자 승인: 양옆만·무릎 35 고정·윗몸 고정(가슴 15% 따라감 up .85)·두 손바닥 뒤통수(palm)·발 모음·끈적한 그루브(els 3)·끝에 강하게 치기(hit)·박자 1.5배(f .55→.825)·끝날 때 손이 귀 옆→가슴 앞으로 내려옴(rm 2, 사용자 선택 B). cd는 드레스(rl 24·ha 1.3) dur 흔드는 시간(초)·r 행인을 부르는 거리(m)·n 최대 인원
const _kik=[0,0,0,0,0,0].map(()=>new THREE.Vector3()),_hv=new THREE.Vector3(),_hv2=new THREE.Vector3(),_hv3=new THREE.Vector3(),_hq=new THREE.Quaternion(),_hq2=new THREE.Quaternion();
function kayShake(K,w,dt){
  const F=window.__hf;let t,e;if(F){t=F.t;e=1}else{if(!(w.hs>0)){if(K.hsOn){K.hsOn=0;K.fc=-1;if(K.px0!==undefined)K.B.pelvis.position.x=K.px0;if(K.pz0!==undefined)K.B.pelvis.position.z=K.pz0;K.B.spine_02.quaternion.identity()}return}t=w.hst||0;e=Math.min(1,t*4,w.hs*4)}K.hsOn=1;
  const c=(F&&F.c)||(window.__bessFit==='dress'&&HIPS.cd)||HIPS.c,B=K.B,q=_uq,s=Math.sin(t*c.f*6.2832),s2=Math.sin(t*c.f*12.566),sq=(c.sq||0)*DEG*e,ln=(c.ln||0)*DEG*e;
  // shp: 좌우 물결 모양(1보다 작으면 끝에서 머무르는 '내밀기'), el: 앞뒤를 탄력 있게(빠르게 튕기고 살짝 넘쳤다 돌아옴, ob 넘침 세기), pb: 앞뒤에 맞춰 골반 오르내림(m)
  // els: 좌우도 탄력 있게(ek 넘어가는 데 드는 박 비율), pbs: 좌우로 옮겨 갈 때 골반이 살짝 내려갔다 내밀 때 올라옴(m), ft: 발 모으기(도, 3 = 예전)
  const ph=(t*c.f)%1,ob=c.ob??1.7,bo=k=>{k=Math.min(1,k)-1;return 1+(ob+1)*k*k*k+ob*k*k},ek=c.ek??.35,wv=x=>x<.5?-1+2*bo(x/ek):1-2*bo((x-.5)/ek);
  // els 3: 부드럽게 이어지는 좌우(k 클수록 옆에서 조금 머묾), 옆에 닿을 때마다 무릎이 부드럽게 내려갔다 올라옴(pbs) / els 2: 튕기듯 내밀고 출렁이며 멈춤(dmp 잦아드는 빠르기, osc 출렁임 수), 박마다 무릎이 쿵 내려갔다 올라옴(pbs m, dk 내려갔다 오는 박 비율)
  const p4=(ph+.75)%1,kk=(p4%.5)/.5,elo=k=>1-Math.exp(-(c.dmp??5)*k)*Math.cos((c.osc??4)*Math.PI*k);
  const ue=c.el===2?Math.tanh((c.k??1.6)*Math.cos(t*c.f*6.2832))/Math.tanh(c.k??1.6):c.el?wv(ph):Math.cos(t*c.f*6.2832);let sp=c.els===3?Math.tanh((c.k??1.6)*s)/Math.tanh(c.k??1.6):c.els===2?(p4<.5?-1+2*elo(kk):1-2*elo(kk)):c.els?wv(p4):c.shp?Math.sign(s)*Math.pow(Math.abs(s),c.shp):s;
  // hit: 끝나기 hit초 전부터 한쪽으로 크게 툭 쳐서 멈춤(ha 배, hd 방향 ±1, 0.15초 안에 넘쳤다 돌아옴), 칠 때 화면 살짝 흔들림
  let hk=0;if(c.hit&&!F&&w.hs<c.hit){hk=Math.min(1,(c.hit-w.hs)/.15);sp+=((c.ha??1.8)*(c.hd??1)*bo(hk)-sp)*hk;if(!K.hitDone){K.hitDone=1;shake=Math.max(shake,.25)}}else if(!F&&w.hs>=(c.hit||0))K.hitDone=0;
  const dip=hk?(1-hk)*s*s+hk*1.6*bo(hk):c.els===3?s*s:c.els===2?Math.sin(Math.PI*Math.min(1,kk/(c.dk??.4))):1-Math.min(1,Math.abs(sp));
  const rl=(c.rl||0)*DEG*sp*e,tw=(c.tw||0)*DEG*sp*e,sw=(c.sw||0)*sp*e,bb=((c.bb||0)*Math.abs(s2)+(c.pb||0)*(1-ue)/2+(c.pbs||0)*dip)*e,LL=K.Lt+K.Lc,sc=K.g2.scale.x||1;
  B.pelvis.position.y=K.py-LL*(1-Math.cos(sq))-bb/sc;B.pelvis.position.x=(K.px0??(K.px0=B.pelvis.position.x))+sw/sc;const fz=(c.fb||0)*sp*e;B.pelvis.position.z=(K.pz0??(K.pz0=B.pelvis.position.z))+fz/sc;   // fb: 엉덩이 앞뒤로 내밀기(m)
  B.pelvis.quaternion.setFromAxisAngle(_kY,tw).multiply(q.setFromAxisAngle(_kZ,rl));
  const iso=c.iso?_uq3.copy(B.pelvis.quaternion.multiply(q.setFromAxisAngle(_kX,((c.px||0)*s2+(c.pc||0)*ue)*DEG*e))).invert():null;   // iso: 엉덩이만(골반이 돈 만큼 허리·다리를 되돌려 윗몸·다리는 제자리). px 골반 앞뒤 까딱(도, 두 배 박자)·pc 골반 앞뒤(도, 좌우와 1/4박 어긋나 둥글게 돌림)
  const la=Math.asin(clamp(sw/sc/LL,-.5,.5));   // 골반을 옆으로 민 만큼 다리를 기울여 발은 제자리
  if(iso){   // 발은 제자리: 골반이 돌아 엉덩이 관절이 움직인 만큼 무릎 굽힘과 허벅지 방향을 다시 풀어 발목을 원래 자리에 둔다
    for(const sd of ['l','r']){const sg=sd==='l'?1:-1,T=B['thigh_'+sd],C=B['calf_'+sd],Ft=B['foot_'+sd],qT=_hq.setFromAxisAngle(_kX,-sq).multiply(q.setFromAxisAngle(_kZ,-sg*(c.ft??3)*DEG));
      const v0=_hv.copy(Ft.position).applyQuaternion(q.setFromAxisAngle(_kX,2*sq)).add(C.position).applyQuaternion(qT);if(c.fin)v0.x-=sg*c.fin/sc;   // fin: 발만 안쪽으로 모음(m, 무릎은 덜 모여 부딪치지 않음)
      const d=_hv2.copy(T.position).applyQuaternion(B.pelvis.quaternion).sub(T.position);d.x+=sw/sc;d.y-=bb/sc;d.z+=fz/sc;const v=d.multiplyScalar(-1).add(v0);
      const Lt=C.position.length(),Lc=Ft.position.length(),ang=D=>Math.acos(clamp((Lt*Lt+Lc*Lc-D*D)/(2*Lt*Lc),-1,1)),bend=Math.max(0,2*sq+ang(v0.length())-ang(Math.min(v.length(),(Lt+Lc)*.999)));
      const v1=_hv3.copy(Ft.position).applyQuaternion(C.quaternion.setFromAxisAngle(_kX,bend)).add(C.position).applyQuaternion(qT).normalize();
      const W=_hq2.setFromUnitVectors(v1,v.normalize()).multiply(qT);T.quaternion.copy(iso).multiply(W);Ft.quaternion.copy(W).multiply(C.quaternion).invert();
      if(K.heel)Ft.quaternion.multiply(q.setFromAxisAngle(_kX,K.heel.foot*DEG))}}
  else for(const sd of ['l','r']){const sg=sd==='l'?1:-1;
    (iso?B['thigh_'+sd].quaternion.copy(iso).multiply(_uq2.setFromAxisAngle(_kZ,-la)):B['thigh_'+sd].quaternion.setFromAxisAngle(_kZ,-rl-la)).multiply(q.setFromAxisAngle(_kX,-sq-ln*.0)).multiply(_uq2.setFromAxisAngle(_kZ,-sg*3*DEG));
    B['calf_'+sd].quaternion.setFromAxisAngle(_kX,2*sq);B['foot_'+sd].quaternion.setFromAxisAngle(_kX,-sq).multiply(q.setFromAxisAngle(_kZ,la));
    if(K.heel)B['foot_'+sd].quaternion.multiply(q.setFromAxisAngle(_kX,K.heel.foot*DEG))}
  B.spine_01.quaternion.setFromAxisAngle(_kZ,-rl*.7).multiply(q.setFromAxisAngle(_kX,ln*.6)).multiply(_uq2.setFromAxisAngle(_kY,-tw*.6));
  B.spine_02.quaternion.setFromAxisAngle(_kZ,-rl*.3).multiply(q.setFromAxisAngle(_kX,ln*.4));
  if(iso){const Ls=B.spine_02.position.length()+B.spine_03.position.length()+(B.neck_01?B.neck_01.position.length():0),cs=Math.asin(clamp(sw/sc/Ls,-.6,.6))*(c.cs??0);const cz=Math.asin(clamp(-fz/sc/Ls,-.6,.6))*(c.cs??0);   // cs: 골반을 옆으로 민 만큼 허리를 반대로 굽혀 가슴은 가운데(1 = 다)
    const s3q=c.up?_hq.copy(B.spine_03.quaternion):null,setW=a=>{B.spine_01.quaternion.copy(iso).multiply(q.setFromAxisAngle(_kZ,a)).multiply(_uq2.setFromAxisAngle(_kX,ln*.6+cz));if(s3q)B.spine_03.quaternion.copy(s3q).premultiply(q.setFromAxisAngle(_kZ,-a))};
    B.spine_02.quaternion.setFromAxisAngle(_kX,ln*.4);setW(cs);
    if(c.up&&Math.abs(sw)>1e-4){   // up: 윗몸 고정(2026-12-13 사용자 '상체는 움직이지 말고 엉덩이만') — 허리만 S자로 굽혀 가슴 자리를 골반 원래 자리 위에 둠(가슴 자리를 재서 두 번 맞춤)
      const P=B.pelvis.parent,cx=()=>{B.spine_03.updateWorldMatrix(true,false);return P.worldToLocal(B.spine_03.getWorldPosition(_hv3)).x-K.px0-(1-Math.min(1,c.up))*sw/sc};   // up이 1보다 작으면 가슴이 엉덩이를 (1-up)만큼 따라감(2026-12-13 사용자 '아주 미세하게 탄력에 맞춰')
      let a0=0,f0=cx(),a1=Math.asin(clamp(sw/sc/(B.spine_02.position.length()+B.spine_03.position.length()),-.6,.6));setW(a1);let f1=cx();
      for(let i=0;i<2&&Math.abs(f1-f0)>1e-6;i++){const a2=clamp(a1-f1*(a1-a0)/(f1-f0),-1,1);a0=a1;f0=f1;a1=a2;setW(a1);f1=cx()}}
    else if(cs)B.head.quaternion.multiply(q.setFromAxisAngle(_kZ,-cs));if(c.hl)B.head.quaternion.multiply(q.setFromAxisAngle(_kX,-(ln+cz)*c.hl))}   // hl: 숙인 만큼 고개를 들어 앞을 봄(1 = 다)else B.head.quaternion.multiply(q.setFromAxisAngle(_kZ,rl*.3));
  let ru=0;if(c.rel&&!F){e=Math.min(1,t*4,w.hs/c.rel);if(c.rm&&w.hs<c.rel){ru=1-e;e=1-Math.max(0,(ru-.55)/.45)**1.5}}   // rm: 내리는 길(1 뒷머리→목 뒤, 2 귀 옆→가슴 앞, 3 목 옆→어깨). ru 0→1 동안 손 목표를 길 따라 옮기고 뒤쪽 45%에서 팔을 놓음(2026-12-13)
  const RP={1:[[.1,-.06,-.13],[.11,-.2,-.09]],2:[[.15,-.02,.02],[.13,-.24,.16]],3:[[.15,-.1,-.04],[.17,-.26,0]]}[c.rm];   // rel: 팔은 끝나기 rel초 전부터 천천히 내림(0.25초에 확 벌어지며 내려가던 것 고침, 2026-12-13)
  const H=c.hand,mix=(a,b)=>[a[0]*e+b[0]*(1-e),a[1]*e+b[1]*(1-e),a[2]*e+b[2]*(1-e)];
  if(H==='hip0'){const hz=window.HIPZ??.12,ux=window.HIPUX??.55;   // hz .2→.12: 손끝이 허리 옆 옷을 뚫고 점으로 비침(칵테일 드레스, 2026-12-15 댄스게임6)
  aimBone(K,'upperarm_r','lowerarm_r',[-ux,-.8,-.2],e);aimBone(K,'lowerarm_r','hand_r',[.85,-.35,hz],e);aimBone(K,'upperarm_l','lowerarm_l',[ux,-.8,-.2],e);aimBone(K,'lowerarm_l','hand_l',[-.85,-.35,hz],e)}
  else if(H==='knee'){aimBone(K,'upperarm_r','lowerarm_r',[-.12,-.75,.65],e);aimBone(K,'lowerarm_r','hand_r',[.05,-.95,.3],e);aimBone(K,'upperarm_l','lowerarm_l',[.12,-.75,.65],e);aimBone(K,'lowerarm_l','hand_l',[-.05,-.95,.3],e)}
  else if(H==='kik'||H==='head'||H==='hip'||H==='up'){const HP=H==='hip'||H==='up';   // up: 들지 않은 왼손은 허리손과 같게(2026-12-15 댄스게임7)   // 팔 두 마디 IK. kik: 손으로 무릎 짚기(무릎 위 ku·바깥 ko·앞 kf m, 팔꿈치 바깥 뒤로) / head: 두 손으로 뒷머리 잡기(머리 뼈에서 옆 hx·위 hy·뒤 hz m, 팔꿈치 옆으로 활짝)
    K.root.updateMatrixWorld(true);const ri=_hq2.copy(K.root.quaternion).invert(),[S,E,T,N,P,X]=_kik,bd=v=>[v.x,v.y,v.z];
    for(const sd of (H==='up'?['l']:['l','r'])){const sg=sd==='l'?1:-1;B['upperarm_'+sd].getWorldPosition(S);B['lowerarm_'+sd].getWorldPosition(E);B['hand_'+sd].getWorldPosition(X);const L1=S.distanceTo(E),L2=E.distanceTo(X);
      if(H==='head'){B.head.getWorldPosition(T);const hd=K.hd||{};let ox=hd.hx??c.hx??.07,oy=hd.hy??c.hy??.1,oz=-(hd.hz??c.hz??.12);if(ru>0&&RP){const k=Math.min(1,ru/.55),seg=k<.5?0:1,f=k<.5?k*2:(k-.5)*2,s3=f*f*(3-2*f),A=seg?RP[0]:[ox,oy,oz],Bp=RP[seg];ox=A[0]+(Bp[0]-A[0])*s3;oy=A[1]+(Bp[1]-A[1])*s3;oz=A[2]+(Bp[2]-A[2])*s3}T.add(X.set(sg*ox,oy,oz).multiplyScalar(K.U||1).applyQuaternion(B.head.getWorldQuaternion(_hq)))}
      else if(HP){const HW=window.HIPW||[1.6,.75,0,-.6];B.thigh_l.getWorldPosition(N);B.thigh_r.getWorldPosition(P);const hw=N.distanceTo(P)/2;B.spine_01.getWorldPosition(T);T.add(N.set(sg*hw*HW[0]*(K.hipK||1),hw*HW[1],hw*HW[2]).applyQuaternion(K.root.quaternion))}   // 허리손 IK(2026-12-15 댄스게임7 안어색): 손목을 허리 옆(골반 위, 엉덩이 너비 HW[0]배 바깥·HW[1] 위·HW[2] 뒤)에 두고 팔꿈치는 옆·뒤로. 예전엔 손이 등 뒤로 숨었음
      else{B['calf_'+sd].getWorldPosition(T);T.add(X.set(sg*(c.ko??.03),c.ku??.1,c.kf??.05).applyQuaternion(K.root.quaternion))}
      if(H==='head'&&window.AUTOCL!==0){const AC=window.AUTOCL||K.acl||[-30,.35,28];N.subVectors(T,S);const D0=Math.min(N.length(),(L1+L2)*.999);N.normalize();const a0=(L1*L1-L2*L2+D0*D0)/(2*D0),h0=Math.sqrt(Math.max(0,L1*L1-a0*a0));   // 신체오류수정1 쇄골 자동 올림(AUTOCL [-30,.35,28]): 위팔이 수평에서 든 각도만큼 쇄골을 올려 어깨가 꼬집히지 않게
        P.set(sg,.25,.1).applyQuaternion(K.root.quaternion);P.addScaledVector(N,-P.dot(N)).normalize();const ed=N.multiplyScalar(a0).addScaledVector(P,h0).normalize(),el=Math.asin(clamp(ed.y,-1,1))/DEG,cc=Math.max(0,Math.min(AC[2],(el-AC[0])*AC[1]));
        if(cc>.5){B['clavicle_'+sd].quaternion.multiply(q.setFromAxisAngle(_kZ,sg*cc*DEG*(window.CLS??1)));K.root.updateMatrixWorld(true);B['upperarm_'+sd].getWorldPosition(S)}}
      N.subVectors(T,S);const D=Math.min(N.length(),(L1+L2)*.999);N.normalize();const a=(L1*L1-L2*L2+D*D)/(2*D),h=Math.sqrt(Math.max(0,L1*L1-a*a));
      P.set(sg,H==='head'?.25:HP?0:-.3,H==='head'?.1:HP?(window.HIPW||[0,0,0,-.6])[3]:-.4).applyQuaternion(K.root.quaternion);P.addScaledVector(N,-P.dot(N)).normalize();E.copy(S).addScaledVector(N,a).addScaledVector(P,h);T.copy(S).addScaledVector(N,D);
      aimBone(K,'upperarm_'+sd,'lowerarm_'+sd,bd(X.subVectors(E,S).applyQuaternion(ri)),e);aimBone(K,'lowerarm_'+sd,'hand_'+sd,bd(X.subVectors(T,E).applyQuaternion(ri)),e);
      if(HP&&B['middle_01_'+sd]){const HF=window.HIPF||[.3,-.6,.75,1];palmOn(K,sd,sg,{hfx:HF[0],hfy:HF[1],hfz:HF[2],hp:HF[3],hcu:window.HIPCU??12,hn:[-sg,0,0]},e)}   // 손끝은 앞·아래(허리 앞쪽을 감쌈), 손바닥은 몸 쪽
      if(H==='head'&&B['middle_01_'+sd]){if(c.palm)palmOn(K,sd,sg,c,ru>0?e*Math.max(0,1-ru*1.4):e);else aimBone(K,'hand_'+sd,'middle_01_'+sd,[-sg,.15,-.35],e)}}}   // 손끝은 머리 가운데로(깍지) / palm: 손바닥을 펴서 뒤통수에 댐
  if(H==='up'||H==='up2'){const two=H==='up2';if(window.AUTOCL!==0&&B.clavicle_r){const AC=window.AUTOCL||K.acl||[-30,.35,28],ud=[-.35,.9,.1+.15*s],el=Math.asin(ud[1]/Math.hypot(...ud))/DEG,cc=Math.max(0,Math.min(AC[2],(el-AC[0])*AC[1]))*e;if(cc>.5){B.clavicle_r.quaternion.multiply(q.setFromAxisAngle(_kZ,-cc*DEG*(window.CLS??1)));if(two&&B.clavicle_l)B.clavicle_l.quaternion.multiply(q.setFromAxisAngle(_kZ,cc*DEG*(window.CLS??1)));K.root.updateMatrixWorld(true)}}   // 든 팔 쇄골 자동 올림(감독11·신체오류수정1 AUTOCL): 어깨가 따라 올라가 재킷 어깨선이 패이지 않게(2026-12-15 댄스게임6)
    const UA=two?(window.UP2A||[.25,.65,.15]):[.35,.3,0];aimBone(K,'upperarm_r','lowerarm_r',[-UA[0],.9,.1+.15*s],e);aimBone(K,'lowerarm_r','hand_r',[UA[1],.95,UA[2]],e);if(two){aimBone(K,'upperarm_l','lowerarm_l',[UA[0],.9,.1-.15*s],e);aimBone(K,'lowerarm_l','hand_l',[-UA[1],.95,UA[2]],e)}
    const cu=(window.UPCU??20)*DEG;if(cu&&K.fk)for(const sd of two?['l','r']:['r']){const sg=sd==='l'?1:-1;['index','middle','ring','pinky'].forEach(f=>{for(const j of ['01','02','03']){const fb=B[f+'_'+j+'_'+sd];if(fb)fb.quaternion.setFromAxisAngle(K.fk[sd],sg*cu)}})}}   // 든 손 손가락 살짝 굽힘(UPCU도, 뻣뻣하게 펴진 손 고침)   // up2: 두 손 다 위로(2026-12-15 사용자 요청)
  K.root.updateMatrixWorld(true);
}
/*SYNC-END*/
const v1=new THREE.Vector3();
// 댄스 모델(dance.js build)에 메인 게임 K 모양을 덧붙임: Lt·Lc 다리 길이, g2.scale 모델 단위→m(.11), fk 손가락 굽힘 축
function prep(K){if(K.g2)return;const B=K.B;
  K.Lt=B.calf_l.position.length();K.Lc=B.foot_l.position.length();K.g2={scale:{x:.11}};K.fk={};
  for(const s of ['l','r'])K.fk[s]=v1.copy(B['pinky_01_'+s].position).sub(B['index_01_'+s].position).normalize().clone()}
function pose(K,t,P,dur,fit){prep(K);K.root.traverse(o=>{if(o.isBone)o.quaternion.identity()});K.B.pelvis.position.set(K.px,K.py,K.B.pelvis.position.z);if(window.Dance)Dance.stand(K,0);const w={hs:Math.max(0,dur-t),hst:t};
  const base=(fit==='dress'?HIPS.cd:HIPS.c),c=Object.assign({},base,{f:.55*(P.speed||1.5),k:1+3*(P.bounce==null?.5:P.bounce)});
  /* 새 요소(2026-12-15 댄스게임5 사용자 "전부 다 하기", 값은 모두 무작위): sway 0~1 좌우 폭(기본 폭의 .5~1.6배), drop 0~1 무릎 굽힘(15~50도),
     twist 0~1 허리 비틀기(0~16도), flow 0~1 끈적함(.5 아래 부드럽게 이어짐 els 3, 위는 박마다 탁 끊김 els 2), hands 'head'|'hip'|'knee'|'up' 손 위치 */
  const lp=(a,b,x)=>a+(b-a)*x;if(P.sway!=null)c.sw=base.sw*lp(.5,1.2,P.sway);if(P.drop!=null)c.sq=lp(15,50,P.drop);if(P.twist!=null)c.tw=lp(0,16,P.twist);
  if(P.flow!=null){c.els=P.flow<.5?3:2;if(c.els===2){c.dmp=lp(8,5,(P.flow-.5)*2);c.osc=3}}   /* 2026-12-15 댄스게임6 사용자 선택: 동작 과함 → sway 최대 1.6→1.2배, flow 튕김 넘침 최대 47%→약 19%(dmp 7~3→8~5, osc 4→3) */if(P.hands)c.hand=P.hands;
  window.__hf=null;const keep=HIPS.c,keepD=HIPS.cd;HIPS.c=c;HIPS.cd=c;try{kayShake(K,w,1/60)}finally{HIPS.c=keep;HIPS.cd=keepD}
  K.root.position.y=(K.y0||0)+(K.heel?K.heel.lift/.11:0);if(window.Dance&&Dance.tube)Dance.tube(K)}
window.DanceHips={pose,HIPS,prep};
})();
