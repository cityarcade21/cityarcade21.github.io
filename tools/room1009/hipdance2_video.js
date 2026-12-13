// Room1009 베스 엉덩이춤 2판(2026-12-13 룸1009호8): "엉덩이춤2" 세션의 kayShake(브랜치 claude/amazing-wright-odze0l c4a6b90a, 운전 게임 index.html)를
//  hipdance2_shake.js로 떼어 Room1009 뼈에 그대로 씀(K.post 뒤). 앞 6초 → 1초 동안 뒤돌기 → 뒤 → 끝 0.9초 강하게 치기
// 릴스 대결(2026-12-13 엉덩이춤대결1): VW·VH·DSF 화면 크기, NOCAP=1 자막 끔, KEEP=<폴더> 프레임·a.wav 남김 → hipdance_duel.py로 합침
// 사용: 서버 8811 켜고 SC='<kayShake 값 JSON>' VO='[[초,"소리","자막"]]' node tools/room1009/hipdance2_video.js <저장.mp4> "char=bess&fit=suit"
//  보낸 값: {"iso":1,"f":0.55,"els":3,"k":2.5,"rl":15,"sw":0.08,"tw":6,"cs":1,"pbs":0,"ft":3,"fin":0.12,"sq":35,"ln":5,"hl":1,"hand":"head","hit":0.9,"ha":1.8,"hd":1,"ob":2,"up":0.85}
//  신체오류수정1 패치: BJSON=<shoulder_smooth.py(브랜치 claude/laughing-galileo-njhwk0 group/) N60 K.6 R4로 편 suit_game.json>(가로채 씀), AUTOCL 기본 켜짐(0이면 끔)
//  kayShake가 바뀌면 hipdance2_shake.js를 다시 떼어 올 것
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]),q=process.argv[3]||'outfit=slip_01',SHOTS=!!process.env.SHOTS;
(async()=>{const tmp=fs.mkdtempSync(path.join(require('os').tmpdir(),'hv-'));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({viewport:{width:+(process.env.VW||390),height:+(process.env.VH||844)},deviceScaleFactor:+(process.env.DSF||1)});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(()=>{const SR=44100;window.__T0=null;
 window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*60,SR);window.__oac=o;
  Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
  Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)}}
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const sp=P.stop;P.stop=function(w){const c=this.context.currentTime;return sp.call(this,(w==null||w<c)?c:w)}}});
await p.clock.install();
await p.addInitScript(v=>{if(v)window.HC=JSON.parse(v)},process.env.HC||'');await p.addInitScript(v=>{window.PREJS=v},process.env.PREJS?fs.readFileSync(process.env.PREJS,'utf8'):'');await p.addInitScript(v=>{window.NOCOV=v},!!process.env.NOCOV);await p.addInitScript(v=>{window.NOCAP=v},!!process.env.NOCAP);await p.addInitScript(v=>{if(v)window.VO=JSON.parse(v)},process.env.VO||'');await p.addInitScript(v=>{if(v)window.CAM=JSON.parse(v)},process.env.CAM||'');if(process.env.BJSON)await p.route(/chars\/bess\/suit_game\.json/,r=>r.fulfill({status:200,contentType:'application/json',body:fs.readFileSync(process.env.BJSON)}));await p.addInitScript(v=>{if(v)window.AUTOCL=JSON.parse(v)},process.env.AUTOCL||'');await p.addInitScript({path:__dirname+'/hipdance2_shake.js'});await p.addInitScript(v=>{window.SC=JSON.parse(v)},process.env.SC||'{}');if(process.env.XFIT)await p.route(/\/outfits\/list\.json/,async r=>{const res=await r.fetch(),L=await res.json();L.push(JSON.parse(process.env.XFIT));r.fulfill({response:res,json:L})});   // 목록에 없는 옷 한 벌 더(2026-12-13 춤대결3 요가바지): XFIT='{"id":..,"shape":..,"tex":{..}}' + outfit=<id>
if(process.env.CHR){const CD=path.join(__dirname,'../../chars',process.env.CHR);await p.route(/\/chars\/bess\/[^?]+/,r=>{let f=decodeURIComponent(new URL(r.request().url()).pathname.split('/').pop());if(/_game\.json$/.test(f))f=process.env.CHRF||process.env.CHR+'_game.json';r.fulfill({path:path.join(CD,f)})})}   // 다른 인물(2026-12-13 춤대결3): CHR=ember 등. 베스 자리(char=bess&fit=suit)에 chars/<CHR>/ 모델·그림을 끼워 넣음
await p.goto('http://127.0.0.1:8811/room1009/?dbg&room=dance&'+q);
for(let i=0;i<160;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.K&&K.ok))break}
await p.evaluate(()=>{window.__p0=K.BB.pelvis.position.toArray()});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg','sub'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.clock.runFor(1500);
const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300);
await p.evaluate(()=>{window.__T0=performance.now();try{document.getElementById('visit').onclick();for(const id of ['corr','doorL','door','btn','hint','msg','sub','title'])try{document.getElementById(id).style.visibility='hidden'}catch(e){}}catch(e){console.log('room',e.message)}
 const kayShake=window.__shakeInit(),BB=K.BB,c=window.SC,TOT=+(window.TOT||12.6),T0s=.6,TURN=window.TURN||[6.6,7.6];
 const KO={B:BB,py:window.__p0[1],Lt:BB.calf_l.position.length(),Lc:BB.foot_l.position.length(),g2:K.g,root:K.g,heel:K.heel},w={hs:0,hst:0},HIPS={c};window.HIPS=HIPS;
 K.cam=Object.assign(K.cam||{},window.CAM||{d:4.6,y:1.05,ly:.9});if(K.bw)K.bw(true);if(K.cover&&!window.NOCOV)K.cover(true);if(window.PREJS)eval(window.PREJS);   /* PREJS=<파일>: 인물·옷별 옷뚫림 보정(춤대결4: duel_fix_ember.js, duel_fix_kay_tee.js) */   // 치마 깨짐 막기(K.cover, 2026-12-13 룸1009호9: 안 켜면 슬립 앞 밑단이 무릎 사이에서 찢어짐)
 const r0=K.g.rotation.y,orig=K.post;let st=null;window.__done=0;
 K.post=(now,t)=>{orig(now,t);if(st==null)st=t;const u=t-st-T0s;
  if(u>=0&&u<TOT){w.hst=u;w.hs=TOT-u}else{w.hs=0}
  const a=Math.min(1,Math.max(0,(u-TURN[0])/(TURN[1]-TURN[0])));K.g.rotation.y=r0+Math.PI*a*a*(3-2*a);
  kayShake(KO,w,1/25);if(K.mo&&window.__MT){const nt=(performance.now()-window.__T0)/1000;let v=[0,0];for(const m of window.__MT){const i=Math.floor((nt-m.t)*60);if(i>=0&&i<m.tr.open.length)v=[m.tr.open[i],m.tr.round[i]]}K.mo.set(v[0],v[1])}if(u>TOT+1)window.__done=1};
 const VO=window.VO||[];if(VO.length){const a=ac(),cap=document.createElement('div');cap.style.cssText='position:fixed;left:16px;right:16px;bottom:18px;text-align:center;font:600 17px sans-serif;color:#fff;text-shadow:0 1px 3px #000,0 0 8px #000;z-index:99';if(!window.NOCAP)document.body.appendChild(cap);
  for(const [t,u,tx,mo] of VO){fetch(u).then(r=>r.arrayBuffer()).then(x=>a.decodeAudioData(x)).then(bf=>{if(mo&&window.Mouth)(window.__MT=window.__MT||[]).push({t,tr:Mouth.track(Mouth.feats(bf.getChannelData(0),bf.sampleRate,60),60,.8)});   /* 넷째 값 1: 이 녹화 인물의 입을 이 대사에 맞춰 벌림(talk-mouth) */const s=a.createBufferSource(),g=a.createGain();g.gain.value=1.4;s.buffer=bf;s.connect(g).connect(a.destination);s.start(t);
   const t0=window.__T0;const iv=setInterval(()=>{const now=(performance.now()-t0)/1000;if(now>=t&&now<t+bf.duration+.4)cap.textContent=tx;else if(now>=t+bf.duration+.4&&cap.textContent==tx){cap.textContent='';clearInterval(iv)}},40)})}}});
let k=0;const shot=()=>p.screenshot({path:path.join(tmp,String(k++).padStart(5,'0')+'.png')});let after=0;
for(let i=0;i<600;i++){await p.clock.runFor(40);await shot();if(await p.evaluate(()=>window.__done)&&++after>15)break}
const secs=k*.04;
const wav=await p.evaluate(async secs=>{const o=window.__oac;if(!o)return null;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
 const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
 w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
 for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
 let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs);
await b.close();
const args=['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%05d.png')];
if(wav){fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));args.push('-i',path.join(tmp,'a.wav'),'-c:a','aac','-b:a','128k','-shortest')}
args.push('-vf','format=yuv420p','-c:v','libx264','-crf','22',out);execFileSync('ffmpeg',args);
if(SHOTS){const fr=fs.readdirSync(tmp).filter(f=>f.endsWith('.png')).sort();const pick=[0.08,.2,.3,.45,.62,.72,.85].map(x=>fr[Math.floor(x*fr.length)]);execFileSync('python3',['-c',`
import sys
from PIL import Image
ims=[Image.open(f).convert('RGB').resize((195,422)) for f in sys.argv[2:]]
c=Image.new('RGB',(195*len(ims),422))
for i,im in enumerate(ims):c.paste(im,(i*195,0))
c.save(sys.argv[1])`,out.replace('.mp4','_s.png'),...pick.map(f=>path.join(tmp,f))])}
if(process.env.KEEP){fs.mkdirSync(process.env.KEEP,{recursive:true});for(const f of fs.readdirSync(tmp))fs.renameSync(path.join(tmp,f),path.join(process.env.KEEP,f))}if(process.env.FRAMES){fs.mkdirSync(process.env.FRAMES,{recursive:true});for(const f of fs.readdirSync(tmp))if(f.endsWith('.png'))fs.copyFileSync(path.join(tmp,f),path.join(process.env.FRAMES,f))}fs.rmSync(tmp,{recursive:true,force:true});   /* FRAMES=<폴더>: 낱장도 남김(점검용) */console.log('saved',out,secs.toFixed(1)+'s',wav?'sound':'nosound')})();
