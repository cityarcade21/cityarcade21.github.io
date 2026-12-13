// 인물 단체 릴스 — 말하는 판(2026-12-12 "단체2", 사용자 요청: "약간 잘려도 화면에 가득, 다양한 동작, 각자 목소리로 말하되 겹치지 않게, 9초").
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/group_reel.js <저장.mp4> [fps 30]
// 처음엔 모두 손 인사 → 차례가 오면 그 인물이 자기 목소리로 한 줄(말풍선) + 자기 동작 → 말한 뒤엔 다른 동작으로 바꿔 계속 움직인다.
// 대사는 게임 목소리 sfx/<id>/를 앞뒤 빈 곳만 잘라 차례로 놓는다(겹치지 않게 0.08초 띄움). 소리는 group_video_sound.py에 목소리 목록을 넘겨 음악을 낮춰 합친다.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const [,,OUT='group_reel.mp4',FPS='30']=process.argv,PORT=process.env.PORT||8802,fps=+FPS,DUR=9,GAP_V=.08,T0=.25;
// 세 줄을 좁게(x 6 간격) + 단을 높게(7) 쌓아 세로 화면을 채운다
const LAY=[['blackred','oak','deepdark'],['jack','navis','ember'],['kay','pixie','bess']];
const XS=[[-6.2,0,6.2],[-6.6,0,6.6],[-6.2,0,6.6]];
// 말하는 차례와 대사(게임 대사 그대로, 파일은 sfx/<id>/<이름>.mp3). talk: 말할 때 동작, post: 말한 뒤 동작
const SAY=[
 ['pixie','boost_5','PIXIE','Sparkle power!'],['blackred','boost_5','BLACKRED','See ya, physics!'],['bess','boost_7','BESS','Mind the dress!'],
 ['jack','boost_0','JACK','Hold on.'],['deepdark','boost_4','DEEPDARK','Into the dark.'],['kay','boost_2','KAY','Punch it.'],
 ['navis','boost_0','NAVIS','Boost engaged.'],['oak','done_8','OAK','Happy to help.'],['ember','boost_7','SERENA','Light it up!']];
const ACT={
 pixie:{wave:['l','wave'],talk:[{l:'tada'},'hop'],post:[{l:'wave'},'sway']},
 blackred:{wave:['r','wave'],talk:[{l:'hip',r:'tada'},'bounce'],post:[{l:'hip',r:'hip'},'nod']},
 bess:{wave:['l','wave'],talk:[{l:'skirt',r:'skirt'},'curtsy'],post:[{r:'face'},'sway']},
 jack:{wave:['r','wave'],talk:[{r:'salute'},'nod'],post:[{l:'hip',r:'hip'},'lean']},
 deepdark:{wave:['l','wave'],talk:[{l:'hip',r:'head'},'sway'],post:[{},'sway']},
 kay:{wave:['r','wave'],talk:[{l:'head',r:'hip'},'sway'],post:[{l:'clasp',r:'clasp'},'bounce']},
 navis:{wave:['r','wave'],talk:[{l:'fwd'},'lean'],post:[{l:'hip',r:'hip'},'nod']},
 oak:{wave:['r','up'],talk:[{l:'up',r:'up'},'bounce'],post:[{l:'hip',r:'hip'},'sway']},
 ember:{wave:['l','wave'],talk:[{l:'hip',r:'face'},'sway'],post:[{l:'hip',r:'hip'},'nod']}};
const HEADREL=['face','chin','salute','head','heart'];
const SPEAK=process.env.SPEAK?process.env.SPEAK.split(','):null;   // SPEAK=pixie,blackred: 이 인물만 소리 내어 말함(나머지는 차례에 동작만. 2026-12-12 사용자: "모두가 한마디씩 할 필요 없음")
const SP=fs.mkdtempSync(path.join(os.tmpdir(),'gr-'));
// 대사 앞뒤 빈 곳 자르고 길이 재서 차례 정하기
let at=T0;const vo=[],turn={};for(const [id,f,name,text] of SAY){const w=path.join(SP,id+'.wav');
 execFileSync('ffmpeg',['-loglevel','error','-y','-i',`sfx/${id}/${f}.mp3`,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','2',w]);
 const d=+execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',w]).toString();if(!SPEAK||SPEAK.includes(id))vo.push([+at.toFixed(3),w]);turn[id]={s:at,e:at+d,name,text};at+=d+GAP_V}
console.log('대사 끝',at.toFixed(2),'초');if(at>DUR)throw new Error('대사가 9초를 넘음');
// 차분한 판(기본, 2026-12-12 사용자: "동작이 산만함, 말할 때 손 올리는 것도 이상함, 케이·픽시 2명만 한마디"): 처음에 다 같이 손 인사 →
// 각자 차분한 자세(CALM)로 바꿔 숨 쉬듯만 움직임. 말하는 사람은 팔을 바꾸지 않고 고개만 살짝 끄덕임. BUSY=1이면 예전(모두 말하고 큰 동작)
const BUSY=process.env.BUSY==='1',CALM={pixie:{},blackred:{l:'hip',r:'hip'},oak:{l:'hip',r:'hip'},deepdark:{},jack:{l:'hip'},navis:{l:'hip',r:'hip'},ember:{l:'hip'},kay:{l:'clasp',r:'clasp'},bess:{l:'skirt',r:'skirt'}};
if(!BUSY){const TALK={pixie:3.3,kay:5.6};for(const id in turn)if(TALK[id]==null)delete turn[id];vo.length=0;
 for(const id in TALK){const w=path.join(SP,id+'.wav'),d=turn[id].e-turn[id].s;turn[id].s=TALK[id];turn[id].e=TALK[id]+d;vo.push([TALK[id],w])}}
// 인물마다 동작 순서(시간, 팔, 몸 움직임). 팔 'wave'는 흔들기, 빈 칸은 게임 기본 팔
const track={};if(BUSY)for(const id in ACT){const A=ACT[id],T=turn[id],n=SAY.findIndex(s=>s[0]===id),L=[{t:0,arms:{},fx:'idle'}],ws=.15+.09*n,we=Math.min(T.s-.3,2.4);
 if(we-ws>.6){L.push({t:ws,arms:{[A.wave[0]]:'wave'},fx:'idle'},{t:we,arms:{},fx:'idle'})}
 L.push({t:Math.max(.02,T.s-.22),arms:A.talk[0],fx:A.talk[1]},{t:T.e+.12,arms:A.post[0],fx:A.post[1]});track[id]=L}
if(!BUSY)for(const id in ACT){const n=['oak','navis','pixie','blackred','deepdark','jack','ember','kay','bess'].indexOf(id),ws=.3+.07*n,we=2.5+.06*n,L=[{t:0,arms:{},fx:'idle'},{t:ws,arms:{[ACT[id].wave[0]]:'wave'},fx:'idle'},{t:we,arms:CALM[id],fx:'idle'}];
 if(turn[id])L.push({t:turn[id].s-.15,arms:CALM[id],fx:'talk'},{t:turn[id].e+.25,arms:CALM[id],fx:'idle'});track[id]=L}
const people=[];LAY.forEach((ids,k)=>{const row=2-k;ids.forEach((id,i)=>{const x=XS[k][i],n=people.length,hr=track[id].some(e=>Object.values(e.arms).some(g=>HEADREL.includes(g))),yaw=hr?0:Math.round(-x*2.2),tilt=hr?0:[5,-4,0,-6,3,6,-5,0,4][n];
 people.push({id,x,row,yaw,t:n*.9,w:{fin:7,fins:null},head:[0,-yaw*.75,tilt],spine:[0,0,-tilt/2]})})});
const CAM={wf:BUSY?2.3:1.5,z0:+(process.env.CZ||100),z1:+(process.env.CZ1||94),y:+(process.env.CY||24),ly:+(process.env.CLY||21.5)};
const scene={people,title:'CITY ARCADE',rise:7,cam:{z:CAM.z0,y:CAM.y,ly:CAM.ly,fov:17}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});console.log(await p.title());
 await p.addStyleTag({content:`#t{top:62px!important;font-size:28px!important;letter-spacing:9px!important;z-index:3}
  #bb{position:absolute;z-index:2;transform:translate(-50%,-100%);background:#fff;color:#1b1530;border-radius:16px;padding:8px 14px 9px;font:700 19px/1.15 Arial,sans-serif;white-space:nowrap;box-shadow:0 4px 18px rgba(0,0,0,.45);opacity:0}
  #bb b{display:block;font-size:11px;letter-spacing:2px;color:#ff3f8e;margin-bottom:2px}#bb:after{content:'';position:absolute;left:50%;bottom:-9px;margin-left:-9px;border:9px solid transparent;border-bottom:0;border-top-color:#fff}`});
 await p.evaluate(on=>{const d=document.createElement('div');d.id='bb';if(!on)d.style.display='none';document.body.appendChild(d)},process.env.BUBBLE==='1');   // 기본은 말풍선 없음, BUBBLE=1이면 보임(2026-12-12 사용자 요청)
 // 팔 자세 미리 풀기(자리에 세우기 전 모델 좌표에서)
 await p.evaluate(track=>{const G=__GP;for(const P of G.P){const id=P.o.id,K=P.K,W=P.W,R={};const rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;
   for(const s of ['l','r'])R[s]=W['p'+s]?{...W['p'+s]}:s==='r'&&W.wand?{r:W.wand.r,f:W.wand.f,e:W.wand.e,t:W.wand.t}:{r:W.arm,f:W.fwd,e:W.el,t:0};
   const C={},sv=(s,g)=>{const k=s+g;if(!C[k]){G.solveArm(K,W,s,g,P.o.t,null,0);C[k]={...W['p'+s]};W['p'+s]={...R[s]}}return C[k]};
   for(const e of track[id])for(const s in e.arms){const g=e.arms[s];if(g==='wave'){const wg=P.o.id==='oak'?'up':'wave';e[s+'A']=sv(s,wg+'@-22');e[s+'B']=sv(s,wg+'@22')}else e[s+'P']=sv(s,g)}
   K.root.position.copy(rp);K.root.rotation.y=ry;P.R=R;P.TR=track[id]}},track);
 await p.evaluate(({turn,DUR,CAM})=>{const G=__GP,T=G.T,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),L=(a,b,k)=>({r:a.r+(b.r-a.r)*k,f:a.f+(b.f-a.f)*k,e:a.e+(b.e-a.e)*k,t:a.t+(b.t-a.t)*k}),bb=document.getElementById('bb'),v=new T.Vector3();
  const WF=CAM.wf,FX=(fx,t,ph)=>{const o=[0,0,0,0,0],S=Math.sin;   // [dy, 머리 숙임, 머리 기울임, 허리 숙임, 허리 기울임]
   if(fx==='idle'){o[4]=1.5*S(t*1.3*Math.PI+ph);o[2]=2*S(t*1.1*Math.PI+ph+1)}
   if(fx==='talk'){o[1]=4*Math.max(0,S(t*Math.PI*3.2));o[2]=3}
   if(fx==='bounce')o[0]=.45*Math.abs(S(t*Math.PI*2+ph));
   if(fx==='hop')o[0]=1.1*Math.abs(S(t*Math.PI*1.8));
   if(fx==='sway'){o[4]=5*S(t*Math.PI*1.8+ph);o[2]=4*S(t*Math.PI*1.8+ph+.6)}
   if(fx==='nod'){o[1]=7*Math.max(0,S(t*Math.PI*1.8+ph));o[2]=4}
   if(fx==='lean'){o[3]=4;o[4]=3*S(t*Math.PI*1.4+ph)}
   if(fx==='curtsy'){o[3]=7*(.5+.5*S(t*Math.PI*1.6-1.5));o[1]=9*(.5+.5*S(t*Math.PI*1.6-1.5));o[2]=5}
   return o};
  window.__frame=t=>{let who=null;
   for(const P of G.P){const id=P.o.id,W=P.W,o=P.o,ph=P.o.t;let arms={l:P.R.l,r:P.R.r},off=[0,0,0,0,0];
    for(const e of P.TR){if(t<e.t)break;const k=sm((t-e.t)/.35),fo=FX(e.fx,t,ph);off=off.map((x,i)=>x+(fo[i]-x)*k);
     for(const s of ['l','r']){const g=e.arms[s];let a=P.R[s];if(g==='wave'){const osc=.5+.5*Math.sin((t-e.t)*2*Math.PI*WF-Math.PI/2);a=L(e[s+'A'],e[s+'B'],osc)}else if(g)a=e[s+'P'];arms[s]=L(arms[s],a,k)}}
    W.pl=arms.l;W.pr=arms.r;const h=o.head||[0,0,0],sp=o.spine||[0,0,0];W._x={head:[h[0]+off[1],h[1],h[2]+off[2]],spine:[sp[0]+off[3],sp[1],sp[2]+off[4]]};
    G.poseX(P.K,W,o.t+t,null,0);P.K.root.position.y=P.y0+off[0];const tu=turn[id];if(tu&&t>=tu.s-.12&&t<=tu.e+.3)who={P,tu}}
   G.cam.position.z=CAM.z0+(CAM.z1-CAM.z0)*sm(t/DUR);G.cam.lookAt(0,CAM.ly,0);G.sc.updateMatrixWorld(true);
   if(who){const {P,tu}=who;P.K.B.head.getWorldPosition(v);v.y+=3.4;v.project(G.cam);const x=(v.x*.5+.5)*innerWidth,y=(-v.y*.5+.5)*innerHeight;
    bb.innerHTML='<b>'+tu.name+'</b>'+tu.text;const w=bb.offsetWidth,bh=bb.offsetHeight;
    bb.style.left=Math.max(w/2+8,Math.min(innerWidth-w/2-8,x))+'px';bb.style.top=Math.max(98+bh,y)+'px';   // 제목(위 약 92px) 아래로만
    bb.style.opacity=Math.min(sm((t-tu.s+.12)/.12),1-sm((t-tu.e-.18)/.12))}else bb.style.opacity=0;
   G.r.render(G.sc,G.cam)}},{turn,DUR,CAM});
 const N=Math.round(DUR*fps),fr=path.join(SP,'f');fs.mkdirSync(fr);const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
 for(let i=0;i<N;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>__frame(t),i/fps);await p.screenshot({path:path.join(fr,String(i).padStart(5,'0')+'.png')});if(i%60===0)console.log('frame',i)}
 await b.close();
 if(only){for(const f of fs.readdirSync(fr))fs.copyFileSync(path.join(fr,f),path.resolve(OUT+'_'+f));console.log('frames only');return}
 const wav=path.join(SP,'a.wav'),vj=path.join(SP,'vo.json');fs.writeFileSync(vj,JSON.stringify(vo));execFileSync('python3',[path.join(__dirname,'group_video_sound.py'),wav,String(DUR),vj],{env:{...process.env,CALM:BUSY?'':'1'}});
 execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',String(fps),'-i',path.join(fr,'%05d.png'),'-i',wav,'-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',path.resolve(OUT)]);
 fs.rmSync(SP,{recursive:true,force:true});console.log('saved',OUT)})();
