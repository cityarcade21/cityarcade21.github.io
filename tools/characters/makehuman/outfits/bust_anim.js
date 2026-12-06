const {chromium}=require('playwright');const fs=require('fs');
const OUT=process.argv[2],FPS=+(process.env.FPS||20),T0=+(process.env.T0||0),T1=+(process.env.T1||30),STEP=+(process.env.STEP||1);
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:360,height:640},deviceScaleFactor:+(process.env.DSF||2)});
await p.goto('http://127.0.0.1:8822/view_anim.html?w=360&h=640&base='+(process.env.BASE||'base_new.json')+'&cam=full&t=2');await p.waitForFunction(()=>document.title=='done');
await p.evaluate(()=>{const A=window.__A,{BB,qa,X,Y,Z,pel0}=A;const D=Math.PI/180,sm=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
 const arm=(raise,fwd,elbow,twist)=>({raise,fwd,elbow,twist});
 const lerpArm=(a,b,k)=>({raise:mix(a.raise,b.raise,k),fwd:mix(a.fwd,b.fwd,k),elbow:mix(a.elbow,b.elbow,k),twist:mix(a.twist,b.twist,k)});
 const DN=arm(-31,4,6,20),GUARD=arm(-20,45,140,-55),PUNCH=arm(58,82,8,20),UP=arm(62,10,25,20),RUNA=s=>arm(-28,34*s,95,20);
 window.__frame=t=>{let P={open:0,spine:[0,0,0],head:[0,0,0],arms:{l:DN,r:DN}},leg=null,py=0,ry=-20+t*9,fist=0;
  const run=(t,amt)=>{const ph=t*2*Math.PI*2.7,s=Math.sin(ph);P.spine=[9*amt,6*s*amt,0];P.arms={l:lerpArm(DN,RUNA(-s),amt),r:lerpArm(DN,RUNA(s),amt)};
   leg={l:[amt*(18+38*s),amt*(28+48*Math.max(0,Math.sin(ph-1.9)))],r:[amt*(18-38*s),amt*(28+48*Math.max(0,Math.sin(ph-1.9+Math.PI)))]};py=amt*(0.35*Math.abs(Math.cos(ph))-0.25)};
  if(t<8){run(t,sm(t/0.6)*(1-sm((t-7.4)/0.6)))}
  else if(t<12){const u=(t-8)%2,   // 점프 두 번: 웅크림 → 뛰어오름 → 착지
    cr=u<0.45?sm(u/0.45):u<0.6?1-sm((u-0.45)/0.15):u<1.25?0:u<1.45?sm((u-1.25)/0.2):1-sm((u-1.45)/0.5),air=u>=0.55&&u<1.3?(u-0.55)/0.75:-1;
    P.knee=38*cr;P.spine=[14*cr,0,0];const up=air>=0?Math.sin(air*Math.PI):0;py=up*3.2;P.arms={l:lerpArm(arm(-34,-22*cr,20,20),UP,sm(up*1.6)),r:lerpArm(arm(-34,-22*cr,20,20),UP,sm(up*1.6))};
    if(air>=0)leg={l:[30*up,55*up],r:[12*up,35*up]}}
  else if(t<18){const k=sm((t-12)/1.4)*(1-sm((t-16.4)/1.4));P.knee=78*k;P.spine=[20*k,0,0];P.head=[-10*k,0,0];P.arms={l:lerpArm(DN,arm(-22,58,28,20),k),r:lerpArm(DN,arm(-22,58,28,20),k)}}
  else{const k=sm((t-18)/0.7)*(1-sm((t-29.3)/0.7)),u=(t-18.7)*2.4,n=Math.floor(u),f=u-n,hit=u>0?sm(f*3.2)*(1-sm((f-0.45)/0.4)):0,L=n%2==0,   // 복싱: 잽·스트레이트 번갈아
    bob=Math.sin(t*5)*0.5;P.knee=14*k;P.hipTwist=-22*k;P.spine=[6*k,(L?16:-20)*hit*k+22*k,0];P.head=[0,-8*k,0];py=bob*0.25*k;fist=k;ry=-25+Math.sin(t*0.5)*25;
    P.arms={l:lerpArm(DN,lerpArm(GUARD,PUNCH,L?hit:0),k),r:lerpArm(DN,lerpArm(GUARD,PUNCH,L?0:hit),k)};P.legOut={l:6*k,r:6*k}}
  A.setPose(P);
  if(leg)for(const s of ['l','r']){BB['thigh_'+s].quaternion.copy(qa(X,-leg[s][0]));BB['calf_'+s].quaternion.copy(qa(X,leg[s][1]));BB['foot_'+s].quaternion.copy(qa(X,-leg[s][1]*0.35))}
  if(fist>0)for(const s of ['l','r'])for(const f of ['index','middle','ring','pinky'])for(const j of ['01','02','03']){const q=BB[f+'_'+j+'_'+s].quaternion.clone();BB[f+'_'+j+'_'+s].quaternion.slerp(q.clone().multiply(q).multiply(q).multiply(q),0)}
  BB.pelvis.position.y+=py;A.g2.rotation.y=0;
  if(BB.breast_l){const J=window.__J||(window.__J={t:null,s:{}});const K=+(window.__JK||170),C=+(window.__JC||9),MAXO=0.9;
   for(const sd of ['l','r']){const bn=BB['breast_'+sd],S=J.s[sd]||(J.s[sd]={rest:bn.position.clone(),p:null,v:new A.T.Vector3()});bn.position.copy(S.rest)}
   A.g2.updateWorldMatrix(true,true);const dtT=J.t==null?0:Math.min(0.1,t-J.t);J.t=t;
   for(const sd of ['l','r']){const bn=BB['breast_'+sd],S=J.s[sd],a=bn.getWorldPosition(new A.T.Vector3());if(!S.p)S.p=a.clone();
    const n=Math.max(1,Math.round(dtT*240));for(let i=0;i<n&&dtT>0;i++){const h=dtT/n,acc=a.clone().sub(S.p).multiplyScalar(K).addScaledVector(S.v,-C);S.v.addScaledVector(acc,h);S.p.addScaledVector(S.v,h)}
    const off=S.p.clone().sub(a);const m=MAXO*0.1*0.35;if(off.length()>m){off.setLength(m);S.p.copy(a).add(off)}
    const lp=bn.parent.worldToLocal(a.clone().add(off.multiplyScalar(+(window.__JG||1))));bn.position.copy(lp)}}
  A.g2.rotation.y=ry*D;A.g2.updateWorldMatrix(true,true);A.r.render(A.sc,A.cam)}});
let n=0;for(let i=Math.round(T0*FPS);i<T1*FPS;i+=STEP){await p.evaluate(t=>window.__frame(t),i/FPS);await p.screenshot({path:`${OUT}/f${String(n++).padStart(4,'0')}.jpg`,type:'jpeg',quality:90})}
console.log('frames',n);await b.close()})();
