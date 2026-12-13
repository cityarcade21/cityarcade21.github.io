// 한 손 휴대폰 쥐기(어려운 일 22, 2026-12-14). scene15.js가 페이지에 넣는다: HOLD {"mode":"grasp",...} → window.__GRASP(o)
// 방법: ① 휴대폰 자리(얼굴 쪽을 보게)를 먼저 정함 ② 휴대폰 기준으로 손 자리(손허리 m)·손 방향(ang)을 정해 팔 IK(손목 w·가운뎃손가락 뿌리 p)
//  ③ 팔 IK에는 손목 관절이 없으므로 손뼈를 목표 방향으로 직접 돌림(손바닥이 휴대폰 뒷면을 정확히 봄) ④ 남은 손목 자리 오차만큼 휴대폰을 손 쪽으로 옮김(쥔 모양은 그대로)
//  ⑤ 네 손가락: 마디마다 휴대폰 상자에 닿을 때까지 굽힘(왼쪽 긴 옆면을 감쌈) ⑥ 엄지: 끝이 오른쪽 옆면 목표 th에 닿게 다섯 각도를 찾음(뚫림 벌점)
// 기본값 = 사용자에게 보일 후보 C. 로그 'grasp': armErr 손목 자리 오차 · wristBend 손목 꺾임(도) · 손가락 각도 · thumbGap 엄지 끝~목표 거리
// o: at 눈에서 본 휴대폰 자리[x,y,z] · tx,ty,tzz 엄지 목표(옆면 밖으로·엄지 뿌리에서 위로·앞뒤) · ang 손 방향(휴대폰 -x에서 +y 쪽으로, 도) · m 가운뎃손가락 뿌리 자리[x,y,z](휴대폰 기준, z는 뒷면에서 떨어진 거리) · roll 휴대폰 기울임(도) · tz 손끝 쪽을 뒷면으로 기울임 · th 엄지 끝 목표[x,y,z] · f,up,sx,sz 휴대폰 자리(face와 같음)
window.__GRASP=(o)=>{const {T,P,solveArm}=window.__GP,PPp=P[0],K=PPp.K,W=PPp.W,B=K.B,BD=K.BD,ph=window.__ph,D=Math.PI/180;
 const h=n=>new T.Vector3().fromArray(BD[n].head),tl=n=>new T.Vector3().fromArray(BD[n].tail),wp=n=>B[n].getWorldPosition(new T.Vector3());
 const PW=.78,PH=1.6,PD=.075,HX=PW/2+.03,HY=PH/2+.03,HZ=PD/2+.03;
 const dirR=h('middle_01_r').sub(h('hand_r')),HL=dirR.length();dirR.normalize();const fk=K.fk.r.clone();fk.addScaledVector(dirR,-fk.dot(dirR)).normalize();const palmR=dirR.clone().applyAxisAngle(fk,-Math.PI/2);
 if(o.at){const e=window.__eye,cc=e.clone().add(new T.Vector3(...o.at));ph.position.copy(cc);ph.quaternion.setFromRotationMatrix(new T.Matrix4().lookAt(e,cc,new T.Vector3(0,1,0)))}   // at: 눈에서 본 휴대폰 자리[x,y,z](화면은 눈을 봄)
 if(o.roll)ph.quaternion.multiply(new T.Quaternion().setFromAxisAngle(new T.Vector3(0,0,1),o.roll*D));
 const c=ph.position.clone(),q=ph.quaternion.clone(),X=new T.Vector3(1,0,0).applyQuaternion(q),Y=new T.Vector3(0,1,0).applyQuaternion(q),Z=new T.Vector3(0,0,1).applyQuaternion(q);
 const pt=(a,b,d)=>c.clone().addScaledVector(X,a).addScaledVector(Y,b).addScaledVector(Z,d),vc=(a,b,d)=>new T.Vector3().addScaledVector(X,a).addScaledVector(Y,b).addScaledVector(Z,d);
 const ang=(o.ang??28)*D,dirW=vc(-Math.cos(ang),Math.sin(ang),o.tz||0).normalize(),palmW=Z.clone().addScaledVector(X,o.px||0);palmW.addScaledVector(dirW,-palmW.dot(dirW)).normalize();
 const mR=new T.Matrix4().makeBasis(dirR,palmR,new T.Vector3().crossVectors(dirR,palmR)),mW=new T.Matrix4().makeBasis(dirW,palmW,new T.Vector3().crossVectors(dirW,palmW));
 const Qh=new T.Quaternion().setFromRotationMatrix(mW.multiply(mR.transpose()));
 const mv=o.m||[-.27,-.3,.14],mcp=pt(mv[0],mv[1],-HZ-mv[2]),sc=K.root.getWorldScale(new T.Vector3()).x,wr=mcp.clone().addScaledVector(dirW,-HL*sc);
 const er=solveArm(K,W,'r',{w:wr.toArray(),p:mcp.toArray()},PPp.o.t||0,null,0);K.root.updateMatrixWorld(true);
 const fa=wp('hand_r').sub(wp('lowerarm_r')).normalize(),bend=Math.acos(Math.min(1,fa.dot(dirW)))/D;
 B.hand_r.quaternion.copy(B.hand_r.parent.getWorldQuaternion(new T.Quaternion()).invert().multiply(Qh));
 const FN=['index','middle','ring','pinky'];for(const f of FN)for(const j of ['01','02','03'])B[f+'_'+j+'_r'].quaternion.identity();
 K.root.updateMatrixWorld(true);ph.position.copy(c).add(wp('hand_r').sub(wr));ph.quaternion.copy(q);ph.updateMatrixWorld(true);window.__pc=ph.position.clone();
 // 휴대폰 상자까지 거리(휴대폰 기준, 음수 = 안)
 const inv=new T.Matrix4().copy(ph.matrixWorld).invert(),v=new T.Vector3();
 const sd=p=>{v.copy(p).applyMatrix4(inv);const x=Math.abs(v.x)-HX,y=Math.abs(v.y)-HY,z=Math.abs(v.z)-HZ;return Math.hypot(Math.max(x,0),Math.max(y,0),Math.max(z,0))+Math.min(Math.max(x,y,z),0)};
 const seg=(n,nx)=>{const a=wp(n),b=nx?wp(nx):B[n].localToWorld(tl(n).sub(h(n)));return [a,b]};
 const pen=(names,rad,from)=>{let m=0;for(let i=from;i<3;i++){const [a,b]=seg(names[i],names[i+1]);for(let k=(i==from?1:0);k<=4;k++){const d=rad[i]-sd(a.clone().lerp(b,k/4));if(d>m)m=d}}return m};
 const LIM=o.lim||[80,105,75],R4=o.rad||[.085,.075,.062],out={};
 // 네 손가락: 끝이 앞면 왼쪽 가장자리 안쪽 줄(x=-HX+fx, z=HZ+fz)에 가깝게, 뚫지 않게 세 마디 각도를 찾음(가운데 마디가 모서리에 걸려 못 굽는 것을 첫 마디를 들어 풀어 줌)
 const FT=o.ft||[.1,.05],FL=[[-35,80],[0,110],[0,80]];
 for(const f of FN){const nm=['01','02','03'].map(j=>f+'_'+j+'_r'),ftip=()=>B[nm[2]].localToWorld(tl(nm[2]).sub(h(nm[2])));
  const setF=a=>{for(let j=0;j<3;j++)B[nm[j]].quaternion.setFromAxisAngle(K.fk.r,-a[j]*D);B[nm[0]].updateWorldMatrix(false,true)};
  const fc=a=>{setF(a);const t=ftip().applyMatrix4(inv);let cc=(t.x+HX-FT[0])**2+(t.z-HZ-FT[1])**2;for(let i=0;i<3;i++){const [p0,p1]=seg(nm[i],nm[i+1]);for(let k=(i?0:1);k<=4;k++){const d=R4[i]-sd(p0.clone().lerp(p1,k/4));if(d>0)cc+=40*d*d}}
   return cc+2e-6*(a[0]*a[0])+1e-6*(a[1]-a[2]*1.2)**2};
  let best=null,bc=1e9;for(const a0 of [-25,-5,15,35])for(const a1 of [20,50,80,105])for(const a2 of [10,40,70]){const a=[a0,a1,a2],cc=fc(a);if(cc<bc){bc=cc;best=a}}
  for(const st of [12,6,3,1.5])for(let n=0,mvd=true;mvd&&n<20;n++){mvd=false;for(let k=0;k<3;k++)for(const d of [st,-st]){const a=best.slice();a[k]=Math.min(FL[k][1],Math.max(FL[k][0],a[k]+d));const cc=fc(a);if(cc<bc-1e-7){bc=cc;best=a;mvd=true}}}
  if(Math.sqrt(bc)>(o.fmax??.15)){best=[0,0,0];for(let j=0;j<3;j++){let a=j==0?-30:0,ok=a;for(;a<=[80,105,75][j];a+=2){best[j]=a;setF(best);if(pen(nm,R4,j)>0)break;ok=a}best[j]=ok}out[f+'_lay']=1}   // 가장자리에 못 닿는 손가락(집게)은 뒷면에 닿을 때까지만 굽혀 받침
  setF(best);out[f]=best.map(x=>+x.toFixed(1)).concat(+Math.sqrt(bc).toFixed(2))}
 // 엄지
 const tn=['thumb_01_r','thumb_02_r','thumb_03_r'],t1=tl(tn[0]).sub(h(tn[0])).normalize(),t2=tl(tn[1]).sub(h(tn[1])).normalize();
 const fx1=new T.Vector3().crossVectors(t1,palmR).normalize(),fx2=new T.Vector3().crossVectors(t2,palmR).normalize();
 const setT=a=>{B[tn[0]].quaternion.setFromAxisAngle(palmR,a[0]*D).multiply(new T.Quaternion().setFromAxisAngle(dirR,a[1]*D)).multiply(new T.Quaternion().setFromAxisAngle(fk,a[2]*D));
  B[tn[1]].quaternion.setFromAxisAngle(fx2,a[3]*D);B[tn[2]].quaternion.setFromAxisAngle(fx2,a[4]*D);B[tn[0]].updateWorldMatrix(false,true)};
 const tip=()=>B[tn[2]].localToWorld(tl(tn[2]).sub(h(tn[2])));
 setT([0,0,0,0,0]);const base=wp(tn[0]).applyMatrix4(inv),tv=o.th||[HX+(o.tx??.07),base.y+(o.ty??.4),o.tzz??.02],tg=pt(tv[0],tv[1],tv[2]);
 const TR=o.trad||[.085,.075,.062],TL=[[-65,65],[-65,65],[-65,65],[-15,70],[-15,70]];
 const cost=a=>{setT(a);let cc=tip().distanceToSquared(tg);for(let i=0;i<3;i++){const [p0,p1]=seg(tn[i],tn[i+1]);for(let k=1;k<=4;k++){const d=TR[i]-sd(p0.clone().lerp(p1,k/4));if(d>0)cc+=30*d*d}}
  return cc+5e-7*(a[0]*a[0]+a[1]*a[1]+a[2]*a[2])+1e-6*(a[3]*a[3]+a[4]*a[4])+(a[3]<0?4e-4*a[3]*a[3]:0)+(a[4]<0?4e-4*a[4]*a[4]:0)};
 let best=[0,0,0,0,0],bc=cost(best);for(const a0 of [-60,-30,0,30,60])for(const a1 of [-60,-30,0,30,60])for(const a2 of [-60,-30,0,30,60])for(const a3 of [0,30])for(const a4 of [0,30]){const a=[a0,a1,a2,a3,a4],cc=cost(a);if(cc<bc){bc=cc;best=a}}
 for(const st of [16,8,4,2,1])for(let n=0,mvd=true;mvd&&n<20;n++){mvd=false;for(let k=0;k<5;k++)for(const d of [st,-st]){const a=best.slice();a[k]=Math.min(TL[k][1],Math.max(TL[k][0],a[k]+d));const cc=cost(a);if(cc<bc-1e-7){bc=cc;best=a;mvd=true}}}
 setT(best);K.root.updateMatrixWorld(true);
 console.log('grasp',JSON.stringify({armErr:er,wristBend:+bend.toFixed(1),fingers:out,thumb:best,thumbBase:[+base.x.toFixed(2),+base.y.toFixed(2),+base.z.toFixed(2)],thumbGap:+Math.sqrt(tip().distanceToSquared(tg)).toFixed(3)}))};
