// 인물 단체 영상(2026-12-12 "단체2", 사용자 요청 "손흔들고 각자 다양한 모션 영상 6초, 릴스 사이즈"): group_photo.html 장면을 프레임마다 움직여 찍는다.
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/group_video.js <저장.mp4> [초 6] [fps 30]
// 릴스 1080×1920(화면 540×960을 2배로). 팔 자세는 group_photo.html의 IK로 미리 풀어 두고(쉼·흔들기 양끝·자기 포즈) 그 사이를 부드럽게 잇는다.
// 소리: 페이지에 소리가 없어 numpy로 짧은 비트(킥·하이햇·화음·전환 효과음)를 만들어 ffmpeg로 합친다(CLAUDE.md "영상에는 소리").
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const [,,OUT='group_video.mp4',SEC='6',FPS='30']=process.argv,PORT=process.env.PORT||8802,DUR=+SEC,fps=+FPS;
// 세 줄(뒤→앞). x는 group_photo.js v1~v5와 같은 간격
const LAY=[['blackred','oak','deepdark'],['jack','navis','ember'],['kay','pixie','bess']];
// wave: 흔드는 팔과 목표(오크는 팔이 길어 머리 위로 흔듦). sig: 3초부터 자기 포즈. fx: 몸 움직임
const PLAN={
 blackred:{wave:['r','wave'],sig:{l:'hip',r:'tada'},fx:'bounce'},
 oak:{wave:['r','up'],sig:{l:'tada',r:'tada'},fx:'bounce'},
 deepdark:{wave:['l','wave'],sig:{l:'hip',r:'head'},fx:'sway'},
 jack:{wave:['r','wave'],sig:{r:'salute'},fx:'nod'},
 navis:{wave:['r','wave'],sig:{l:'fwd',r:'hip'},fx:'lean'},
 ember:{wave:['l','wave'],sig:{l:'hip',r:'face'},fx:'sway'},
 kay:{wave:['r','wave'],sig:{l:'head',r:'hip'},fx:'sway'},
 pixie:{wave:['l','wave'],sig:{l:'tada'},fx:'hop'},
 bess:{wave:['l','wave'],sig:{l:'skirt',r:'skirt'},fx:'nod'}};
const HEADREL=['face','chin','salute','head','heart'];
const people=[];LAY.forEach((ids,k)=>{const row=2-k,xs=row===2?[-6.6,0,6.6]:row===1?[-7.9,0,7.9]:[-6.6,0,6.9];
 ids.forEach((id,i)=>{const x=xs[i],n=people.length,hr=Object.values(PLAN[id].sig).some(g=>HEADREL.includes(g)),yaw=hr?0:Math.round(-x*2.2),tilt=hr?0:[5,-4,0,-6,3,6,-5,0,4][n];
  people.push({id,x,row,yaw,t:n*.9,w:{fin:7,fins:null},head:[0,-yaw*.75,tilt],spine:[0,0,-tilt/2]})})});
const scene={people,title:'CITY ARCADE',cam:{z:190,y:22,ly:17.5,fov:17}};
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'gv-'));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CON',m.text())});await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});console.log(await p.title());
 // 글자: 릴스 위쪽 안전 영역 아래(위 약 13%)에 제목, 4초부터 부제
 await p.addStyleTag({content:`#t{top:118px!important;font-size:34px!important;letter-spacing:10px!important}#s{position:absolute;left:0;right:0;top:166px;text-align:center;font:700 17px/1 Arial,sans-serif;letter-spacing:7px;color:#fff;text-shadow:0 0 12px #ff5fa2;opacity:0}`});
 await p.evaluate(()=>{const d=document.createElement('div');d.id='s';d.textContent='MEET THE CAST';document.body.appendChild(d)});
 // 팔 자세를 미리 풀기: 쉼(게임 기본 팔) / 흔들기 양끝(@-22, @+22) / 자기 포즈
 const solved=await p.evaluate(PLAN=>{const G=__GP,out={};
  for(const P of G.P){const id=P.o.id,pl=PLAN[id],K=P.K,W=P.W,R={};const rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;   // IK 목표는 모델 좌표라 자리에 세우기 전 상태로 푼다
   
   for(const s of ['l','r'])R[s]=W['p'+s]?{...W['p'+s]}:s==='r'&&W.wand?{r:W.wand.r,f:W.wand.f,e:W.wand.e,t:W.wand.t}:{r:W.arm,f:W.fwd,e:W.el,t:0};
   const sv=(s,g)=>{G.solveArm(K,W,s,g,P.o.t,null,0);const a={...W['p'+s]};W['p'+s]={...R[s]};return a};
   const [ws,wg]=pl.wave,A=sv(ws,wg+'@-22'),B=sv(ws,wg+'@22'),S={};for(const s in pl.sig)S[s]=sv(s,pl.sig[s]);
   K.root.position.copy(rp);K.root.rotation.y=ry;P.R=R;P.A=A;P.B=B;P.S=S;out[id]={A,B,S}}
  return out},PLAN);
 console.log(JSON.stringify(solved));
 await p.evaluate(({PLAN,DUR})=>{const G=__GP,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),L=(a,b,k)=>({r:a.r+(b.r-a.r)*k,f:a.f+(b.f-a.f)*k,e:a.e+(b.e-a.e)*k,t:a.t+(b.t-a.t)*k}),sub=document.getElementById('s');
  const ord={};G.P.forEach((P,n)=>ord[P.o.id]=[4,1,7,3,0,5,8,2,6][n]);   // 흔들기 시작 순서(가운데부터 퍼지게)
  window.__frame=t=>{for(const P of G.P){const id=P.o.id,pl=PLAN[id],n=ord[id],W=P.W,o=P.o;
    const ws=.25+.11*n,we=2.75+.04*n,ss=2.95+.07*n,kw=sm((t-ws)/.35)*(1-sm((t-we)/.35)),ks=sm((t-ss)/.45),ph=t-ws,osc=.5+.5*Math.sin(ph*2*Math.PI*2.3-Math.PI/2);
    for(const s of ['l','r']){let a=P.R[s];if(pl.wave[0]===s)a=L(a,L(P.A,P.B,osc),kw);if(P.S[s])a=L(a,P.S[s],ks);W['p'+s]=a}
    const k2=ks,ts=t-ss,h=o.head||[0,0,0],sp=o.spine||[0,0,0];let hx=h[0],hz=h[2],sz=sp[2],sx=sp[0],dy=0;
    hz+=kw*3*Math.sin(ph*2*Math.PI*1.15);   // 흔드는 동안 고개를 살짝 갸웃
    if(pl.fx==='bounce')dy=k2*.45*Math.abs(Math.sin(ts*Math.PI*2));
    if(pl.fx==='hop')dy=k2*1.1*Math.abs(Math.sin(ts*Math.PI*1.8));
    if(pl.fx==='sway'){sz+=k2*5*Math.sin(ts*Math.PI*2*.9);hz+=k2*4*Math.sin(ts*Math.PI*2*.9+.6)}
    if(pl.fx==='nod'){hx+=k2*7*Math.max(0,Math.sin(ts*Math.PI*2*.9));hz+=k2*4}
    if(pl.fx==='lean'){sx+=k2*4;sz+=k2*3*Math.sin(ts*Math.PI*2*.7)}
    W._x={head:[hx,h[1],hz],spine:[sx,sp[1],sz]};G.poseX(P.K,W,o.t+t,null,0);P.K.root.position.y=P.y0+dy}
   const z=190-14*sm(t/DUR);G.cam.position.z=z;G.cam.lookAt(0,17.5,0);sub.style.opacity=sm((t-3.6)/.6);G.r.render(G.sc,G.cam)}},{PLAN,DUR});
 const N=Math.round(DUR*fps);for(let i=0;i<N;i++){await p.evaluate(t=>__frame(t),i/fps);await p.screenshot({path:path.join(tmp,String(i).padStart(5,'0')+'.png')});if(i%30===0)console.log('frame',i)}
 await b.close();
 const wav=path.join(tmp,'a.wav');execFileSync('python3',[path.join(__dirname,'group_video_sound.py'),wav,String(DUR)]);
 execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',String(fps),'-i',path.join(tmp,'%05d.png'),'-i',wav,'-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',path.resolve(OUT)]);
 fs.rmSync(tmp,{recursive:true,force:true});console.log('saved',OUT)})();
