/* 말하는 베스 얼굴. talk/face.js(미도리)와 같은 방식이고 모델·표정·빛·배경만 베스 것이다. 모델은 chars/bess/, 입은 tools/characters/mouth.js, 몸은 dance/dance.js.
   TalkFace.start(canvas,옷) → Promise. 그 뒤 mood('idle|listening|thinking|speaking'), track(소리에서 뽑은 입 모양), say(글, 빠르기), hush() */
window.TalkFace=(()=>{
const T=THREE;
/* 옷: 한 벌 모델 파일 또는 옷 목록(outfits/dance_list.json)의 id */
const FITS={gown:'hero_game.json',suit:'suit_game.json',longtee:'longtee_game.json',croptee:'croptee_game.json'};
const FACE=[800,369,1024,689];   // 피부 그림(1024) 안의 얼굴 칸. tools/princess_face.py의 RECT와 같게
const BASE={"smile-up":.2,"mouth-corner-puller":.3,"mouth-retraction":.1,"eye-left-opened-up":.14,"eye-right-opened-up":.14,"eyebrows-left-inner-up":.12,"eyebrows-right-inner-up":.12};
const MOOD={idle:{},listening:{"smile-up":.26,"eye-left-opened-up":.22,"eye-right-opened-up":.22},thinking:{"eyebrows-left-up":.7,"eye-left-slit":.12,"eye-right-slit":.12},speaking:{"smile-up":.26}};
const HEAD={idle:[0,0,0],listening:[.04,.05,.07],thinking:[-.05,-.14,-.05],speaking:[0,0,0]};   // 숙임·돌림·갸웃
let cur={...BASE},mode='idle',K,mo,GS,o0,morph,bodyG,hd=[0,0,0],script=null,clock=0,open=0,round=0;
/* 한글 모음(중성 0~20) → [벌림, 오므림] */
const V=[[.8,0],[.65,-.4],[.8,0],[.65,-.4],[.62,.1],[.52,-.4],[.62,.1],[.52,-.4],[.42,.8],[.65,.5],[.6,.4],[.45,.5],[.42,.8],[.3,.95],[.5,.6],[.45,.5],[.35,.6],[.3,.95],[.24,-.3],[.28,-.5],[.24,-.7]];
const E={a:[.7,0],e:[.5,-.4],i:[.28,-.6],o:[.5,.8],u:[.32,.9],y:[.28,-.5]};
function visemes(t){const L=[];let at=0;const put=(d,o,r)=>{L.push([at,at+d,o,r]);at+=d};
 for(const ch of t){const c=ch.charCodeAt(0)-0xac00;
  if(c>=0&&c<11172){const lip=[6,7,8,17].includes(c/588|0),end=[16,17].includes(c%28),v=V[(c%588)/28|0];if(lip)put(.045,0,0);put(.12,v[0],v[1]);if(end)put(.045,0,0)}   // 입술소리(ㅁㅂㅃㅍ)는 다문다
  else if(E[ch.toLowerCase()])put(.09,...E[ch.toLowerCase()]);
  else if(/[mbp]/i.test(ch))put(.06,0,0);else if(/[a-z]/i.test(ch))put(.05,.2,0);
  else if(/[0-9]/.test(ch))put(.2,.55,0);
  else if(/[.!?。？！\n]/.test(ch))put(.38,0,0);else if(/[,、]/.test(ch))put(.2,.04,0);else if(ch===' ')put(.03,.18,0)}
 return {L,len:at,i:0}}
function apply(w,op,ro){for(const {o,m,body} of GS){const a=body?mo.o0:o.g.attributes.position.array;a.set(body?o0:o.p0);
  for(const k in w){const U=m.morph[k],v=w[k];if(!U||!v)continue;const I=U.i,D=U.d;for(let j=0;j<I.length;j++){const q=I[j]*3;a[q]+=D[3*j]*v;a[q+1]+=D[3*j+1]*v;a[q+2]+=D[3*j+2]*v}}
  if(!body)o.g.attributes.position.needsUpdate=true}
 mo.set(op,ro);FaceNorm.apply(bodyG,morph,o0)}
async function loadFit(fit){if(FITS[fit])return Dance.load('bess',FITS[fit],null);
 const L=await fetch('../chars/bess/outfits/dance_list.json').then(r=>r.json()),o=L.find(o=>o.id===fit);
 return o?Dance.load('bess','longtee_game.json',{...o,heels:o.heels[0]}):Dance.load('bess',FITS.gown,null)}
async function start(cv,fit){
 /* 그림을 blob으로 받아 어느 주소에서 열려도 WebGL에 쓸 수 있게 한다 */
 T.TextureLoader.prototype.load=function(u,ok,_,no){const t=new T.Texture();fetch(u).then(r=>{if(!r.ok)throw Error(u);return r.blob()}).then(b=>{const i=new Image();i.onload=()=>{t.image=i;t.needsUpdate=true;ok&&ok(t)};i.onerror=no;i.src=URL.createObjectURL(b)}).catch(no);return t};
 const M=await loadFit(fit),bo=M.G.find(o=>o.name==='body');bodyG=bo.g;
 mo=Mouth.setup(M,bo.g,null,{id:'bess',srgb:1});o0=Float32Array.from(mo.o0);if(mo.cover)mo.cover();
 morph=M.meshes.find(x=>x.name==='body').morph;FaceNorm.addSmile(morph,o0,.55,.2);for(const o of M.G)o.mat.emissive.setHex(0x343434);
 /* 눈썹 안쪽을 조금 올린다(댄스게임의 베스와 같은 값 .02, dance/index.html BROW) */
 {const a=M.G.find(o=>o.name==='brows').g.attributes.position.array;for(let j=0;j<a.length;j+=3){const t=Math.min(1,Math.max(0,(.36-Math.abs(a[j]))/.24));a[j+1]+=.02*t*t*(3-2*t)}}
 GS=M.G.map(o=>({o,m:M.meshes.find(x=>x.name===o.name&&x.morph),body:o===bo})).filter(x=>x.m);for(const x of GS)x.o.p0=x.o.g.attributes.position.array.slice();
 /* 머리카락의 덜 불투명한 곳에 배경색이 비치지 않게 한다(talk/face.js와 같음) */
 M.G.find(o=>o.name==='hair').mat.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace(/}\s*$/,'gl_FragColor.a=1.;}')};
 K=Dance.build(M);mo.attach(K.B.head);Dance.stand(K,0);
 /* 얼굴 피부 그림을 크게(2026-12-30 사용자 "입주변 피부개선", "그림 속 얼굴을 크게 수정"): 몸 그림에서 얼굴은 세로 약 200픽셀이라 가까이 비추면 얼룩져 보인다.
    얼굴 칸(FACE)에 든 면만 4배로 키워 다듬은 그림(face_skin.jpg, tools/princess_face.py)으로 그린다. 점의 uv는 그대로 두고 그림 쪽에서 칸을 맞춘다. 이 페이지에서만. ?skin=0 끔 */
 if(!/[?&]skin=0/.test(location.search))try{const g=bo.g,uv=g.attributes.uv.array,ix=g.index.array,[x0,y0,x1,y1]=FACE.map(v=>v/1024),inF=i=>uv[2*i]>=x0&&uv[2*i]<=x1&&1-uv[2*i+1]>=y0&&1-uv[2*i+1]<=y1,A=[],B=[];
  for(let t=0;t<ix.length;t+=3)(inF(ix[t])&&inF(ix[t+1])&&inF(ix[t+2])?B:A).push(ix[t],ix[t+1],ix[t+2]);
  const tx=await new Promise((ok,no)=>new T.TextureLoader().load('face_skin.jpg',ok,undefined,no)),m0=bo.mat,m1=m0.clone();tx.encoding=m0.map.encoding;tx.anisotropy=8;tx.repeat.set(1/(x1-x0),1/(y1-y0));tx.offset.set(-x0/(x1-x0),-(1-y1)/(y1-y0));m1.map=m1.emissiveMap=tx;
  ix.set(A);ix.set(B,A.length);g.index.needsUpdate=true;g.clearGroups();g.addGroup(0,A.length,0);g.addGroup(A.length,B.length,1);
  K.root.traverse(o=>{if(o.geometry===g)o.material=[m0,m1]})}catch(e){console.warn('skin',e)}
 /* 눈 밑 속눈썹 줄을 절반 세기로(2026-12-30 사용자 "눈밑 아이라인 현재의 50%"): 속눈썹 조각에서 눈 가운데보다 아래 면만 따로 묶어 불투명도 LOW로 그린다. 이 페이지에서만. ?low=1 이면 원래대로 */
 try{const LOW=+(new URLSearchParams(location.search).get('low')||.5),la=M.G.find(o=>o.name==='lashes'),ey=M.G.find(o=>o.name==='eyes');if(LOW<1&&la&&ey){
  const g=la.g,p=g.attributes.position.array,ix=g.index.array,e=ey.g.attributes.position.array;let cy=0;for(let i=1;i<e.length;i+=3)cy+=e[i];cy/=e.length/3;const A=[],B=[];
  for(let i=0;i<ix.length;i+=3)((p[3*ix[i]+1]+p[3*ix[i+1]+1]+p[3*ix[i+2]+1])/3<cy?B:A).push(ix[i],ix[i+1],ix[i+2]);
  g.setIndex(A.concat(B));g.clearGroups();g.addGroup(0,A.length,0);g.addGroup(A.length,B.length,1);const m1=la.mat.clone();m1.transparent=true;m1.opacity=LOW;
  K.root.traverse(o=>{if(o.geometry===g)o.material=[la.mat,m1]})}}catch(e){console.warn('lash',e)}
 const R=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true});R.outputEncoding=T.sRGBEncoding;R.setPixelRatio(Math.min(2,devicePixelRatio));
 const S=new T.Scene();S.add(new T.HemisphereLight(0xffd9f0,0x2a0c1c,.75));const d=new T.DirectionalLight(0xffd28a,.42);d.position.set(1,5,8);S.add(d);S.add(K.root);
 const cam=new T.PerspectiveCamera(20,1,1,200),hp=K.B.head.getWorldPosition(new T.Vector3()),h=K.top-K.bot;
 const size=()=>{const w=cv.clientWidth,H=cv.clientHeight;if(!w||!H)return;R.setSize(w,H,false);cam.aspect=w/H;const vis=Math.max(h*.275,h*.155/cam.aspect),y=hp.y+h*.078-vis*.33;cam.position.set(hp.x,y+h*.004,hp.z+vis/2/Math.tan(Math.PI/18));cam.lookAt(hp.x,y,hp.z);cam.updateProjectionMatrix()};
 const ro=new ResizeObserver(size);ro.observe(cv);size();
 const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;let last=0,nb=2,bl=0;
 const q=new T.Quaternion(),e=new T.Euler();
 const tick=ms=>{requestAnimationFrame(tick);if(ms-last<30)return;const dt=Math.min(.1,(ms-last)/1000),t=ms/1000;last=ms;const k=1-Math.exp(-dt*7);
  if(t>nb){bl=(t-nb)/.25;if(bl>=1){bl=0;nb=t+3+Math.random()*2}}const lid=bl?Math.sin(bl*Math.PI):0;   // 깜빡임은 Room1009와 같은 0.25초·3~5초
  const goal={...BASE,...MOOD[mode]};for(const n of new Set([...Object.keys(cur),...Object.keys(goal)]))cur[n]=(cur[n]||0)+((goal[n]||0)-(cur[n]||0))*k;
  let to=0,tr=0;if(script&&script.tr){const T=script.tr,i=Math.max(0,Math.round((T.now()-T.at)*60));to=T.open[i]||0;tr=T.round[i]||0}else if(script){clock+=dt*script.rate;const L=script.L;while(script.i<L.length&&L[script.i][1]<clock)script.i++;const v=L[script.i];if(v){to=v[2]*.8;tr=v[3]}else if(clock>script.len+.25){script.i=0;clock=0}}
  const m=1-Math.exp(-dt*22);open+=(to-open)*m;round+=(tr-round)*m;
  const w={...cur};if(lid)for(const s of ['left','right']){const c='eye-'+s+'-closure',l='eye-'+s+'-slit';w[c]=(w[c]||0)+(1-(w[c]||0))*lid;w[l]=Math.min(1,(w[l]||0)+.3*lid);}
  apply(w,open<.01?0:open,Math.abs(round)<.01?0:round);
  Dance.stand(K,calm?0:t*.6);for(const s of ['l','r'])Dance.aim(K,'upperarm_'+s,'lowerarm_'+s,[s==='l'?.3:-.3,-1,.04],1);const g=HEAD[mode],sp=script&&!calm?1:0;
  const want=[g[0]+sp*(.03*Math.sin(t*2.9)+.05*open),g[1]+sp*.05*Math.sin(t*1.3),g[2]+sp*.03*Math.sin(t*1.9)];for(let i=0;i<3;i++)hd[i]+=(want[i]-hd[i])*k;
  K.B.head.quaternion.multiply(q.setFromEuler(e.set(hd[0],hd[1],hd[2])));
  R.render(S,cam);TalkFace.now={mode,open,round,lid}};
 requestAnimationFrame(tick)}
return {start,mood(m){mode=m},say(t,rate){script={...visemes(t),rate:rate||1};clock=0},track(tr){script={tr}},hush(){script=null},visemes,_body:()=>bodyG}})();
