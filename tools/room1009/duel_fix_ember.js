// 춤대결4(2026-12-13): 세리나(ember) 빨간 코트 옷뚫림 막기. hipdance2_video.js에 PREJS=tools/room1009/duel_fix_ember.js로 넘김(K.cover 뒤에 실행)
// ① 코트 앞쪽 가운데 벨트 아래(y<2.2, |x|<1.6) 점의 뼈 무게를 반경 1.8 안 이웃과 고르게: K.cover 뒤 앞자락 두 겹이 서로 다른 허벅지를 따라 엇갈려 앞트임에 어두운 삼각형이 비쳤음
// ② 벨트 아래 코트 속 몸 면 숨김(앞쪽, 코트 점 0.9 안): 엉덩이를 흔들면 배 살이 코트 밖으로 비쳤음
window.SMR=1.8;window.SMX=1.6;window.SMY=2.2;window.HD=0.9;window.HY1=2.9;
(()=>{const R=+(window.SMR||0.35),Y1=+(window.SMY||3.2),XW=+(window.SMX||1.3);let me=null;K.g.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count==2104)me=o});if(!me){console.log('no coat');return}
const g=me.geometry,P=g.attributes.position.array,A=g.attributes.skinIndex,B=g.attributes.skinWeight,SI=A.array.slice(),SW=B.array.slice(),n=A.count;
const sel=[];for(let v=0;v<n;v++){const x=P[3*v],y=P[3*v+1],z=P[3*v+2];if(y<Y1&&z>+(window.SMZ??-0.2)&&Math.abs(x)<XW)sel.push(v)}
for(const v of sel){const x=P[3*v],y=P[3*v+1],z=P[3*v+2];const acc=new Map();let tw=0;
 for(let u=0;u<n;u++){const dx=P[3*u]-x,dy=P[3*u+1]-y,dz=P[3*u+2]-z,d2=dx*dx+dy*dy+dz*dz;if(d2>R*R)continue;const k=Math.exp(-d2/(R*R/4));tw+=k;for(let j=0;j<4;j++){const b=SI[4*u+j],w=SW[4*u+j];if(w>0)acc.set(b,(acc.get(b)||0)+w*k)}}
 // 가운데로 갈수록 세게(가장자리는 원래대로)
 const s=Math.min(1,Math.max(0,(XW-Math.abs(x))/(XW*0.4)));
 const orig=new Map();for(let j=0;j<4;j++){const b=SI[4*v+j],w=SW[4*v+j];if(w>0)orig.set(b,w)}
 const mix=new Map();for(const [b,w] of acc)mix.set(b,s*w/tw);for(const [b,w] of orig)mix.set(b,(mix.get(b)||0)+(1-s)*w);
 const top=[...mix].sort((a,b)=>b[1]-a[1]).slice(0,4);const sum=top.reduce((a,c)=>a+c[1],0);
 for(let j=0;j<4;j++){A.array[4*v+j]=top[j]?top[j][0]:0;B.array[4*v+j]=top[j]?top[j][1]/sum:0}}
A.needsUpdate=B.needsUpdate=true;})();
(()=>{let bo=null,co=null;K.g.traverse(o=>{if(o.isSkinnedMesh){const c=o.geometry.attributes.position.count;if(c==3337)bo=o;if(c==2104)co=o}});if(!bo||!co){;return}
const g=bo.geometry,P=g.attributes.position.array,CP=co.geometry.attributes.position.array,ix=g.index.array,keep=[];const Y0=+(window.HY0||0.6),Y1=+(window.HY1||2.6),D=+(window.HD||0.35);let cut=0;
const near=v=>{const x=P[3*v],y=P[3*v+1],z=P[3*v+2];if(y<Y0||y>Y1||z<0)return false;for(let u=0;u<CP.length;u+=3){const dx=CP[u]-x,dy=CP[u+1]-y,dz=CP[u+2]-z;if(dx*dx+dy*dy+dz*dz<D*D&&CP[u+2]>z)return true}return false};
const nv=new Map();const N=v=>{if(!nv.has(v))nv.set(v,near(v));return nv.get(v)};
for(let f=0;f<ix.length;f+=3){if(N(ix[f])&&N(ix[f+1])&&N(ix[f+2])){cut++;continue}keep.push(ix[f],ix[f+1],ix[f+2])}
g.setIndex(keep);})();
