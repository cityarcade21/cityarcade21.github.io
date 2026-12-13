// 한 손 휴대폰 쥐기(어려운 일 22, 2026-12-14). scene15.js가 페이지에 넣는다: HOLD {"mode":"grasp",...} → window.__GRASP(o)
// 방법: ① 휴대폰 자리(얼굴 쪽을 보게)를 먼저 정함 ② 휴대폰 기준으로 손 자리(손허리 m)·손 방향(ang)을 정해 팔 IK(손목 w·가운뎃손가락 뿌리 p)
//  ③ 팔 IK에는 손목 관절이 없으므로 손뼈를 목표 방향으로 직접 돌림(손바닥이 휴대폰 뒷면을 정확히 봄) ④ 남은 손목 자리 오차만큼 휴대폰을 손 쪽으로 옮김(쥔 모양은 그대로)
//  ⑤ 네 손가락: 마디마다 휴대폰 상자에 닿을 때까지 굽힘(왼쪽 긴 옆면을 감쌈) ⑥ 엄지: 끝이 오른쪽 옆면 목표 th에 닿게 다섯 각도를 찾음(뚫림 벌점)
// 기본값 = 사용자에게 보일 후보 C. 로그 'grasp': armErr 손목 자리 오차 · wristBend 손목 꺾임(도) · 손가락 각도 · thumbGap 엄지 끝~목표 거리
// o: at 눈에서 본 휴대폰 자리[x,y,z] · tx,ty,tzz 엄지 목표(옆면 밖으로·엄지 뿌리에서 위로·앞뒤) · ang 손 방향(휴대폰 -x에서 +y 쪽으로, 도) · m 가운뎃손가락 뿌리 자리[x,y,z](휴대폰 기준, z는 뒷면에서 떨어진 거리) · roll 휴대폰 기울임(도) · tz 손끝 쪽을 뒷면으로 기울임 · th 엄지 끝 목표[x,y,z] · f,up,sx,sz 휴대폰 자리(face와 같음)
window.__GRASP=(o)=>{const {T,P,solveArm}=window.__GP,PPp=P[0],K=PPp.K,W=PPp.W,B=K.B,BD=K.BD,ph=window.__ph,D=Math.PI/180;
 const h=n=>new T.Vector3().fromArray(BD[n].head),tl=n=>new T.Vector3().fromArray(BD[n].tail),wp=n=>B[n].getWorldPosition(new T.Vector3());
 const PS=o.ps||1,PW=.78*PS,PH=1.6*PS,PD=.075*PS,HX=PW/2+.03,HY=PH/2+.03,HZ=PD/2+.03;ph.scale.setScalar(PS);window.__PS=PS;   // ps 휴대폰 크기 배율(어려운 일 23: 손 모델이 작아 0.78 너비로는 엄지가 화면 왼쪽에 못 닿음). o의 자리 값은 모두 세계 단위
 const dirR=h('middle_01_r').sub(h('hand_r')),HL=dirR.length();dirR.normalize();const fk=K.fk.r.clone();fk.addScaledVector(dirR,-fk.dot(dirR)).normalize();const palmR=dirR.clone().applyAxisAngle(fk,-Math.PI/2);
 if(o.at){const e=window.__eye,cc=e.clone().add(new T.Vector3(...o.at));ph.position.copy(cc);ph.quaternion.setFromRotationMatrix(new T.Matrix4().lookAt(e,cc,new T.Vector3(0,1,0)))}   // at: 눈에서 본 휴대폰 자리[x,y,z](화면은 눈을 봄)
 if(o.roll)ph.quaternion.multiply(new T.Quaternion().setFromAxisAngle(new T.Vector3(0,0,1),o.roll*D));
 const c=ph.position.clone(),q=ph.quaternion.clone(),X=new T.Vector3(1,0,0).applyQuaternion(q),Y=new T.Vector3(0,1,0).applyQuaternion(q),Z=new T.Vector3(0,0,1).applyQuaternion(q);
 const pt=(a,b,d)=>c.clone().addScaledVector(X,a).addScaledVector(Y,b).addScaledVector(Z,d),vc=(a,b,d)=>new T.Vector3().addScaledVector(X,a).addScaledVector(Y,b).addScaledVector(Z,d);
 const ang=(o.ang??28)*D,dirW=vc(-Math.cos(ang),Math.sin(ang),o.tz||0).normalize(),palmW=Z.clone().addScaledVector(X,o.px||0);palmW.addScaledVector(dirW,-palmW.dot(dirW)).normalize();
 const mR=new T.Matrix4().makeBasis(dirR,palmR,new T.Vector3().crossVectors(dirR,palmR)),mW=new T.Matrix4().makeBasis(dirW,palmW,new T.Vector3().crossVectors(dirW,palmW));
 const Qh=new T.Quaternion().setFromRotationMatrix(mW.multiply(mR.transpose()));
 const mv=o.m||[-.22,-.3,.14],mcp=pt(mv[0],mv[1],-HZ-mv[2]),sc=K.root.getWorldScale(new T.Vector3()).x,wr=mcp.clone().addScaledVector(dirW,-HL*sc);
 const er=solveArm(K,W,'r',{w:wr.toArray(),p:mcp.toArray()},PPp.o.t||0,null,0);K.root.updateMatrixWorld(true);
 const fa=wp('hand_r').sub(wp('lowerarm_r')).normalize(),bend=Math.acos(Math.min(1,fa.dot(dirW)))/D;
 B.hand_r.quaternion.copy(B.hand_r.parent.getWorldQuaternion(new T.Quaternion()).invert().multiply(Qh));
 const FN=['index','middle','ring','pinky'];for(const f of FN)for(const j of ['01','02','03'])B[f+'_'+j+'_r'].quaternion.identity();
 K.root.updateMatrixWorld(true);ph.position.copy(c).add(wp('hand_r').sub(wr));ph.quaternion.copy(q);ph.updateMatrixWorld(true);window.__pc=ph.position.clone();
 // 휴대폰 상자까지 거리(휴대폰 기준, 음수 = 안)
 const phM=new T.Matrix4().compose(ph.position,ph.quaternion,new T.Vector3(1,1,1)),inv=new T.Matrix4().copy(phM).invert(),v=new T.Vector3();   // 배율을 뺀 휴대폰 틀(거리는 세계 단위)
 const sd=p=>{v.copy(p).applyMatrix4(inv);const x=Math.abs(v.x)-HX,y=Math.abs(v.y)-HY,z=Math.abs(v.z)-HZ;return Math.hypot(Math.max(x,0),Math.max(y,0),Math.max(z,0))+Math.min(Math.max(x,y,z),0)};
 const seg=(n,nx)=>{const a=wp(n),b=nx?wp(nx):B[n].localToWorld(tl(n).sub(h(n)));return [a,b]};
 const pen=(names,rad,from)=>{let m=0;for(let i=from;i<3;i++){const [a,b]=seg(names[i],names[i+1]);for(let k=(i==from?1:0);k<=4;k++){const d=rad[i]-sd(a.clone().lerp(b,k/4));if(d>m)m=d}}return m};
 const LIM=o.lim||[80,105,75],R4=o.rad||[.085,.075,.062],out={};
 // 네 손가락: 끝이 앞면 왼쪽 가장자리 안쪽 줄(x=-HX+fx, z=HZ+fz)에 가깝게, 뚫지 않게 세 마디 각도를 찾음(가운데 마디가 모서리에 걸려 못 굽는 것을 첫 마디를 들어 풀어 줌)
 const AD=[0,0,0,0],FT=o.ft||[.1,.05],FS=o.fs||[-.05,0],FL=[[-35,80],[0,110],[0,80]];
 for(const f of FN){const nm=['01','02','03'].map(j=>f+'_'+j+'_r'),ftip=()=>B[nm[2]].localToWorld(tl(nm[2]).sub(h(nm[2])));
  const adq=new T.Quaternion().setFromAxisAngle(palmR,((o.ad||AD)[FN.indexOf(f)]||0)*D),setF=a=>{for(let j=0;j<3;j++)B[nm[j]].quaternion.setFromAxisAngle(K.fk.r,-a[j]*D);B[nm[0]].quaternion.premultiply(adq);B[nm[0]].updateWorldMatrix(false,true)};
  let TG=FT;const fc=a=>{setF(a);const t=ftip().applyMatrix4(inv);let cc=(t.x+HX-TG[0])**2+(t.z-HZ-TG[1])**2;for(let i=0;i<3;i++){const [p0,p1]=seg(nm[i],nm[i+1]);for(let k=(i?0:1);k<=4;k++){const d=R4[i]-sd(p0.clone().lerp(p1,k/4));if(d>0)cc+=40*d*d}}
   return cc+2e-6*(a[0]*a[0])+1e-6*(a[1]-a[2]*1.2)**2};
  let best,bc;const find=()=>{best=null;bc=1e9;for(const a0 of [-25,-5,15,35])for(const a1 of [20,50,80,105])for(const a2 of [10,40,70]){const a=[a0,a1,a2],cc=fc(a);if(cc<bc){bc=cc;best=a}}
  for(const st of [12,6,3,1.5])for(let n=0,mvd=true;mvd&&n<20;n++){mvd=false;for(let k=0;k<3;k++)for(const d of [st,-st]){const a=best.slice();a[k]=Math.min(FL[k][1],Math.max(FL[k][0],a[k]+d));const cc=fc(a);if(cc<bc-1e-7){bc=cc;best=a;mvd=true}}}};find();
  if(Math.sqrt(bc)>(o.fmax??.15)){TG=[FS[0],FS[1]-HZ];find();out[f+'_side']=1}   // 앞면 가장자리에 못 닿으면 옆면 가운데(x=-HX+fs0)에 손끝을 댐
  if(Math.sqrt(bc)>(o.fmax??.15)){best=[0,0,0];for(let j=0;j<3;j++){let a=j==0?-30:0,ok=a;for(;a<=[80,105,75][j];a+=2){best[j]=a;setF(best);if(pen(nm,R4,j)>0)break;ok=a}best[j]=ok}out[f+'_lay']=1}   // 가장자리에 못 닿는 손가락(집게)은 뒷면에 닿을 때까지만 굽혀 받침
  setF(best);out[f]=best.map(x=>+x.toFixed(1)).concat(+Math.sqrt(bc).toFixed(2))}
 // 엄지
 const tn=['thumb_01_r','thumb_02_r','thumb_03_r'],t1=tl(tn[0]).sub(h(tn[0])).normalize(),t2=tl(tn[1]).sub(h(tn[1])).normalize();
 const fx1=new T.Vector3().crossVectors(t1,palmR).normalize(),fx2=new T.Vector3().crossVectors(t2,palmR).normalize();
 const setT=a=>{B[tn[0]].quaternion.setFromAxisAngle(palmR,a[0]*D).multiply(new T.Quaternion().setFromAxisAngle(dirR,a[1]*D)).multiply(new T.Quaternion().setFromAxisAngle(fk,a[2]*D));
  B[tn[1]].quaternion.setFromAxisAngle(fx2,a[3]*D);B[tn[2]].quaternion.setFromAxisAngle(fx2,a[4]*D);B[tn[0]].updateWorldMatrix(false,true)};
 const tip=()=>B[tn[2]].localToWorld(tl(tn[2]).sub(h(tn[2])));
 setT([0,0,0,0,0]);const base=wp(tn[0]).applyMatrix4(inv),tv=o.th||[HX+(o.tx??.02),base.y+(o.ty??.3),o.tzz??.1],tg=new T.Vector3(tv[0],tv[1],tv[2]).applyMatrix4(phM);   // 옮긴 뒤의 휴대폰 기준(어려운 일 23: 전에는 옮기기 전 자리로 재서 손목 오차만큼 어긋났음)

 const TR=o.trad||[.085,.075,.062],TL=[[-65,65],[-65,65],[-65,65],[-15,70],[-15,70]];
 const cost=a=>{setT(a);const tp=tip();let cc=tp.distanceToSquared(tg);if(o.th&&tv[2]>HZ){const z=tp.clone().applyMatrix4(inv).z;if(z<HZ+TR[2])cc+=10*(HZ+TR[2]-z)**2}   // 화면 위 목표: 엄지 끝이 앞면보다 뒤에 있으면 큰 벌점(뒷면에서 목표 바로 뒤에 붙는 가짜 답을 막음)
  for(let i=0;i<3;i++){const [p0,p1]=seg(tn[i],tn[i+1]);for(let k=1;k<=4;k++){const d=TR[i]-sd(p0.clone().lerp(p1,k/4));if(d>0)cc+=(o.tpen??300)*d*d}}
  return cc+5e-7*(a[0]*a[0]+a[1]*a[1]+a[2]*a[2])+1e-6*(a[3]*a[3]+a[4]*a[4])+(a[3]<0?4e-4*a[3]*a[3]:0)+(a[4]<0?4e-4*a[4]*a[4]:0)};
 let best=[0,0,0,0,0],bc=cost(best);for(const a0 of [-60,-30,0,30,60])for(const a1 of [-60,-30,0,30,60])for(const a2 of [-60,-30,0,30,60])for(const a3 of [0,30])for(const a4 of [0,30]){const a=[a0,a1,a2,a3,a4],cc=cost(a);if(cc<bc){bc=cc;best=a}}
 for(const st of [16,8,4,2,1])for(let n=0,mvd=true;mvd&&n<20;n++){mvd=false;for(let k=0;k<5;k++)for(const d of [st,-st]){const a=best.slice();a[k]=Math.min(TL[k][1],Math.max(TL[k][0],a[k]+d));const cc=cost(a);if(cc<bc-1e-7){bc=cc;best=a;mvd=true}}}
 setT(best);K.root.updateMatrixWorld(true);
 let pp=0;for(const n of ['index_01_r','middle_01_r','ring_01_r','pinky_01_r','thumb_01_r']){const a0=wp('hand_r'),b0=wp(n);for(let k=0;k<=4;k++){const d=(o.prad??.07)-sd(a0.clone().lerp(b0,k/4));if(d>pp)pp=d}}   // 손바닥이 휴대폰을 파고든 깊이
 console.log('grasp',JSON.stringify({armErr:er,palmPen:+pp.toFixed(3),tipP:tip().applyMatrix4(inv).toArray().map(x=>+x.toFixed(2)),wristBend:+bend.toFixed(1),fingers:out,thumb:best,thumbBase:[+base.x.toFixed(2),+base.y.toFixed(2),+base.z.toFixed(2)],thumbGap:+Math.sqrt(tip().distanceToSquared(tg)).toFixed(3)}))};
