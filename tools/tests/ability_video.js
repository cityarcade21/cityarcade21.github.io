// 인물 능력 영상(소리 포함, 2026-12-12): node tools/tests/ability_video.js <저장.mp4> <deepdark|ember> <종류,종류> [주소]
// 방식은 tools/tests/kay_run_video.js와 같다(가짜 시계 40ms씩, 소리는 OfflineAudioContext → ffmpeg). 능력마다 SECS초(기본 4.6)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]||'ability.mp4'),CH=process.argv[3]||'deepdark',KS=(process.argv[4]||'crow').split(','),BASE=process.argv[5]||'http://127.0.0.1:8802/',N=Math.round(+(process.env.SECS||4.6)*25);
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'abv-'));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/\/(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('function abilityKind(){','window.__AB=()=>({abilityUse,player,police,spawnPolice,AB,set stars(v){stars=v},get stars(){return stars}});function abilityKind(){');r.fulfill({response:res,body:t})});
 await p.addInitScript(ch=>{try{localStorage.setItem('ca-player',JSON.stringify({char:ch,pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}
  const SR=44100;window.__T0=null;
  window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*180,SR);window.__oac=o;
   Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
   Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
  for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)};
   const sp=P.stop;P.stop=function(w){const c=this.context.currentTime;return sp.call(this,(w==null||w<c)?c:w)}}},CH);
 await p.clock.install();
 await p.goto(`${BASE}?city=${process.env.CITY||'manhattan'}&hour=${process.env.HOUR||14}&wx=clear&kay=1`);
 const until=async(fn,n=240)=>{for(let i=0;i<n;i++){await p.clock.fastForward(500);await p.waitForTimeout(150);if(await p.evaluate(fn).catch(()=>0))return 1}return 0};
 const T0=Date.now(),lg=m=>process.env.DEBUG&&console.error(((Date.now()-T0)/1000).toFixed(0)+'s '+m);await until(()=>{const e=document.querySelector('#tapStart');return e&&e.offsetParent});lg('tap');await p.click('#tapStart').catch(()=>{});await p.clock.runFor(800);await p.click('#start').catch(()=>{});
 await until(()=>{const L=document.querySelector('#loading');return (!L||L.hidden)&&window.__AB});lg('loaded');for(let i=0;i<8;i++){await p.clock.fastForward(500);await p.waitForTimeout(150)}await p.clock.runFor(400);lg('settled');
 await p.clock.pauseAt(await p.evaluate(()=>Date.now())+200);await p.evaluate(()=>{window.__T0=performance.now()});
 lg('paused');await p.keyboard.down('KeyW');let k=0;
 for(const K of KS){lg('seg '+K+' '+errs.join(';'));
  await p.evaluate(()=>{const T=__AB();T.stars=2;for(let i=0;i<40&&T.police.length<2;i++)T.spawnPolice();const q=T.player;T.police.forEach((c,i)=>{const a=i%2?4:-4,bk=13+i*5;c.x=q.x-Math.sin(q.h)*bk+Math.cos(q.h)*a;c.z=q.z-Math.cos(q.h)*bk-Math.sin(q.h)*a;c.h=q.h;c.speed=q.speed||0;c.blindT=0;c.lostT=0;c.ramT=0})});
  for(let i=0;i<15;i++){await p.clock.runFor(40);await p.waitForTimeout(25);await p.screenshot({path:path.join(tmp,String(k++).padStart(4,'0')+'.png')})}   // 쓰기 전 0.6초
  await p.evaluate(K=>{const T=__AB();T.stars=Math.max(T.stars,2);T.AB.cur=K;T.AB.chase=true;T.AB.ready=10;T.abilityUse();if(T.AB.ready>0)throw new Error('안 써짐 '+K)},K).catch(e=>errs.push(e.message));
  for(let i=0;i<N-15;i++){await p.clock.runFor(40);await p.waitForTimeout(25);await p.screenshot({path:path.join(tmp,String(k++).padStart(4,'0')+'.png')})}}
 const secs=k*.04;
 const wav=await p.evaluate(async secs=>{const o=window.__oac;if(!o)return null;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
  const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
  w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
  let pk=0;for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));pk=Math.max(pk,Math.abs(s));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
  window.__pk=pk;let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs).catch(e=>{errs.push('소리: '+e.message);return null});
 const pk=await p.evaluate(()=>window.__pk||0);await b.close();
 const args=['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%04d.png')];
 if(wav){fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));args.push('-i',path.join(tmp,'a.wav'),'-c:a','aac','-b:a','128k','-shortest')}
 args.push('-vf','scale=720:-2,format=yuv420p','-c:v','libx264','-crf','21',out);execFileSync('ffmpeg',args);
 fs.rmSync(tmp,{recursive:true,force:true});console.log(JSON.stringify({saved:out,secs,sound:wav?'있음(최대 '+pk.toFixed(3)+')':'없음',errs}))})();
