/* 카지노 Kay: 본 게임과 같은 MakeHuman Kay(chars/kay/hero_game.json, 뼈 53개, 티셔츠+반바지).
   본 게임 index.html의 kayModel·kayInst·kayWalk·kayJig를 카지노용으로 옮겼다(달리기 없음, 걷기 최고 2.3m/s).
   makeKay()는 Rocketbox figure()와 같은 모양(play·ready·mixer.update)을 돌려줘 카지노 코드가 그대로 쓴다.
   걷는 속도는 play()에 넘긴 값이 아니라 실제로 움직인 거리로 계산한다. 앉기('sit')는 뼈 회전으로 만든 자세(KSIT). */
(function(){
const T=THREE,DEG=Math.PI/180,clamp=(v,a,b)=>v<a?a:v>b?b:v;
const _kX=new T.Vector3(1,0,0),_kY=new T.Vector3(0,1,0),_kZ=new T.Vector3(0,0,1),_kq=new T.Quaternion();
// KC: 크기(모델 단위→m)와 색. sc .102 = 키 약 1.71m(2026-12-06 사용자 선택 ②, 시안 docs/mockups/casino_kay.png. 본 게임 .11은 약 1.84m)
const KC=window.__KC={sc:.102,emi:0x343434,bright:1};
// KSIT: 의자 앉은 자세. seat 엉덩이 아래 의자 높이(m, 카지노 의자 윗면 .59), lean 상체 앞으로(도), hx·hz·hy 두 손 자리(몸 기준 m), knee 무릎 벌림(도), cross 다리 꼬기(1), lap 왼손을 무릎에(1), head 고개 숙임(도)
const KSIT=window.__KSIT={seat:.59,lean:4,hx:.17,hz:.5,hy:.97,knee:6,cross:0,lap:2,head:3,back:3,fwd:.1};   // 2026-12-06 사용자 선택 D(두 손 무릎 위)
// KSOFA: VIP 소파(g.seat 있을 때)에서만 덮어쓰는 값. 허리 꼿꼿이·가슴 펴고 턱 들기(2026-12-07 사용자 선택 ②, 시안 docs/mockups/casino_vip_kay_posture.png)
const KSOFA=window.__KSOFA={lean:-4,back:6,head:-4};
// KCROSS: VIP 소파 다리 꼬기 두 가지(2026-12-12 사용자 선택 A 깊게 꼬기·C 앞으로 숙이기, 앉을 때마다 무작위. g.cross에 넣으면 KSOFA 위에 덮어쓴다. 값 뜻은 crossLegs, 후보·촬영 도구 tools/casino/cross/)
const KCROSS=window.__KCROSS=[{lean:3,back:2,head:0,cx:{top:'r',bt:[-0.12,-0.1,1],bc:[0.02,-1,0.2],ko:[0.03,0.15,0],tc:[0.4,-0.9,0.15],tf:32,bf:-8,roll:8,tilt:8,side:6,tiltH:-4,look:-8,hands:[[-0.07,0.075,-0.2,0.35],[0.0,0.06,-0.04,-0.4]],px:0.5,pz:-0.8}},
 {lean:16,back:0,head:-8,cx:{top:'r',bt:[-0.12,-0.1,1],bc:[0.02,-1,0.05],ko:[0.03,0.14,0],tc:[0.4,-0.9,0.12],tf:32,bf:-2,roll:7,tilt:0,twist:-8,look:-10,hands:[[0.02,0.06,-0.02,0.5],[-0.04,0.085,-0.12,-0.6]],px:0.9,pz:-0.4}}];
const KW={A:.36,add:5,bob:.65,len:1.5*.102/.11};   // 한 걸음 주기 길이: 본 게임 값을 키에 맞춰 줄임
const JIG={K:170,C:9,max:.0315,acc:.2,amax:6,walk:.6};
let MP=null;
// 카지노 K 옷(2026-12-06 사용자 선택 1·1, 시안 docs/mockups/casino_kay_outfits.jpg): 티+반바지·목폴라·칵테일 드레스·장교 군복 4모양 중 무작위, 색도 무작위.
// ?fit=<id>면 그 옷, 'tee'면 티+반바지. 오프숄더·후드 등 다른 본편 옷은 쓰지 않는다
const FIT_SHAPES=['tee','turtleneck','cocktail','officer','longtee','kal','brasuit'];   // bunny(바니걸)는 2026-12-24 사용자 "카지노에서 케이 바니걸 의상 삭제"로 뺌   // brasuit 2026-12-10 (bikiniwide는 2026-12-18 사용자 요청으로 전체 삭제)   // kal 승무원 유니폼(하이힐, 앉기용 치마) 2026-12-08   // bunny 바니걸(카지노 전용 casinoOnly, 하이힐 heel) 2026-12-07   // longtee 목폴라 반팔 롱드레스(옆트임 게임용) 2026-12-07 사용자 추가
function fit(dir,J,want0){const want=want0||(J?null:new URLSearchParams(location.search).get('fit'));
 return fetch(dir+'outfits/list.json').then(r=>r.json()).then(Ls=>{Ls=Ls.filter(o=>J?o.id!=='bare_01':FIT_SHAPES.includes(o.shape));   /* 잭은 웃통 벗은 옷만 빼고 전부 무작위(2026-12-11 사용자 선택) */let it=want&&Ls.find(o=>o.id===want);
  if(!it){const sh=[...new Set(Ls.map(o=>o.shape))],s1=sh[Math.random()*sh.length|0],c=Ls.filter(o=>o.shape===s1);it=c[Math.random()*c.length|0]}
  if(!it||it.shape==='tee')return null;return fetch(dir+'outfits/'+it.shape+'.json').then(r=>r.json()).then(O=>(it.shape==='longtee'?fetch(dir+'outfits/longtee_cross.json').then(r=>r.json()).catch(()=>null):Promise.resolve(null)).then(X=>({O,X,tex:it.tex,id:it.id,base:it.base,heels:it.heels&&it.heels[Math.random()*it.heels.length|0]})))   /* X: 롱드레스 다리 꼬기용 속 몸(옆트임이 벌어질 때 속이 비지 않게, tools/casino/cross/make_under.py) 2026-12-12 */   /* heels: 하이힐 그림 목록 중 하나(승무원 2026-12-08) */}).catch(()=>null)}
// ch: 'kay'(기본)·'jack'·'blackred'(2026-12-11 카지노 손님 시안). 잭은 옷 없는 몸 outfits/base.json + 옷 한 벌, 블랙레드는 한 벌 모델에서 칼(swords)을 뺀다. 캐릭터마다 한 번만 받는다
// 치마 무게 고르게(2026-12-12 룸1009호8 "치마 깨짐", 스킬 skirt-fix): 치마 점의 골반·허벅지 몫이 이웃끼리 들쭉날쭉해 걷거나 앉으면 밑단이 톱니처럼 갈라지고 허벅지가 뚫고 나왔음.
//  골반+양 허벅지 몫의 합(q)은 두고 위치로만 다시 나눔: 높이(엉덩이 관절 위 골반 → 아래 허벅지, 앞쪽은 관절 높이에서 다 허벅지, 뒤 엉덩이는 천천히) × 좌우(가운데 반반). Room1009 K.cover와 같은 식을 옷을 입힐 때 한 번만
//  종아리 무게가 있는 옷(바지·긴 치마)·가랑이가 있는 옷(가운데 아래 점 20개 넘음)·골반 허벅지 점이 50개 이하인 조각(구두)은 그대로
function skirtW(M,m){const bi=n=>M.bones.findIndex(b=>b.name===n),pv=bi('pelvis'),tl=bi('thigh_l'),tr=bi('thigh_r'),ci=new Set([bi('calf_l'),bi('calf_r')]),SI=m.skinIndex,SW=m.skinWeight,P=m.pos,n=P.length;
 const hd=n2=>M.bones.find(b=>b.name===n2).head,hL=hd('thigh_l'),hR=hd('thigh_r'),hy=(hL[1]+hR[1])/2,ln=hy-hd('calf_l')[1],hw=Math.abs(hL[0]-hR[0])/2,sl=Math.sign(hL[0])||1,hz=(hL[2]+hR[2])/2,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),lp=(a,b,t)=>a+(b-a)*t;
 for(let v=0;v<SI.length;v++)if(ci.has(SI[v])&&SW[v]>.3)return null;let cr=0;for(const q of P)if(Math.abs(q[0])<.25&&q[2]>-.5&&q[2]<.8&&q[1]<hy)cr++;if(cr>20)return null;
 const AI=SI.slice(),AW=SW.slice();let cnt=0;
 for(let v=0;v<n;v++){const o4=4*v;let q=0;const sl4=[];for(let j=0;j<4;j++){const b=AI[o4+j];if(b===pv||b===tl||b===tr){q+=AW[o4+j];sl4.push(j)}}
  if(q<.05)continue;cnt++;const [x,y,z]=P[v],fz=sm((z-hz+.1*ln)/(.3*ln)),H=sm((hy+lp(.05,.3,fz)*ln-y)/(lp(.5,.3,fz)*ln))*q,shL=sm((sl*x+hw*.8)/(hw*1.6));
  for(const j of sl4)AW[o4+j]=0;const free=sl4.slice();for(let j=0;j<4&&free.length<3;j++)if(!free.includes(j)&&AW[o4+j]<.02){free.push(j);q+=AW[o4+j];AW[o4+j]=0}
  if(free.length<3){const lo=[0,1,2,3].filter(j=>!free.includes(j)).sort((a,b)=>AW[o4+a]-AW[o4+b]);while(free.length<3){const j=lo.shift();q+=AW[o4+j];AW[o4+j]=0;free.push(j)}}
  const val=[q-H,H*shL,H*(1-shL)],need=[pv,tl,tr];free.slice(0,3).forEach((j,i)=>{AI[o4+j]=need[i];AW[o4+j]=val[i]})}
 return cnt>50?{skinIndex:AI,skinWeight:AW}:null}
const MPS={};
// 베스·세리나 손님(2026-12-15 댄스게임4): 케이 새 옷 17벌(chars/<bess|ember>/outfits/dance_list.json, tools/fit_other.py) 중 하나. ?gfit=<id>면 그 옷
function girlFit(dir){const want=new URLSearchParams(location.search).get('gfit');return fetch(dir+'outfits/dance_list.json').then(r=>r.json()).then(Ls=>{Ls=Ls.filter(o=>!o.secret);   /* 비밀 의상(secret)은 댄스게임·Room1009에만(2026-12-15 사용자 지정) */const it=(want&&Ls.find(o=>o.id===want))||Ls[Math.random()*Ls.length|0];
 return fetch(dir+'outfits/'+it.shape+'.json').then(r=>r.json()).then(O=>({O,X:null,tex:it.tex,id:it.id,base:null,heels:it.heels&&it.heels[Math.random()*it.heels.length|0]}))}).catch(()=>null)}
// 한 벌 모델(옷이 모델에 붙어 있음): 블랙레이·요정, 2026-12-15 카지노 8명 출연으로 네이비스·딥다크·오크 추가(chars/<id>/<id>_game.json)
const ONE={blackred:1,pixie:1,navis:1,deepdark:1,oak:1,oldking:1,midori:1,mayparker:1,eugene:1,laura:1,mijin:1},DROP={blackred:['swords'],oldking:['prop']};   // 올드킹(2026-12-15 카지노8): 모델의 prop 대신 본게임처럼 코드 지팡이(oldkingStaff)   // DROP: 손에 든 무기·소품은 카지노에서 뺀다
const MDRKAL=J=>{const v=['01','02','03'][Math.random()*3|0],H=['kal_heels.jpg','kal_heels_black.jpg','kal_heels_red.jpg','kal_heels_nude.jpg'];for(const m of J.meshes){if(!m.tex)continue;if(/kal_(jacket|skirt)_01/.test(m.tex))m.tex=m.tex.replace('_01.jpg','_'+v+'.jpg');else if(v!=='01'&&m.name==='scarf')m.tex=m.tex.replace('kal_scarf.jpg','kal_scarf_'+v+'.jpg');else if(v!=='01'&&m.name==='heels')m.tex=m.tex.replace('kal_heels.jpg',H[Math.random()*4|0])}return J};   // 미도리 승무원 유니폼 색 3가지 무작위(kal_01~03, Room1009 케이 옷 목록과 같은 그림. 2026-12-17 미도리8)
function model(ch,want){ch=ch||'kay';const J=ch==='jack',PX=ch==='pixie',BR=!!ONE[ch],GB=ch==='bess'||ch==='ember',dir='../chars/'+(J?'jack/':BR||GB?ch+'/':'kay/'),key=ch+'|'+(want||'');   /* pixie 요정(2026-12-11 요정12 부탁): 블랙레드처럼 한 벌 모델, 날개는 inst()에서 코드로 */
 return MPS[key]||(MPS[key]=Promise.all([(ch==='mayparker'&&window.MayUni?MayUni.loadCasino(dir):fetch(dir+(J?'outfits/base.json':BR?(ch==='mayparker'?'may':ch==='eugene'?'sweat':ch)+'_game.json'/* 유진: 카지노에서만 초록 CHICAGO 맨투맨 sweat_game.json(2026-12-26 사용자 "카지노에만넣기"). 맨몸으로 되돌리려면 ch==='eugene'?'sweat': 를 뺀다 *//* 미진: 당분간 옷 없이 mijin_game.json(2026-12-25 사용자 "당분간 카지노에서 미진은 옷없이"). 옷 입히려면 ch==='mijin'?'tee':ch 로 되돌림(tee_game.json = 크롭티·요가팬츠) */:ch==='bess'?'longtee_game.json':ch==='ember'?'bikini_game.json':'hero_game.json')).then(r=>r.json())),BR?null:GB?girlFit(dir):fit(dir,J,want)]).then(([M,F])=>new Promise((res,rej)=>{const L=new T.TextureLoader();let pend=0;M.G=[];if(!J&&!BR&&!GB)window.__kayFit=F?F.id:'tee';
  if(J)for(const m of M.meshes)m.tex='outfits/'+((F&&F.base&&F.base[m.name])||m.tex);if(ch==='midori')MDRKAL(M);if(BR)M.meshes=M.meshes.filter(m=>!(DROP[ch]||[]).includes(m.name));M.ch=ch;
  // 옷을 입으면(본 게임 kayModel과 같은 방식): 티·반바지를 빼고, 옷에 가려질 몸 삼각형(F.O.hide [시작,개수])도 빼고, 옷 메시와 'skin'(몸 그림) 메시를 더한다
  // 치마면 무게를 먼저 고르게 하고, 숨긴 몸 면 중 허벅지 면(세 점 모두 허벅지·종아리 몫 0.6 넘음)을 밑단 위 0.3 허벅지 길이 아래에서 다시 그림(앉으면 밑단이 들려 숨긴 경계가 들쭉날쭉 보였음, 스킬 skirt-fix)
  const SKW={};let cov=null;if(F&&!J)for(const m of F.O.meshes)if(m.name!=='skin'){const r=skirtW(M,m);if(r)SKW[m.name]=r}
  if(Object.keys(SKW).length){const hd=n2=>M.bones.find(b=>b.name===n2).head,hy=hd('thigh_l')[1],lk=hy-hd('calf_l')[1];let hem=9;for(const m of F.O.meshes)if(SKW[m.name])for(const q of m.pos)if(q[1]<hem&&q[1]>hy-lk*1.05)hem=q[1];
   const bi=new Set(['thigh_l','thigh_r','calf_l','calf_r'].map(n2=>M.bones.findIndex(b=>b.name===n2)));const hz=hd('thigh_l')[2],kz=hd('calf_l')[2];cov={yk:Math.max(hy-.4*lk,hem+.3*lk),bi,fr:q=>q[2]>hz+(kz-hz)*(hy-q[1])/lk}}   // fr: 허벅지 앞쪽 절반만(뒤쪽까지 그리면 몸에 붙은 치마 뒤로 살 점이 비침, 승무원 치마)
  const MS=[];for(const m of M.meshes){if(F&&(m.name==='tee'||m.name==='shorts'||(F.O.noBase||[]).includes(m.name)))continue;   /* noBase: 하이힐 옷은 운동화 뺌 */let idx=m.idx;
   if(F&&m.name==='body'){const hd=new Uint8Array(idx.length/3),H=F.O.hide;for(let k=0;k<H.length;k+=2)hd.fill(1,H[k],H[k]+H[k+1]);idx=[];const w=v=>{let a=0;for(let j=0;j<4;j++)if(cov.bi.has(m.skinIndex[4*v+j]))a+=m.skinWeight[4*v+j];return a},keep=t=>cov&&m.pos[m.idx[t*3]][1]<cov.yk&&cov.fr(m.pos[m.idx[t*3]])&&Math.min(w(m.idx[t*3]),w(m.idx[t*3+1]),w(m.idx[t*3+2]))>.6;
    for(let t=0;t<hd.length;t++)if(!hd[t]||keep(t))idx.push(m.idx[t*3],m.idx[t*3+1],m.idx[t*3+2])}
   if(F&&m.name==='body'&&F.O.bodyFeet)idx=idx.concat(F.O.bodyFeet);/* bodyFeet: 하이힐 옷이면 몸에 채운 진짜 발 중 구두 밖 면(tools/heel_feet.py) */
   MS.push(Object.assign({},m,{idx,ds:!!m.alpha||['shorts','tee'].includes(m.name)}))}
  if(F)for(const m of F.O.meshes)MS.push(Object.assign({},m,SKW[m.name]||{},{tex:m.name==='skin'?'body.jpg':'outfits/'+(m.tex&&m.name==='heels'?(F.heels||m.tex):typeof F.tex==='object'?F.tex[m.name]:F.tex),ds:!!m.double}));
  if(F&&F.X&&!J)for(const m of F.X.meshes)MS.push(Object.assign({},m,{tex:'body.jpg',cross:1}));
  for(const m of MS){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);
   if(m.n)g.setAttribute('normal',new T.Float32BufferAttribute(m.n,3));else g.computeVertexNormals();
   g.setAttribute('skinIndex',new T.Uint16BufferAttribute(m.skinIndex,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(m.skinWeight,4));
   /* 흔들림(2026-12-30 카지노21, 사용자 "카지노에 남은 것 넣기"): 치마는 댄스와 같은 방식(dance/dance.js swayAttr·swayMat), 머리는 턱 아래로 내려온 부분만 머리뼈를 늦게 따라감. 매 프레임 갱신은 casino/fx.js. ?sway=0 끔 */
   const SWOK=!/[?&]sway=0/.test(location.search),sa=SWOK&&!m.cross&&window.Dance&&Dance.swayAttr?Dance.swayAttr(M,m):null;if(sa)g.setAttribute('aSw',new T.Float32BufferAttribute(sa,3));
   let ha=null;if(SWOK&&m.name==='hair'){const hb=M.bones.find(b=>b.name==='head'),nb=M.bones.find(b=>b.name==='neck_01');if(hb&&nb){const y1=nb.head[1],L=Math.max(.6,hb.head[1]-nb.head[1])*2.2;ha=new Float32Array(m.pos.length);let any=0;for(let v=0;v<m.pos.length;v++){const t=Math.min(1,Math.max(0,(y1-m.pos[v][1])/L));if(t>0){ha[v]=t*t;any=1}}if(!any)ha=null}}
   if(ha)g.setAttribute('aHs',new T.Float32BufferAttribute(ha,1));
   pend++;const t=L.load(dir+m.tex,()=>{if(--pend===0)res(M)},undefined,rej);M.heel=F&&F.O.heel||M.heel||null;t.encoding=T.sRGBEncoding;t.anisotropy=4;
   const hair=m.name==='hair',mat=new T.MeshLambertMaterial({map:t,skinning:true,side:m.ds?T.DoubleSide:T.FrontSide,transparent:!!m.alpha&&!hair,alphaTest:hair?.55:m.alpha?(m.sheer?.02:.35):0,depthWrite:!m.alpha||hair,emissive:KC.emi,emissiveMap:t});if(m.name==='heels'){mat.polygonOffset=true;mat.polygonOffsetFactor=-4;mat.polygonOffsetUnits=-40}/* 하이힐: 몸 진짜 발(bodyFeet)이 구두 입구에서 살과 겹치므로 구두를 조금 앞으로 당겨 그림(tools/heel_feet.py) */
   mat.color.setScalar(KC.bright);
   if(sa)Dance.swayMat(mat,M);
   if(ha){const U=M.hairU||(M.hairU={value:new T.Vector3()});mat.onBeforeCompile=sh=>{sh.uniforms.uHs=U;sh.vertexShader='attribute float aHs;uniform vec3 uHs;\n'+sh.vertexShader.replace('#include <skinning_vertex>','#include <skinning_vertex>\n transformed.xyz+=uHs*aHs;')};mat.customProgramCacheKey=()=>'hairsway'}
   if(m.col){const c=[];for(const v of m.col)c.push(v,v,v);g.setAttribute('color',new T.Float32BufferAttribute(c,3));mat.vertexColors=true}
   M.G.push({g,mat,name:m.name,order:m.order||0,cross:m.cross,mo:m.morph||null})}})))}
function inst(M,g){
 const root=new T.Group(),g2=new T.Group();const sc=KC.sc;g2.scale.setScalar(sc);   // 인물 크기는 모델 파일 그대로(배율 없음, 2026-12-18 사용자 "배율 다 삭제")
 let mn=1e9;for(const m of M.meshes)for(const q of m.pos)if(q[1]<mn)mn=q[1];g2.position.y=-mn*sc+.01+(M.heel?M.heel.lift*10*sc:0);root.add(g2);   /* heel.lift: Room1009 단위(몸 0.1배) → 몸 단위 ×10 */
 const bones=[],B={},BD={};
 for(const bd of M.bones){const bn=new T.Bone();bn.name=bd.name;BD[bd.name]=bd;const ph=bd.parent?BD[bd.parent].head:[0,0,0];bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);(bd.parent?B[bd.parent]:g2).add(bn);B[bd.name]=bn;bones.push(bn)}
 g.add(root);root.updateMatrixWorld(true);const skel=new T.Skeleton(bones);
 const dirOf=n=>{const b=BD[n];return new T.Vector3(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2])};
 const K={heel:M.heel,B,BD,g2,root,ph:0,mv:0,py:B.pelvis.position.y,pz:B.pelvis.position.z,mn,Lt:dirOf('thigh_l').length(),Lc:dirOf('calf_l').length(),arm:{},fk:{},crossM:[]};
 for(const s of ['l','r']){const U=dirOf('upperarm_'+s),F=dirOf('lowerarm_'+s);K.arm[s]={La:U.length(),Lb:F.length(),U:U.normalize(),F:F.normalize(),E:U.clone().cross(_kZ)}}
 for(const s of ['l','r']){const sg=s==='l'?1:-1,h=n=>new T.Vector3().fromArray(BD[n].head),kn=h('pinky_01_'+s).sub(h('index_01_'+s)).normalize();K.fk[s]=kn}
 K.palm={};for(const s of ['l','r']){const h=n=>new T.Vector3().fromArray(BD[n].head),f=h('middle_01_'+s).sub(h('hand_'+s)).normalize(),n=new T.Vector3().crossVectors(K.fk[s],f);if(s==='r')n.negate();n.addScaledVector(f,-n.dot(f)).normalize();K.palm[s]={inv:new T.Matrix4().makeBasis(f,n,new T.Vector3().crossVectors(f,n)).invert()}}
 fingers(K,0);
 /* 상황별 표정(세리나표정2, 2026-12-15 사용자 선택, ../chars/face_expr.js): 표정 데이터(morph)가 있는 메시만. 블랙레이는 데이터가 없어 저절로 빠짐 */
 K.ch=M.ch;K.M=M;K.sway=M.sway||null;K.hairU=M.hairU||null;if(K.sway||K.hairU)(window.__SWK=window.__SWK||[]).push(K);K.FX=M.G.filter(o=>o.mo).map(o=>{const U=new Set();for(const k in o.mo)for(const i of o.mo[k].i)U.add(i);return {g:o.g,mo:o.mo,U:[...U],b:Float32Array.from(o.g.attributes.position.array)}});K.fx={E:null,nx:null,ex:0,hold:0,k:''};
 for(const o of M.G){const me=new T.SkinnedMesh(o.g,o.mat);me.frustumCulled=false;me.renderOrder=o.order;if(o.cross){me.visible=false;K.crossM.push(me)}g2.add(me);me.updateMatrixWorld(true);me.bind(skel,me.matrixWorld)}
 if(M.ch==='pixie'&&B.spine_03){   // 요정 날개 4장: 본편 index.html kayInst와 같은 모양(2026-12-11 요정12)
  const wm=new T.MeshBasicMaterial({color:0xdff6ff,transparent:true,opacity:.34,side:T.DoubleSide,depthWrite:false}),em=new T.LineBasicMaterial({color:0xffffff,transparent:true,opacity:.75}),u=.95,wg=new T.Group();
  for(const sg of[1,-1])for(const [len,wid,ang,dy] of [[4.6,1.5,.55,.3],[3.4,1.1,-.35,-.7]]){const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(len*.3,wid,len*.85,wid*1.1,len,wid*.2);sh.bezierCurveTo(len*.9,-wid*.5,len*.4,-wid*.5,0,0);
   const w=new T.Group();w.add(new T.Mesh(new T.ShapeGeometry(sh,10),wm),new T.LineLoop(new T.BufferGeometry().setFromPoints(sh.getPoints(14).map(q=>new T.Vector3(q.x,q.y,0))),em));w.children.forEach(o=>{o.frustumCulled=false;o.renderOrder=9});
   w.scale.set(sg*u,u,u);w.rotation.z=sg*ang;w.rotation.y=sg*.5;w.position.set(sg*.3*u,dy*u,-1.1*u);wg.add(w)}
  B.spine_03.add(wg);K.wings=wg;
  if(B.hand_r){   // 요술봉 A 별 봉: 본편 kayInst와 같은 모양. 서 있거나 걸을 때만 오른손에 쥐고 앉으면 숨김(2026-12-12 사용자 선택)
   const h=n=>new T.Vector3().fromArray(BD[n].head),hd=dirOf('hand_r').normalize(),fk=K.fk.r,palm=hd.clone().applyAxisAngle(fk,-Math.PI/2);
   const Lw=2.3,lm=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e}),wd=new T.Group(),sf=new T.Mesh(new T.CylinderGeometry(.04,.05,Lw+.45,8),lm(0xe9edf5,0x666b77)),sh=new T.Shape();sf.position.y=(Lw-.45)/2;
   for(let i=0;i<10;i++){const r=i%2?.2:.46,a=i*Math.PI/5+Math.PI/2;sh[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}
   const st=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.1,bevelEnabled:true,bevelThickness:.04,bevelSize:.04,bevelSegments:1}),lm(0xffe9a0,0x9a7a2c));st.position.set(0,Lw+.36,-.05);
   const gc=document.createElement('canvas');gc.width=gc.height=64;const gx=gc.getContext('2d'),gg=gx.createRadialGradient(32,32,0,32,32,32);gg.addColorStop(0,'rgba(255,255,255,1)');gg.addColorStop(.25,'rgba(255,255,255,.55)');gg.addColorStop(1,'rgba(255,255,255,0)');gx.fillStyle=gg;gx.fillRect(0,0,64,64);
   const gl=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(gc),color:0xffe7a0,transparent:true,opacity:.4,blending:T.AdditiveBlending,depthWrite:false}));gl.scale.set(1.6,1.6,1);gl.position.y=Lw+.36;gl.renderOrder=10;
   wd.add(sf,st,gl);wd.children.forEach(o=>{o.frustumCulled=false});
   wd.position.copy(h('middle_01_r').add(palm.multiplyScalar(.2)).add(hd.clone().multiplyScalar(.02)).sub(h('hand_r')));wd.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),fk.clone().negate());wd.scale.setScalar(1.2);B.hand_r.add(wd);K.wand=wd;
   for(const j of ['01','02','03'])B['thumb_'+j+'_r'].quaternion.setFromAxisAngle(hd,-22*DEG).multiply(new T.Quaternion().setFromAxisAngle(fk,-14*DEG));fingers(K,0)}}
 if(M.ch==='oldking'&&B.hand_r){   // 올드킹 지팡이 C 갈라진 끝(본게임 index.html kayInst와 같은 모양). 카지노에서는 앉아서도 쥔다(2026-12-15 사용자 선택 "그대로 들고") — staffTick
  const h=n=>new T.Vector3().fromArray(BD[n].head),hd=dirOf('hand_r').normalize(),fk=K.fk.r,palm=hd.clone().applyAxisAngle(fk,-Math.PI/2),wd=new T.Group(),wm=new T.MeshLambertMaterial({color:0x4a2e18,emissive:0x140b05}),UP={dn:11.6,up:7.4,r:.11};
  const sf=new T.Mesh(new T.CylinderGeometry(UP.r,UP.r*1.15,UP.dn+UP.up,8),wm);sf.position.y=(UP.up-UP.dn)/2;wd.add(sf);
  for(const [q,hh] of [[-1,.9],[1,.75],[.2,.55]]){const L=Math.hypot(hh*10,3.8*q)/10,br=new T.Mesh(new T.CylinderGeometry(.07,.09,L,6),wm);br.position.set(.19*q,UP.up+hh/2,0);br.rotation.z=-Math.atan2(.38*q,hh);wd.add(br)}
  wd.children.forEach(o=>{o.frustumCulled=false});wd.position.copy(h('middle_01_r').add(palm.multiplyScalar(.2)).add(hd.clone().multiplyScalar(.02)).sub(h('hand_r')));wd.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),fk.clone().negate());B.hand_r.add(wd);K.staff=wd;K.staffP=wd.position.clone();K.staffDn=UP.dn;fingers(K,0)}
 return K}
// 올드킹 지팡이: 몸(g2) 기준으로 곧게 세운다(아래 끝은 바닥에 묻힘). 앉으면 얼굴을 가리지 않게 윗끝을 바깥(오른쪽)으로 20도 기울인다
const _sq=new T.Quaternion(),_sq2=new T.Quaternion(),_sv=new T.Vector3(),_sv2=new T.Vector3();
function staffTick(K,g){const s=K.staff;if(!s)return;K.root.updateMatrixWorld(true);K.g2.getWorldQuaternion(_sq);s.parent.getWorldQuaternion(_sq2);if(g.want==='sit')_sq.multiply(_sq2.setFromAxisAngle(_kZ,(window.__OST||20)*DEG));s.parent.getWorldQuaternion(_sq2);s.quaternion.copy(_sq2.invert().multiply(_sq));s.position.copy(K.staffP)}
function fingers(K,c){const B=K.B;for(const s of ['l','r']){const sg=s==='l'?1:-1;['index','middle','ring','pinky'].forEach((f,i)=>{for(const [j,k] of [['01',.9],['02',1.1],['03',.8]])B[f+'_'+j+'_'+s].quaternion.setFromAxisAngle(K.fk[s],sg*((K.wand&&K.wand.visible||K.staff)&&s==='r'?78*k:(12+4*i)*k+c)*DEG)})}}
function resetBones(K){for(const n in K.B){const b=K.B[n];if(!/^(index|middle|ring|pinky|thumb)/.test(n))b.quaternion.identity()}K.B.pelvis.position.set(K.B.pelvis.position.x,K.py,K.pz);K.g2.position.z=0}
const _ks=new T.Vector3(),_kd=new T.Vector3(),_ke=new T.Vector3(),_kp=new T.Vector3(),_kv=new T.Vector3(),_kpq=new T.Quaternion(),_kq2=new T.Quaternion();
function reach(K,s,target,pole,fdir){const B=K.B,R=K.arm[s],up=B['upperarm_'+s],lo=B['lowerarm_'+s],sc=_kv.setFromMatrixScale(K.g2.matrixWorld).x,a=R.La*sc,b=R.Lb*sc;
 up.getWorldPosition(_ks);B['clavicle_'+s].getWorldQuaternion(_kpq);
 const d=_kd.subVectors(target,_ks),D=Math.min(d.length(),a+b-.002);d.normalize();const ca=(a*a+D*D-b*b)/(2*a*D),sa=Math.sqrt(Math.max(0,1-ca*ca));
 _kp.copy(pole).addScaledVector(d,-pole.dot(d)).normalize();_ke.copy(d).multiplyScalar(ca*a).addScaledVector(_kp,sa*a);
 const lw=_kv.copy(d).multiplyScalar(D).sub(_ke).normalize();
 up.quaternion.setFromUnitVectors(R.U,_ke.normalize().applyQuaternion(_kq2.copy(_kpq).invert()));
 lo.quaternion.setFromUnitVectors(R.F,lw.applyQuaternion(_kq2.copy(_kpq).multiply(up.quaternion).invert()));
 // hand lies palm-down on the shoulder, fingers forward over it and tipped down (2026-12-07: the hand stood on edge before)
 const H=B['hand_'+s],P=K.palm[s],fh=fdir?_kd.set(fdir.x,0,fdir.z).normalize():_kd.set(target.x-_ks.x,0,target.z-_ks.z).normalize(),tilt=KHAND.tilt*DEG;
 const fT=_kv.copy(fh).multiplyScalar(Math.cos(tilt)).add(_ke.set(0,-Math.sin(tilt),0)).normalize();
 const nT=_ke.set(0,-1,0).addScaledVector(fT,fT.y).normalize(),bT=_kp.crossVectors(fT,nT);
 _km.makeBasis(fT,nT,bT).multiply(P.inv);_kq2.setFromRotationMatrix(_km);
 lo.updateWorldMatrix(true,false);lo.getWorldQuaternion(_kpq);H.quaternion.copy(_kpq.invert().multiply(_kq2));
 ['index','middle','ring','pinky'].forEach((f,i)=>{for(const [j,k] of [['01',1.2],['02',1.3],['03',1]])B[f+'_'+j+'_'+s].quaternion.setFromAxisAngle(K.fk[s],(s==='l'?1:-1)*(KHAND.curl+3*i)*k*DEG)})}
const KHAND=window.KHAND={tilt:18,curl:15,fwd:.6},_km=new T.Matrix4();
let clock=0;
function walk(K,dt,sp){
 const B=K.B,q=_kq;K.mv+=(clamp(sp/1.2,0,1)-K.mv)*Math.min(1,dt*9);
 const mv=K.mv;K.rn=(K.rn||0)+(clamp((sp-2.6)/1.8,0,1)-(K.rn||0))*Math.min(1,dt*6);const rn=K.rn;// run blend (Shift, 2026-12-17)
 if(sp>.1)K.ph+=dt*sp/(KW.len*(1+.7*rn))*6.2832;
 const p=K.ph,A=KW.A*mv*(1+.45*rn),wk=mv,LA=[0,0],LK=[0,0];let reachL=0;
 for(let i=0;i<2;i++){const ps=i?p+Math.PI:p,cs=Math.cos(ps-.35);LA[i]=-A*Math.sin(ps);LK[i]=(.06+Math.pow(Math.max(0,cs),1.4)*.85*(1+.7*rn))*mv;reachL=Math.max(reachL,K.Lt*Math.cos(LA[i])+K.Lc*Math.cos(LA[i]+LK[i]))}
 const LL=K.Lt+K.Lc,drop=LL-reachL,sh=(1-KW.bob)*wk*Math.max(0,LL*(1-Math.cos(A))-drop),kx=Math.sqrt(2*sh*LL/(K.Lt*K.Lc));
 for(const s of ['l','r']){const sg=s==='l'?1:-1,i=s==='l'?0:1,ps=i?p+Math.PI:p,sn=Math.sin(ps);
  const a=LA[i]-kx*K.Lc/LL,k=LK[i]+kx,ft=clamp(-(a+k)*.55,-.5,.3);
  B['thigh_'+s].quaternion.setFromAxisAngle(_kX,a).multiply(q.setFromAxisAngle(_kZ,-sg*(6-4*mv+KW.add*wk)*DEG)).multiply(q.setFromAxisAngle(_kY,sg*4*DEG));
  B['calf_'+s].quaternion.setFromAxisAngle(_kX,k);
  B['foot_'+s].quaternion.setFromAxisAngle(_kX,ft).multiply(q.setFromAxisAngle(_kZ,sg*6*DEG*(1-mv))).multiply(q.setFromAxisAngle(_kY,sg*6*DEG));
  const R=K.arm[s],S=s==='l'?{r:-29,f:6,e:14,t:25}:{r:-30,f:5,e:12,t:22},ck=K.ch==='eugene'?(1-mv)*(1-rn):0;if(ck){const G=s==='l'?{r:-33.5,f:3,e:41,t:18}:{r:-33.5,f:7.5,e:39.5,t:13.5};for(const k in G)S[k]+=(G[k]-S[k])*ck}   /* 유진: 서 있을 때 두 손 앞에 모음(2026-12-25 사용자 선택, chars/idle.js WHO.eugene pl·pr와 같은 값), 걸으면 보통 팔 */
  const sw=sn*.34*mv*(1+1.1*rn),el=S.e+10*mv+Math.max(0,-sn)*14*mv+55*rn,tw=S.t;
  B['upperarm_'+s].quaternion.setFromAxisAngle(_kX,sw).multiply(q.setFromAxisAngle(_kY,-sg*S.f*DEG)).multiply(q.setFromAxisAngle(_kZ,sg*S.r*DEG)).multiply(q.setFromAxisAngle(R.U,sg*tw*DEG));
  B['lowerarm_'+s].quaternion.setFromAxisAngle(R.E,(el-39)*DEG);if(ck)B['lowerarm_'+s].quaternion.premultiply(q.setFromAxisAngle(_kZ,sg*-18*ck*DEG))}
 heelFeet(K);
 const tw=Math.sin(p)*mv;
 B.pelvis.position.y=K.py-drop-sh;B.pelvis.position.z=K.pz;
 B.pelvis.quaternion.setFromAxisAngle(_kY,tw*.07);
 B.spine_01.quaternion.setFromAxisAngle(_kX,.03*mv+.12*rn+Math.sin(K.t*1.6)*.008*(1-mv)).multiply(q.setFromAxisAngle(_kY,-tw*.1));
 B.spine_02.quaternion.identity();
 B.spine_03.quaternion.setFromAxisAngle(_kY,-tw*.07);
 B.neck_01.quaternion.setFromAxisAngle(_kY,-1.2*DEG).multiply(q.setFromAxisAngle(_kX,.2*DEG));
 B.head.quaternion.setFromAxisAngle(_kY,-1.8*DEG+tw*.05).multiply(q.setFromAxisAngle(_kX,2.4*DEG*(1-mv)))}
const _h=new T.Vector3(),_p=new T.Vector3();
function heelFeet(K){if(!K.heel)return;for(const s of ['l','r']){K.B['foot_'+s].quaternion.multiply(_kq.setFromAxisAngle(_kX,K.heel.foot*DEG));if(K.heel.toe)K.B['ball_'+s].quaternion.setFromAxisAngle(_kX,-K.heel.toe*DEG)}}   // 하이힐 옷: 발끝 세우기
function sit(K,g){const B=K.B,q=_kq,P=g.seat!=null?Object.assign({},KSIT,KSOFA,g.cross,g.sitP):KSIT/* g.sitP: 그 사람만의 앉은 자세 값(카지노 딜러: 소파처럼 뒤로 젖히지 않고 케이를 바라봄, 2026-12-25) */,sc=K.g2.scale.x;resetBones(K);
 // 엉덩이: 골반 뼈를 의자 높이에 맞춘다(엉덩이 살 두께 약 .1m). g(바깥 그룹)의 y는 카지노 코드가 -.05로 둔다
 const gS=g.scale.y||1,hipW=((g.seat!=null?g.seat:P.seat)+.1*gS-g.position.y)/gS;/* gS: 바깥 그룹을 키워도(카지노 테이블 사람 1.2배, 2026-12-23) 엉덩이가 의자 높이에 그대로 *//* g.seat: 의자 대신 다른 높이(VIP 소파 2026-12-07) *//* g.rise 0~1: 앉은 자세에서 선 자세로 가는 중간(카지노 딜러가 춤추려고 일어설 때, 2026-12-25 카지노16). 0이면 예전과 같음 */const rs=Math.min(1,Math.max(0,g.rise||0)),sr=1-rs,hipS=(K.py+B.Root.position.y)*sc+K.g2.position.y,hipC=hipW+(hipS-hipW)*rs;B.pelvis.position.y=(hipC-K.g2.position.y)/sc-B.Root.position.y;B.pelvis.position.z=K.pz;K.g2.position.z=(P.fwd||0)*sr;
 for(const s of ['l','r']){const sg=s==='l'?1:-1,cr=P.cross&&s==='r';
  if(cr){B['thigh_'+s].quaternion.setFromAxisAngle(_kX,-100*DEG).multiply(q.setFromAxisAngle(_kZ,20*DEG));B['calf_'+s].quaternion.setFromAxisAngle(_kX,84*DEG).multiply(q.setFromAxisAngle(_kZ,-8*DEG));B['foot_'+s].quaternion.setFromAxisAngle(_kX,20*DEG)}
  else{B['thigh_'+s].quaternion.setFromAxisAngle(_kX,-(84-(P.cross?4:0))*sr*DEG).multiply(q.setFromAxisAngle(_kZ,-sg*(P.knee-(P.cross&&s==='l'?3:0))*sr*DEG));B['calf_'+s].quaternion.setFromAxisAngle(_kX,(80+(P.cross?6:0))*sr*DEG);B['foot_'+s].quaternion.setFromAxisAngle(_kX,-6*sr*DEG)}}
 if(P.cx)crossLegs(K,P.cx);
 heelFeet(K);
 B.spine_01.quaternion.setFromAxisAngle(_kX,(P.lean-P.back)*.5*sr*DEG);B.spine_02.quaternion.setFromAxisAngle(_kX,P.lean*.3*sr*DEG);B.spine_03.quaternion.setFromAxisAngle(_kX,(P.lean*.3+P.back*.3)*sr*DEG);
 B.neck_01.quaternion.setFromAxisAngle(_kX,P.head*.4*DEG);B.head.quaternion.setFromAxisAngle(_kX,P.head*.6*DEG);
 if(P.cx){const c=P.cx;B.spine_01.quaternion.premultiply(_cq.copy(B.pelvis.quaternion).invert());   // 골반을 기울여도 윗몸은 그대로 세우고, 따로 준 값만큼만 기울인다
  B.spine_01.quaternion.multiply(q.setFromAxisAngle(_kX,-(c.rec||0)*.5*DEG));B.spine_02.quaternion.multiply(q.setFromAxisAngle(_kZ,(c.side||0)*.5*DEG)).multiply(q.setFromAxisAngle(_kY,(c.twist||0)*.5*DEG));B.spine_03.quaternion.multiply(q.setFromAxisAngle(_kZ,(c.side||0)*.5*DEG)).multiply(q.setFromAxisAngle(_kY,(c.twist||0)*.5*DEG));
  B.head.quaternion.multiply(q.setFromAxisAngle(_kY,(c.look||0)*DEG)).multiply(q.setFromAxisAngle(_kZ,(c.tiltH||0)*DEG))}
 K.root.updateWorldMatrix(true,true);
 if(P.cx&&P.cx.hands){const c=P.cx,t=c.top||'r',st=t==='l'?1:-1;B['calf_'+t].getWorldPosition(_cv);K.root.worldToLocal(_cv);   // 손: 위에 올린 무릎 둘레(윗몸 기준 m)
  for(const s of ['l','r']){const sg=s==='l'?1:-1,o=c.hands[s===t?0:1];if(o[4])_h.set(o[0]*sg,o[1],o[2]);else _h.set(_cv.x+o[0]*-st,_cv.y+o[1],_cv.z+o[2]);   /* o[4]=1: 무릎 기준이 아니라 몸 기준 자리(제 쪽 옆 +, 바닥에서 높이, 앞) — 손으로 소파 짚기 */K.root.localToWorld(_h);_p.set(sg*(c.px!=null?c.px:.9),-.4,c.pz!=null?c.pz:-.3);_p.transformDirection(K.root.matrixWorld);
   _cw.set(o[3]!=null?o[3]*(o[4]?sg:-st):0,0,1).transformDirection(K.root.matrixWorld);reach(K,s,_h,_p,_cw)}
  fingers(K,c.curl!=null?c.curl:10);return}
 for(const s of ['l','r']){const sg=s==='l'?1:-1;
  if(rs>0){_h.set(sg*(.09+.14*rs),hipC+.06-.2*rs,.3*sr+.04)}else if(P.lap===2||(P.lap&&s==='l')){_h.set(sg*.09,hipW+.06,.3)}else{_h.set(sg*P.hx,P.hy-g.position.y,P.hz)}
  K.root.localToWorld(_h);_p.set(sg*.3,-1,.1);_p.transformDirection(K.root.matrixWorld);reach(K,s,_h,_p)}
 fingers(K,8)}
// 다리 꼬기(2026-12-12): 방향(몸 기준, x는 위에 올리는 다리 쪽이 −, y 위, z 앞)으로 허벅지·종아리를 놓는다. 허벅지는 방향을 맞춘 뒤 제 축으로 돌려 무릎이 접히는 방향을 종아리에 맞춘다
// c={top:'r'|'l', bt·bc 아래 다리 허벅지·종아리 방향, tt·tc 위 다리, tf·bf 발목(도), roll 골반 좌우(도, 올린 쪽 엉덩이 들림), tilt 골반 뒤로(도), yaw 골반 돌림(도)}
const _cq=new T.Quaternion(),_cq2=new T.Quaternion(),_cv=new T.Vector3(),_cw=new T.Vector3(),_ca=new T.Vector3(),_cf=new T.Vector3();
function aimLeg(K,s,td,cd,pq){const B=K.B,th=B['thigh_'+s],ca=B['calf_'+s],Dt=_ca.fromArray(K.BD['thigh_'+s].tail).sub(_cv.fromArray(K.BD['thigh_'+s].head)).normalize().clone(),Dc=new T.Vector3().fromArray(K.BD['calf_'+s].tail).sub(_cv.fromArray(K.BD['calf_'+s].head)).normalize();
 const pi=_cq2.copy(pq).invert(),t=td.clone().normalize().applyQuaternion(pi),c=cd.clone().normalize().applyQuaternion(pi);
 th.quaternion.setFromUnitVectors(Dt,t);const c1=c.applyQuaternion(_cq.copy(th.quaternion).invert());
 const f=_cf.set(0,0,-1).addScaledVector(Dt,Dt.z).normalize(),cp=_cw.copy(c1).addScaledVector(Dt,-c1.dot(Dt));
 if(cp.length()>1e-4){cp.normalize();const ang=Math.atan2(_cv.crossVectors(f,cp).dot(Dt),f.dot(cp));_cq.setFromAxisAngle(Dt,ang);th.quaternion.multiply(_cq);c1.applyQuaternion(_cq.invert())}
 ca.quaternion.setFromUnitVectors(Dc,c1)}
function crossLegs(K,c){const B=K.B,t=c.top||'r',b=t==='l'?'r':'l',m=t==='r'?1:-1,V=a=>new T.Vector3(a[0]*m,a[1],a[2]);
 const pq=B.pelvis.quaternion.setFromAxisAngle(_kY,(c.yaw||0)*m*DEG).multiply(_cq.setFromAxisAngle(_kZ,(c.roll||0)*m*DEG)).multiply(_cq.setFromAxisAngle(_kX,-(c.tilt||0)*DEG)).clone();
 let tt=c.tt&&V(c.tt);if(c.ko){const H=n=>new T.Vector3().fromArray(K.BD[n].head).applyQuaternion(pq);   // ko: 위 무릎 자리 = 아래 무릎 + [옆(아래 다리 바깥쪽 +), 위, 앞] m
  tt=H('thigh_'+b).addScaledVector(V(c.bt).normalize(),K.Lt).add(V(c.ko).multiplyScalar(1/KC.sc)).sub(H('thigh_'+t))}
 aimLeg(K,b,V(c.bt),V(c.bc),pq);aimLeg(K,t,tt,V(c.tc),pq);
 B['foot_'+b].quaternion.setFromAxisAngle(_kX,(c.bf||0)*DEG);B['foot_'+t].quaternion.setFromAxisAngle(_kX,(c.tf||0)*DEG).multiply(_cq.setFromAxisAngle(_kY,(c.tfy||0)*m*DEG));
 if(c.dy)B.pelvis.position.y+=c.dy/KC.sc}
const _jw=new T.Vector3(),_jv=new T.Vector3(),_ja=new T.Vector3(),_jp=new T.Vector3(),_jq=new T.Quaternion();
function jig(K,dt,gain){
 const B=K.B,R=K.root;if(!B.breast_l||!(dt>0))return;dt=Math.min(.1,dt);
 const J=K.J||(K.J={s:{},w:new T.Vector3(),v:new T.Vector3(),g:new T.Vector3(),ok:false});
 for(const sd of ['l','r']){const bn=B['breast_'+sd],S=J.s[sd]||(J.s[sd]={rest:bn.position.clone(),p:null,v:new T.Vector3()});bn.position.copy(S.rest)}
 R.updateWorldMatrix(true,true);R.getWorldPosition(_jw);
 if(J.ok&&_jw.distanceTo(J.w)<5){_jv.subVectors(_jw,J.w).divideScalar(dt);_ja.subVectors(_jv,J.v).divideScalar(dt);J.v.copy(_jv);if(_ja.length()>JIG.amax)_ja.setLength(JIG.amax);J.g.lerp(_ja,Math.min(1,dt*8))}
 else{J.v.set(0,0,0);J.g.set(0,0,0);J.ok=true;for(const sd of ['l','r'])J.s[sd].p=null}
 J.w.copy(_jw);_ja.copy(J.g).applyQuaternion(R.getWorldQuaternion(_jq).invert()).multiplyScalar(JIG.acc);
 const m=JIG.max*K.g2.scale.x*10,n=Math.max(1,Math.round(dt*240)),h=dt/n;
 for(const sd of ['l','r']){const bn=B['breast_'+sd],S=J.s[sd],a=R.worldToLocal(bn.getWorldPosition(_jp));if(!S.p)S.p=a.clone();
  for(let i=0;i<n;i++){_jv.subVectors(a,S.p).multiplyScalar(JIG.K).addScaledVector(S.v,-JIG.C).sub(_ja);S.v.addScaledVector(_jv,h);S.p.addScaledVector(S.v,h)}
  _jv.subVectors(S.p,a);if(_jv.length()>m){_jv.setLength(m);S.p.copy(a).add(_jv);S.v.multiplyScalar(.5)}
  bn.position.copy(bn.parent.worldToLocal(R.localToWorld(_jv.multiplyScalar(gain||1).add(a))))}}
// g.hand={s:'l'|'r',t:world target,p:elbow pole}: one arm reaches a point (VIP shoulder, 2026-12-07)
// 표정 한 틀(입 벌림은 뺌: 카지노엔 입속을 그리는 mouth.js가 없어 벌리면 붉은 면만 보임): 0.17초쯤에 걸쳐 짓고 hold가 끝나면 풂. 바뀔 때만 점을 다시 쓰고, 표정 동안은 표정 점의 빛 방향도 다시 계산
function faceTick(K,dt){const F=K.fx;if(!F||!K.FX.length)return;F.hold-=dt;const xt=F.E&&!F.nx&&F.hold>0?1:0;F.ex+=(xt-F.ex)*Math.min(1,dt*6);
 if(F.ex<.003){F.ex=0;if(F.nx){F.E=F.nx;F.nx=null}else if(!xt)F.E=null}const ex=F.ex,E=F.E,key=Math.round(ex*50)+(E?E.c:'');if(key===F.k)return;F.k=key;
 for(const X of K.FX){const a=X.g.attributes.position.array,b=X.b;for(const i of X.U){const j=3*i;a[j]=b[j];a[j+1]=b[j+1];a[j+2]=b[j+2]}
  if(E&&ex){const W=E.w;for(const k in W)if(k!=='mouth-open'){const v=W[k]*ex,D=X.mo[k];if(!v||!D)continue;for(let q=0;q<D.i.length;q++){const j=3*D.i[q];a[j]+=D.d[3*q]*v;a[j+1]+=D.d[3*q+1]*v;a[j+2]+=D.d[3*q+2]*v}}}
  if(K.mX===X||!('mouth' in K))X.x=a.slice();/* 입 벌리기 전 표정만의 점 값(mouthTick 바탕) */X.g.attributes.position.needsUpdate=true;const na=X.g.attributes.normal;if(!na)continue;if(!X.n0)X.n0=Float32Array.from(na.array);
  if(ex>.02&&!(E&&E.nn)){/* E.nn: 눈썹만 조금 움직이는 표정은 법선을 다시 계산하지 않음(턱 아래 줄 방지, 카지노 딜러 2026-12-25) */X.g.computeVertexNormals();const m=X.g.attributes.normal.array,t=X.U.map(i=>[m[3*i],m[3*i+1],m[3*i+2]]);m.set(X.n0);X.U.forEach((i,k)=>{m[3*i]=t[k][0];m[3*i+1]=t[k][1];m[3*i+2]=t[k][2]})}else na.array.set(X.n0);X.g.attributes.normal.needsUpdate=true}}
// 말할 때 입 모양(2026-12-25 카지노17 사용자 "딜러 음성 나올 때 입 모양"): 공용 모듈 tools/characters/mouth.js. 표정(faceTick)이 점을 쓴 뒤 그 값을 바탕(o0)으로 넘기고 그 위에 입을 벌린다
function mouthPrep(K){if(K.mouth!==undefined||!window.Mouth)return K.mouth;K.mouth=null;try{const o=K.M.G.find(o=>o.name==='body');if(o){K.mouth=Mouth.setup(K.M,o.g,K.B.head,{id:K.ch,srgb:1});K.mX=K.FX.find(X=>X.g===o.g)||null}}catch(e){window.__mouthErr=K.ch+': '+e.message}return K.mouth}
function mouthTick(K){const m=K.mouth,s=K.talk;if(!m)return;let op=0,rd=0;
 if(s){const n=performance.now(),c=s.a.currentTime;if(c!==s.c){s.c=c;s.n=n}   // currentTime이 띄엄띄엄 바뀌는 휴대폰: 사이는 시계로 잇는다
  if(s.a.ended||s.a.paused&&n-s.t0>400||window.__curV&&window.__curV()!==s.a)K.talk=null;else{const i=Math.floor((c+(c?Math.min(.25,(n-s.n)/1000):0))*60);op=s.tr.open[i]||0;rd=s.tr.round[i]||0}}
 K.mo1=(K.mo1||0)+(op-(K.mo1||0))*.6;K.mr1=(K.mr1||0)+(rd-(K.mr1||0))*.6;if(!s&&K.mo1<.01){K.mo1=0;K.mr1=0}
 const k=Math.round(K.mo1*100)+','+Math.round(K.mr1*50)+','+K.fx.k;if(k===K.mk)return;K.mk=k;
 if(K.mX){const a=m.A.array;if(K.mf!==K.fx.k){K.mf=K.fx.k;const o=m.o0,b=K.mX.x||K.mX.b;for(const i of K.mX.U){const j=3*i;o[j]=b[j];o[j+1]=b[j+1];o[j+2]=b[j+2]}}}
 m.set(K.mo1,K.mr1)}
// 고개 동작: [길이(초), t→[숙임 x, 돌림 y,기울임 z](도)]. 앉은 자세의 머리·목 값(K.h0·K.n0) 위에 얹고, 머리 .65·목 .35로 나눈다
const GEST={nod:[.9,t=>[13*Math.abs(Math.sin(Math.PI*t/.45)),0,0]],nod1:[.8,t=>[18*Math.sin(Math.PI*t/.8),0,0]],
 shake:[1.1,t=>[2,16*Math.sin(2*Math.PI*t/.5)*Math.sin(Math.PI*t/1.1),0]],tilt:[1.3,t=>{const e=Math.sin(Math.PI*t/1.3);return[4*e,0,14*e]}],
 back:[1.1,t=>{const e=Math.sin(Math.PI*t/1.1);return[-14*e,0,4*e]}]};window.__GEST=GEST;
function gestTick(K,g,dt){const G=g.G;if(!G||!K.h0)return;G.t+=dt;const D=GEST[G.n],B=K.B;B.head.quaternion.copy(K.h0);B.neck_01.quaternion.copy(K.n0);if(G.t>=D[0]){g.G=null;return}
 const[x,y,z]=D[1](G.t);for(const[b,w]of[[B.head,.65],[B.neck_01,.35]])b.quaternion.multiply(_kq.setFromAxisAngle(_kX,x*w*DEG)).multiply(_kq.setFromAxisAngle(_kY,y*w*DEG)).multiply(_kq.setFromAxisAngle(_kZ,z*w*DEG))}
// 춤 한 프레임(g.dance). 어깨 털기는 Room1009처럼 g2를 root로, 엉덩이 춤은 몸을 돌린 바깥 그룹 g를 root로(hips.js가 root 회전을 몸 방향으로 씀)
const ARMB=['clavicle','upperarm','lowerarm','hand'].flatMap(n=>[n+'_l',n+'_r']),ARM_IN=.9;   // 춤 시작 때 팔이 한순간에 튀지 않게: 춤 직전 팔 자세에서 춤 자세로 ARM_IN초에 걸쳐 넘어감(2026-12-25 사용자 "골반춤 시작할 때 손이 한순간에 머리로 튀는 것 고치기")
// 뒤돌아 엉덩이 내밀기(2026-12-27 사용자 "카지노 딜러가 블랙잭이 나오면 특별 멘트 후 룸1009의 뒤돌아 엉덩이 보여주기", 선택 1: 몸동작만, 치마 걷기·바지 내리기 없음).
//  Room1009 GEST.bshow C안과 같은 값(room1009/index.html BSV.C·BSH·BST): 무릎 26·골반 26·허리 아랫마디 -20·윗몸 4, 윗몸 비틀기 -14, 고개 [-6,-50]. 손만 다름(아래 grip). 몸 돌리기는 부르는 쪽(casino/index.html bjShow)이 함
const BSHOW=window.BSHOW_P={knee:26,hip:26,low:-20,sp:4,tw:-14,head:[-6,-50],dz:.08,IN:.75,OUT:.65,hand:[.18,.07,-.07],pole:[1,-.2,-.8],grip:[0,-.2,1]}   /* 손바닥으로 골반 잡기, 손가락 앞으로(2026-12-27 사용자 "손바닥으로 골반을 잡고" 시안 A. 그 전 Room1009 hipL [.19,.03,0]·[1,-.2,-.6]) */   /* dz·hand는 m(Room1009 값 그대로), 뼈 단위로는 /g2 크기 */,_bq=new T.Quaternion(),_bt=new T.Vector3(),_bp=new T.Vector3(),_bf=new T.Vector3(),_bn=new T.Vector3(),_bq2=new T.Quaternion(),_bq3=new T.Quaternion();
function bshowPose(K,D){const B=K.B,q=_kq,o=BSHOW,s3=x=>x<=0?0:x>=1?1:x*x*(3-2*x),w=Math.min(s3(D.t/o.IN),s3((D.dur-D.t)/o.OUT)),k=o.knee*w*DEG;
 walk(K,0,0);const u=1/K.g2.scale.x,aq=ARMB.map(n=>B[n]?B[n].quaternion.clone():null);
 B.pelvis.position.y-=(K.Lt+K.Lc)*(1-Math.cos(k));B.pelvis.position.z+=o.dz*u*w;B.pelvis.quaternion.setFromAxisAngle(_kX,o.hip*w*DEG);_bq.copy(B.pelvis.quaternion).invert();
 for(const s of ['l','r']){B['thigh_'+s].quaternion.premultiply(_bq).multiply(q.setFromAxisAngle(_kX,-k));B['calf_'+s].quaternion.setFromAxisAngle(_kX,2*k);B['foot_'+s].quaternion.premultiply(q.setFromAxisAngle(_kX,-k))}
 for(const n of ['spine_01','spine_02','spine_03'])B[n].quaternion.setFromAxisAngle(_kY,o.tw/3*w*DEG).multiply(q.setFromAxisAngle(_kX,o.sp/3*w*DEG));B.spine_01.quaternion.multiply(q.setFromAxisAngle(_kX,o.low*w*DEG));
 for(const [n,f] of [['neck_01',.4],['head',.6]])B[n].quaternion.multiply(q.setFromAxisAngle(_kY,o.head[1]*f*w*DEG)).multiply(q.setFromAxisAngle(_kX,o.head[0]*f*w*DEG));
 if(w>0&&K.arm){K.root.updateWorldMatrix(true,true);for(const s of ['l','r']){const sg=s==='l'?1:-1;B.pelvis.localToWorld(_bt.set(sg*o.hand[0]*u,o.hand[1]*u,o.hand[2]*u));B.pelvis.getWorldQuaternion(_bq);_bp.set(sg*o.pole[0],o.pole[1],o.pole[2]).applyQuaternion(_bq);reach(K,s,_bt,_bp,null);if(o.grip){const f=_bf.set(sg*o.grip[0],o.grip[1],o.grip[2]).applyQuaternion(_bq).normalize(),n=_bn.set(-sg,0,0).applyQuaternion(_bq);n.addScaledVector(f,-n.dot(f)).normalize();_km.makeBasis(f,n,_bp.crossVectors(f,n)).multiply(K.palm[s].inv);_bq2.setFromRotationMatrix(_km);const lo=B['lowerarm_'+s];lo.updateWorldMatrix(true,false);lo.getWorldQuaternion(_bq3);B['hand_'+s].quaternion.copy(_bq3.invert().multiply(_bq2))}}   /* grip: 손바닥을 몸 쪽으로 대고 손가락을 이 방향(골반 기준)으로 */
  ARMB.forEach((n,i)=>{const b=B[n];if(b&&aq[i]){_bq.copy(b.quaternion);b.quaternion.copy(aq[i]).slerp(_bq,w)}})}}
function danceTick(K,g,dt){const D=g.D;if(!D.a0)D.a0=ARMB.map(n=>K.B[n]?K.B[n].quaternion.clone():null);D.t+=dt;if(D.t>=D.dur){danceEnd(K,g);return false}
 if(!K.dk){const px=K.B.pelvis.position.x,hl=K.heel?{foot:K.heel.foot,toe:K.heel.toe,lift:0}:null;
  K.dk={m:{B:K.B,px,py:K.py,root:K.g2,y0:K.g2.position.y,heel:hl},h:{B:K.B,px,py:K.py,root:g,y0:0,heel:hl,g2:K.g2,Lt:K.Lt,Lc:K.Lc,fk:K.fk}}}
 if(D.kind==='bshow')bshowPose(K,D);else if(D.kind==='hips')DanceHips.pose(K.dk.h,D.t,D.P,D.dur);else Moves.pose(K.dk.m,D.t,D.P,'shimmy','B',D.dur);
 if(D.t<ARM_IN){const x=D.t/ARM_IN,w=x*x*(3-2*x);ARMB.forEach((n,i)=>{const b=K.B[n];if(b&&D.a0[i]){_kq.copy(b.quaternion);b.quaternion.copy(D.a0[i]).slerp(_kq,w)}})}return true}
function danceEnd(K,g){g.D=null;if(!K.dk)return;resetBones(K);K.B.pelvis.position.x=K.dk.m.px;K.g2.position.y=K.dk.m.y0;g.position.y=0;fingers(K,0)}
window.makeKay=function(scene,o){o=o||{};
 const g=new T.Group();scene.add(g);g.legs=[{rotation:{x:0}},{rotation:{x:0}}];g.want='idle';g.speed=1;
 let K=null,lx=null,lz=null,sitK='';
 g.play=(n,sp)=>{g.want=n;if(sp!==undefined)g.speed=sp};
 g.mixer=null;
 g.gest=n=>{if(!GEST[n])return;g.G={n,t:0}};   // 고개 동작(VIP 대답 고를 때, 2026-12-15 사용자 요청): nod 끄덕끄덕, nod1 크게 한 번, shake 도리도리, tilt 갸웃, back 젖히기
 /* 춤(2026-12-19 카지노10 사용자 "세리나 메이 미도리 유진이 가끔 랜덤으로 2가지 춤추기"): 댄스 게임 두 춤을 그대로 씀 — 'hips' 엉덩이 춤(dance/hips.js), 'shimmy' 어깨 털기 B 팔 벌리고(dance/moves.js).
    값은 댄스 게임·Room1009처럼 무작위. 서 있을 때만(앉거나 걸으면 멈춤). g.dance(kind,초), g.dancing() */
 g.dance=(kind,dur)=>{if(!window.Moves||!window.DanceHips)return false;const R=Math.random,r2=x=>Math.round(x*100)/100;g.D={kind:kind||(R()<.5?'hips':'shimmy'),t:0,dur:dur||10,P:{speed:r2(1.4+.3*R()),bounce:r2(R()),sway:r2(R()),drop:r2(R()),twist:r2(R()),flow:r2(R()),rc:[1,1.8,2.6,3.4][R()*4|0],hands:['head','hip','knee'][R()*3|0]}};return true};
 g.dancing=()=>!!g.D;g.stopDance=()=>{if(g.D)g.D.t=Math.max(g.D.t,g.D.dur-.7)};   // 끝 동작(.6초)으로 부드럽게 멈춤
 g.face=(key,sec=2.8)=>{if(!K||!K.FX.length||!window.FACE_EXPR)return;const e=FACE_EXPR.get(K.ch||'kay',FACE_EXPR.cgroup(key));if(!e)return;const F=K.fx;if(F.E&&F.E.c!==e.c&&F.ex>.05)F.nx=e;else{F.E=e;F.nx=null}F.hold=sec};
 g.mouthPrep=()=>K&&mouthPrep(K);g.say=(a,tr)=>{if(K&&mouthPrep(K))K.talk={a,tr,c:-1,n:0,t0:performance.now()}};   // a: 재생 중인 Audio, tr: Mouth.track 결과
 g.ready=model(o.ch,o.fit).then(M=>{K=inst(M,g);g.K=K;g.mixer={update(dt){K.t=(K.t||0)+dt;faceTick(K,dt);mouthTick(K);if(K.wand)K.wand.visible=g.want!=='sit';
   if(g.D&&(g.want!=='idle'))danceEnd(K,g);
   if(g.D){if(danceTick(K,g,dt))return}
   if(g.want==='sit'){const k=JSON.stringify(KSIT)+JSON.stringify(KSOFA)+JSON.stringify(g.cross||0)+JSON.stringify(g.sitP||0)+g.seat+(g.rise||0)+g.position.y+g.rotation.y+KC.sc+g.scale.y;if(sitK!==k||K.mv>0){K.mv=0;sit(K,g);sitK=k;K.h0=K.B.head.quaternion.clone();K.n0=K.B.neck_01.quaternion.clone();for(const me of K.crossM)me.visible=!!(g.cross&&g.seat!=null)}lx=null;jig(K,dt,.4);gestTick(K,g,dt);staffTick(K,g);return}
   if(sitK){sitK='';for(const me of K.crossM)me.visible=false;K.B.hand_l.quaternion.identity();K.B.hand_r.quaternion.identity();fingers(K,0)}   // 일어서면 앉을 때 돌린 손목을 되돌린다(2026-12-07: 테이블에서 일어선 뒤 손바닥이 뒤를 향했음)
   const x=g.position.x,z=g.position.z;let sp=0;if(lx!==null&&dt>0)sp=Math.min(6,Math.hypot(x-lx,z-lz)/dt);lx=x;lz=z;
   if(g.want!=='walk')sp=0;K.spF=(K.spF||0)+(sp-(K.spF||0))*Math.min(1,dt*10);
   walk(K,dt,K.spF<.05?0:K.spF);jig(K,dt,JIG.walk);
   if(g.hand){reach(K,g.hand.s,g.hand.t,g.hand.p,g.hand.f);K.hOn=1}else if(K.hOn){K.hOn=0;K.B.hand_l.quaternion.identity();K.B.hand_r.quaternion.identity();fingers(K,0)}staffTick(K,g)}};g.mixer.update(0)}).catch(e=>console.warn('kay',e));
 return g};
})();
