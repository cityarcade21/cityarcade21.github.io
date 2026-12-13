// 인물 단체 릴스 "단체사진 찍는 순간"(2026-12-12 "단체3", 사용자 선택: 동작 계획 1, 대사 B). 9초, 차례가 온 사람만 움직인다.
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/group_reel_photo.js <저장.mp4> <목소리폴더> [fps 30]
// 목소리폴더: kay.wav("Okay, everyone, smile!" af_bella 1.05) · pixie.wav("I can't see! Too many giants!" af_jessica 1.1) · oak.wav("I am smiling." bm_george .86)
//   게임 목소리 설정 그대로 kokoro-onnx로 만든다(tools/voice/<인물>_lines.py 머리말).
// 흐름: 0~0.3 정지 / 0.3 케이 양손 허리·고개 뒤로 돌려 대사 / 1.0~1.9 뒷줄부터 0.15초 간격 사진 포즈 / 2.2 픽시 두 번 깡충+대사 /
//   4.1 흰 번쩍+찰칵, 0.3초 멈춤 / 4.6 반응 / 6.5 오크 천천히 끄덕+대사 / 7.6~ 다 같이 손 한 번 흔듦, 픽시 요술봉 번쩍
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const [,,OUT='group_reel_photo.mp4',VD='.',FPS='30']=process.argv,PORT=process.env.PORT||8802,fps=+FPS,DUR=9,FLASH=4.1,FREEZE=.3;
const LAY=[['blackred','oak','deepdark'],['jack','navis','ember'],['kay','pixie','bess']];
const XS=[[-6.2,0,6.2],[-6.6,0,6.6],[-6.2,0,6.6]];
const SP=fs.mkdtempSync(path.join(os.tmpdir(),'grp-'));
// 대사: 앞뒤 빈 곳 자르기
const VOT={kay:.3,pixie:2.2,oak:6.5},vo=[],turn={};
for(const id in VOT){const w=path.join(SP,id+'.wav');execFileSync('ffmpeg',['-loglevel','error','-y','-i',path.join(VD,id+'.wav'),'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','2',w]);
 const d=+execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',w]).toString();vo.push([VOT[id],w]);turn[id]={s:VOT[id],e:VOT[id]+d};console.log(id,VOT[id],'~',(VOT[id]+d).toFixed(2))}
// 효과음: 찰칵(셔터) + 요술봉 반짝
const SR=44100,wav=(f,a)=>{const n=a.length,b=Buffer.alloc(44+n*4);b.write('RIFF',0);b.writeUInt32LE(36+n*4,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(2,22);b.writeUInt32LE(SR,24);b.writeUInt32LE(SR*4,28);b.writeUInt16LE(4,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(n*4,40);
 for(let i=0;i<n;i++){const v=Math.max(-1,Math.min(1,a[i]))*32767|0;b.writeInt16LE(v,44+i*4);b.writeInt16LE(v,46+i*4)}fs.writeFileSync(f,b)};
{let s=1;const rnd=()=>(s=(s*16807)%2147483647)/2147483647*2-1,a=new Float32Array(SR*.22);for(let i=0;i<a.length;i++){const t=i/SR;a[i]=rnd()*(Math.exp(-t*90)+(t>.07?.8*Math.exp(-(t-.07)*70):0))*.9+Math.sin(2*Math.PI*1900*t)*Math.exp(-t*60)*.3}
 const f=path.join(SP,'click.wav');wav(f,a);vo.push([FLASH,f])}
{const a=new Float32Array(SR*1.1);[2093,2637,3136,4186].forEach((hz,k)=>{const o=Math.round(k*.06*SR);for(let i=o;i<a.length;i++){const t=(i-o)/SR;a[i]+=Math.sin(2*Math.PI*hz*t)*Math.exp(-t*5)*.25}});
 const f=path.join(SP,'spark.wav');wav(f,a);vo.push([7.75,f])}
// 인물마다 동작 순서. arms: 'hip' 같은 목표 이름, {a,b,f,d} 흔들기(두 목표 사이를 f번/초, d초 동안), 빈 칸은 앞 것을 이어 씀. h: 머리 더하기[숙임,돌림,기울임], sp: 허리 더하기
const W8=(g,f=1.3,d=1.25)=>({a:g+'@-22',b:g+'@22',f,d}),WAVE={blackred:['r','wave'],oak:['r','up'],deepdark:['l','wave'],jack:['r','wave'],navis:['r','wave'],ember:['l','wave'],kay:['r','wave'],pixie:['l','wave'],bess:['l','wave']};
const EV={
 kay:[{t:.3,arms:{l:'hip',r:'hip'},h:[0,58,4],sp:[0,22,0],fx:'talk',d:.4},{t:1.95,h:[0,0,0],sp:[0,0,0],fx:'idle',d:.4}],
 blackred:[{t:1.0,arms:{r:'salute'}},{t:4.6,arms:{l:'hip',r:'shrug'},h:[0,0,8]}],
 oak:[{t:1.15,arms:{l:'hip',r:'hip'}},{t:6.45,fx:'slownod'},{t:turn.oak.e+.2,fx:'idle'}],
 deepdark:[{t:1.3,arms:{l:'head'}}],
 jack:[{t:1.45,arms:{r:'hip'}},{t:4.6,arms:{r:{a:'head@-14',b:'head@14',f:3,d:1.4}},h:[0,0,7]}],
 navis:[{t:1.6,arms:{l:'fwd'}},{t:4.6,h:[0,0,15]}],
 ember:[{t:1.75,arms:{l:'face'}},{t:4.6,h:[0,-38,0],d:.5},{t:6.2,h:[0,0,0],d:.5}],
 bess:[{t:1.9,arms:{l:'skirt',r:'skirt'}},{t:4.6,arms:{r:'head'}}],
 pixie:[{t:2.2,fx:'hop2'},{t:3.3,fx:'talk'},{t:turn.pixie.e+.1,fx:'idle'}]};
const HEADREL=['face','chin','salute','head','heart'];
const track={};for(const id in EV){let arms={},h=[0,0,0],sp=[0,0,0],fx='idle';const L=[{t:0,arms:{},h,sp,fx,d:.35}];
 for(const e of EV[id]){arms={...arms,...(e.arms||{})};h=e.h||h;sp=e.sp||sp;fx=e.fx||fx;L.push({t:e.t,arms:{...arms},h,sp,fx,d:e.d||.35})}
 const [ws,wg]=WAVE[id],T1=7.6+.05*LAY.flat().indexOf(id);L.push({t:T1,arms:{...arms,[ws]:W8(wg)},h,sp,fx:'idle',d:.3});track[id]=L}
const people=[];LAY.forEach((ids,k)=>{const row=2-k;ids.forEach((id,i)=>{const x=XS[k][i],n=people.length,hr=track[id].some(e=>Object.values(e.arms).some(g=>HEADREL.includes(typeof g==='string'?g:g.a.split('@')[0]))),yaw=hr?0:Math.round(-x*2.2),tilt=hr?0:[5,-4,0,-6,3,6,-5,0,4][n];
 people.push({id,x,row,yaw,t:n*.9,w:{fin:7,fins:null},head:[0,-yaw*.75,tilt],spine:[0,0,-tilt/2]})})});
const CAM={z0:+(process.env.CZ||100),z1:+(process.env.CZ1||94),y:+(process.env.CY||24),ly:+(process.env.CLY||21.5)};
const scene={people,title:'CITY ARCADE',rise:7,cam:{z:CAM.z0,y:CAM.y,ly:CAM.ly,fov:17}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});console.log(await p.title());
 await p.addStyleTag({content:`#t{top:62px!important;font-size:28px!important;letter-spacing:9px!important;z-index:3}#fl{position:absolute;inset:0;background:#fff;opacity:0;z-index:4}`});
 await p.evaluate(()=>{const d=document.createElement('div');d.id='fl';document.body.appendChild(d)});
 // 팔 자세 미리 풀기(자리에 세우기 전 모델 좌표에서)
 await p.evaluate(track=>{const G=__GP;for(const P of G.P){const id=P.o.id,K=P.K,W=P.W,R={};const rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;
   for(const s of ['l','r'])R[s]=W['p'+s]?{...W['p'+s]}:s==='r'&&W.wand?{r:W.wand.r,f:W.wand.f,e:W.wand.e,t:W.wand.t}:{r:W.arm,f:W.fwd,e:W.el,t:0};
   const C={},sv=(s,g)=>{const k=s+g;if(!C[k]){G.solveArm(K,W,s,g,P.o.t,null,0);C[k]={...W['p'+s]};W['p'+s]={...R[s]}}return C[k]};
   for(const e of track[id])for(const s in e.arms){const g=e.arms[s];if(typeof g==='string')e[s+'P']=sv(s,g);else{e[s+'A']=sv(s,g.a);e[s+'B']=sv(s,g.b)}}
   K.root.position.copy(rp);K.root.rotation.y=ry;P.R=R;P.TR=track[id];K.root.traverse(o=>{if(o.isSprite){P.glow=o;P.gs=o.scale.x;P.go=o.material.opacity}})}},track);
 await p.evaluate(({DUR,CAM,FLASH,FREEZE})=>{const G=__GP,T=G.T,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),L=(a,b,k)=>({r:a.r+(b.r-a.r)*k,f:a.f+(b.f-a.f)*k,e:a.e+(b.e-a.e)*k,t:a.t+(b.t-a.t)*k}),fl=document.getElementById('fl'),S=Math.sin;
  const FX=(fx,t,ph,dt)=>{const o=[0,0,0,0,0];   // [dy, 머리 숙임, 머리 기울임, 허리 숙임, 허리 기울임]. idle은 숨 쉬듯 아주 작게
   if(fx==='idle'){o[4]=.5*S(t*1.1*Math.PI+ph);o[2]=.7*S(t*.9*Math.PI+ph+1)}
   if(fx==='talk'){o[1]=4*Math.max(0,S(t*Math.PI*3.2));o[2]=3}
   if(fx==='hop2'){o[0]=dt<1?1.2*Math.abs(S(dt*Math.PI*2)):0}
   if(fx==='slownod'){o[1]=9*Math.pow(Math.max(0,S(dt*Math.PI*1.25)),2)}
   return o};
  window.__frame=t=>{const te=t<FLASH?t:t<FLASH+FREEZE?FLASH:t-FREEZE;   // 찰칵 순간 0.3초 멈춤
   for(const P of G.P){const W=P.W,o=P.o,ph=o.t;let arms={l:P.R.l,r:P.R.r},off=[0,0,0,0,0],h=[0,0,0],sp=[0,0,0];
    for(const e of P.TR){if(te<e.t)break;const k=sm((te-e.t)/e.d),fo=FX(e.fx,te,ph,te-e.t);off=off.map((x,i)=>x+(fo[i]-x)*k);h=h.map((x,i)=>x+(e.h[i]-x)*k);sp=sp.map((x,i)=>x+(e.sp[i]-x)*k);
     for(const s of ['l','r']){const g=e.arms[s];let a=P.R[s];if(g&&typeof g==='object'){const u=Math.min(te-e.t,g.d),osc=.5-.5*Math.cos(u*2*Math.PI*g.f);a=L(e[s+'A'],e[s+'B'],u<g.d?osc:.5)}else if(g)a=e[s+'P'];arms[s]=L(arms[s],a,k)}}
    W.pl=arms.l;W.pr=arms.r;const h0=o.head||[0,0,0],s0=o.spine||[0,0,0];W._x={head:[h0[0]+h[0]+off[1],h0[1]+h[1],h0[2]+h[2]+off[2]],spine:[s0[0]+sp[0]+off[3],s0[1]+sp[1],s0[2]+sp[2]+off[4]]};
    G.poseX(P.K,W,o.t+te,null,0);P.K.root.position.y=P.y0+off[0];
    if(P.glow){const g=te>7.75?Math.exp(-(te-7.75)*2.2)*sm((te-7.75)/.08):0;P.glow.scale.setScalar(P.gs*(1+5*g));P.glow.material.opacity=Math.min(1,P.go+g)}}   // 요술봉 번쩍
   fl.style.opacity=t<FLASH?0:Math.max(0,.95*Math.exp(-(t-FLASH)*7));
   G.cam.position.z=CAM.z0+(CAM.z1-CAM.z0)*sm(t/DUR);G.cam.lookAt(0,CAM.ly,0);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}},{DUR,CAM,FLASH,FREEZE});
 const N=Math.round(DUR*fps),fr=path.join(SP,'f');fs.mkdirSync(fr);const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
 for(let i=0;i<N;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>__frame(t),i/fps);await p.screenshot({path:path.join(fr,String(i).padStart(5,'0')+'.png')});if(i%60===0)console.log('frame',i)}
 await b.close();
 if(only){for(const f of fs.readdirSync(fr))fs.copyFileSync(path.join(fr,f),path.resolve(OUT+'_'+f));console.log('frames only');return}
 const a=path.join(SP,'a.wav'),vj=path.join(SP,'vo.json');fs.writeFileSync(vj,JSON.stringify(vo));execFileSync('python3',[path.join(__dirname,'group_video_sound.py'),a,String(DUR),vj],{env:{...process.env,CALM:'1'}});
 execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',String(fps),'-i',path.join(fr,'%05d.png'),'-i',a,'-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',path.resolve(OUT)]);
 fs.rmSync(SP,{recursive:true,force:true});console.log('saved',OUT)})();
