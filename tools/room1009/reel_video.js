// Room1009 케이 릴스(세로 1080×1920, 소리 포함) 만들기 — 2026-12-13 비키니5. 비키니4에서 떨림 없이 만든 방식을 도구로 남김.
// 쓰는 법: 저장소 맨 위에서 python3 -m http.server 8811 --bind 127.0.0.1 을 띄운 뒤
//   node tools/room1009/reel_video.js <장면.json> <저장할.mp4>
//   장면.json = [{"g":"m048","ry":0,"z0":[cx,cy,w],"z1":[cx,cy,w]}, ...]  (z는 390×844 화면 좌표: 가운데 x·y와 자를 폭 w, 높이는 w×16/9. 장면 동안 z0→z1로 천천히 밀고 당김. 빼면 전신↔가까이 번갈아)
//   예: tools/room1009/reel_halter.json (케이 흰 홀터 비키니 15초)
//   환경값: OUTFIT(옷, 기본 halter_01) SEC(장면 길이 1.5) START(몸짓 시작 뒤 찍기 시작 2.8초) REST(다음 몸짓 전 기다림 8초) BPM(80) NOMUSIC=1(배경음악 빼기) BASE(주소)
// 떨림 막는 규칙(비키니4에서 찾음, 바꾸지 말 것):
//   ① 시계를 꼭 멈춤(clock.pauseAt) — 안 멈추면 스크린샷 찍는 동안 실제 시간이 흘러 몸짓이 들쭉날쭉
//   ② 프레임 간격 32ms(게임 갱신 16ms의 2배), 영상 125/4 fps — 40ms면 갱신 2·3번이 번갈아 출렁임
//   ③ 앞 몸짓이 끝나 제자리로 돌아온 뒤 다음 몸짓 시작(기다리는 동안 K.stop()으로 그리기 멈춰 빠르게)
//   ④ 확대·이동은 clip 스크린샷이 아니라 화면 전체(배율 3)를 찍고 PIL resize(box=소수점)으로 자름 — clip은 정수로 반올림돼 튐
//   ⑤ 확인: 매 프레임 머리 뼈 위치를 재서 마지막에 "튐" 수를 보여 줌(0이면 고름)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const S=JSON.parse(fs.readFileSync(process.argv[2]));const out=path.resolve(process.argv[3]||'reel.mp4');
const E=process.env,OUTFIT=E.OUTFIT||'halter_01',SEC=+(E.SEC||1.5),START=+(E.START||2.8)*1000,REST=+(E.REST||8)*1000,BPM=+(E.BPM||80);
const base=E.BASE||'http://127.0.0.1:8811/room1009/',DT=32,FPS=125/4,NF=Math.round(SEC*1000/DT),W=390,H=844,DSF=3;
const FULL=[[195,430,390],[195,420,360]],CLOSE=[[195,300,280],[195,280,240]];   // 기본 줌: 전신 천천히 밀기 / 가까이 천천히 밀기
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'reel-'));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:DSF});p.on('pageerror',e=>console.log('ERR',e.message));
await p.clock.install();
await p.goto(base+'?dbg&outfit='+OUTFIT);
for(let i=0;i<200;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.K&&K.ok))break}
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg','sub'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.clock.runFor(4000);
const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300);   // ① 시계 멈춤
let k=0;const boxes=[],heads=[];
for(let si=0;si<S.length;si++){const s=S[si],dz=si%2?CLOSE:FULL,z0=s.z0||dz[0],z1=s.z1||dz[1];
 if(si){await p.evaluate(()=>K.stop());await p.clock.runFor(REST);}   // ③ 제자리 돌아오기 기다림
 const ok=await p.evaluate(([g,ry])=>{if(!R9.GEST[g])return 'no '+g;K.start();K.g.rotation.y=ry*Math.PI/180;R9.GEST[g](6000);return 'ok'},[s.g,s.ry||0]);
 console.log(si,s.g,s.ry||0,ok);await p.clock.runFor(START);
 for(let f=0;f<NF;f++){await p.clock.runFor(DT);   // ② 32ms
  await p.screenshot({path:path.join(tmp,String(k).padStart(5,'0')+'.png')});
  const u=f/(NF-1),e=u*u*(3-2*u),z=[0,1,2].map(i=>z0[i]+(z1[i]-z0[i])*e);boxes.push(z);k++;
  heads.push(await p.evaluate(()=>{let h=null;K.g.traverse(o=>{if(!h&&o.isBone&&/^head$/i.test(o.name))h=o});if(!h)return null;K.g.updateMatrixWorld(true);const v=h.getWorldPosition(new h.position.constructor());return [v.x,v.y,v.z]}))}}
await b.close();
// ⑤ 장면 안에서 머리 속도가 앞뒤 평균의 3배 넘게 튀는 프레임 수
let jump=0;for(let i=2;i<heads.length;i++){if(i%NF<2||!heads[i]||!heads[i-1]||!heads[i-2])continue;
 const d=(a,c)=>Math.hypot(a[0]-c[0],a[1]-c[1],a[2]-c[2]),v1=d(heads[i],heads[i-1]),v0=d(heads[i-1],heads[i-2]);if(Math.max(v0,v1)>1e-4&&(v1>3*v0+1e-3||v0>3*v1+1e-3))jump++}
// ④ 소수점 상자로 잘라 1080×1920
fs.writeFileSync(path.join(tmp,'boxes.json'),JSON.stringify(boxes));
execFileSync('python3',['-I','-c',`import json,sys,os
from PIL import Image
d=sys.argv[1];B=json.load(open(os.path.join(d,'boxes.json')))
for i,(cx,cy,w) in enumerate(B):
  h=w*16/9;s=${DSF};f=os.path.join(d,'%05d.png'%i);im=Image.open(f).convert('RGB')
  im.resize((1080,1920),Image.LANCZOS,box=((cx-w/2)*s,(cy-h/2)*s,(cx+w/2)*s,(cy+h/2)*s)).save(os.path.join(d,'c%05d.png'%i));os.remove(f)`,tmp]);
const secs=k/FPS,args=['-loglevel','error','-y','-framerate','125/4','-i',path.join(tmp,'c%05d.png')];
if(!E.NOMUSIC){fs.writeFileSync(path.join(tmp,'a.wav'),music(secs,S.length));args.push('-i',path.join(tmp,'a.wav'),'-c:a','aac','-b:a','160k','-shortest')}
args.push('-vf','format=yuv420p','-c:v','libx264','-crf','18','-r','125/4',out);execFileSync('ffmpeg',args);
fs.rmSync(tmp,{recursive:true,force:true});console.log('saved',out,secs.toFixed(2)+'s',NF+'프레임×'+S.length+'장면','머리 튐',jump)})();

// 자작 배경음악(저작권 걱정 없음): BPM 박자, 부드러운 화음 + 낮은 북 + 하이햇 + 장면 바뀔 때 반짝 소리
function music(secs,nScene){const SR=44100,n=Math.ceil(secs*SR),L=new Float32Array(n),R=new Float32Array(n),beat=60/BPM;
 const hz=m=>440*Math.pow(2,(m-69)/12),chords=[[57,60,64,67],[53,57,60,64],[48,52,55,59],[55,59,62,65]];   // Am7 Fmaj7 Cmaj7 G7
 const add=(t0,dur,fn,g,pan=0)=>{const a=Math.max(0,Math.floor(t0*SR)),z=Math.min(n,Math.floor((t0+dur)*SR));for(let i=a;i<z;i++){const t=i/SR-t0,v=fn(t)*g;L[i]+=v*(1-pan)/1;R[i]+=v*(1+pan)/1}};
 for(let bar=0;bar*4*beat<secs;bar++){const c=chords[bar%4],t0=bar*4*beat;
  for(const m of c)add(t0,4*beat+.3,t=>Math.sin(2*Math.PI*hz(m)*t)*.6*Math.min(1,t/.25)*Math.exp(-t*.35)+Math.sin(2*Math.PI*hz(m+12)*t)*.12*Math.exp(-t*.8),.045);
  add(t0,4*beat,t=>Math.sin(2*Math.PI*hz(c[0]-12)*t)*Math.exp(-t*.6),.12);   // 베이스
  for(let q=0;q<4;q++){const tb=t0+q*beat;
   add(tb,.35,t=>Math.sin(2*Math.PI*(55+60*Math.exp(-t*30))*t)*Math.exp(-t*9),.35);   // 북
   add(tb+beat/2,.06,t=>(Math.random()*2-1)*Math.exp(-t*60),.05,(q%2?.3:-.3));   // 하이햇
   const arp=c[(q*2+bar)%4]+12;add(tb+beat/2,beat,t=>Math.sin(2*Math.PI*hz(arp)*t)*Math.exp(-t*4),.05,q%2?-.4:.4)}}
 for(let s=1;s<nScene;s++){const t0=s*SEC-.04;for(const [m,dl] of [[88,0],[93,.05],[96,.1]])add(t0+dl,.6,t=>Math.sin(2*Math.PI*hz(m)*t)*Math.exp(-t*7),.05,dl*6-.3)}   // 반짝
 for(let i=0;i<n;i++){const t=i/SR,fade=Math.min(1,t/.4,(secs-t)/.8);L[i]*=fade;R[i]*=fade}
 let mx=0;for(let i=0;i<n;i++)mx=Math.max(mx,Math.abs(L[i]),Math.abs(R[i]));const g=mx>0?.85/mx:1;
 const buf=Buffer.alloc(44+n*4);buf.write('RIFF',0);buf.writeUInt32LE(36+n*4,4);buf.write('WAVEfmt ',8);buf.writeUInt32LE(16,16);buf.writeUInt16LE(1,20);buf.writeUInt16LE(2,22);
 buf.writeUInt32LE(SR,24);buf.writeUInt32LE(SR*4,28);buf.writeUInt16LE(4,32);buf.writeUInt16LE(16,34);buf.write('data',36);buf.writeUInt32LE(n*4,40);
 for(let i=0;i<n;i++){buf.writeInt16LE(Math.round(L[i]*g*32767),44+i*4);buf.writeInt16LE(Math.round(R[i]*g*32767),46+i*4)}return buf}
