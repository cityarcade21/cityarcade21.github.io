// 릴스 3 "지금 내 가슴 본 거야?"(2026-12-13 사용자 요청). 서로 눈을 보며 시작 → 볼래? 코트를 실제로 벌림(K 등에 가림, coat_open.js) → 오마이갓 →
//   세리나가 "너도 보여줘" 하며 달려들고 K가 "싫어" 하며 가슴을 가리고 끝.
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/reel_serena_kay3.js <저장.mp4> <목소리폴더> [fps 30]
// 목소리(kokoro-onnx): ember1 "Were you just looking at my boobs? My boobs aren't small." af_sarah 1.0 · kay1 "I didn't look. What are you talking about?" af_bella 1.05
//   · ember2 "Wanna see?" af_sarah 1.0 · kay2 "Oh my God! Don't! Put it back on, quick!" af_bella 1.1 · ember3 "Your turn! Show me yours!" af_sarah 1.1 · kay3 "No way!" af_bella 1.1 · kay4 "I'm gonna go fix my makeup real quick." af_bella 1.05
// ONLY=초,초 SEC=1 이면 그 장면만 png(미리보기). FORCE=컷이름 이면 그 카메라로만.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const [,,OUT='reel_serena_kay2.mp4',VD='.',FPS='30']=process.argv,PORT=process.env.PORT||8802,fps=+FPS;
const SP=fs.mkdtempSync(path.join(os.tmpdir(),'rsk3-'));
// 대사 차례(앞 대사 끝 + 쉼). 호흡을 길게(사용자 요청)
const SLOW=1.5;   // 호흡 1.5배 느리게(2026-12-13 사용자)
const ORDER=[['ember1','ember',1.2],['kay1','kay',.9],['ember2','ember',1.3],['kay2','kay',.95],['ember3','ember',1.05],['kay3','kay',.2],['kay4','kay',.45]],vo=[],L={},PCM={};let t=0;
for(const [k,id,gap] of ORDER){const w=path.join(SP,k+'.wav');execFileSync('ffmpeg',['-loglevel','error','-y','-i',path.join(VD,k+'.wav'),'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','2',w]);
 const d=+execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',w]).toString();
 if(k==='kay2')t+=.65*SLOW;   // 코트 벌린 뒤 K가 얼어붙는 틈
 const s=t+gap*SLOW;vo.push([s,w]);L[k]={id,s,e:s+d};t=s+d;
 const pcm=execFileSync('ffmpeg',['-v','error','-i',w,'-ac','1','-ar','16000','-f','f32le','-'],{maxBuffer:1<<26});PCM[k]=Array.from(new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2));console.log(k,s.toFixed(2),'~',(s+d).toFixed(2))}
const CHK=require('./reel_checks.js'),VOICE=process.env.ONLY?{ok:false,lines:[]}:CHK.voice(path.join(__dirname,'../voice/reel3_lines.py'),VD);   // 목소리 자동 검사(틀리면 멈춤, 2026-12-15 재발 방지)
const COAT=L.ember2.e+.45*SLOW,CLOSE=L.kay2.e+.45*SLOW,LUNGE=L.ember3.s-.15,TURN=L.kay4.e-.15,WALK=TURN+.55,END=+(L.kay4.e+(+process.env.TAIL||5.8)).toFixed(2),ENDC=process.env.NOEND?0:2.6,DUR=+(process.env.DUR||(END+ENDC).toFixed(2));   // 끝 화면(ENDC초, 2026-12-13 사용자 선택 D "Meet them in the city."). NOEND=1이면 뺌
const SUB=[['ember1','SERENA',"Were you just looking at <em>my boobs?</em><br>My boobs aren't small.",'방금 내 가슴 본 거야? 내 가슴 작지 않거든.'],['kay1','K',"<em>I didn't look.</em><br>What are you talking about?",'안 봤어. 무슨 소리야?'],['ember2','SERENA','Wanna <em>see?</em>','볼래?'],['kay2','K',"<em>Oh my God!</em> Don't!<br>Put it back on, quick!",'세상에! 하지 마! 빨리 다시 입어!'],['ember3','SERENA','<em>Your turn!</em> Show me yours!','이제 네 차례! 너도 보여줘!'],['kay3','K','<em>No way!</em>','절대 싫어!'],['kay4','K',"I'm gonna go fix<br>my <em>makeup</em> real quick.",'잠깐 화장 좀 고치고 올게.']].map(([k,n,s,ko],i,A)=>[L[k].s-.1,Math.min(L[k].e+.6,i+1<A.length?L[A[i+1][0]].s-.12:1e9),n,s,ko]);   // 한글 자막: 영어 밑 작은 글씨(2026-12-13 사용자). 글꼴 fonts/NotoSansKR800_reel3.ttf는 이 대사 글자만 담음(대사 바꾸면 다시 받기)
// 동작: h=[숙임,돌림,기울임], sp=허리[숙임,돌림,기울임], arms 목표(이름 또는 {n,d})
// 서로 눈을 보며 시작(고개 바로). 코트를 벌릴 때도 둘이 서로 눈을 봄(2026-12-13 사용자). 코트는 GRIP(깃 끝을 잡은 자리, 코트를 다 연 상태에서 계산). mv=[x,z] 자리 옮김
const X=[{n:'chest',d:[-1.3,.2,.5]},{n:'chest',d:[1.3,.2,.5]}];   // K 팔 엇갈려 가슴 가리기
const EV={
 ember:[{t:L.ember1.s-.15,h:[0,0,2],arms:{l:'hip'},d:.4},{t:L.ember1.e+.3,h:[0,0,0],d:.6},{t:L.ember2.s-.2,h:[-2,0,8],d:.4},
   {t:COAT-.1,h:[0,0,2],sp:[-3,0,0],arms:{l:'GRIP',r:'GRIP'},d:.6},{t:CLOSE,h:[0,0,0],sp:[0,0,0],arms:{l:null,r:null},d:.6},
   {t:LUNGE,h:[4,0,-6],sp:[12,0,0],arms:{l:'fwd',r:'fwd'},mv:[1.2,2.6],d:.45},
   {t:L.kay3.e+.25,h:[2,0,3],sp:[0,0,0],arms:{l:null,r:null},mv:[.9,2.1],d:.9},{t:L.kay4.e+1.3,h:[5,0,14],sp:[2,0,0],d:1.6}],   // K가 돌아서 가면 애틋하게 바라봄(고개 기울임, 2026-12-13 사용자)
 kay:[{t:L.ember1.e+.25,h:[0,0,-6],d:.5},{t:L.kay1.s,h:[0,0,4],d:.4},{t:L.kay1.e+.3,h:[0,0,0],d:.6},
   {t:COAT+.15,h:[-3,0,0],sp:[-5,0,0],arms:{l:'fwd',r:'fwd'},d:.3},{t:CLOSE+.1,h:[0,0,0],sp:[0,0,0],arms:{l:null,r:null},d:.7},
   {t:LUNGE+.25,h:[-6,0,6],sp:[-10,0,0],arms:{l:{n:'chest',d:[-.5,1.3,.6]},r:{n:'chest',d:[.5,1.3,.6]}},mv:[.4,1.4],d:.35},{t:TURN,h:[2,0,0],sp:[0,0,0],arms:{l:null,r:null},d:.5}]};   // 싫다고 한 뒤 돌아서 걸어감(돌기·걷기는 __frame에서)
const track={};for(const id in EV){let arms={},h=[0,0,0],sp=[0,0,0],mv=[0,0];const T0=[{t:0,arms:{},h,sp,mv,d:.3}];
 for(const e of EV[id]){arms={...arms,...(e.arms||{})};for(const k in arms)if(arms[k]==null)delete arms[k];h=e.h||h;sp=e.sp||sp;mv=e.mv||mv;T0.push({t:e.t,arms:{...arms},h,sp,mv,d:e.d||.35})}track[id]=T0}
const people=[{id:'kay',x:1.6,z:5.2,yaw:180,t:0,w:{fin:7,fins:null}},{id:'ember',x:0,z:0,yaw:0,t:.9,w:{fin:7,fins:null}}];
// 컷: A=K 등 너머 세리나 정면, A2=K 등 바로 뒤(K 몸이 세리나 가슴을 가림), Kc=K 얼굴 단독, S=옆모습 둘, Sw=옆 넓게, Ec=세리나 얼굴 단독, Ec2=더 가까이, B=세리나 등 너머 K 정면, H=위에서 비스듬히
const CUTS=[[0,'S'],[L.ember1.s+.2,'PKw'],[L.ember1.e+.2,'Ku'],[L.kay1.e+.3,'S'],[L.ember2.s-.2,'PKw'],[COAT-.15,'A2'],[L.kay2.s-.1,'F'],[CLOSE+.75,'PKl'],[L.kay3.s-.1,'Ke'],[TURN-.05,'Bk'],[WALK+(+process.env.EWT||2.3),'Ew']];
const scene={people,title:'',rise:0,nofloor:1,cam:{z:40,y:13,ly:10,fov:34}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});console.log(await p.title());
 await p.addScriptTag({url:`http://127.0.0.1:${PORT}/tools/characters/mouth.js`});await p.addScriptTag({url:`http://127.0.0.1:${PORT}/tools/characters/coat_open.js`});await p.addScriptTag({url:`http://127.0.0.1:${PORT}/tools/characters/face.js`});
 await p.evaluate(`(${require('./reel_room3d.js').toString()})(${JSON.stringify(process.env.DOOR||'A')})`);
 await p.addStyleTag({content:`html,body{background:#1a1416!important}#t{display:none}
  @font-face{font-family:'Lilita One';src:url(/tools/characters/fonts/LilitaOne.woff2)}@font-face{font-family:'KR';src:url(/tools/characters/fonts/NotoSansKR800_reel3.ttf)}
  .sub.low{bottom:150px}   /* Wanna see 장면은 가슴 아래(허리띠)로 내림 */
  .sub .ko{font:800 18px/1.25 'KR',sans-serif;margin-top:3px;-webkit-text-stroke:4px #000;paint-order:stroke fill;text-shadow:0 2px 0 #000;letter-spacing:0}
  .sub{position:absolute;left:30px;right:95px;bottom:260px;text-align:center;color:#fff;opacity:0;z-index:5}   /* 자막 아래 1/4(C안, 2026-12-13 사용자 선택. 릴스 아래 안전 영역 x60~890 → 오른쪽 95). 얼굴·가슴을 가리지 않게 가까운 장면 카메라 조정. 자막 D안(2026-12-13 사용자 선택): Lilita One 36 이하(한 줄이 폭에 맞게 줄임), 검정 테두리, 말한 사람 색 강조어 */
  .sub span{display:inline-block;white-space:nowrap;font:36px/1.12 'Lilita One',sans-serif;letter-spacing:.5px;-webkit-text-stroke:6px #000;paint-order:stroke fill;text-shadow:0 4px 0 #000}.sub em{font-style:normal}.sub.e em{color:#ff7a5a}.sub.k em{color:#ffcf6a}
  .sub b{display:block;font-size:15px;letter-spacing:4px;color:#ffcf6a;margin-bottom:4px}.sub.e b{color:#ff6a4a}
  #end{position:absolute;inset:0;z-index:8;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;background:rgba(10,6,12,.72);backdrop-filter:blur(6px)}
  #end .t{font:96px/.95 'Lilita One';letter-spacing:2px;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:0 7px 0 #000}#end .t1{color:#ffcf6a}#end .t2{color:#ff7a5a}
  #end .pr{margin:34px 30px 0;font:30px/1.2 'Lilita One';-webkit-text-stroke:6px #000;paint-order:stroke fill;text-shadow:0 4px 0 #000}
  #end .dm{margin-top:30px;font:800 26px 'Poppins',sans-serif;background:#fff;color:#111;padding:8px 22px;border-radius:40px}
  @font-face{font-family:'Poppins';font-weight:800;src:url(/tools/characters/fonts/Poppins800.woff2)}
  #vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%);z-index:2;pointer-events:none}`});
 await p.evaluate(SUB=>{document.body.insertAdjacentHTML('beforeend','<div id="vg"></div><div id="end"><div class="t t1">CITY</div><div class="t t2">ARCADE</div><div class="pr">Meet them in the city.</div><div class="dm">cityarcade21.com</div></div>'+SUB.map((s,i)=>`<div class="sub ${s[2]==='K'?'k':'e'}${[0,2,4].includes(i)?' low':''}" id="s${i}"><span>${s[3]}</span><div class="ko">${s[4]}</div></div>`).join(''))},SUB);if(process.env.SUBCSS)await p.addStyleTag({content:process.env.SUBCSS});await p.evaluate(async()=>{await document.fonts.load("36px 'Lilita One'");await document.fonts.load("800 17px KR",'볼래');await document.fonts.load("800 26px Poppins");await document.fonts.ready;for(const e of document.querySelectorAll('.sub span')){let f=36;while(e.getBoundingClientRect().width>e.parentElement.clientWidth-12&&f>16){f-=.5;e.style.fontSize=f+'px'}}});   // 자막 자리 시험
 await require('./reel_safe.js')(p,'.sub');   // 자막 안전 영역 자동 검사(벗어나면 멈춤, 2026-12-15 재발 방지)
 await p.evaluate(v=>Object.assign(window,v),{E2F:process.env.E2F,E2D:process.env.E2D,UD:process.env.UD,WCY:process.env.WCY,WV:process.env.WV,TDIR:process.env.TDIR,DOPEN:process.env.DOPEN,WSP:process.env.WSP,FX:process.env.FX,FS:process.env.FS,PKW:process.env.PKW,EW:process.env.EW,UF:process.env.UF,EUF:process.env.EUF,EUM:process.env.EUM,E2M:process.env.E2M,EUD:process.env.EUD,KEY:process.env.KEY,FXONLY:process.env.FXONLY});
 // 입 모양: 대사마다 목소리 → 초당 60칸
 await p.evaluate(({PCM,L})=>{const G=__GP,GF=100,FIST=[90,95,100,105];for(const P of G.P){const id=P.o.id,bn=P.K.M.meshes.find(m=>m.name==='body').pos.length;let body=null;P.K.root.traverse(o=>{if(o.isSkinnedMesh&&!body&&o.geometry.attributes.position.count===bn)body=o});
   P.mo=body?Mouth.setup(P.K.M,body.geometry,P.K.B.head,{id,srgb:1}):null;
   {const gs={};for(const nm of ['body','brows','lashes']){const c=P.K.M.meshes.find(m=>m.name===nm);if(c)P.K.root.traverse(o=>{if(o.isSkinnedMesh&&!gs[nm]&&o.geometry.attributes.position.count===c.pos.length)gs[nm]=o.geometry})}P.fc=Face.setup(P.K.M,gs,{skip:P.mo,only:window.FXONLY?window.FXONLY.split(','):null})}/* 눈썹·눈 표정(face.js) */P.clips=[];for(const k in L)if(L[k].id===id)P.clips.push({s:L[k].s,tr:Mouth.track(Mouth.feats(new Float32Array(PCM[k]),16000,60),60,.8)})}},{PCM,L});
 await p.evaluate(([x,y,f,h,e])=>{if(x!=null)window.AX=+x;if(y!=null)window.AY=+y;window.FORCE=f||null;window.__END=e;window.HIDE=h||null},[process.env.AX,process.env.AY,process.env.FORCE,process.env.HIDE,ENDC?END:null]);
 // 카메라 자리: 머리·가슴 위치 기준
 await p.evaluate(()=>{const G=__GP,T=G.T;G.sc.updateMatrixWorld(true);const bp=(id,b,dy=0)=>{const P=G.P.find(q=>q.o.id===id),v=new T.Vector3();P.K.B[b].getWorldPosition(v);return [v.x,v.y+dy,v.z]};
  const K=bp('kay','head',.6),E=bp('ember','head',.6),Kc=bp('kay','spine_03'),Ec=bp('ember','spine_03'),a=(v,d)=>v.map((x,i)=>x+d[i]),m=K.map((x,i)=>(x+E[i])/2);
  const dir=Kc.map((x,i)=>x-Ec[i]),n=Math.hypot(...dir),u=dir.map(x=>x/n),A2=a(Kc,[u[0]*15-u[2]*(window.AX??-6.4),u[1]*15+(window.AY??3),u[2]*15+u[0]*(window.AX??-6.4)]);   // 세리나 가슴 → K 등 → 카메라가 한 줄
  window.SH={F:{pos:[Ec[0]-u[0]*26-u[2]*9,9.5,Ec[2]-u[2]*26+u[0]*9],look:[(Ec[0]+Kc[0])/2,8,(Ec[2]+Kc[2])/2],fov:40,dr:[0,0,0]},   // K "Oh my God" 때 세리나 뒷모습까지 둘 다 전신 풀샷
   A:{pos:a(K,[-4.6,1.2,14]),look:a(E,[.6,-3.4,0]),fov:30,dr:[.5,0,-1.2]},A2:{pos:A2,look:a(E,[0,-2.6,0]),fov:32,dr:[0,.2,-.8]},
   Kc:{pos:a(K,[-6,-2.6,-6.6]),look:a(K,[0,-1.3,0]),fov:24,dr:[.2,0,.5]},S:{pos:a(m,[24,-2,0]),look:a(m,[0,-3,0]),fov:30,dr:[-1.2,0,0]},Sw:{pos:a(m,[-28,2,3]),look:a(m,[0,-5,0]),fov:36,dr:[1.5,0,0]},
   Ec:{pos:a(E,[-5.2,.4,9.5]),look:a(E,[0,-1.3,0]),fov:24,dr:[.2,0,-.6]},Ec2:{pos:a(E,[-3.8,.2,7.6]),look:a(E,[0,-.9,0]),fov:22,dr:[.1,0,-.4]},
   B:{pos:a(E,[8,1.2,-12]),look:a(K,[0,-3.4,0]),fov:34,dr:[.4,0,.8]},H:{pos:a(m,[14,14,22]),look:a(m,[0,-6,0]),fov:34,dr:[-2,-1,-2]},
   Se:{pos:a(m,[-24,1,6]),look:a(m,[.8,-5,2.2]),fov:38,dr:[1.2,0,0]},Ke:{pos:a(K,[12,0,-8]),look:a(K,[.2,+(window.KEY||-3.6),1.4]),fov:32,dr:[.3,0,.3]}}
  // 코트 장면 후보 각도(FORCE=V0..V9로 한 각도만 찍기, 2026-12-13 사용자 "그 신이 핵심이라 스샷 10장"). 모두 세리나 가슴은 K 몸에 가림
  const V=(d,ax,ay,fov,ly=-2.6,lk=E)=>({pos:a(Kc,[u[0]*d-u[2]*ax,u[1]*d+ay,u[2]*d+u[0]*ax]),look:a(lk,[0,ly,0]),fov,dr:[0,0,0]});
  Object.assign(SH,{V0:V(15,-4.2,3,32),V1:V(15,4.6,3,32),V2:V(13,-4.4,-3.5,34,-1.2),V3:V(15,-3.6,8,32,-3.4),V4:V(9,-2.6,2.6,22,-1.4),
   V5:V(26,-5.5,4,34,-6),V6:SH.Kc,V7:SH.B,V8:{pos:a(E,[-2.5,9,-9]),look:a(K,[0,-4,0]),fov:36,dr:[0,0,0]},V9:V(7.5,-3.2,2.2,18,-.9)})});
 // 팔 자세 미리 풀기
 await p.evaluate(track=>{const G=__GP,GF=100,FIST=[90,95,100,105];for(const P of G.P){const id=P.o.id,K=P.K,W=P.W,R={};const rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;
   for(const s of ['l','r'])R[s]=W['p'+s]?{...W['p'+s]}:{r:W.arm,f:W.fwd,e:W.el,t:0};
   const C={},sv=(s,g)=>{const k=s+JSON.stringify(g);if(g==='GRIP')return 'GRIP';if(!C[k]){G.solveArm(K,W,s,g,P.o.t,null,0);C[k]={...W['p'+s]};W['p'+s]={...R[s]}}return C[k]};
   // 깃 끝을 실제로 잡는 팔 자세·자락 당김을 코트 열림 0~1 다섯 칸으로 미리 계산(2026-12-13 사용자 "자락을 손으로 못 잡고 있음")
   if(id==='ember'){const f0=W.fin,x0=W._x;W.fin=GF;W._x={hand:{l:FIST,r:FIST}};P.GT=[0,.25,.5,.75,1].map(c=>{P.coat&&(P.coat.pull={});const o={};for(const s of ['l','r'])o[s]=CoatOpen.hold(G,P,s,c);return o});W.fin=f0;W._x=x0;CoatOpen.set(P,0);for(const s of ['l','r'])W['p'+s]={...R[s]}}
   for(const e of track[id])for(const s in e.arms)e[s+'P']=sv(s,e.arms[s]);
   K.root.position.copy(rp);K.root.rotation.y=ry;P.R=R;P.TR=track[id]}},track);
 await p.evaluate(({DUR,SUB,CUTS,COAT,CLOSE,TURN,WALK})=>{const G=__GP,FIST=[90,95,100,105],sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),Lr=(a,b,k)=>({r:a.r+(b.r-a.r)*k,f:a.f+(b.f-a.f)*k,e:a.e+(b.e-a.e)*k,t:a.t+(b.t-a.t)*k}),S=Math.sin;
  const gp=(P,s,c)=>{const T=P.GT,x=c*4,i=Math.min(3,Math.floor(x)),u=x-i,a=T[i][s],b=T[i+1][s];return {...Lr(a,b,u),pull:a.pull&&b.pull?{bi:a.pull.bi,d:a.pull.d.map((v,j)=>v+(b.pull.d[j]-v)*u)}:null}};
  // 서로 눈 바라보기: 상대 머리 쪽으로 고개 돌림·숙임을 매 프레임 계산(2026-12-13 사용자 "시선처리 서로를 바라보기"). 머리 높이 15.45, 앞=+Z, 숙임+ 아래, 돌림+ 왼쪽(+X)
  const aim=(P,ty=0)=>{const Q=G.P.find(q=>q!==P),r=P.K.root,o=Q.K.root,ry=r.rotation.y,dx=o.position.x-r.position.x,dz=o.position.z-r.position.z,lx=dx*Math.cos(ry)-dz*Math.sin(ry),lz=dx*Math.sin(ry)+dz*Math.cos(ry),d=Math.hypot(lx,lz);
   return [-Math.atan2(o.position.y-r.position.y+ty,d)*180/Math.PI,Math.atan2(lx,lz)*180/Math.PI]};
  // 움직이는 카메라(2026-12-13 사용자 "세리나 눈 이상함, K는 어딜 보는지"): 얼굴 컷은 상대 어깨 너머 시선 줄 위에서 찍어 눈이 상대를 보는 게 보이게.
  // PK/PK2 = K 눈으로 본 모습(넓게/얼굴 가까이), PE/PE2 = 세리나 눈으로 본 모습. FORCE=PK 처럼 쓴다
  const T=G.T,Pid=id=>G.P.find(q=>q.o.id===id),eye=(id,fw=.55)=>{const B=Pid(id).K.B.head,v=new T.Vector3(),q=new T.Quaternion();B.getWorldPosition(v);B.getWorldQuaternion(q);return v.add(new T.Vector3(0,0,1).applyQuaternion(q).multiplyScalar(fw)).add(new T.Vector3(0,.45,0))};
  const ov=(fr,to,fov,sd=1,dn=.9)=>{const A=eye(fr,0),B=eye(to),d=A.clone().sub(B).setY(0).normalize(),s=new T.Vector3(-d.z,0,d.x);return {pos:A.add(d.multiplyScalar(-.9)).add(s.multiplyScalar(sd*.6)).add(new T.Vector3(0,.1,0)).toArray(),look:B.sub(new T.Vector3(0,dn,0)).toArray(),fov,dr:[0,0,0]}};
  const pov=(fr,to,fov,dn,bk=0)=>{const A=eye(fr,.75),B=eye(to);if(bk){const d=B.clone().sub(A).setY(0),n=d.length();d.normalize();A.add(d.multiplyScalar(bk.D?n-bk.D:bk))}B.y-=dn;return {pos:A.toArray(),look:B.toArray(),fov,dr:[0,0,0],near:.05}};
  Object.assign(window.SH,{Ec:()=>ov('kay','ember',42),Ec2:()=>mid(...(window.E2M||'12,9,24,2.5,2.5').split(',').map(Number)),Kc:()=>ov('ember','kay',42,-1),PK:()=>pov('kay','ember',50,1.5,{D:8.4}),PKl:()=>pov('kay','ember',42,2.2,-4.6),PKw:()=>{const v=(window.PKW||'42,2.2,10').split(',').map(Number);return pov('kay','ember',v[0],v[1],v[2]?{D:v[2]}:0)},PK2:()=>pov('kay','ember',36,.4),PE:()=>pov('ember','kay',55,1.6),PE2:()=>pov('ember','kay',36,.4)});
  // 상체샷(가슴까지): 상대 어깨 위 비스듬히 뒤에서(2026-12-13 사용자 "얼굴샷이 너무 많아 상체샷 추가")
  const up=(fr,to,fov,sd=1,dn=1.9)=>{const A=eye(fr,0),B=eye(to),d=A.clone().sub(B).setY(0).normalize(),s=new T.Vector3(-d.z,0,d.x);return {pos:A.add(d.multiplyScalar(1.6)).add(s.multiplyScalar(sd*2.1)).add(new T.Vector3(0,.5,0)).toArray(),look:B.sub(new T.Vector3(0,dn,0)).toArray(),fov,dr:[0,0,0]}};
  // 정면 보통 화각(2026-12-13 사용자 "왜 위에서 아래로 광각으로?"): 세리나 앞 멀리·가슴 높이에서 찍어 얼굴~가슴골이 자막 위에 오게. K에 가리지 않게 옆으로 비킴
  const mid=(D,sd,fov,cy,ly)=>{const A=eye('ember',0),B=eye('kay',0),d=B.clone().sub(A).setY(0).normalize(),s=new T.Vector3(-d.z,0,d.x);return {pos:A.clone().add(d.multiplyScalar(D)).add(s.multiplyScalar(sd)).add(new T.Vector3(0,-cy,0)).toArray(),look:A.clone().add(new T.Vector3(0,-ly,0)).toArray(),fov,dr:[0,0,0]}};
  window.MID=mid;
  Object.assign(window.SH,{Eu:()=>mid(...(window.EUM||'16,10,30,2.5,3').split(',').map(Number)),Ku:()=>up('ember','kay',+(window.UF||30),-1,+(window.UD||1.25))});
  // 끝: Bk=세리나 등 너머로 K가 돌아서 걸어가는 모습, Ew=멀어지는 K를 바라보는 세리나 얼굴(2026-12-13 사용자 "애틋한 눈빛으로 지켜보며 엔딩")
  const hp=id=>{const v=new T.Vector3();Pid(id).K.B.head.getWorldPosition(v);return v},rp=id=>Pid(id).K.root.position;
  Object.assign(window.SH,{Bk:()=>{const e=window.BKE||(window.BKE=hp('ember').clone()),k=rp('kay'),y0=Pid('kay').y0??k.y;return {pos:[e.x-4.6,e.y+1.6,e.z-13],look:[k.x,y0+6,k.z],fov:50,dr:[0,0,0]}},
   Ew:()=>{const e=hp('ember'),W=(window.EW||'.8,-.6,10,-.6,26').split(',').map(Number);return {pos:[e.x+W[0],e.y+W[1],e.z+W[2]],look:[e.x,e.y+W[3],e.z],fov:W[4],dr:[.3,0,-2]}}});
  const CAM=n=>{const S=window.SH[n];return typeof S==='function'?S():S};
  window.__frame=t=>{for(const P of G.P){const W=P.W,o=P.o,ph=o.t;const cc=o.id==='ember'?sm((t-COAT-.1)/.8)*(1-sm((t-CLOSE)/.7)):0,gw={l:0,r:0};let arms={l:P.R.l,r:P.R.r},h=[0,0,0],sp=[0,0,0],mv=[0,0];
    for(const e of P.TR){if(t<e.t)break;const k=sm((t-e.t)/e.d);h=h.map((x,i)=>x+(e.h[i]-x)*k);sp=sp.map((x,i)=>x+(e.sp[i]-x)*k);mv=mv.map((x,i)=>x+(e.mv[i]-x)*k);
     for(const s of ['l','r']){const a=e[s+'P']==='GRIP'?gp(P,s,cc):e.arms[s]?e[s+'P']:P.R[s];arms[s]=Lr(arms[s],a,k);gw[s]+=((e[s+'P']==='GRIP'?1:0)-gw[s])*k}}
    let op=0,rd=0;for(const c of P.clips){const i=Math.floor((t-c.s)*60);if(i>=0&&i<c.tr.open.length){op=c.tr.open[i];rd=c.tr.round[i]}}
    const talk=op>0?2.5*op:0,idle=[.6*S(t*1.1*Math.PI+ph),.7*S(t*.9*Math.PI+ph+1)];
    W.pl=arms.l;W.pr=arms.r;const h0=o.head||[0,0,0],s0=o.spine||[0,0,0];const A=aim(P,o.id==='kay'?-3.2*sm((t-COAT-.1)/.8)*(1-sm((t-CLOSE)/.7)):0);   // 세리나가 가슴을 보여 줄 때 K는 가슴을 봄(2026-12-13 사용자)
    if(o.id==='kay'){const k=1-sm((t-TURN)/.4);A[0]*=k;A[1]*=k}   // 돌아서면 세리나를 보지 않음
    W._x={head:[h0[0]+h[0]+talk+A[0]-(s0[0]+sp[0]),h0[1]+h[1]+A[1],h0[2]+h[2]+idle[1]],spine:[s0[0]+sp[0],s0[1]+sp[1],s0[2]+sp[2]+idle[0]],hand:o.id==='ember'&&(gw.l||gw.r)?{l:FIST.map(x=>7+(x-7)*gw.l),r:FIST.map(x=>7+(x-7)*gw.r)}:undefined};
    P.K.root.position.x=(o.x||0)+mv[0];P.K.root.position.z=(o.z||0)+mv[1];
    if(o.id==='ember'){const key=cc+','+gw.l+','+gw.r;if(key!==P.co){const pl={};for(const s of ['l','r']){const q=gp(P,s,cc).pull;if(q)pl[s]={bi:q.bi,d:q.d.map(x=>x*gw[s])}}CoatOpen.set(P,cc,pl);P.co=key}W.fin=7+93*Math.max(gw.l,gw.r)}
    if(o.id==='kay'){const r=P.K.root;if(P.y0==null)P.y0=r.position.y;const CY=+(window.WCY||1.1),V=+(window.WV||8),w=sm((t-WALK+.25)/.45),ph=Math.max(0,t-WALK+.25)*2*Math.PI/CY,sn=Math.sin(ph),cs=Math.cos(ph);
     r.rotation.y=Math.PI*(1+(+(window.TDIR||1))*sm((t-TURN)/.7));   // 180° 돌기
     if(w>0){const SPR=+(window.WSP??-7)*w;W._x.legs={l:[20*sn*w,SPR,w*(5+24*Math.max(0,cs)),-6*Math.max(0,cs)*w],r:[-20*sn*w,SPR,w*(5+24*Math.max(0,-cs)),-6*Math.max(0,-cs)*w]};W.pl={...W.pl,f:W.pl.f-14*sn*w};W.pr={...W.pr,f:W.pr.f+14*sn*w};
      r.position.z+=V*Math.max(0,t-WALK);r.position.y=P.y0-.45*w*Math.abs(sn)}}   // 걷기(다리 엇갈림·팔 흔들기·몸 오르내림)
    if(P.fc){let k={sad:0,up:0,frown:0,lid:0};if(o.id==='ember'){const a=sm((t-TURN-.2)/1.4);k={sad:.35*a,up:.1*a,frown:0,lid:.25*a}}if(window.FX){const v=window.FX.split(',').map(Number);k={sad:v[0]||0,up:v[1]||0,frown:v[2]||0,lid:v[3]||0}}const key=JSON.stringify(k);if(key!==P.fk){P.fc.set(k);P.fk=key}}   // 애틋한 눈빛(2026-12-13 사용자). FX=sad,up,frown,lid 로 시험
    G.poseX(P.K,W,o.t+t,null,0);if(o.id==='ember')CoatOpen.thumb(G,P,gw);if(P.mo)P.mo.set(op,rd);if(P.fc&&P.fc.smile){let sm0=o.id==='ember'?(window.FS!=null?+window.FS:.6)*sm((t-TURN-.6)/1.6):0;P.fc.smile(sm0)}}
   if(G.door){const o=(window.DOPEN||'2.6,1.1').split(',').map(Number);G.door.set(sm((t-WALK-o[0])/o[1]))}   // 문: K가 다가가면 복도 쪽으로 열림
   if(window.__END!=null){const e=document.getElementById('end'),a=sm((t-window.__END)/.5),q=sm((t-window.__END-.1)/.6);e.style.opacity=a;for(const c of e.children)c.style.transform=`scale(${.85+.15*q})`}SUB.forEach((s,i)=>{const el=document.getElementById('s'+i),a=Math.min(sm((t-s[0])/.15),1-sm((t-s[1])/.2));el.style.opacity=a;el.style.transform=`translateY(${(1-sm((t-s[0])/.2))*10}px)`});
   let ci=0;for(let i=0;i<CUTS.length;i++)if(t>=CUTS[i][0])ci=i;   const c0=CUTS[ci][0],c1=ci+1<CUTS.length?CUTS[ci+1][0]:DUR,u=(t-c0)/(c1-c0),V=(G.sc.updateMatrixWorld(true),CAM(window.FORCE||CUTS[ci][1]));
   {const cn=window.FORCE||CUTS[ci][1];for(const Q of G.P)Q.K.root.visible=!(Q.o.id===window.HIDE||((cn==='PKw'||cn==='PKl')&&Q.o.id==='kay'))}   // PKw: K 눈으로 본 컷(그 컷만 K를 숨김)
G.cam.fov=V.fov;G.cam.near=V.near||G.cam.userData.n0||(G.cam.userData.n0=G.cam.near);G.cam.updateProjectionMatrix();G.cam.position.set(...V.pos.map((x,i)=>x+V.dr[i]*u));G.cam.lookAt(...V.look);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}},{DUR,SUB,CUTS,COAT,CLOSE,TURN,WALK});
 const N=Math.round(DUR*fps),fr=path.join(SP,'f');fs.mkdirSync(fr);const only=process.env.ONLY?process.env.ONLY.split(',').map(x=>Math.round(+x*(x.includes('.')||process.env.SEC?fps:1))):null;
 for(let i=0;i<N;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>__frame(t),i/fps);await p.screenshot({path:path.join(fr,String(i).padStart(5,'0')+'.png')});if(i%60===0)console.log('frame',i)}
 await b.close();console.log('DUR',DUR,'CUTS',JSON.stringify(CUTS.map(c=>[+c[0].toFixed(2),c[1]])));
 if(only){for(const f of fs.readdirSync(fr))fs.copyFileSync(path.join(fr,f),path.resolve(OUT+'_'+f));console.log('frames only');return}
 const a=path.join(SP,'a.wav'),vj=path.join(SP,'vo.json');fs.writeFileSync(vj,JSON.stringify(vo));execFileSync('python3',[path.join(__dirname,'group_video_sound.py'),a,String(DUR),vj],{env:{...process.env,CALM:'1'}});
 execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',String(fps),'-i',path.join(fr,'%05d.png'),'-i',a,'-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',path.resolve(OUT)]);
 CHK.stamp(OUT,{subtitles_safe:!process.env.SAFE_SKIP,voice_ok:VOICE.ok,voice:VOICE.lines.map(l=>[l.name,l.heard])});   // 검사 표(보내기 직전 훅이 확인)
 fs.rmSync(SP,{recursive:true,force:true});console.log('saved',OUT)})();
