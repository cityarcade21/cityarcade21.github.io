/* 말하는 미도리 얼굴. 모델·표정·입은 댄스게임 것을 그대로 쓴다(dance/dance.js·facenorm.js, tools/characters/mouth.js).
   TalkFace.start(canvas) → Promise. 그 뒤 mood('idle|listening|thinking|speaking'), say(글, 빠르기), hush()
   미도리 목소리(voice.js)는 소리로 입을 맞춘다: track(). Claude 목소리는 소리를 받을 수 없어 글의 모음을 말 속도에 맞춰 입 모양으로 바꾼다. */
window.TalkFace=(()=>{
const T=THREE,LASH=[.42,.12],FILE='brasuit_game.json';   // 브라탑 = 미도리 기본 옷(2026-12-27 사용자 선택). suit·turtleneck은 설정에서
/* 표정 = 사용자가 고른 덜 화난 기본 얼굴(dance/index.html FACE0.midori·BROW), 빛·머리색 = 카지노와 같게(2026-12-27 사용자 "얼굴도 좀 다른 것 같은데") */
const BASE={"eyebrows-left-up":.48,"eyebrows-right-up":.48,"eyebrows-left-inner-up":.28,"eyebrows-right-inner-up":.28,"eye-left-opened-up":.16,"eye-right-opened-up":.16,"mouth-retraction":.32,"mouth-corner-puller":.12,"smile-up":.16,"mouth-depression":-.16};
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
/* 옷: 한 벌 모델(브라탑·정장·목폴라)이 없으면 댄스게임처럼 옷 목록(outfits/dance_list.json)의 옷을 입힌다 */
async function loadFit(fit){if(fit==='bare')return Dance.load('midori','midori_game.json',null);   /* 옷 없이(2026-12-27 사용자 "배경은 그대로 옷 없이 맨몸으로") */
 if(/^(brasuit|suit|turtleneck)$/.test(fit||''))return Dance.load('midori',fit+'_game.json',null);
 const L=await fetch('../chars/midori/outfits/dance_list.json').then(r=>r.json()),o={...(L.find(o=>o.id===fit)||L.find(o=>o.id==='cocktail_02'))};
 /* 칵테일 드레스는 이 페이지에서만 윗선이 낮고 몸에 붙는 모양(cocktail_low.json, tools/talk_dress_low.py)을 쓴다. 흰색(cocktail_12.jpg)도 이 페이지에만 있다(2026-12-27 사용자) */
 if(o.shape==='cocktail'){o.shape='cocktail_low';if(fit==='cocktail_12')o.tex='cocktail_12.jpg'}
 return Dance.load('midori','midori_game.json',{...o,heels:'kal_heels_black.jpg'})}
async function start(cv,fit){
 /* 그림을 blob으로 받아 어느 주소에서 열려도 WebGL에 쓸 수 있게 한다 */
 T.TextureLoader.prototype.load=function(u,ok,_,no){const t=new T.Texture();fetch(u).then(r=>{if(!r.ok)throw Error(u);return r.blob()}).then(b=>{const i=new Image();i.onload=()=>{t.image=i;t.needsUpdate=true;ok&&ok(t)};i.onerror=no;i.src=URL.createObjectURL(b)}).catch(no);return t};
 const M=await loadFit(fit),bo=M.G.find(o=>o.name==='body');bodyG=bo.g;
 mo=Mouth.setup(M,bo.g,null,{id:'midori',srgb:1});o0=Float32Array.from(mo.o0);if(mo.cover)mo.cover();
 morph=M.meshes.find(x=>x.name==='body').morph;FaceNorm.addSmile(morph,o0,.55,.2);for(const o of M.G)o.mat.emissive.setHex(0x343434);if(fit==='cocktail_12')for(const o of M.G)if(o.name==='cocktail')o.mat.emissive.setHex(0x6a6a6a);   /* 화이트 드레스는 더 밝게(2026-12-27 사용자 "좀더밝은흰색으로") */
 {const a=M.G.find(o=>o.name==='brows').g.attributes.position.array;for(let j=0;j<a.length;j+=3){const t=Math.min(1,Math.max(0,(.36-Math.abs(a[j]))/.24));a[j+1]+=.02*t*t*(3-2*t)}}
 GS=M.G.map(o=>({o,m:M.meshes.find(x=>x.name===o.name&&x.morph),body:o===bo})).filter(x=>x.m);for(const x of GS)x.o.p0=x.o.g.attributes.position.array.slice();
 /* 아이라인 옅게(2026-12-27 사용자 "아이라인이 너무 진한 것 같은데"): 속눈썹 그림의 진하기를 위 LASH[0]·아래 LASH[1]배로. 이 페이지에서만, 게임 그림은 그대로 */
 const la=M.G.find(o=>o.name==='lashes').mat,im=la.map.image,c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d'),cut=im.height*.53;
 x.globalAlpha=LASH[0];x.drawImage(im,0,0,im.width,cut,0,0,im.width,cut);x.globalAlpha=LASH[1];x.drawImage(im,0,cut,im.width,im.height-cut,0,cut,im.width,im.height-cut);la.map.image=c;la.map.needsUpdate=true;la.alphaTest=.02;la.depthWrite=false;
 /* 머리카락 이마 쪽 얼룩(2026-12-27 사용자 "머리카락 이마 쪽 깨진 것"): 머리카락 그림의 덜 불투명한 곳이 캔버스까지 비쳐 와인색 배경이 섞여 보였다. 머리카락은 늘 불투명하게 그린다 */
 M.G.find(o=>o.name==='hair').mat.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace(/}\s*$/,'gl_FragColor.a=1.;}')};
 K=Dance.build(M);mo.attach(K.B.head);Dance.stand(K,0);
 const R=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true});R.outputEncoding=T.sRGBEncoding;R.setPixelRatio(Math.min(2,devicePixelRatio));
 const S=new T.Scene();S.add(new T.HemisphereLight(0xffd9f0,0x2a0c1c,.75));const d=new T.DirectionalLight(0xffd28a,.42);d.position.set(1,5,8);S.add(d);S.add(K.root);
 const cam=new T.PerspectiveCamera(20,1,1,200),hp=K.B.head.getWorldPosition(new T.Vector3()),h=K.top-K.bot;
 const size=()=>{const w=cv.clientWidth,H=cv.clientHeight;if(!w||!H)return;R.setSize(w,H,false);cam.aspect=w/H;const vis=Math.max(h*.275,h*.2/cam.aspect),y=hp.y+h*.078-vis*.37;cam.position.set(hp.x,y+h*.004,hp.z+vis/2/Math.tan(Math.PI/18));cam.lookAt(hp.x,y,hp.z);cam.updateProjectionMatrix()};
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
  Dance.stand(K,calm?0:t*.6);for(const s of ['l','r'])Dance.aim(K,'upperarm_'+s,'lowerarm_'+s,[s==='l'?.45:-.45,-1,.04],1);const g=HEAD[mode],sp=script&&!calm?1:0;
  const want=[g[0]+sp*(.03*Math.sin(t*2.9)+.05*open),g[1]+sp*.05*Math.sin(t*1.3),g[2]+sp*.03*Math.sin(t*1.9)];for(let i=0;i<3;i++)hd[i]+=(want[i]-hd[i])*k;
  K.B.head.quaternion.multiply(q.setFromEuler(e.set(hd[0],hd[1],hd[2])));
  R.render(S,cam);TalkFace.now={mode,open,round,lid}};
 requestAnimationFrame(tick)}
return {start,mood(m){mode=m},say(t,rate){script={...visemes(t),rate:rate||1};clock=0},track(tr){script={tr}},hush(){script=null},visemes}})();
