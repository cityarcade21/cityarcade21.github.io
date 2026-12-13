// 왼손 집게손가락으로 화면 누르기(어려운 일 23, 2026-12-14). scene15.js가 페이지에 넣고 컷마다 window.__TAP(s.tap) 을 부른다
// 까닭: 쥔 손(오른손) 엄지는 짧아서 하트(화면 왼쪽 아래)에 못 닿음(README '하트 누르기'). 2D 살색 막대 대신 몸과 이어진 3D 왼손으로 누른다
// s.tap = {l: 화면에서 뜬 거리(0 = 닿음), e: 들어오는 정도(0 = 하트 위, 1 = 화면 밖 왼쪽 아래), at:[x,y] 화면 자리(휴대폰 기준, 없으면 하트)} · 없으면 왼팔을 처음 자세로 되돌림
// 방법: 손 방향(집게가 화면을 비스듬히 누르는 방향)을 먼저 정해 손뼈에 직접 넣고, 집게 끝이 목표에 오도록 손목 목표를 남은 오차만큼 11번 옮겨 팔 IK를 다시 푼다
window.__TAP=(tp)=>{const {T,P,solveArm}=window.__GP,PPp=P[0],K=PPp.K,W=PPp.W,B=K.B,BD=K.BD,ph=window.__ph,D=Math.PI/180;
 const NM=['clavicle_l','upperarm_l','lowerarm_l','hand_l'].concat(['thumb','index','middle','ring','pinky'].flatMap(f=>['01','02','03'].map(j=>f+'_'+j+'_l'))).filter(n=>B[n]);
 // 오른손(쥔 손) 지키기: solveArm은 poseX로 온몸을 다시 잡아 grasp.js가 직접 돌린 오른손·손가락·엄지를 지운다 → 처음 값을 적어 두고 팔 IK 뒤마다 되돌림
 const RN=Object.keys(B).filter(n=>n.endsWith('_r')&&/^(hand|thumb|index|middle|ring|pinky)/.test(n));
 if(!window.__TAP0){window.__TAP0={};for(const n of NM.concat(RN))window.__TAP0[n]=B[n].quaternion.clone()}
 const keepR=()=>{for(const n of RN)B[n].quaternion.copy(window.__TAP0[n])};
 if(!tp){for(const n of NM)B[n].quaternion.copy(window.__TAP0[n]);keepR();K.root.updateMatrixWorld(true);return}
 const h=n=>new T.Vector3().fromArray(BD[n].head),tl=n=>new T.Vector3().fromArray(BD[n].tail),wp=n=>B[n].getWorldPosition(new T.Vector3());
 const PS=window.__PS||1,q=ph.quaternion,X=new T.Vector3(1,0,0).applyQuaternion(q),Y=new T.Vector3(0,1,0).applyQuaternion(q),Z=new T.Vector3(0,0,1).applyQuaternion(q);
 const vc=(a,b,d)=>new T.Vector3().addScaledVector(X,a).addScaledVector(Y,b).addScaledVector(Z,d);
 const at=tp.at||[(50/620-.5)*(.78-.11)*PS,(.5-1030/1300)*(1.6-.11)*PS],e=tp.e||0,en=tp.en||[-.3,-.75,.4];
 const tg=ph.position.clone().add(vc(at[0]+en[0]*e,at[1]+en[1]*e,(.0375+.012)*PS+(tp.r??.05)+(tp.l||0)+en[2]*e));   // 집게 끝 뼈 끝 자리(손끝 살 두께 r만큼 화면에서 띄움)
 const dv=tp.dir||[.6,.75,-.25],pv=tp.palm||[.25,-.8,-.5];   // 후보 24개를 재서 고름(집게 끝 오차 0.03, 손목 꺾임 36도, 팔이 몸 앞으로 자연스럽게 옴)
 const dirW=vc(...dv).normalize(),palmW=vc(...pv);palmW.addScaledVector(dirW,-palmW.dot(dirW)).normalize();
 const dirL=h('middle_01_l').sub(h('hand_l')),HL=dirL.length();dirL.normalize();const fk=K.fk.l.clone();fk.addScaledVector(dirL,-fk.dot(dirL)).normalize();const palmL=dirL.clone().applyAxisAngle(fk,(tp.ps??-1)*Math.PI/2);
 const mL=new T.Matrix4().makeBasis(dirL,palmL,new T.Vector3().crossVectors(dirL,palmL)),mW=new T.Matrix4().makeBasis(dirW,palmW,new T.Vector3().crossVectors(dirW,palmW));
 const Qh=new T.Quaternion().setFromRotationMatrix(mW.multiply(mL.transpose())),sc=K.root.getWorldScale(new T.Vector3()).x;
 const FA={index:tp.fi||[8,12,8],middle:[70,88,70],ring:[76,90,72],pinky:[80,90,72]};
 const setH=()=>{keepR();B.hand_l.quaternion.copy(B.hand_l.parent.getWorldQuaternion(new T.Quaternion()).invert().multiply(Qh));for(const f in FA)for(let j=0;j<3;j++)B[f+'_0'+(j+1)+'_l'].quaternion.setFromAxisAngle(K.fk.l,-FA[f][j]*D);
  for(const j of ['01','02','03'])B['thumb_'+j+'_l'].quaternion.copy(window.__TAP0['thumb_'+j+'_l']);K.root.updateMatrixWorld(true)};
 const tip=()=>B.index_03_l.localToWorld(tl('index_03_l').sub(h('index_03_l')));
 let wr=tg.clone().addScaledVector(dirW,-(HL+.62)*sc),er=0,res=0;
 const sol=()=>{er=solveArm(K,W,'l',{w:wr.toArray(),p:wr.clone().addScaledVector(dirW,HL*sc).toArray()},PPp.o.t||0,null,0);K.root.updateMatrixWorld(true);setH();return tg.clone().sub(tip())};
 let bw=wr.clone(),br=1e9;for(let it=0;it<14;it++){const d=sol();res=d.length();if(res<br){br=res;bw.copy(wr)}if(res<.02)break;wr.addScaledVector(d,it<6?1:.6)}
 if(res>br+1e-6){wr.copy(bw);res=sol().length()}   // 팔 IK가 다른 답으로 튀어 오차가 커진 번은 버리고 가장 잘 맞은 손목 자리로 되돌림
 const fa=wp('hand_l').sub(wp('lowerarm_l')).normalize();
 if(tp.log)console.log('tap',JSON.stringify({armErr:er,tipErr:+res.toFixed(3),wristBend:+(Math.acos(Math.min(1,fa.dot(dirW)))/D).toFixed(1)}))};
