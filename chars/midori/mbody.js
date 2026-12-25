// 미도리 몸선·피부 다듬기 시험판(2026-12-25 미도리몸다듬기). 사용자가 하나를 고르면 그것만 정식 반영하고 이 파일은 지움.
// 주소 값: ?mbody=0(또는 없음) 지금 몸 / 굴곡 11·12·13(5·10·15%: 허리 더 잘록, 골반 선 더 둥글게) / 매끄럽게 31·32·33(5·10·15%: 치수 그대로, 각진 곳만)
// 피부 결·윤기 10%는 0 말고 모두. 쓰는 법: 게임 스크립트보다 먼저 넣으면 chars/midori/*.json을 받을 때 쉬는 자세 점을 고침(몸·옷·옷 밑 몸 모두 같은 식).
// 재질은 게임 쪽에서 m.mskin인 메시에 MBody.skin(mat). 치수 확인: node tools/mbody_file.js <값> <저장.json> 뒤 python3 tools/body_size.py --file <저장.json>
(function(G){
// ?mbody=all: 카지노에서만, 일곱 명(0·11·12·13·31·32·33)을 음료 바와 블랙잭 사이에 한 줄로 세움(casino/index.html MBody.all, kay.js model의 mb)
const ALL=!!(G.location&&/[?&]mbody=all\b/.test(location.search)),q=G.MBODY_Q!=null?+G.MBODY_Q:+((G.location&&location.search.match(/[?&]mbody=(\d+)/)||[])[1]||0);
let MODE='',P=0;const set=v=>{v=+v||0;MODE=v>=11&&v<=13?'curve':v>=31&&v<=33?'smooth':'';P=MODE?[.05,.1,.15][v%10-1]:0};set(q);const MODE0=MODE,P0=P;
// 굴곡: 허리·골반 높이(쉬는 자세, 1단위=10cm. 값은 python3 tools/body_size.py midori --json 의 y)와 둘레 차이를 P만큼 벌림
const YW=2.79,SW_=.55,YH=.24,SH=.95,KW=.347,KH=.3,KHZ=.5;
// 매끄럽게: 잔 굴곡을 걸러낸 면(S) 쪽으로 P만큼. 걸러내는 폭 = IT번
const IT=40,LAM=.5,MU=-.53;
const DEF=['Root','pelvis','thigh_l','calf_l','foot_l','ball_l','thigh_r','calf_r','foot_r','ball_r','spine_01','spine_02','spine_03','clavicle_l','clavicle_r','upperarm_l','lowerarm_l','hand_l','upperarm_r','lowerarm_r','hand_r','neck_01','head'];
let NAMES=DEF;
const isArm=n=>!n||/upperarm|lowerarm|twist|hand|index|middle|ring|pinky|thumb/.test(n),isEnd=n=>!n||/head|hand|foot|ball|index|middle|ring|pinky|thumb/.test(n);
function mask(m,i,f){const si=m.skinIndex,sw=m.skinWeight;if(!si||!sw)return 1;let s=0;for(let k=0;k<4;k++){const n=NAMES[si[i*4+k]];if(f(n))s+=sw[i*4+k];else if(f===isEnd&&/neck/.test(n))s+=sw[i*4+k]*.5}return Math.max(0,1-s)}
function flat(m){const p=m.pos,t=typeof p[0]==='number',n=t?p.length/3:p.length,A=new Float64Array(n*3);if(t)A.set(p);else for(let i=0;i<n;i++){A[i*3]=p[i][0];A[i*3+1]=p[i][1];A[i*3+2]=p[i][2]}return{A,n,t}}
function put(m,A,n,t){const r=v=>Math.round(v*1e5)/1e5;if(t)for(let i=0;i<n*3;i++)m.pos[i]=r(A[i]);else for(let i=0;i<n;i++){const p=m.pos[i];p[0]=r(A[i*3]);p[1]=r(A[i*3+1]);p[2]=r(A[i*3+2])}}
function weld(A,n){const M=new Map(),W=new Int32Array(n);let c=0;for(let i=0;i<n;i++){const k=Math.round(A[i*3]*2e3)+'_'+Math.round(A[i*3+1]*2e3)+'_'+Math.round(A[i*3+2]*2e3);let w=M.get(k);if(w===undefined)M.set(k,w=c++);W[i]=w}return{W,c}}
function normals(A,idx,W,c){const N=new Float64Array(c*3);for(let t=0;t<idx.length;t+=3){const a=idx[t]*3,b=idx[t+1]*3,d=idx[t+2]*3,ux=A[b]-A[a],uy=A[b+1]-A[a+1],uz=A[b+2]-A[a+2],vx=A[d]-A[a],vy=A[d+1]-A[a+1],vz=A[d+2]-A[a+2],x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;for(const v of[idx[t],idx[t+1],idx[t+2]]){const w=W[v]*3;N[w]+=x;N[w+1]+=y;N[w+2]+=z}}
 for(let i=0;i<c;i++){const l=Math.hypot(N[i*3],N[i*3+1],N[i*3+2])||1;N[i*3]/=l;N[i*3+1]/=l;N[i*3+2]/=l}return N}
function curve(m,A,n){for(let i=0;i<n;i++){const y=A[i*3+1];if(y<YH-3*SH||y>YW+3*SW_)continue;const w=mask(m,i,isArm);if(!w)continue;
  const a=Math.exp(-(((y-YW)/SW_)**2)),h=Math.exp(-(((y-YH)/SH)**2)),zc=.32+(.5-.32)*Math.min(1,Math.max(0,(y-YH)/(YW-YH)));
  A[i*3]*=1+P*w*(KH*h-KW*a);A[i*3+2]=zc+(A[i*3+2]-zc)*(1+P*w*(KH*KHZ*h-KW*a))}}
function smooth(m,A,n,W,c){const idx=m.idx,X=new Float64Array(c*3),K=new Float64Array(c),cnt=new Float64Array(c);
 for(let i=0;i<n;i++){const w=W[i];X[w*3]=A[i*3];X[w*3+1]=A[i*3+1];X[w*3+2]=A[i*3+2];K[w]+=mask(m,i,isEnd);cnt[w]++}
 for(let i=0;i<c;i++)K[i]/=cnt[i]||1;
 const E=new Map(),nb=[];for(let i=0;i<c;i++)nb.push([]);
 for(let t=0;t<idx.length;t+=3)for(let k=0;k<3;k++){const a=W[idx[t+k]],b=W[idx[t+(k+1)%3]];if(a===b)continue;const key=a<b?a*c+b:b*c+a;E.set(key,(E.get(key)||0)+1)}
 for(const [key,v] of E){const a=Math.floor(key/c),b=key-a*c;nb[a].push(b);nb[b].push(a);if(v===1)K[a]=K[b]=0}   // 가장자리(옷 밑단·몸 잘린 곳)는 그대로
 const S=X.slice(),T2=new Float64Array(c*3);
 for(let it=0;it<IT*2;it++){const f=it&1?MU:LAM;for(let i=0;i<c;i++){const L=nb[i],l=L.length;if(!l||!K[i]){T2[i*3]=S[i*3];T2[i*3+1]=S[i*3+1];T2[i*3+2]=S[i*3+2];continue}let x=0,y=0,z=0;for(const j of L){x+=S[j*3];y+=S[j*3+1];z+=S[j*3+2]}
   T2[i*3]=S[i*3]+f*(x/l-S[i*3]);T2[i*3+1]=S[i*3+1]+f*(y/l-S[i*3+1]);T2[i*3+2]=S[i*3+2]+f*(z/l-S[i*3+2])}S.set(T2)}
 let mx=0;for(let i=0;i<n;i++){const w=W[i],k=P*K[w];for(let j=0;j<3;j++){const d=k*(S[w*3+j]-X[w*3+j]);A[i*3+j]+=d;if(Math.abs(d)>mx)mx=Math.abs(d)}}return mx}
function mesh(m){if(!m||!m.pos||!m.pos.length||!m.idx)return;const {A,n,t}=flat(m),{W,c}=weld(A,n),N0=m.n&&normals(A,m.idx,W,c);
 if(MODE==='curve')curve(m,A,n);else smooth(m,A,n,W,c);
 if(m.n){const N1=normals(A,m.idx,W,c);for(let i=0;i<n;i++){const w=W[i]*3;let x=m.n[i*3]+N1[w]-N0[w],y=m.n[i*3+1]+N1[w+1]-N0[w+1],z=m.n[i*3+2]+N1[w+2]-N0[w+2];const l=Math.hypot(x,y,z)||1;m.n[i*3]=Math.round(x/l*1e4)/1e4;m.n[i*3+1]=Math.round(y/l*1e4)/1e4;m.n[i*3+2]=Math.round(z/l*1e4)/1e4}}
 put(m,A,n,t)}
function apply(d,v){set(v!=null?v:q);if(!MODE||!d||d.mbody)return d;const L=Array.isArray(d.meshes)?d.meshes:null;if(!L)return d;d.mbody=v!=null?v:q;if(G.MBody)G.MBody.n=(G.MBody.n||0)+1;
 if(Array.isArray(d.bones)&&d.bones.length)NAMES=d.bones.map(b=>b.name);
 for(const m of L){mesh(m);if(m.name==='body'&&/^body/.test(m.tex||''))m.mskin=1}return d}
// 피부 결·윤기 10%: 윤기 = 거칠기 10% 낮춤(반짝임이 없는 재질은 옅은 반짝임을 넣음), 결 = 피부 그림의 잔무늬를 10% 더 또렷하게
function skin(mat){if(!mat||mat.mbody)return mat;mat.mbody=1;
 if('roughness'in mat)mat.roughness*=.9;else if(mat.specular){mat.specular.setScalar(.1);mat.shininess=28}
 let tries=0;const go=()=>{const t=mat.map,im=t&&t.image;if(!im||!im.width){if(tries++<150)setTimeout(go,200);return}if(im.getContext)return;
  try{const w=im.width,h=im.height,c=document.createElement('canvas'),s=document.createElement('canvas');c.width=w;c.height=h;s.width=w>>2;s.height=h>>2;
   const x=c.getContext('2d'),sx=s.getContext('2d');sx.drawImage(im,0,0,s.width,s.height);x.imageSmoothingQuality='high';x.drawImage(s,0,0,w,h);const B=x.getImageData(0,0,w,h).data;x.drawImage(im,0,0);const I=x.getImageData(0,0,w,h),a=I.data;
   for(let i=0;i<a.length;i++)if((i&3)!==3)a[i]+=.1*(a[i]-B[i]);   // Uint8Clamped라 넘치면 알아서 잘림
   x.putImageData(I,0,0);t.image=c;t.needsUpdate=true}catch(e){console.warn('mbody skin',e)}};go();return mat}
G.MBody={q,all:ALL,mode:MODE0,p:P0,apply,skin};
if(MODE0&&!ALL&&G.fetch&&G.location){const F=G.fetch;G.fetch=function(u){const pr=F.apply(this,arguments),s=typeof u==='string'?u:(u&&u.url)||'';
 if(!/chars\/midori\/[^?#]*\.json/.test(s))return pr;
 return pr.then(r=>{if(r&&r.ok){const j=r.json.bind(r);r.json=()=>j().then(d=>{try{apply(d)}catch(e){console.warn('mbody',e)}return d})}return r})}}
if(typeof module!=='undefined')module.exports=G.MBody;
})(typeof window!=='undefined'?window:globalThis);
