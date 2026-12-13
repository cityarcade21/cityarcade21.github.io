// 머리카락이 팔을 뚫지 않게(2026-12-13 어려운 일 17, 사용자 선택): 머리카락은 굳은 껍질이라 누워서 팔을 베면 단발 끝이 팔을 뚫고 반대쪽으로 나왔다.
// HAIRCOL(i): i번 사람의 머리카락 점 가운데 팔(모든 사람의 위팔·아래팔·손) 가까이에 있는 것을 '팔에서 머리 쪽' 면까지 밀어 팔 위에 눕힌다.
//   팔 반지름 R(위팔 0.5, 아래팔 0.42, 손 0.4 — 모델 단위, 1=10cm)의 INF배(2.2) 안에 있는 점만, 가장자리로 갈수록 약하게.
//   자세를 다 잡은 뒤(가리기 손까지) 장면 post 끝에 부른다. PLACE가 불릴 때마다(장면이 바뀔 때) 처음 모양으로 되돌린다.
//   손을 머리 뒤에 대는 자세처럼 손과 머리 사이에 머리카락이 끼는 자세에는 쓰지 않는다(머리카락이 머리 안으로 밀림).
;(()=>{const SAVE=new Map();   /* 조각마다 처음 자리(앞면·뒷면 조각이 userData를 같이 써서 따로 둠) */
const hairs=i=>{const r=[];__S.MS[i].g2.traverse(o=>{if(o.isSkinnedMesh&&o.name=='hair'&&!r.some(x=>x.geometry===o.geometry))r.push(o)});return r};
window.HAIRRESET=()=>{__S.MS.forEach((m,i)=>{for(const o of hairs(i)){const g=o.geometry,p=SAVE.get(g);if(p){g.attributes.position.array.set(p);g.attributes.position.needsUpdate=true}}})};
if(!window.PLACE0){window.PLACE0=window.PLACE;window.PLACE=(...a)=>{HAIRRESET();return PLACE0(...a)}}
window.HAIRCOL=(i,opt)=>{opt=opt||{};const {T}=__S;const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const INF=opt.inf||2.2,MG=opt.margin??0.03;
 const inv=new T.Matrix4().copy(m.g2.matrixWorld).invert();const caps=[];
 for(const mm of __S.MS){if(mm.g2.position.x>20)continue;for(const s of ['l','r']){const P=n=>mm.BB[n]?mm.BB[n].getWorldPosition(new T.Vector3()).applyMatrix4(inv):null;
  const a=P('upperarm_'+s),b=P('lowerarm_'+s),c=P('hand_'+s),d=P('middle_01_'+s);if(a&&b)caps.push([a,b,0.5]);if(b&&c)caps.push([b,c,0.42]);if(c&&d)caps.push([c,d.clone().add(d.clone().sub(c)),0.4])}}
 let moved=0;for(const o of hairs(i)){const g=o.geometry,PA=g.attributes.position,NA=g.attributes.normal,SI=g.attributes.skinIndex.array,SW=g.attributes.skinWeight.array,sk=o.skeleton;
  if(!SAVE.has(g))SAVE.set(g,PA.array.slice());
  const p0=SAVE.get(g),out=PA.array;out.set(p0);const n=PA.count;o.updateMatrixWorld(true);const bi=new T.Matrix4().copy(o.matrixWorld).invert();   /* 지금 몸 자리 기준(묶을 때 자리가 아님: 눕히면 달라짐) */
  const BM=sk.bones.map((b,j)=>new T.Matrix4().multiplyMatrices(b.matrixWorld,sk.boneInverses[j]).premultiply(bi).multiply(o.bindMatrix).elements);
  const Q=new Float32Array(n*3),MV=new Float32Array(n*9);const hc=new T.Vector3();
  for(let k=0;k<n;k++){const x=p0[k*3],y=p0[k*3+1],z=p0[k*3+2];let e=[0,0,0,0,0,0,0,0,0,0,0,0];
   for(let j=0;j<4;j++){const w=SW[k*4+j];if(!w)continue;const M=BM[SI[k*4+j]];e[0]+=w*M[0];e[1]+=w*M[1];e[2]+=w*M[2];e[3]+=w*M[4];e[4]+=w*M[5];e[5]+=w*M[6];e[6]+=w*M[8];e[7]+=w*M[9];e[8]+=w*M[10];e[9]+=w*M[12];e[10]+=w*M[13];e[11]+=w*M[14]}
   Q[k*3]=e[0]*x+e[3]*y+e[6]*z+e[9];Q[k*3+1]=e[1]*x+e[4]*y+e[7]*z+e[10];Q[k*3+2]=e[2]*x+e[5]*y+e[8]*z+e[11];for(let q=0;q<9;q++)MV[k*9+q]=e[q];hc.x+=Q[k*3];hc.y+=Q[k*3+1];hc.z+=Q[k*3+2]}
  hc.multiplyScalar(1/n);const p=new T.Vector3(),ax=new T.Vector3(),cp=new T.Vector3(),nn=new T.Vector3(),dd=new T.Vector3(),m3=new T.Matrix3();let any=false;
  for(let k=0;k<n;k++){p.set(Q[k*3],Q[k*3+1],Q[k*3+2]);let ch=false;
   for(const [a,b,r] of caps){ax.subVectors(b,a);const L=ax.length();ax.multiplyScalar(1/L);let t=dd.subVectors(p,a).dot(ax);t=Math.max(0,Math.min(L,t));cp.copy(a).addScaledVector(ax,t);
    const dist=p.distanceTo(cp),RI=r*INF;if(dist>=RI)continue;nn.subVectors(hc,cp);nn.addScaledVector(ax,-nn.dot(ax));if(nn.lengthSq()<1e-8)continue;nn.normalize();
    const s=dd.subVectors(p,cp).dot(nn),need=r+MG-s;if(need<=0)continue;let u=Math.max(0,Math.min(1,(RI-dist)/(RI-r*1.4)));u=u*u*(3-2*u);p.addScaledVector(nn,need*u);ch=true}
   if(ch){dd.set(p.x-Q[k*3],p.y-Q[k*3+1],p.z-Q[k*3+2]);m3.set(MV[k*9],MV[k*9+3],MV[k*9+6],MV[k*9+1],MV[k*9+4],MV[k*9+7],MV[k*9+2],MV[k*9+5],MV[k*9+8]).invert();dd.applyMatrix3(m3);
    out[k*3]+=dd.x;out[k*3+1]+=dd.y;out[k*3+2]+=dd.z;moved++;any=true}}
  PA.needsUpdate=true}   /* 법선은 그대로 둔다(다시 계산하면 머리카락이 어둡게 찍혔음. 밀린 곳은 팔에 가려 거의 안 보임) */
 window.__LOG=(window.__LOG||'')+'LOG haircol '+i+' moved '+moved+'\n'}})();
