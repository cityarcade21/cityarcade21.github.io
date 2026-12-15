// 수영장 비키니 릴스 34초(2026-12-13 비키니6 처음 판, 2026-12-14 비키니8 새 스토리 C '세리나의 선크림'으로 대본 바꿈: 12컷, 케이·베스·픽시·세리나). 스킬 reels-make 순서대로 만든 것.
// 대사 tools/characters/pool_reel_lines.json, 목소리 tools/voice/pool_reel_voice.py(→ <목소리폴더>/<컷>.wav).
// 모델: tools/characters/_swim/<id>/m.json(swim_build.py, 커밋 안 함). 무대: scene_photo.js의 pool, 인물 자세: pose_lib.js(bikini20.js의 pp).
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고
//   전체 스크린샷: SHOTS=1 node tools/characters/pool_reel.js <저장폴더> <목소리폴더>   → 컷마다 말하는 중간 장면 png + 한 장 모음(_sheet.jpg)
//   영상:          node tools/characters/pool_reel.js <저장.mp4> <목소리폴더>        (ONLY=c03,c05 처럼 컷만 골라 시험)
// 장면 하나 = 새 페이지. 키 자세 사이를 .35초에 부드럽게 바꾸고, 말하는 사람은 목소리 세기로 입을 연다(mouth.js).
// 듣는 사람(2026-12-14 비키니10, 사용자 "말하는 사람 말고는 돌처럼 서 있어 어색"): 말하는 사람 쪽으로 0.25초 늦게 고개·상체 돌림, 무게 옮기기·숨쉬기·팔 조금, 눈 깜빡임(blink.js). 끄기 LIVE=0, 컷마다 look:0·idle:0·blink:0, 인물 눈 시점 컷은 pov:1(모두 카메라를 봄)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const {pp,cam}=require('./bikini20.js'),{BUILD}=require('./scene_photo.js');
const [,,OUT,VD]=process.argv,PORT=process.env.PORT||8802,FPS=+(process.env.FPS||30),SHOTS=!!process.env.SHOTS,ONLY=process.env.ONLY?process.env.ONLY.split(','):null,STORY=process.env.STORY;   // STORY=e → pool_stories/e.js·e_lines.json(2026-12-14 비키니8, 다른 스토리)
const LINES={};for(const [c,who,en,ko,hi] of JSON.parse(fs.readFileSync(path.join(__dirname,STORY?`pool_stories/${STORY}_lines.json`:'pool_reel_lines.json'),'utf8')))LINES[c]={who,en,ko,hi};
// 자막 강조 단어 색(2026-12-14 사용자 레퍼런스 '자막스타일': 이름표 없이 둥근 굵은 글자 + 진한 테두리 + 핵심 단어 색)
const HI={kay:'#ffd23f',bess:'#ffb02e',pixie:'#ff8fcf',ember:'#ff6b4a'};
const NAME={kay:'KAY',bess:'BESS',pixie:'PIXIE',ember:'SERENA'},COL={kay:'#7f8aa8',bess:'#d9a92e',pixie:'#ff6fae',ember:'#e0283c'};
// 카메라 섞기(2026-12-14 사용자 "측면·후방·근접·캐릭터의 눈 샷 섞어서"): 1 정면 넓게 · 2 측면 · 3 근접 · 4 후방 · 5 근접 · 6 정면 · 7 측면 근접 · 8 세리나 눈 · 9 낮은 측면 · 10 세리나 눈 · 11 위 · 12 정면
// 사람: [id, 처음 자세, x, z, 몸 돌림, pp 옵션, [[시각, 자세], ...]]
const W12={y:-12};
let CUTS=[
 {id:'c01',dur:3.6,say:[['c01',.3]],cam:cam(0,12.5,62,0,10.4,18,32),push:.07,people:[
   ['pixie','peace',-4,19.5,10,{},[[2.2,'excited']]],['bess','love',1.5,20.5,-4,{},[[.3,'vogue']]],['kay','hiphand',-1.2,16,6,{}],['ember','relaxed',4.6,16.5,-12,{mir:1},[[1.4,'peace']]]]},
 {id:'c02',dur:2.6,say:[['c02',.3]],seat:1,props:[{k:'bench',x:0,z:17.4,w:8,h:4.8}],cam:cam(30,10.5,36,-5,9,19.6,30),push:.1,people:[
   ['kay','chair',0,18,-25,{},[[.3,'chaireat']]]]},
 {id:'c03',dur:2.4,say:[['c03',.3]],cam:cam(2.5,14.6,29,0,13.6,14,30),push:.08,people:[
   ['ember','surprise',0,14,-15,{face:.6},[[.9,'shy']]]]},
 {id:'c04',dur:2.6,say:[['c04',.4]],cam:cam(2.2,14.2,46,2,12.9,16,30),push:.06,people:[
   ['kay','relaxed',.6,16,-90,{face:.5}],['ember','carry',3.8,16,-90,{noprop:1,face:.55}]]},
 {id:'c05',dur:2.6,say:[['c05',.3]],cam:cam(6,14.8,36,2.8,13.6,16,32),push:.08,fx:[{k:'spark',who:'ember',t0:.2,t1:2.5}],people:[
   ['kay','relaxed',.6,16,-90,{face:.5}],['ember','carry',3.8,16,-90,{noprop:1,face:.75},[[1.2,'shy']]]]},
 {id:'c06',dur:2.6,say:[['c06',.3]],cam:cam(1,13.8,31,0,12.7,16,28),push:.1,fx:[{k:'steam',t0:0}],people:[
   ['pixie','surprise',0,16,-10,{face:.6},[[.9,'point']]]]},
 {id:'c07',dur:2.6,say:[['c07',.3]],cam:cam(-7,14.6,32,0,14.3,16,30),push:.08,fx:[{k:'steam',who:'bess',t0:0}],people:[
   ['bess','surprise',0,16,-15,{face:.5},[[.4,'headhands']]]]},
 {id:'c08',dur:2.6,say:[['c08',.3]],cam:cam(2.5,14.6,29,0,13.6,14,30),push:.08,fx:[{k:'puff',who:'ember',t:.25}],people:[
   ['ember','gasp',0,14,-15,{face:.6},[[1.2,'facepalm']]]]},
 {id:'c09',dur:2.4,say:[['c09',.3]],cam:cam(0,14.2,40,0,13.8,16,32),push:.06,people:[
   ['kay','relaxed',0,16,0,{},[[.3,'think']]]]},
 {id:'c10',dur:2.4,say:[['c10',.3]],cam:cam(6,14.2,28,0,13.4,14,30),push:.08,people:[
   ['ember','listen',0,14,15,{face:.2},[[.25,'shy']]]]},
 {id:'c11',dur:3.0,say:[['c11',.3]],cam:cam(0,36,6,0,-8,-16,36),push:.05,fx:[{k:'steam',t0:0}],people:[
   ['pixie','surprise',0,-20,360,W12,[[.3,'excited']]],['bess','relaxed',4.5,-16,270,W12,[[1.9,'cheer']]],['kay','relaxed',0,-12,180,W12,[[1.9,'cheer']]],['ember','shy',-4.5,-16,450,W12,[[1.9,'cheer']]]]},
 {id:'c12',dur:4.0,say:[['c12a',.3],['c12b',2.1]],cam:cam(3,4.5,16,0,1.6,-14,46),push:.04,fx:[{k:'steam',t0:0}],people:[
   ['bess','cheer',.8,-12.5,-4,{...W12,mir:1},[[.3,'victory']]],['kay','cheer',-3.4,-14.5,12,W12,[[2.1,'wink']]],['pixie','cheer',3.8,-14,-14,{...W12,mir:1},[[.8,'excited']]],['ember','cheer',-.6,-17.5,4,W12,[[3.3,'shy']]]]}];
if(STORY)CUTS=require('./pool_stories/'+STORY+'.js')(cam,W12);
const SP=fs.mkdtempSync(path.join(os.tmpdir(),'pool-'));
// 목소리: 앞뒤 빈 곳을 자르고 길이·입 모양 재료(16kHz 소리)
const VO={};for(const c in LINES){const w=path.join(SP,c+'.wav');execFileSync('ffmpeg',['-loglevel','error','-y','-i',path.join(VD,c+'.wav'),'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','1',w]);
 const pcm=execFileSync('ffmpeg',['-v','error','-i',w,'-ac','1','-ar','16000','-f','f32le','-'],{maxBuffer:1<<26});VO[c]={w,dur:pcm.length/4/16000,pcm:Array.from(new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2))}}
// 자세 이름 → 기분(표정)
const MOODOF=p=>/angry|gasp|facepalm/.test(p)?'angry':/surprise/.test(p)?'surprise':/scared/.test(p)?'worry':/think|listen/.test(p)?'think':/folded|bothhips/.test(p)?'stern':/shy|wink|love|peace|cheer|excited|victory|present|thumbs|pointup|vogue|hiphand|point|chaireat/.test(p)?'happy':'calm';
// 한 장면에 대사 여러 줄(2026-12-15 비키니11, 사용자 "씬이 너무 많고 정신없음 → 8장면"): say의 시각이 null이면 앞 대사 끝 + C.gap(기본 .45)에 이어 말함(첫 줄은 C.lead, 기본 .3).
// 자세 키·반응·효과의 시각은 'a03+.4'(그 대사 시작 기준)·'a03e-.2'(그 대사 끝 기준) 꼴로 적을 수 있음
for(const C of CUTS){let cur=C.lead!=null?C.lead:.3;C.say=C.say.map(([c,at])=>{if(at==null)at=cur;cur=at+VO[c].dur+(C.gap!=null?C.gap:.45);return [c,+at.toFixed(3)]});
 const RT=x=>{if(typeof x!=='string')return x;const m=/^(a\d+)(e?)([+-][\d.]+)?$/.exec(x);if(!m)return x;const sy=C.say.find(q=>q[0]===m[1]);if(!sy)throw new Error('시각 '+x);return +(sy[1]+(m[2]?VO[m[1]].dur:0)+(+(m[3]||0))).toFixed(3)};
 for(const p of C.people)if(p[6])p[6]=p[6].map(k=>[RT(k[0]),...k.slice(1)]);
 if(C.react)C.react=C.react.map(r=>[r[0],r[1],/^a/.test(r[2])?RT(r[2]):r[2],r[3]]);
 for(const f of C.fx||[])for(const k of ['t0','t1','t'])if(f[k]!=null)f[k]=RT(f[k]);for(const f of C.fx||[])if(f.vis)f.vis=f.vis.map(RT)}
let T0=0;for(const C of CUTS){if(!C.dur)C.dur=+(Math.max(...C.say.map(([c,at])=>at+VO[c].dur))+(C.tail!=null?C.tail:.6)).toFixed(2);C.t0=T0;T0+=C.dur;for(const [c,at] of C.say){const e=at+VO[c].dur;if(e>C.dur-.15)console.log('주의: 대사가 컷보다 김',C.id,c,e.toFixed(2),'>',C.dur)}}
const DUR=T0;console.log('전체',DUR.toFixed(2),'초');
// 페이지 안: 키 자세 미리 풀기 + 프레임 그리기
const SETUP=async({C,specs,moods,mouth,NAME,COL,HI,LIVE,CHIN0,FACESET})=>{const G=__GP,T=G.T,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),V=new T.Vector3();
 const lowY=K=>{K.root.updateMatrixWorld(true);const inv=new T.Matrix4().copy(K.root.matrixWorld).invert();let lo=1e9;K.root.traverse(m=>{if(!m.isSkinnedMesh)return;const P=m.geometry.attributes.position,st=Math.max(1,P.count/3000|0);
  for(let i=0;i<P.count;i+=st){V.fromBufferAttribute(P,i);(m.applyBoneTransform||m.boneTransform).call(m,i,V);V.applyMatrix4(m.matrixWorld).applyMatrix4(inv);if(V.y<lo)lo=V.y}});return lo};
 G.P.forEach((P,n)=>{const K=P.K,W=P.W,rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;
  const R={};for(const s of ['l','r'])R[s]={r:W.arm,f:W.fwd,e:W.el,t:0};
  P.keys=specs[n].map(([t,o])=>{W._x={head:o.head,spine:o.spine,legs:o.legs,pel:o.pel,hip:o.hip,cl:o.cl,hand:o.hand,flat:o.flat,mh:o.mh};W.pl={...R.l};W.pr={...R.r};G.poseX(K,W,0,null,0);K.root.updateMatrixWorld(true);
   for(const s of ['l','r'])if(o.ik&&o.ik[s])G.solveArm(K,W,s,o.ik[s],0,null,0);G.poseX(K,W,0,null,0);return {t,pl:{...W.pl},pr:{...W.pr},x:JSON.parse(JSON.stringify(W._x)),lo:lowY(K)}});
  K.root.position.copy(rp);K.root.rotation.y=ry;P.gy=P.o.y!=null?P.o.y:0;
  let body=null;const bn=P.K.M.meshes.find(m=>m.name==='body').pos.length;K.root.traverse(o=>{if(o.isSkinnedMesh&&!body&&o.geometry.attributes.position.count===bn)body=o});
  try{P.mo=Mouth.setup(K.M,body.geometry,K.B.head,{id:P.o.id,srgb:1})}catch(e){console.log('mouth',P.o.id,e.message)}
  const ln=(P.K.M.meshes.find(m=>m.name==='lashes')||{pos:[]}).pos.length;let lash=null;K.root.traverse(o=>{if(o.isSkinnedMesh&&!lash&&o!==body&&ln&&o.geometry.attributes.position.count===ln)lash=o});
  try{const bs=[];const one=(name,g,lg)=>{const b=window.Blink&&Blink.setup(K.M,{name,body:g,lashes:lg});if(b){bs.push(b);console.log('mouth blink',P.o.id,name,b.info.join('|'))}};one('body',body.geometry,lash&&lash.geometry);
   for(const m of K.M.meshes)if(m.name!=='body'&&m.pos.length>bn){let g=null;K.root.traverse(o=>{if(o.isSkinnedMesh&&!g&&o.geometry.attributes.position.count===m.pos.length)g=o.geometry});if(g)one(m.name,g,null)}   // 고해상도 몸(수영복 bikini)
   if(bs.length){bs.forEach(q=>q.force=!!P.mo);P.bl={set:b=>bs.forEach(q=>q.set(b))}}P.bs=bs;
   {const en=(K.M.meshes.find(m=>m.name==='eyes')||{pos:[]}).pos.length;let eg=null;K.root.traverse(o=>{if(o.isSkinnedMesh&&!eg&&en&&o.geometry.attributes.position.count===en)eg=o});
    if(eg&&window.Blink){P.ey=Blink.eyes(K.M,eg.geometry);const hi=eg.skeleton.bones.indexOf(K.B.head);P.hinv=hi>=0?eg.skeleton.boneInverses[hi]:null;const me=K.M.meshes.find(m=>m.name==='eyes').pos;P.ec=[0,1,2].map(j=>me.reduce((q,v)=>q+v[j],0)/me.length)}}}catch(e){console.log('mouth blink',P.o.id,e.message)}
  // 표정(2026-12-15 비키니11, 사용자 "릴스 인물에 표정 넣기"): expr_game.py가 _swim m.json에 넣은 morph(눈·눈썹·입꼬리 17개)를 자세 기분·말하기·반응에 맞춰 섞음
  P.fx=[];for(const m of K.M.meshes){if(!m.morph||!Object.keys(m.morph).length)continue;let g=null;K.root.traverse(o=>{if(o.isSkinnedMesh&&!g&&o.geometry.attributes.position.count===m.pos.length)g=o.geometry});if(!g)continue;
   const U=new Set();for(const k in m.morph)for(const i of m.morph[k].i)U.add(i);P.fx.push({name:m.name,A:g.attributes.position,b:g.attributes.position.array.slice(),U:[...U],mo:m.morph})}
  P.mood=moods[n];
  P.seed=[...P.o.id].reduce((a,c)=>a*31+c.charCodeAt(0),7)%997+1;P.ph2=P.seed*.37});
 const LA=(a,b,k)=>{if(typeof a==='number'&&typeof b==='number')return a+(b-a)*k;if(Array.isArray(a)||Array.isArray(b)){const A=a||[],B=b||[],n=Math.max(A.length,B.length),r=[];for(let i=0;i<n;i++)r.push(LA(A[i]||0,B[i]||0,k));return r}
  if((a&&typeof a==='object')||(b&&typeof b==='object')){if(!(a&&typeof a==='object')||!(b&&typeof b==='object'))return k<.5?a:b;const r={};for(const q of new Set([...Object.keys(a),...Object.keys(b)]))r[q]=LA(a[q],b[q],k);return r}return k<.5?a:b};
 const LR=(a,b,k)=>({r:a.r+(b.r-a.r)*k,f:a.f+(b.f-a.f)*k,e:a.e+(b.e-a.e)*k,t:a.t+(b.t-a.t)*k});
 // 자막(말풍선 아님, 2026-12-13 사용자): 릴스 글자 안전 영역 아래쪽 x 60~890, 아랫선 y 1540(1080×1920 기준)
 const bub=document.createElement('div');bub.id='bub';document.body.appendChild(bub);
 const st=document.createElement('style');st.textContent=`#t{display:none}#bub{position:absolute;left:30px;width:415px;bottom:190px;z-index:5;opacity:0;text-align:center}
  @font-face{font-family:Lil;src:url(/tools/characters/fonts/LilitaOne.ttf)}@font-face{font-family:BHS;src:url(/tools/characters/fonts/BlackHan.ttf)}
  #bub .e{font:400 28px/1.12 Lil,Arial,sans-serif;text-wrap:balance;color:#fff;-webkit-text-stroke:6px #15151c;paint-order:stroke fill;letter-spacing:.3px;filter:drop-shadow(0 2px 3px rgba(0,0,0,.45))}
  #bub .e b{font-weight:400}
  #bub .k{font:400 20px/1.3 BHS,'WenQuanYi Zen Hei',sans-serif;color:#fff;margin-top:6px;-webkit-text-stroke:4px #15151c;paint-order:stroke fill;filter:drop-shadow(0 1px 2px rgba(0,0,0,.45))}`;document.head.appendChild(st);
 const tracks=mouth.map(m=>{const F=Mouth.feats(new Float32Array(m.pcm),16000,60),tr=Mouth.track(F,60,.8);return {...m,open:tr.open,round:tr.round}});
 // 효과(불꽃·연기·물보라)
 const fxo=[];for(const f of C.fx||[]){const n=f.k==='splash'?90:f.k==='spark'?26:f.k==='steam'?(f.who?18:46):14,g=new T.Group(),ms=[];G.sc.add(g);
  for(let i=0;i<n;i++){const c=f.k==='spark'?[0xffb03a,0xff6a2a,0xffe27a][i%3]:f.k==='puff'?0x9a9aa4:f.k==='steam'?0xf2f4f8:0xffffff;const m=new T.Mesh(new T.SphereGeometry(f.k==='splash'?.35:f.k==='puff'?.9:f.k==='steam'?(f.who?.6:1.4):.18,8,6),new T.MeshBasicMaterial({color:c,transparent:true,opacity:0,depthWrite:false}));
   m.userData={ph:Math.random(),a:Math.random()*Math.PI*2,v:.6+Math.random()*.8,x:f.z!=null?(f.x||0)+(Math.random()-.5)*7:(Math.random()-.5)*26,z:f.z!=null?f.z+(Math.random()-.5)*4:-17+(Math.random()-.5)*8};g.add(m);ms.push(m)}fxo.push({f,ms})}
 // 검은 화면 글자(card, 2026-12-14 비키니9 결말 B "결과는 2편에서"): t0~t1 동안 화면 전체를 덮음
 const cards=(C.fx||[]).filter(f=>f.k==='card').map(f=>{const d=document.createElement('div');d.style.cssText='position:absolute;inset:0;z-index:6;background:#000;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0';
  d.innerHTML=`<div style="font:400 40px/1.1 Lil,Arial;color:#fff;letter-spacing:1px;margin-right:65px">${f.en}</div><div style="font:400 24px/1.4 BHS,sans-serif;color:#fff;margin:10px 65px 0 0">${f.ko}</div>`;document.body.appendChild(d);return {f,d}});
 // 폰 화면(phone, 2026-12-14 비키니9 사용자 "손으로 폰 잡는 게 어색 → 어깨 너머·눈 시점"): 손 없이 화면만 띄움. rows=[[이름,색,시작수,끝수]], 수는 t0~t1 동안 늘어남
 const phones=(C.fx||[]).filter(f=>f.k==='phone').map(f=>{const d=document.createElement('div'),sc=f.scale||1;
  d.style.cssText=`position:absolute;left:${237-120*sc+(f.dx||0)}px;top:${f.top||150}px;width:${240*sc}px;height:${430*sc}px;z-index:4;border-radius:${30*sc}px;background:#111;padding:${10*sc}px;box-sizing:border-box;box-shadow:0 10px 40px rgba(0,0,0,.45);transform:rotate(${f.rot||0}deg)`;
  d.innerHTML=`<div style="width:100%;height:100%;border-radius:${22*sc}px;background:linear-gradient(#fff6fb,#ffe3f1);padding:${22*sc}px ${16*sc}px;box-sizing:border-box;font-family:Lil,Arial">
   <div style="font-size:${22*sc}px;color:#ff4fa3;text-align:center;margin-bottom:${4*sc}px">POOL VOTE</div><div style="font:400 ${12*sc}px BHS,sans-serif;color:#a06;text-align:center;margin-bottom:${18*sc}px">${f.sub||'누가 제일 귀여워?'}</div>
   ${f.rows.map(([n,c],i)=>`<div style="display:flex;align-items:center;margin:${10*sc}px 0"><div style="width:${62*sc}px;font-size:${15*sc}px;color:#333">${n}</div><div style="flex:1;height:${16*sc}px;background:#f3d3e3;border-radius:${8*sc}px;overflow:hidden"><div class="bar" style="height:100%;width:0;background:${c}"></div></div><div class="num" style="width:${58*sc}px;text-align:right;font-size:${15*sc}px;color:#333">0</div></div>`).join('')}
   ${f.foot?`<div style="margin-top:${18*sc}px;font:400 ${12*sc}px BHS,sans-serif;color:#a06;text-align:center">${f.foot}</div>`:''}</div>`;
  document.body.appendChild(d);return {f,d,bars:[...d.querySelectorAll('.bar')],nums:[...d.querySelectorAll('.num')]}});
 const hp=id=>{const P=G.P.find(q=>q.o.id===id);if(!P)return new T.Vector3();P.K.root.updateMatrixWorld(true);const a=P.K.B.hand_r.getWorldPosition(new T.Vector3()),b=P.K.B.hand_l.getWorldPosition(new T.Vector3());return a.y>b.y?a:b};
 const c0=C.cam,L0=new T.Vector3(c0.lx,c0.ly,c0.lz),P0=new T.Vector3(c0.x,c0.y,c0.z).sub(L0).multiplyScalar(C.far||1).add(L0);
 // 릴스 안전 영역(2026-12-13 사용자 "릴스영역주의"): 오른쪽 버튼 자리(x 890~1080)를 피해 화면 가운데를 x 475(안전 영역 가운데)로 옮김 = 65px 왼쪽
 G.cam.setViewOffset(innerWidth,innerHeight,65*innerWidth/1080,0,innerWidth,innerHeight);
 // 턱 내리기(2026-12-15 비키니11, 사용자 "너무 다들 고개를 들고 있음"): 모든 인물 고개를 CHIN도 숙임(+가 숙임). 컷 옵션 chin, 시험 CHIN 환경변수
 const CHS=[5,9,13],CHIN_=P=>P.o.chin!=null?P.o.chin:C.chin!=null?C.chin:CHIN0!=null?CHIN0:CHS[[...P.o.id+C.id].reduce((a,c)=>a*31+c.charCodeAt(0),3)%3];   // 사용자 "2 3 4 각각 다양하게": 인물·컷마다 5·9·13도 중 하나
 const IDLE=C.idle!=null?C.idle:LIVE,BLINK=LIVE&&C.blink!==0,yawOf=P=>P.K.root.rotation.y;
 // 탄력(2026-12-14 사용자 "작게 천천히 자연스럽게 탄력있게"): 늦게 따라와 7%쯤 넘쳤다가 돌아옴
 // 시선 대상(2026-12-15 비키니11, 사용자 "a15에서 베스·케이가 세리나 대신 픽시를 보게"): 컷 옵션 lookAt:'pixie' → 그 인물 말고는 모두(말하는 사람 포함) 그 인물을 봄
 const TGT=(P,m)=>C.lookAt&&G.P.find(q=>q.o.id===C.lookAt)?(P.o.id===C.lookAt?(m.who===P.o.id?null:m.who):C.lookAt):(m.who===P.o.id?null:m.who);
 // 반응 몸짓(2026-12-15 비키니11): 컷 옵션 react:[[인물,'nod'|'tilt'|'shrug',시각,세기]]. 시각이 'e+.1'·'e-.3' 꼴이면 대사 끝 기준
 const SEND=tracks.reduce((q,m)=>Math.max(q,m.at+m.dur),0),RE=(C.react||[]).map(([who,k,at,a])=>({who,k,a:a||1,at:typeof at==='string'?SEND+parseFloat(at.slice(1)):at}));
 const MOOD={happy:{'mouth-corner-puller':.65,'eyebrows-left-up':.2,'eyebrows-right-up':.2,'eye-left-slit':.25,'eye-right-slit':.25},
  angry:{'eyebrows-left-down':.75,'eyebrows-right-down':.75,'eye-left-slit':.35,'eye-right-slit':.35,'mouth-compression':.4,'mouth-depression':.25},
  surprise:{'eyebrows-left-up':.85,'eyebrows-right-up':.85,'eye-left-opened-up':.6,'eye-right-opened-up':.6},
  worry:{'eyebrows-left-inner-up':.85,'eyebrows-right-inner-up':.85,'eye-left-opened-up':.3,'eye-right-opened-up':.3,'mouth-depression':.35},
  think:{'eyebrows-left-up':.55,'eyebrows-right-down':.3,'eye-right-slit':.2,'mouth-pursing':.3},
  stern:{'eyebrows-left-down':.35,'eyebrows-right-down':.35,'mouth-compression':.25},
  calm:{'mouth-corner-puller':.2}};
 // 표정 후보(2026-12-15 사용자 "표정이 너무 무서움 → 좀 더 좋은 표정"): FACESET A 부드럽게 · B 활짝 웃음 · C 귀여운 삐침 · D 살짝 미소만
 const sm2=(o)=>({...o}),SM=(c,sl,bu)=>({'mouth-corner-puller':c,'eye-left-slit':sl||0,'eye-right-slit':sl||0,'eyebrows-left-up':bu||0,'eyebrows-right-up':bu||0});
 const SETS={A:{all:SM(.5,.2,.15),angry:{...SM(.3,.1,0),'eyebrows-left-down':.25,'eyebrows-right-down':.25},surprise:{...SM(.3,0,.6)}},
  B:{all:{...SM(1,.45,.3),'mouth-elevation':.3},surprise:{...SM(.7,0,.7)}},
  C:{all:SM(.6,.2,.1),angry:{'mouth-pursing':.8,'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6,'eyebrows-left-down':.2,'eyebrows-right-down':.2},stern:{'mouth-pursing':.6,'eyebrows-left-inner-up':.4,'eyebrows-right-inner-up':.4},worry:{'eyebrows-left-inner-up':.6,'eyebrows-right-inner-up':.6,'mouth-pursing':.3}},
  D:{all:SM(.45,.15,0)}};
 if(SETS[FACESET]){const Z=SETS[FACESET];for(const k in MOOD)MOOD[k]=Z[k]||Z.all}
 const FSC=1,FADD=0;
 const FACEW=(P,t,me,rx)=>{const W={},ms=P.mood||[[0,'calm']];let i=0;while(i+1<ms.length&&t>=ms[i+1][0])i++;const a=MOOD[ms[Math.max(0,i-1)][1]]||MOOD.calm,b=MOOD[ms[i][1]]||MOOD.calm,k=i===0?1:sm((t-ms[i][0])/.45);
  for(const q of new Set([...Object.keys(a),...Object.keys(b)]))W[q]=(a[q]||0)*(1-k)+(b[q]||0)*k;
  if(FSC!==1)for(const q in W)W[q]*=FSC;if(FACESET&&P.o.id==='ember'){W['eye-left-slit']=(W['eye-left-slit']||0)+.25;W['eye-right-slit']=(W['eye-right-slit']||0)+.25}if(FADD)W['mouth-corner-puller']=(W['mouth-corner-puller']||0)+FADD;
  if(me){for(const q of ['mouth-compression','mouth-pursing','mouth-depression'])if(W[q])W[q]*=.3;W['eyebrows-left-up']=(W['eyebrows-left-up']||0)+.25;W['eyebrows-right-up']=(W['eyebrows-right-up']||0)+.25}   // 말할 때 눈썹 살짝 올림, 입 다무는 값은 줄임
  if(rx.tw){W['eyebrows-left-inner-up']=(W['eyebrows-left-inner-up']||0)+.5*rx.tw;W['eyebrows-right-inner-up']=(W['eyebrows-right-inner-up']||0)+.5*rx.tw}   // 갸웃: 눈썹 안쪽 올림
  if(rx.nw)W['mouth-corner-puller']=(W['mouth-corner-puller']||0)+.25*rx.nw;   // 끄덕: 살짝 미소
  return W};
 const FACE=(P,W)=>{if(!P.fx.length)return;const key=Object.entries(W).map(([k,v])=>k+Math.round(v*40)).join();if(key===P.fk)return;P.fk=key;
  for(const E of P.fx){const a=E.A.array,b=E.b,o=new Float32Array(E.U.length*3);E.U.forEach((i,q)=>{o[3*q]=b[3*i];o[3*q+1]=b[3*i+1];o[3*q+2]=b[3*i+2]});const ix=new Map(E.U.map((i,q)=>[i,q]));
   for(const k in W){const v=W[k],D=E.mo[k];if(!v||!D)continue;for(let q=0;q<D.i.length;q++){const r=3*ix.get(D.i[q]);o[r]+=D.d[3*q]*v;o[r+1]+=D.d[3*q+1]*v;o[r+2]+=D.d[3*q+2]*v}}
   const bases=[a];if(E.name==='body'){if(P.mo&&P.mo.o0)bases.push(P.mo.o0);for(const q of P.bs||[])if(q.o0&&q.o0.length===a.length)bases.push(q.o0)}if(E.name==='lashes')for(const q of P.bs||[]){if(q.o0l&&q.o0l.length===a.length)bases.push(q.o0l);q.lb=-1}
   for(const T of bases)E.U.forEach((i,q)=>{T[3*i]=o[3*q];T[3*i+1]=o[3*q+1];T[3*i+2]=o[3*q+2]});E.A.needsUpdate=true}};
 const RX=(P,t)=>{const r={p:0,y:0,r:0,c:0,s:0,tw:0,nw:0};if(!LIVE)return r;for(const e of RE){if(e.who!==P.o.id)continue;const u=t-e.at;if(u<0)continue;
   if(e.k==='nod'){const D=1.05;if(u>D)continue;const v=u/D;r.p+=e.a*7.5*(.5-.5*Math.cos(Math.PI*4*v))*(1-.5*v);r.s+=e.a*1.5*Math.sin(Math.PI*v);r.nw=Math.max(r.nw,Math.sin(Math.PI*v))}   // 끄덕끄덕(두 번째는 작게)
   else if(e.k==='tilt'){const D=1.7;if(u>D+.5)continue;const v=SPR(u/.5)*(1-sm((u-D)/.5));r.r+=e.a*11*v;r.y+=e.a*4*v;r.p-=e.a*2*v;r.tw=Math.max(r.tw,v)}   // 갸웃(탄력 있게 기울였다 천천히 돌아옴)
   else if(e.k==='shrug'){const D=1.15;if(u>D)continue;const v=u<.28?SPR(u/.28*1.1):1-sm((u-.55)/.6);r.c+=e.a*13*v;r.p-=e.a*2.5*v;r.r+=e.a*3*v}}   // 어깨 으쓱
  return r};
 const SPR=x=>x<=0?0:x>=1.6?1:1-Math.exp(-6*x)*Math.cos(7*x),LOOK=(P,t)=>{if(!LIVE||C.look===0||C.pov)return [0,0,0];let ang=0,pit=0,wsum=0;for(const m of tracks){const wid=TGT(P,m);if(!wid)continue;const S=G.P.find(q=>q.o.id===wid);if(!S)continue;
   const w=SPR((t-m.at-.35)/.9)*(1-SPR((t-(m.at+m.dur+.5))/1.1));if(w<=0)continue;const a=P.K.root.position,b=S.K.root.position,dx=b.x-a.x,dz=b.z-a.z,ry=yawOf(P),lx=dx*Math.cos(-ry)+dz*Math.sin(-ry),lz=-dx*Math.sin(-ry)+dz*Math.cos(-ry);
   let g=Math.atan2(lx,lz)*180/Math.PI*.6;g=Math.max(-24,Math.min(24,g));ang+=g*w;wsum+=w}return [ang,0,(ang>0?-1:1)*2.2*Math.min(1,wsum)]};
 // 시선·움직임(2026-12-14 비키니10 "시선처리, 움직임 자연스럽게"): 사인파 대신 '가만히 있다가 가끔 바뀌는' 값(HN), 눈이 먼저 가고 고개가 따라감
 const RN=(i,sd)=>{const v=Math.sin(i*12.9898+sd*78.233)*43758.5453;return (v-Math.floor(v))*2-1},HN=(T,sd,L,tr)=>{const i=Math.floor(T/L),u=T-i*L;return RN(i-1,sd)+(RN(i,sd)-RN(i-1,sd))*sm(u/tr)};
 const HEADW=P=>{P.K.root.updateMatrixWorld(true);if(P.hinv)return new T.Vector3(...P.ec).applyMatrix4(new T.Matrix4().multiplyMatrices(P.K.B.head.matrixWorld,P.hinv));return P.K.B.head.getWorldPosition(new T.Vector3())};   // 상대의 두 눈 가운데
 // 눈이 볼 곳(세계 좌표) → 눈알 좌우·위아래 각도(인물 바탕 자세 공간에서)
 const GAZE=(P,wp)=>{if(!P.hinv)return [0,0];const m=new T.Matrix4().multiplyMatrices(P.K.B.head.matrixWorld,P.hinv).invert(),q=wp.clone().applyMatrix4(m),dx=q.x-P.ec[0],dy=q.y-P.ec[1],dz=q.z-P.ec[2];
  return [Math.atan2(dx,dz)*180/Math.PI,Math.atan2(dy,Math.hypot(dx,dz))*180/Math.PI]};
 const ENG=(P,t)=>{let best=null,bw=0;for(const m of tracks){const wid=TGT(P,m);if(!wid||(m.who===P.o.id&&!C.lookAt))continue;if(!G.P.find(q=>q.o.id===wid))continue;const w=sm((t-m.at-.12)/.14)*(1-sm((t-(m.at+m.dur+.35))/.2));if(w>bw){bw=w;best=m}}return [best,bw]};
 window.__frame=t=>{let speak=null;for(const m of tracks){const u=t-m.at;if(u>=0&&u<m.dur){speak=m;break}}
  for(const P of G.P){const K=P.K,W=P.W,ks=P.keys;let i=0;while(i+1<ks.length&&t>=ks[i+1].t)i++;const a=ks[Math.max(0,i-1)],b=ks[i],k=i===0?1:sm((t-b.t)/(C.ease||.5));
   W.pl=LR(a.pl,b.pl,k);W.pr=LR(a.pr,b.pr,k);const x=LA(a.x,b.x,k),ph=P.o.t||0,me=speak&&speak.who===P.o.id;
   const q2=P.ph2,TT=C.t0+t,sd=P.seed,lk=LOOK(P,t),h=x.head||[0,0,0],s=x.spine||[0,0,0],hp0=x.hip||[0,0,0],sw=IDLE*1.3*HN(TT,sd,3.9,1.5),br=IDLE*.5*Math.sin(TT*1.45+q2);
   let nod=0;if(me){let o=0,c=0;for(let j=Math.floor((t-speak.at)*60)-10;j<=Math.floor((t-speak.at)*60)-3;j++)if(j>=0&&j<speak.open.length){o+=speak.open[j];c++}nod=c?2.6*o/c:0}   // 말하는 사람: 음절 세기를 0.1초 늦게 따라 끄덕임
   const rx=RX(P,t);if(rx.c){const c0=x.cl||{};x.cl={l:[((c0.l||[])[0]||0)+rx.c,((c0.l||[])[1]||0)+rx.c*.25],r:[((c0.r||[])[0]||0)+rx.c,((c0.r||[])[1]||0)+rx.c*.25]}}
   x.head=[h[0]+Math.max(0,Math.min(CHIN_(P),Math.abs(h[2]||0)>8?5:CHIN_(P),6-(h[0]+.5*(s[0]||0))))+nod+rx.p+lk[1]+IDLE*.5*HN(TT,sd+1,2.6,.9),(h[1]||0)+rx.y+lk[0]*.75+IDLE*.7*HN(TT,sd+2,3.1,1.1),(h[2]||0)+(me?2:0)+rx.r+lk[2]+IDLE*.6*HN(TT,sd+3,3.4,1.2)-sw*.4];
   x.spine=[(s[0]||0)+br+rx.s,(s[1]||0)+lk[0]*.25,(s[2]||0)-sw*.55];x.hip=[hp0[0]||0,hp0[1]||0,(hp0[2]||0)+sw];
   if(IDLE&&!me){const e=1.4*HN(TT,sd+4,4.3,1.3);W.pl={...W.pl,e:W.pl.e+e,f:W.pl.f+.7*HN(TT,sd+5,3.7,1.2)};W.pr={...W.pr,e:W.pr.e-e*.8,f:W.pr.f+.7*HN(TT,sd+6,4.1,1.2)}}W._x=x;
   G.poseX(K,W,ph+t,null,0);K.root.position.y=P.gy-(a.lo+(b.lo-a.lo)*k)+(P.o.air||0);
   if(LIVE)FACE(P,FACEW(P,t,me,rx));
   if(P.mo){if(me){const j=Math.min(speak.open.length-1,Math.floor((t-speak.at)*60));P.mo.set(speak.open[j],speak.round[j])}else P.mo.set(0,0)}
   if(P.ey&&LIVE){K.root.updateMatrixWorld(true);const TT=C.t0+t,sd=P.seed,mic=[2.2*HN(TT,sd+7,1.7,.07),1.2*HN(TT,sd+8,2.3,.07)];let tg=null,w=0,ex=0;   // 눈: 말하는 사람은 카메라, 듣는 사람은 말하는 사람 머리(0.12초 만에 먼저 감), 아니면 앞쪽 + 가끔 작은 눈 옮김
    if((me&&!(C.lookAt&&C.lookAt!==P.o.id))||C.pov){tg=G.cam.position.clone();w=1;if(!C.pov&&Math.abs(GAZE(P,tg)[0])>30){tg=null;let bd=40;for(const Q of G.P){if(Q===P)continue;const e=HEADW(Q),g=GAZE(P,e);if(Math.abs(g[0])<bd){bd=Math.abs(g[0]);tg=e}}}}   // 카메라가 얼굴 앞 30도 밖이면(옆에서 찍은 컷) 곁눈질 대신 앞에 있는 인물을 봄   // pov: 카메라가 어떤 인물의 눈인 컷 → 모두 그 인물(카메라)을 봄
    else{const [m,bw]=ENG(P,t);if(m){tg=HEADW(G.P.find(q=>q.o.id===TGT(P,m)));w=bw;const d=t-m.at-.12;if(d>=0&&d<.16)ex=d<.06?sm(d/.06):1-sm((d-.06)/.1)}}   // 시선을 크게 옮길 때 한 번 깜빡
    let gy=mic[0],gp=mic[1]-2;if(tg){const g=GAZE(P,tg);gy=gy*(1-w)+Math.max(-24,Math.min(24,g[0]))*w+mic[0]*.3*w;gp=gp*(1-w)+Math.max(-12,Math.min(10,g[1]))*w}P.ey.set(gy,gp);P.ex=ex}
   if(P.bl)P.bl.set(LIVE===2?1:BLINK?Math.max(Blink.at(C.t0+t,P.seed),P.ex||0):0)}   // 입 다음에(입이 눈가 점을 되돌림). LIVE=2: 눈 감은 채(점검용)
  for(const {f,ms} of fxo){if(f.k==='spark'){const h=hp(f.who),on=t>=f.t0&&t<f.t1;ms.forEach((m,i)=>{const u=((t*1.6+m.userData.ph)%1);m.position.set(h.x+Math.cos(m.userData.a)*u*2.2,h.y+u*2.6,h.z+Math.sin(m.userData.a)*u*2.2+1);m.material.opacity=on?(1-u):0;m.scale.setScalar(1-u*.6)})}
   if(f.k==='puff'){const h=hp(f.who),u=t-f.t;ms.forEach(m=>{const v=m.userData.v;m.position.set(h.x+Math.cos(m.userData.a)*u*2.4*v,h.y+.5+u*3*v,h.z+1+Math.sin(m.userData.a)*u*1.5);m.scale.setScalar(.6+u*1.8);m.material.opacity=u<0?0:Math.max(0,.75-u*.55)})}
   if(f.k==='steam'){const H=f.who?(()=>{const P=G.P.find(q=>q.o.id===f.who);P.K.root.updateMatrixWorld(true);return P.K.B.head.getWorldPosition(new T.Vector3())})():null;ms.forEach(m=>{const d=m.userData,per=2.2+d.v,u=t<f.t0?-1:((t-f.t0+d.ph*per)%per)/per;
    if(H)m.position.set(H.x+Math.cos(d.a)*(.6+u*1.2),H.y+.8+u*3.2,H.z+Math.sin(d.a)*(.6+u*1.2));else m.position.set(d.x+Math.cos(d.a)*u*1.5,-1+u*7,d.z+Math.sin(d.a)*u*1.5);m.scale.setScalar(.6+u*1.4);m.material.opacity=u<0?0:.5*Math.sin(Math.PI*u)})}
   if(f.k==='splash'){ms.forEach(m=>{const d=m.userData,per=.9+d.v*.5,u=t<f.t0?-1:((t-f.t0+d.ph*per)%per)/per;m.position.set(d.x+Math.cos(d.a)*u*3,-1.2+Math.max(0,u*(1-u))*4*(3+d.v*4),d.z+Math.sin(d.a)*u*2);m.material.opacity=u<0?0:.9*(1-u*u)})}}
  for(const {f,d} of phones)if(f.vis)d.style.opacity=t>=f.vis[0]&&t<f.vis[1]?1:0;   // vis:[보이기 시작, 끝]
  for(const {f,d,bars,nums} of phones){const u=sm(((t-(f.t0||0))/Math.max(.01,(f.t1||1)-(f.t0||0))));const mx=Math.max(...f.rows.map(r=>r[3]),1);
   f.rows.forEach((r,i)=>{const v=Math.round(r[2]+(r[3]-r[2])*u);nums[i].textContent=v.toLocaleString('en-US');bars[i].style.width=(100*v/mx)+'%'})}
  for(const {f,d} of cards)d.style.opacity=t>=f.t0&&t<f.t1?1:0;
  const sh=speak||tracks.find(m=>t>=m.at-.15&&t<m.at+m.dur+.35);bub.style.opacity=sh?1:0;
  if(sh&&bub.dataset.c!==sh.c){bub.dataset.c=sh.c;const en=sh.hi?sh.en.replace(sh.hi,`<b style="color:${HI[sh.who]}">${sh.hi}</b>`):sh.en;bub.innerHTML=`<div class="e">${en}</div><div class="k">${sh.ko}</div>`}
  const pu=sm(t/C.dur)*C.push,cp=P0.clone().lerp(L0,pu);G.cam.position.copy(cp);G.cam.fov=c0.fov;G.cam.aspect=innerWidth/innerHeight;G.cam.updateProjectionMatrix();G.cam.lookAt(L0);
  G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const fr=path.join(SP,'f');fs.mkdirSync(fr);if(SHOTS)fs.mkdirSync(OUT,{recursive:true});let fi=0;const shots=[];
 for(const C of CUTS){const N=Math.round(C.dur*FPS);if(ONLY&&!ONLY.includes(C.id)){fi+=N;continue}
  const people=[],specs=[],moods=[];for(const [id,p0,x,z,yaw,o,ks] of C.people){const s0=pp(id,p0,x,z,yaw,o);if(o.chin!=null)s0.chin=o.chin;if(o.nowand)s0.w={fin:7,fins:null,wand:null};people.push(s0);moods.push([[0,MOODOF(p0)],...(ks||[]).map(([t,pn])=>[t,MOODOF(pn)])]);specs.push([[0,s0],...(ks||[]).map(([t,pn,ko])=>[t,pp(id,pn,x,z,yaw,ko?{...o,...ko}:o)])])}
  const sc={stage:'pool',seat:C.seat,props:C.props,cam:C.cam,swim:1,title:'',nofloor:true,people:people.map(o=>({w:{fin:7,fins:null},...o,ik:o.ik||{}}))};
  const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',C.id,e.message));p.on('console',m=>{if(/mouth|ERR/.test(m.text()))console.log(C.id,m.text())});
  await p.addInitScript(s=>{window.__scene=s},sc);await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);
  await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});const tt=await p.title();if(tt!=='ok'){console.log(C.id,tt);await p.close();continue}
  await p.evaluate(`(${BUILD.toString()})({sc:window.__scene,T:THREE,G:window.__GP})`);await p.addScriptTag({url:'/tools/characters/mouth.js'});await p.addScriptTag({url:'/tools/characters/blink.js'});
  const mouth=C.say.map(([c,at])=>({c,at,who:LINES[c].who,en:LINES[c].en,ko:LINES[c].ko,hi:LINES[c].hi,dur:VO[c].dur,pcm:VO[c].pcm}));
  await p.evaluate(`(${SETUP.toString()})(${JSON.stringify({C,specs,moods,mouth,NAME,COL,HI,FACESET:process.env.FACESET||'A',CHIN0:process.env.CHIN?+process.env.CHIN:null,LIVE:process.env.LIVE==='0'?0:process.env.LIVE==='2'?2:1})})`);await p.evaluate(()=>Promise.all([document.fonts.load('28px Lil'),document.fonts.load('18px BHS','가나다')]));
  if(SHOTS){const m=mouth[mouth.length-1],t=C.shot!=null?C.shot:m?Math.min(C.dur-.1,m.at+m.dur*.55):C.dur*.6;await p.evaluate(t=>__frame(t),t);const f=path.join(OUT,C.id+'.png');await p.screenshot({path:f});shots.push(f);console.log(C.id,'shot',t.toFixed(2));
   for(const f of (C.fx||[]).filter(f=>f.k==='card')){await p.evaluate(t=>__frame(t),(f.t0+f.t1)/2);const g=path.join(OUT,C.id+'_card.png');await p.screenshot({path:g});shots.splice(shots.length-1,0,g)}}
  else{for(let i=0;i<N;i++){await p.evaluate(t=>__frame(t),i/FPS);await p.screenshot({path:path.join(fr,String(fi+i).padStart(5,'0')+'.png'),type:'png'})}console.log(C.id,'frames',N)}
  fi+=N;await p.close()}
 await b.close();
 if(SHOTS){execFileSync('python3',['-c',`
import sys
from PIL import Image,ImageDraw,ImageFont
fs=sys.argv[2:];W,H=360,640;cols=4;rows=(len(fs)+cols-1)//cols;S=Image.new('RGB',(cols*W+(cols+1)*16,rows*(H+44)+16),(24,24,30));d=ImageDraw.Draw(S);F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',26)
for i,f in enumerate(fs):
  x=16+(i%cols)*(W+16);y=16+(i//cols)*(H+44);S.paste(Image.open(f).convert('RGB').resize((W,H)),(x,y+36));d.text((x,y),'컷 %d'%(i+1),fill=(255,255,255),font=F)
S.save(sys.argv[1],quality=90)`,path.join(OUT,'_sheet.jpg'),...shots]);fs.rmSync(SP,{recursive:true,force:true});console.log('saved',path.join(OUT,'_sheet.jpg'));return}
 const vo=[];let o2=0;for(const C of CUTS){if(ONLY&&!ONLY.includes(C.id))continue;for(const [c,at] of C.say)vo.push([(ONLY?o2:C.t0)+at,VO[c].w]);o2+=C.dur}   // ONLY: 고른 컷만 이어 붙인 길이에 소리를 맞춤
 const a=path.join(SP,'a.wav'),vj=path.join(SP,'vo.json');fs.writeFileSync(vj,JSON.stringify(vo));execFileSync('python3',[path.join(__dirname,'group_video_sound.py'),a,String(ONLY?o2:DUR),vj],{env:{...process.env,CALM:'1'}});
 const inp=ONLY?['-pattern_type','glob','-i',path.join(fr,'*.png')]:['-i',path.join(fr,'%05d.png')];
 execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',String(FPS),...inp,'-i',a,'-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',path.resolve(OUT)]);
 fs.rmSync(SP,{recursive:true,force:true});console.log('saved',OUT)})();
