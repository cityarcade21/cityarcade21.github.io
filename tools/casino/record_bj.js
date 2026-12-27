// 카지노 블랙잭 한 판 영상(소리 포함) — 2026-12-27 카지노딜러액션1. tools/room1009/record_video.js와 같은 방식(가짜 시계 25fps + OfflineAudioContext)
// 쓰는 법: 저장소 맨 위에서 python3 -m http.server 8811 --bind 127.0.0.1 을 띄운 뒤
//   node tools/casino/record_bj.js <저장할.mp4> [쿼리, 예: "bshow=1"] [결과 뒤 찍을 초, 기본 11]
// 목소리(new Audio)는 가짜 시계에 맞는 가짜 Audio로 바꿔 언제 무엇을 틀었는지 적어 두고, 끝에 ffmpeg로 배경음악 위에 얹는다
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]||'casino_bj.mp4'),q=process.argv[3]||'',TAIL=+(process.argv[4]||11),base='http://127.0.0.1:8811/casino/',ROOT=path.resolve(__dirname,'../..');
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'cbj-'));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});
await p.addInitScript(()=>{const SR=44100;window.__T0=null;window.__plays=[];const now=()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000),OAC=window.OfflineAudioContext;
 window.AudioContext=window.webkitAudioContext=function(){const o=new OAC(2,SR*180,SR);window.__oac=o;
  Object.defineProperty(o,'currentTime',{get:now});Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)}
  const sp=P.stop;P.stop=function(w){const c=this.context.currentTime;return sp.call(this,(w==null||w<c)?c:w)}}
 window.Audio=class{constructor(u){this.src=new URL(u,location.href).href;this.volume=1;this.duration=NaN;this._s=null;this._c=0;this._p=null;
   fetch(this.src).then(r=>r.ok?r.arrayBuffer():Promise.reject()).then(a=>new Promise((y,n)=>new OAC(1,1,SR).decodeAudioData(a,y,n))).then(x=>{this.duration=x.duration}).catch(()=>{this.duration=0})}
  get currentTime(){return this._s==null?this._c:Math.min(this.duration||1e9,(performance.now()-this._s)/1000)}set currentTime(v){this._c=v;if(this._s!=null)this._s=performance.now()-v*1000}
  get ended(){return this._s!=null&&this.duration>=0&&this.currentTime>=this.duration}get paused(){return this._s==null||this.ended}
  play(){if(this._p&&!this.ended)this._p.e=now();this._s=performance.now()-this._c*1000;if(this.duration!==0&&window.__T0!=null){this._p={u:this.src,t:now(),v:this.volume,e:null};window.__plays.push(this._p)}return Promise.resolve()}
  pause(){if(this._s!=null){this._c=this.currentTime;if(this._p&&!this.ended)this._p.e=now();this._s=null}}addEventListener(){}removeEventListener(){}load(){}}});
await p.clock.install();await p.goto(base+(q?'?'+q:''));
for(let i=0;i<120;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>{try{const d=tables.find(t=>t.name==='BLACKJACK').g.dealer;return !!(d&&d.K)}catch(e){return false}}))break}
await p.evaluate(()=>document.getElementById('ttlGo').click());for(let i=0;i<6;i++){await p.clock.runFor(500);await p.waitForTimeout(100)}
await p.evaluate(()=>openTable());for(let i=0;i<6;i++){await p.clock.runFor(500);await p.waitForTimeout(100)}
const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300);await p.evaluate(()=>{window.__T0=performance.now()});
let k=0;const shot=async()=>{await p.clock.runFor(40);await p.screenshot({path:path.join(tmp,String(k++).padStart(5,'0')+'.png')})};
for(let i=0;i<20;i++)await shot();await p.evaluate(()=>{document.querySelector('.chip[data-v="25"]').click();document.getElementById('deal').click()});
let done=0;for(let i=0;i<2500;i++){await shot();const s=await p.evaluate(()=>{if(st==='play'&&!busy)document.getElementById('stand').click();return st});if(s==='done'&&++done>TAIL*25)break}
const secs=k*0.04,plays=await p.evaluate(()=>window.__plays);
const wav=await p.evaluate(async secs=>{const o=window.__oac;if(!o)return null;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
 const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
 w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
 for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
 let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs);
await b.close();
const args=['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%05d.png')],ins=[];
if(wav){fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));args.push('-i',path.join(tmp,'a.wav'));ins.push('[1:a]anull[m0]')}
const V=plays.map(x=>({...x,f:path.join(ROOT,decodeURIComponent(new URL(x.u).pathname))})).filter(x=>fs.existsSync(x.f));
V.forEach((x,i)=>{args.push('-i',x.f);const n=ins.length+1;ins.push(`[${n}:a]${x.e!=null?`atrim=0:${Math.max(.05,x.e-x.t).toFixed(3)},`:''}volume=${x.v},adelay=${Math.round(x.t*1000)}:all=1[m${n-1}]`)});
if(ins.length){args.push('-filter_complex',ins.join(';')+';'+ins.map((_,i)=>`[m${i}]`).join('')+`amix=inputs=${ins.length}:normalize=0:duration=longest[a]`,'-map','0:v','-map','[a]','-c:a','aac','-b:a','128k','-t',secs.toFixed(2))}
args.push('-vf','format=yuv420p','-c:v','libx264','-crf','22',out);execFileSync('ffmpeg',args);
fs.rmSync(tmp,{recursive:true,force:true});console.log('saved',out,secs.toFixed(1)+'s','배경 소리',wav?'있음':'없음','목소리',V.length+'개',plays.map(x=>x.t.toFixed(1)+' '+x.u.split('/').slice(-2).join('/')).join(' | '))})();
