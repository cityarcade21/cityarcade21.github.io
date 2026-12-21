// Room1009 가슴·엉덩이 동작만 잘라 붙인 영상(소리 포함) — 2026-12-21 룸1009호15, 사용자 "케이 내리고올리고 돌아서내리고올리고, 옷종류별로1장씩, 1개영상으로, 쓸데없는부분은제외"
// 쓰는 법: 저장소 맨 위에서 python3 -m http.server 8811 --bind 127.0.0.1 을 띄운 뒤
//   node tools/room1009/gesture_reel.js <저장.mp4> <쿼리1> [쿼리2 …]   (쿼리 예: "outfit=slip_01", 엉덩이만: "outfit=suit_01|bshow")
//   옷마다 따로 브라우저를 열어(동시에 JOBS=4개) 가슴 동작(g=boob) 끝나면 바로 돌아서 엉덩이 내밀기(GEST.bshow)를 이어 하게 하고,
//   동작 시작 0.3초 전 ~ 끝 0.3초 뒤만 찍어 붙임. 소리는 record_video.js와 같은 방식(OfflineAudioContext + 가짜 시계)으로 같은 구간만 잘라 합침.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]),Q=process.argv.slice(3),base=process.env.BASE||'http://127.0.0.1:8811/room1009/',JOBS=+(process.env.JOBS||4);
async function clip(q,file){const [qq,mode]=q.split('|'),g=mode||'boob',tmp=fs.mkdtempSync(path.join(os.tmpdir(),'r9g-'));
 const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
 const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});
 await p.addInitScript(()=>{try{localStorage.setItem('r9_fails','2')}catch(e){}
  const SR=44100;window.__T0=null;
  window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*120,SR);window.__oac=o;
   Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
   Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
  for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)}}
  for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const sp=P.stop;P.stop=function(w){const c=this.context.currentTime;return sp.call(this,(w==null||w<c)?c:w)}}});
 await p.clock.install();await p.goto(base+'?dbg&kind=word&g='+g+'&'+qq);
 for(let i=0;i<160;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.K&&K.ok))break}
 await p.evaluate(g=>{const G=window.GEST,o=G[g];G[g]=async d=>{window.__BT=performance.now();const r=await o(d);if(g=='boob'){await new Promise(z=>setTimeout(z,250));await G.bshow()}window.__BE=performance.now();return r}},g);
 await p.click('#visit');await p.clock.runFor(1500);{const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300)}
 await p.evaluate(()=>{window.__T0=performance.now()});
 for(let t=0;t<3;t++){await p.click('#doorL',{position:{x:135,y:300+t*40}});await p.clock.runFor(240)}
 let k=0,t0=null;const PRE=8;const ring=[];   // 시작 전 0.3초(8장)는 고리로 들고 있다가 씀
 for(let i=0;i<4000;i++){await p.clock.runFor(40);const s=await p.evaluate(()=>[window.__BT||0,window.__BE||0,(performance.now()-window.__T0)/1000]);
  const f=path.join(tmp,'r'+(i%PRE)+'.png');
  if(!s[0]){await p.screenshot({path:f});ring.push(f);if(ring.length>PRE)ring.shift();continue}
  if(t0==null){t0=s[2]-ring.length*.04;for(const r of ring)fs.renameSync(r,path.join(tmp,String(k++).padStart(5,'0')+'.png'))}
  await p.screenshot({path:path.join(tmp,String(k++).padStart(5,'0')+'.png')});
  if(s[1]){for(let j=0;j<8;j++){await p.clock.runFor(40);await p.screenshot({path:path.join(tmp,String(k++).padStart(5,'0')+'.png')})}break}}
 const t1=t0+k*.04;
 const wav=await p.evaluate(async([a,z])=>{const o=window.__oac;if(!o)return null;const ab=await o.startRendering();const s0=Math.floor(a*ab.sampleRate),n=Math.min(ab.length-s0,Math.ceil((z-a)*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
  const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
  w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
  for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][s0+i]));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
  let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},[Math.max(0,t0),t1]);
 await b.close();
 const args=['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%05d.png')];
 if(wav){fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));args.push('-i',path.join(tmp,'a.wav'))}else args.push('-f','lavfi','-i','anullsrc=r=44100:cl=stereo');
 args.push('-c:a','aac','-b:a','128k','-ar','44100','-ac','2','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','22','-r','25',file);execFileSync('ffmpeg',args);
 fs.rmSync(tmp,{recursive:true,force:true});console.log('clip',q,(k*.04).toFixed(1)+'s',wav?'소리':'무음')}
(async()=>{const dir=fs.mkdtempSync(path.join(os.tmpdir(),'r9reel-')),files=Q.map((_,i)=>path.join(dir,i+'.mp4'));let n=0;
 await Promise.all(Array.from({length:Math.min(JOBS,Q.length)},async()=>{while(n<Q.length){const i=n++;try{await clip(Q[i],files[i])}catch(e){console.log('실패',Q[i],e.message)}}}));
 const ok=files.filter(f=>fs.existsSync(f));fs.writeFileSync(path.join(dir,'l.txt'),ok.map(f=>"file '"+f+"'").join('\n'));
 execFileSync('ffmpeg',['-loglevel','error','-y','-f','concat','-safe','0','-i',path.join(dir,'l.txt'),'-c','copy',out]);console.log('saved',out,ok.length+'개')})();
