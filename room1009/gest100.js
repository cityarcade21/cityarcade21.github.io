// Room1009 새 몸짓 100개(2026-12-12 룸1009호7, 사용자 요청 "동작 100개 더"). 승인 전: 무작위에 안 들어가고 ?g=m001~m100 으로만 나옴
// 열쇠 자세(k) 목록을 차례로 잇는 공용 엔진 하나 + 몸짓마다 자세 데이터.
//  k: [{t:이 자세까지 걸리는 ms, h:머무는 ms, p:뼈 값(앞 자세에서 이어받음), ik:{l|r:[뼈,[x,y,z],[극 방향]]|0}, f:{표정 이름:세기}, ry:몸 돌리기(도), cam:카메라 물림(0~1), gz:앞뒤, aim:카메라 눈맞춤(0~1)}]
//  o(t): 시간(초)에 따른 덧붙임(흔들기 등), ow: 그 덧붙임이 켜지는 자세 번호 구간 [시작,끝]
(()=>{
const {GEST,lay,mixP,addP,anim,E,lerp,wait,aimCam,camTo,MID,FACE,K,LAY,DG}=window.R9;
const clone=o=>JSON.parse(JSON.stringify(o));
const merge=(a,b)=>{const r=clone(a||{});for(const k in b){const v=b[k];if(v&&typeof v=='object'&&!Array.isArray(v))r[k]=merge(r[k],v);else r[k]=v}return r};
const RX={f:[4,10,18,28],t:50};
const sstep=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
// 손을 몸에 붙이거나 뗄 때(2026-12-12 사용자 "손이 몸 뚫는 것"): 제자리 손끝과 목표 사이를 몸 바깥·앞으로 7cm 둥글게 돌아가게 해 옷·살을 지나지 않게
function bulge(pa,pb,u){const T=THREE,tg=pa.clone().lerp(pb,E.io(u)),d=pa.distanceTo(pb);if(d<.03)return tg;   // 두 자리 사이를 옮길 때 몸을 가로지르지 않게 바깥으로 살짝
 const nk=K.BB.neck_01.getWorldPosition(new T.Vector3()),up=tg.y>nk.y-.02,c=up?K.BB.head.getWorldPosition(new T.Vector3()):K.BB.spine_01.getWorldPosition(new T.Vector3()),o=tg.clone().sub(c);if(!up)o.y=0;
 return tg.add(o.normalize().multiplyScalar(Math.min(.04,d*.3)*Math.sin(Math.PI*u)))}
function away(s,pa,pb,u){const T=THREE,h=K.BB['hand_'+s].getWorldPosition(new T.Vector3()),la=K.BB['lowerarm_'+s].getWorldPosition(new T.Vector3()),
  rest=h.clone().add(h.clone().sub(la).normalize().multiplyScalar(.075)),from=pa||rest,to=pb||rest,tg=from.clone().lerp(to,E.io(u));
 const c=K.BB.spine_01.getWorldPosition(new T.Vector3()),q=K.g.getWorldQuaternion(new T.Quaternion()),fw=new T.Vector3(0,0,1).applyQuaternion(q),
  hd=K.BB.head.getWorldPosition(new T.Vector3()),nk=K.BB.neck_01.getWorldPosition(new T.Vector3()),up=Math.max(from.y,to.y)>nk.y-.02,
  o=tg.clone().sub(up?hd:c);if(!up)o.y=0;else{o.x*=2.5;o.y=Math.max(o.y,0)}o.normalize().add(fw.multiplyScalar(up?.3:.6)).normalize();return tg.add(o.multiplyScalar((up?.14:.1)*Math.sin(Math.PI*u)))}   // 머리 쪽 목표면 머리 둘레로 크게
function play(def,d){if(!K.g)return Promise.resolve();
 const r0=K.g.rotation.y,c0=K.cam?{...K.cam}:null,gz0=K.gz||0;
 // 자세 이어받기
 let acc={p:{},f:{},ry:0,cam:0,gz:0,aim:0};const ks=def.k.map(k=>{const rel={};if(k.ik&&acc.ik)for(const sd of ['l','r'])if(acc.ik[sd]&&!k.ik[sd]&&!(k.p&&k.p['hand'+sd.toUpperCase()]))rel['hand'+sd.toUpperCase()]=RX;   // 손을 떼면 손가락도 원래대로
 acc={p:merge(merge(acc.p,rel),k.p||{}),f:k.f!==undefined?Object.assign({},k.f||{}):acc.f,ik:k.ik===undefined?acc.ik:k.ik,ry:k.ry??acc.ry,cam:k.cam??acc.cam,gz:k.gz??acc.gz,aim:k.aim??acc.aim};return Object.assign({t:k.t||600,h:k.h||0},acc)});
 const st={i:0,u:0,w:0,t0:performance.now()};R9.cur={st,ks};
 const cur=()=>{const A=st.i>0?ks[st.i-1]:null,B=ks[st.i];return [A,B]};
 const L=lay({w:1,pose:(P,w)=>{const [A,B]=cur(),u=st.u,W=st.w;
   for(const s of ['L','R'])if((B.p['hand'+s]||A&&A.p['hand'+s])&&!P['hand'+s])P['hand'+s]=clone(RX);
   if(A){mixP(P,A.p,W);mixP(P,B.p,W*u)}else mixP(P,B.p,W*u);
   const ai=A?lerp(A.aim,B.aim,u):B.aim*u;if(ai>0)aimCam(P,ai*W);
   if(def.o){const i=st.i,ow=def.ow||[0,ks.length-1];let g=i>ow[0]&&i<=ow[1]?1:i==ow[0]?u:i==ow[1]+1?1-u:0;if(g>0)addP(P,def.o((performance.now()-st.t0)/1000),g*W)}},
  post:W=>{const [A,B]=cur(),u=st.u;
   for(const s of ['l','r']){const a=A&&A.ik&&A.ik[s],b=B.ik&&B.ik[s];if(!a&&!b)continue;
    const one=!a!==!b,wa=a?1:0,wb=b?1:0,ww=(one?(a?1-sstep((u-.75)/.25):sstep(u/.25)):(A?lerp(wa,wb,u):wb*u))*W;if(ww<.001)continue;
    const ts=(performance.now()-st.t0)/1000,AD=def.adj||{},po=(e,ki)=>{let o=e[3]?e[1].map((v,j)=>v+e[3](ts)[j]):e[1];const ad=AD[ki]&&AD[ki][s];return ad?o.map((v,j)=>v+ad[j]):o},pa=a?K.pt(a[0],po(a,st.i-1)):null,pb=b?K.pt(b[0],po(b,st.i)):null,tg=pa&&pb?bulge(pa,pb,u):one?away(s,pa,pb,u):(pa||pb);
    const pl=a&&b?a[2].map((v,j)=>lerp(v,b[2][j],u)):(a||b)[2];K.ik(s,tg,ww,1,K.V(...pl))}
   if(K.g)K.g.rotation.y=r0+(A?lerp(A.ry,B.ry,u):B.ry*u)*W*DG;
   const cm=(A?lerp(A.cam,B.cam,u):B.cam*u)*W;if(c0)camTo(c0,MID,cm);
   K.gz=gz0+(A?lerp(A.gz,B.gz,u):B.gz*u)*W;
   if(FACE.gs.length){const keys=new Set([...Object.keys(B.f),...(A?Object.keys(A.f):[])]);
    for(const k of keys){const fa=A?(A.f[k]||0):0,fb=B.f[k]||0;FACE.w[k]=lerp(fa,fb,u)*W}FACE.apply()}}});
 const run=async()=>{for(let i=0;i<ks.length;i++){st.i=i;st.u=0;await anim(ks[i].t,ks[i].e||E.io,u=>st.u=u);if(ks[i].h)await wait(ks[i].h)}
   const used=performance.now()-st.t0;if(d&&d>used+900)await wait(d-used-900);
   await anim(def.out||900,E.io,t=>st.w=1-t);LAY.delete(L);
   if(K.g)K.g.rotation.y=r0;if(c0)Object.assign(K.cam,c0);K.gz=gz0;if(FACE.gs.length){for(const k in FACE.w)FACE.w[k]=0;FACE.apply()}};
 const legs=!def.nocov&&/knee|leg|lift/.test(JSON.stringify(def.k)+(def.o||''));if(legs&&K.cover)K.cover(true);   // 다리를 쓰는 몸짓은 치마가 허벅지와 한 판으로(K.cover, 치마 밑단 톱니 뚫림 고침)
 st.w=1;return run().finally(()=>{if(legs&&K.cover)K.cover(false)})}
// ---- 자주 쓰는 손 자리(뼈 기준, x+ = K의 왼쪽, y+ 위, z+ 앞)
const H={
 chinR:['head',[-.03,-.09,.12],[-1,-1,-.2]], chinL:['head',[.03,-.09,.12],[1,-1,-.2]],
 cheekR:['head',[-.07,-.03,.1],[-1,-1,-.2]], cheekL:['head',[.07,-.03,.1],[1,-1,-.2]],
 mouthR:['head',[-.01,-.03,.16],[-1,-1,-.3]], mouthL:['head',[.01,-.03,.16],[1,-1,-.3]],
 earR:['head',[-.1,.02,.02],[-1,-.6,.3]], earL:['head',[.1,.02,.02],[1,-.6,.3]],
 hairR:['head',[-.09,.09,.03],[-1,-.3,.4]], hairL:['head',[.09,.09,.03],[1,-.3,.4]],
 crownR:['head',[-.04,.17,.02],[-1,0,.2]], crownL:['head',[.04,.17,.02],[1,0,.2]],
 napeR:['head',[-.05,.02,-.08],[-1,.2,-.4]], napeL:['head',[.05,.02,-.08],[1,.2,-.4]],
 neckR:['neck_01',[-.03,.03,.07],[-1,-1,-.2]], neckL:['neck_01',[.03,.03,.07],[1,-1,-.2]],
 chestR:['spine_03',[.0,.05,.16],[-1,-1,0]], chestL:['spine_03',[-.0,.05,.16],[1,-1,0]],
 heartR:['spine_03',[.05,.02,.16],[-1,-1,0]], heartL:['spine_03',[.05,.02,.16],[1,-1,0]],
 collarR:['spine_03',[-.06,.14,.1],[-1,-1,0]], collarL:['spine_03',[.06,.14,.1],[1,-1,0]],
 shoulderR:['spine_03',[.15,.15,.04],[-1,-1,.2]], shoulderL:['spine_03',[-.15,.15,.04],[1,-1,.2]],
 waistR:['pelvis',[-.15,.12,.04],[-1,-.2,-.6]], waistL:['pelvis',[.15,.12,.04],[1,-.2,-.6]],
 hipR:['pelvis',[-.19,.03,0],[-1,-.2,-.6]], hipL:['pelvis',[.19,.03,0],[1,-.2,-.6]],
 thighR:['pelvis',[-.13,-.18,.1],[-1,.2,-.2]], thighL:['pelvis',[.13,-.18,.1],[1,.2,-.2]],
 bellyR:['pelvis',[-.02,.12,.15],[-1,-.6,-.2]], bellyL:['pelvis',[.02,.12,.15],[1,-.6,-.2]],
 backR:['pelvis',[-.06,.08,-.16],[-1,.3,.6]], backL:['pelvis',[.06,.08,-.16],[1,.3,.6]],
 frontR:['spine_03',[-.12,-.05,.38],[-1,-1.2,-.2]], frontL:['spine_03',[.12,-.05,.38],[1,-1.2,-.2]],
 farR:['spine_03',[-.18,.05,.5],[-1,-1,-.2]], farL:['spine_03',[.18,.05,.5],[1,-1,-.2]],
 sideR:['spine_03',[-.5,.05,.12],[-.3,-1,-.6]], sideL:['spine_03',[.5,.05,.12],[.3,-1,-.6]],
 upR:['spine_03',[-.22,.6,.1],[-1,0,-.3]], upL:['spine_03',[.22,.6,.1],[1,0,-.3]],
 highR:['spine_03',[-.35,.45,.25],[-1,-.3,-.4]], highL:['spine_03',[.35,.45,.25],[1,-.3,-.4]],
 eyeR:['head',[-.05,.04,.16],[-1,-1,-.2]], eyeL:['head',[.05,.04,.16],[1,-1,-.2]],
 browR:['head',[-.07,.1,.13],[-1,-.8,-.1]], browL:['head',[.07,.1,.13],[1,-.8,-.1]],
 lipsR:['head',[-.0,-.035,.13],[-1,-1,-.2]], lipsL:['head',[.0,-.035,.13],[1,-1,-.2]]};
window.H100=H;
// 손가락
const FI={point:{f:[0,80,85,90],t:40},fist:{f:[80,85,90,95],t:30},open:{f:[0,0,0,0],t:20},soft:{f:[10,18,26,34],t:40},peace:{f:[0,0,85,90],t:35},
 shh:{f:[0,75,85,90],t:45},pinch:{f:[35,55,60,65],t:30},ok:{f:[45,10,10,10],t:35},call:{f:[85,85,85,0],t:0},grab:{f:[55,60,62,64],t:26},heart:{f:[30,35,40,45],t:25}};
window.FI100=FI;
// 표정
const F={smile:{'mouth-corner-puller':.6,'mouth-elevation':.1,'eye-left-slit':.25,'eye-right-slit':.25},
 grin:{'mouth-corner-puller':.9,'mouth-open':.25,'mouth-elevation':.15,'eye-left-slit':.45,'eye-right-slit':.45},
 smirk:{'mouth-corner-puller':.35,'mouth-upward-retraction':.2,'eyebrows-left-up':.4,'eye-right-slit':.25},
 winkL:{'eye-left-closure':1,'mouth-corner-puller':.5,'eyebrows-left-down':.3},
 winkR:{'eye-right-closure':1,'mouth-corner-puller':.5,'eyebrows-right-down':.3},
 closed:{'eye-left-closure':1,'eye-right-closure':1},
 dreamy:{'eye-left-closure':.55,'eye-right-closure':.55,'mouth-corner-puller':.3,'mouth-parling':.1},
 surprise:{'eyebrows-left-up':1,'eyebrows-right-up':1,'eye-left-opened-up':.8,'eye-right-opened-up':.8,'mouth-open':.35},
 pout:{'mouth-pursing':.7,'mouth-protusion':.5,'eyebrows-left-inner-up':.3,'eyebrows-right-inner-up':.3},
 kiss:{'mouth-pursing':.9,'mouth-protusion':.7,'eye-left-closure':.6,'eye-right-closure':.6},
 frown:{'eyebrows-left-down':.7,'eyebrows-right-down':.7,'mouth-depression':.4,'mouth-compression':.3},
 annoyed:{'eye-left-slit':.6,'eye-right-slit':.6,'eyebrows-left-down':.4,'eyebrows-right-down':.4,'mouth-compression':.4},
 sad:{'eyebrows-left-inner-up':.8,'eyebrows-right-inner-up':.8,'mouth-depression':.4,'eye-left-slit':.2,'eye-right-slit':.2},
 think:{'eyebrows-left-up':.5,'eyebrows-right-down':.3,'mouth-compression':.25,'mouth-part-later':.2},
 laugh:{'mouth-corner-puller':1,'mouth-open':.55,'eye-left-closure':.6,'eye-right-closure':.6,'eyebrows-left-up':.3,'eyebrows-right-up':.3},
 yawn:{'mouth-open':1,'eye-left-closure':.85,'eye-right-closure':.85,'eyebrows-left-up':.5,'eyebrows-right-up':.5},
 sly:{'eye-left-slit':.5,'eye-right-slit':.5,'mouth-corner-puller':.45,'eyebrows-left-up':.35},
 shy:{'eye-left-slit':.4,'eye-right-slit':.4,'mouth-corner-puller':.35,'eyebrows-left-inner-up':.4,'eyebrows-right-inner-up':.4},
 bite:{'mouth-upward-retraction':.3,'mouth-compression':.3,'eye-left-slit':.35,'eye-right-slit':.35,'mouth-corner-puller':.2},
 shush:{'mouth-pursing':.6,'eyebrows-left-up':.4,'eyebrows-right-up':.4},
 neutral:{}};
window.F100=F;
const sn=x=>Math.sin(Math.PI*2*x);
window.play100=play;
})();
