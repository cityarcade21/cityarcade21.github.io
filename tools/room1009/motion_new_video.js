// 새 몸짓 시안 이어 붙인 영상(소리: 몸짓마다 Kay 대사 한 줄). LIST=stare,kiss node motion_new_video.js out.mp4  (2026-12-05 모션3)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]);const NAMES={stare:['1. 들이밀고 빤히','word_3'],kiss:['2. 손키스','come_0'],pout:['3. 눈 감고 입술 내밀기','word_7'],beckon:['4-1. 오라는 손짓','come_1'],shoo:['4-2. 가라는 손짓','snap_0'],kick:['5. 차려는 시늉','snap_2'],back1:['뒤돌기 1. 짝다리 + 한 손 허리','word_5'],back2:['뒤돌기 2. 숙여 내밀기 + 두 손 허리','word_9'],back:['뒤돌기','word_9'],nod:['1. 고개 까딱','word_2'],sway:['2. 엉덩이 살랑','word_4'],sline:['3. 옆으로 S라인','word_6'],headback:['4. 고개 젖히고 눈 감기','word_8'],walkaway:['7. 뒤돌아 서 있기','word_10'],hip:['허리 짚기','word_0'],hair:['머리 넘기기','word_1'],fortune:['미래 암시 고개','fortune_0'],silent0:['말 없이 쳐다보기',''],snap0:['고개 홱','snap_1'],come0:['들어오라 고개','come_2'],'spin?full&elg=2':['돌기 2','spin_0'],'spin?full&elg=3':['돌기 3','spin_1'],'spin?full&elg=4':['돌기 4','spin_2'],'spin?full&elg=5':['돌기 5','spin_3'],'spin?pivot':['한 발 축 돌기','spin_4'],'spin?half':['반 바퀴 돌아보기','spin_0']};
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'stp-'));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(()=>{const SR=44100;window.__T0=null;
 window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*420,SR);window.__oac=o;
  Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
  Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)}}});
await p.clock.install();await p.goto('http://127.0.0.1:8811/room1009/?dbg&outfit='+(process.env.OUTFIT||'slip_01')+(process.env.Q?'&'+process.env.Q:''));
for(let i=0;i<120;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.K&&K.ok))break}
const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300);
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg'])try{document.getElementById(id).style.visibility='hidden'}catch(e){}
 const lb=document.createElement('div');lb.id='lb';lb.style.cssText='position:fixed;left:0;right:0;top:70px;text-align:center;color:#fff;font:600 22px sans-serif;text-shadow:0 2px 6px #000;z-index:99';document.body.appendChild(lb);
 K.cam={d:2.84,y:1.44,ly:1.22};K.start();window.__T0=performance.now()});
if(process.env.NOLABEL)await p.evaluate(()=>{window.__nolabel=1;document.getElementById('sub').style.display='none'});
let k=0;const shot=()=>p.screenshot({path:path.join(tmp,String(k++).padStart(5,'0')+'.png')});
for(let i=0;i<10;i++){await p.clock.runFor(40);await shot()}
for(const g of (process.env.LIST||'stare,kiss,pout,beckon,shoo,kick').split(',')){const [nm,v]=NAMES[g];
 await p.evaluate(([g,nm,v])=>{if(!window.__nolabel)document.getElementById('lb').textContent=nm;window.__done=false;
  if(g.startsWith('spin?')){history.replaceState(null,'',location.pathname+'?'+g.slice(5));spin(0,buf('voice/'+v+'.mp3')).then(()=>clearLay(300)).then(()=>{history.replaceState(null,'',location.pathname);window.__done=true});return}
  (v?buf('voice/'+v+'.mp3'):Promise.resolve(null)).then(b=>{if(b)playBuf(b);return GEST[g](b?b.duration*1000:3000)}).then(()=>clearLay(300)).then(()=>{window.__done=true})},[g,nm,v]);
 for(let j=0;j<900;j++){await p.clock.runFor(40);await p.waitForTimeout(5);await shot();if(await p.evaluate(()=>window.__done))break}
 for(let j=0;j<(+process.env.GAP||12);j++){await p.clock.runFor(40);await shot()}}
const secs=k*.04;
const wav=await p.evaluate(async secs=>{const o=window.__oac;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
 const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
 w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
 for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
 let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs);
await b.close();fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));
execFileSync('ffmpeg',['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%05d.png'),'-i',path.join(tmp,'a.wav'),'-c:a','aac','-b:a','128k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','23',out]);
fs.rmSync(tmp,{recursive:true,force:true});console.log('saved',out,secs.toFixed(1)+'s')})();
