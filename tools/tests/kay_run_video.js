// 케이 달리기 후보를 실제 속도 영상(소리 포함)으로 나란히 비교(2026-12-07 어려운 일 7): node tools/tests/kay_run_video.js <저장.mp4> [주소] '[후보 JSON 배열(최대 4)]'
// 후보마다 window.__KR에 덮어쓸 값(sp 달리기 속도 m/s, len 한 주기 길이 더하기, gnd·hop 골반 오르내림 등). 칸마다 앞 3초는 게임 카메라(뒤), 뒤 3초는 옆에서 본 모습.
// 방식은 tools/room1009/record_video.js와 같다: 브라우저 시계를 멈춰 40ms씩 넘기며 찍고(25fps), 소리는 OfflineAudioContext로 받아 ffmpeg로 합친다. 환경 변수 CITY HOUR SECS(한 시점 초, 기본 3)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]||'kayrun.mp4'),BASE=process.argv[3]||'http://127.0.0.1:8802/',C=JSON.parse(process.argv[4]||'[{}]').slice(0,4),N=Math.round(+(process.env.SECS||3)*25);
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'krv-'));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}
  const SR=44100;window.__T0=null;
  window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*180,SR);window.__oac=o;
   Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
   Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
  for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)};
   const sp=P.stop;P.stop=function(w){const c=this.context.currentTime;return sp.call(this,(w==null||w<c)?c:w)}}});
 // 시계를 처음부터 가짜로 둔다(중간에 바꾸면 게임 시간이 튀어 화면이 비었음). 불러오는 동안은 0.5초씩 넘기며 기다린다
 await p.clock.install();
 await p.goto(`${BASE}?city=${process.env.CITY||'manhattan'}&hour=${process.env.HOUR||14}&wx=clear&kay=1`);
 const until=async(fn,n=240)=>{for(let i=0;i<n;i++){await p.clock.runFor(500);await p.waitForTimeout(120);if(await p.evaluate(fn).catch(()=>0))return 1}return 0};
 await until(()=>{const e=document.querySelector('#tapStart');return e&&e.offsetParent});await p.click('#tapStart').catch(()=>{});await p.clock.runFor(800);await p.click('#start').catch(()=>{});
 await until(()=>{const L=document.querySelector('#loading');return (!L||L.hidden)&&window.__walker});for(let i=0;i<6;i++){await p.clock.runFor(500);await p.waitForTimeout(100)}
 await p.keyboard.press('KeyF');if(!await until(()=>window.__walker&&__walker.P&&__walker.P.K,120))errs.push('케이 모델이 안 끼워짐');await p.clock.runFor(800);
 await p.evaluate(()=>{const w=__walker;w.x+=Math.sin(w.h)*9;w.z+=Math.cos(w.h)*9;window.__st={x:w.x,z:w.z,h:w.h};
  const d=document.createElement('div');d.id='krvL';d.style.cssText='position:fixed;left:81px;top:306px;z-index:99999;font:700 15px/1 monospace;color:#fff;background:#000a;padding:4px 6px;border-radius:4px';document.body.appendChild(d)});
 await p.clock.pauseAt(await p.evaluate(()=>Date.now())+200);await p.evaluate(()=>{window.__T0=performance.now()});
 for(let c=0;c<C.length;c++){fs.mkdirSync(path.join(tmp,'c'+c));let k=0;
  for(const [vn,dv] of [['',0],[' side',-Math.PI/2]]){
   for(const k2 of ['KeyW','KeyA','KeyD','ShiftLeft'])await p.keyboard.up(k2);
   await p.evaluate(([kr,c,vn])=>{Object.assign(window.__KR,window.__KR0||(window.__KR0=Object.assign({},window.__KR)),kr);const w=__walker,s=window.__st;w.x=s.x;w.z=s.z;w.h=s.h;w.camYaw=s.h;
    document.getElementById('krvL').textContent=(c+1)+' · '+Math.round(window.__KR.sp*3.6)+'km/h'+vn},[C[c],c,vn]);
   // 걷는 방향은 화면 기준이라, 옆에서 볼 때는 옆 방향 키를 눌러야 처음 방향 그대로 달린다(어느 쪽 키인지는 달려 보고 정함)
   const warm=async key=>{await p.evaluate(()=>{const w=__walker,s=window.__st;w.x=s.x;w.z=s.z;w.h=s.h});await p.keyboard.down(key);await p.keyboard.down('ShiftLeft');
    for(let i=0;i<25;i++){await p.evaluate(dv=>{__walker.camYaw=window.__st.h+dv},dv);await p.clock.runFor(40)}
    return p.evaluate(()=>{const d=__walker.h-window.__st.h;return Math.abs(Math.atan2(Math.sin(d),Math.cos(d)))<.4})};
   let key=dv?'KeyD':'KeyW';if(!await warm(key)){await p.keyboard.up(key);key='KeyA';if(!await warm(key))errs.push('옆모습 방향을 못 맞춤')}
   for(let i=0;i<N;i++){await p.evaluate(dv=>{__walker.camYaw=window.__st.h+dv},dv);await p.clock.runFor(40);await p.waitForTimeout(30);
    await p.screenshot({path:path.join(tmp,'c'+c,String(k++).padStart(4,'0')+'.png'),clip:{x:75,y:300,width:240,height:420}})}}}
 const secs=N*2*.04;
 const wav=await p.evaluate(async secs=>{const o=window.__oac;if(!o)return null;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
  const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
  w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
  let pk=0;for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));pk=Math.max(pk,Math.abs(s));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
  window.__pk=pk;let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs).catch(e=>{errs.push('소리: '+e.message);return null});
 const pk=await p.evaluate(()=>window.__pk||0);await b.close();
 const args=['-loglevel','error','-y'];for(let c=0;c<C.length;c++)args.push('-framerate','25','-i',path.join(tmp,'c'+c,'%04d.png'));
 if(wav){fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));args.push('-i',path.join(tmp,'a.wav'))}
 const n=C.length,lay=['0_0','w0_0','0_h0','w0_h0'].slice(0,n).join('|');
 args.push('-filter_complex',(n>1?`xstack=inputs=${n}:layout=${lay}:fill=black,`:'')+'scale=720:-2,format=yuv420p[v]','-map','[v]');
 if(wav)args.push('-map',n+':a','-c:a','aac','-b:a','128k','-shortest');
 args.push('-c:v','libx264','-crf','20',out);execFileSync('ffmpeg',args);
 fs.rmSync(tmp,{recursive:true,force:true});console.log(JSON.stringify({saved:out,secs,sound:wav?'있음(최대 '+pk.toFixed(3)+')':'없음',errs}))})();
