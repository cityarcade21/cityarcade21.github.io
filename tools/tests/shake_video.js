// 엉덩이 흔들기를 다른 인물에게 시켜 보는 영상(소리 포함, 2026-12-12): node tools/tests/shake_video.js <저장.mp4> <인물> [주소]
// 방식은 ability_video.js와 같다(가짜 시계 40ms씩, 소리는 OfflineAudioContext → ffmpeg). SECS초(기본 4.6), CJ='{"iso":1,…}'로 HIPS.c 값 덮어쓰기, 뒤쪽 비스듬히 본 모습(DV)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]||'shake.mp4'),CH=process.argv[3]||'kay',BASE=process.argv[4]||'http://127.0.0.1:8802/',N=Math.round(+(process.env.SECS||4.6)*25);
const NAME={kay:'Kay',jack:'Jack',blackred:'Blackred',navis:'Navis',deepdark:'Deepdark',ember:'Serena',oak:'Oak',bess:'Bess'}[CH]||CH;
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'shv-'));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/\/(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('function stepShake(dt){','window.__BS=bessShake;function stepShake(dt){').replace('window.__player=player;','window.__cam=()=>camera;window.__player=player;').replace("'Bess is shaking it',n+","'"+NAME+" is shaking it',n+");r.fulfill({response:res,body:t})});
 await p.addInitScript(ch=>{try{localStorage.setItem('ca-player',JSON.stringify({char:ch,pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}
  const SR=44100;window.__T0=null;
  window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*180,SR);window.__oac=o;
   Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
   Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
  for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)};
   const sp=P.stop;P.stop=function(w){const c=this.context.currentTime;return sp.call(this,(w==null||w<c)?c:w)}}},CH);
 await p.clock.install();
 await p.goto(`${BASE}?city=${process.env.CITY||'manhattan'}&hour=${process.env.HOUR||14}&wx=clear&kay=1&char=${CH}${process.env.FIT?'&fit='+process.env.FIT:''}`);
 const until=async(fn,n=240)=>{for(let i=0;i<n;i++){await p.clock.fastForward(500);await p.waitForTimeout(150);if(await p.evaluate(fn).catch(()=>0))return 1}return 0};
 const T0=Date.now(),lg=m=>process.env.DEBUG&&console.error(((Date.now()-T0)/1000).toFixed(0)+'s '+m);await until(()=>{const e=document.querySelector('#tapStart');return e&&e.offsetParent});await p.click('#tapStart').catch(()=>{});await p.clock.runFor(800);await p.click('#start').catch(()=>{});
 await until(()=>{const L=document.querySelector('#loading');return (!L||L.hidden)&&window.__BS});lg('loaded');for(let i=0;i<8;i++){await p.clock.fastForward(500);await p.waitForTimeout(150)}
 await p.keyboard.press('KeyF');if(!await until(()=>window.__walker&&__walker.P&&__walker.P.K,80))errs.push('걷는 모델 없음');lg('foot');
 // 행인이 많은 보도로 옮기고 카메라를 뒤쪽 비스듬히
 await p.evaluate(dv=>{const w=__walker;let best=null,bd=1e9;for(const q of __peds){if(q.state!=='walk')continue;let n=0;for(const o of __peds)if(Math.hypot(o.x-q.x,o.z-q.z)<25)n++;const d=-n+Math.hypot(q.x-w.x,q.z-w.z)/1000;if(d<bd){bd=d;best=q}}if(best){w.x=best.x+1;w.z=best.z+1}w.camYaw=w.h+dv},+(process.env.DV||Math.PI*.15));
 // 카메라가 벽·사람에 막혀 다가오지 않는 방향을 고른다(8방향 중 인물과 카메라 사이가 가장 먼 쪽)
 {const dv=+(process.env.DV||Math.PI*.15),h0=await p.evaluate(()=>__walker.h);let best=[h0,-1];const ds=[];
  const NS=8;for(let i=0;i<NS;i++){const h=h0+i*Math.PI*2/NS;await p.evaluate(([h,dv])=>{__walker.h=h;__walker.camYaw=h+dv},[h,dv]);for(let j=0;j<4;j++){await p.clock.fastForward(300);await p.waitForTimeout(120)}
   const d=await p.evaluate(()=>{const c=__cam().position,w=__walker;let m=Math.hypot(c.x-w.x,c.z-w.z);for(const q of __peds){const ax=c.x-w.x,az=c.z-w.z,L=Math.hypot(ax,az)||1,t=((q.x-w.x)*ax+(q.z-w.z)*az)/L;if(t>.5&&t<L&&Math.abs(((q.x-w.x)*az-(q.z-w.z)*ax)/L)<.7)m-=3}return m});ds.push([h,d])}
  for(let i=0;i<NS;i++){const sc=ds[i][1]+Math.min(ds[(i+NS/2)%NS][1],ds[i][1]);if(sc>best[1])best=[ds[i][0],sc]}   // 뒤(카메라 쪽)와 앞(행인이 모일 쪽) 둘 다 트인 방향
  await p.evaluate(([h,dv])=>{__walker.h=h;__walker.camYaw=h+dv},[best[0],dv]);lg('cam '+best[1].toFixed(1))}
 for(let i=0;i<6;i++){await p.clock.fastForward(300);await p.waitForTimeout(150)}await p.clock.runFor(400);
 for(let i=0;;i++){try{await p.clock.pauseAt(await p.evaluate(()=>Date.now())+1000*(i+1));break}catch(e){if(i>4)throw e}}   // 여럿 동시에 찍으면 시계가 앞서 나가 '과거로 못 감' 오류가 나서 다시 시도
 await p.evaluate(()=>{window.__T0=performance.now()});let k=0;
 const OR=+(process.env.ORBIT||0),h0=await p.evaluate(()=>__walker.h),dv0=+(process.env.DV||Math.PI*.15);   // ORBIT: 찍는 동안 카메라가 인물 둘레를 ORBIT바퀴 돎(여러 각도, 2026-12-13)
 const shot=async n=>{for(let i=0;i<n;i++){if(OR)await p.evaluate(a=>{__walker.camYaw=a},h0+dv0+OR*2*Math.PI*k/N);await p.clock.runFor(40);await p.waitForTimeout(25);await p.screenshot({path:path.join(tmp,String(k++).padStart(4,'0')+'.png')})}};
 await p.evaluate(()=>{const w=__walker,d=q=>Math.hypot(q.x-w.x,q.z-w.z),fan=new Set(__peds.filter(q=>(q.state==='walk'||q.state==='cross'||q.state==='watch')&&d(q)<__HS.r).sort((a,b)=>d(a)-d(b)).slice(0,__HS.n));
  for(const q of __peds)if(!fan.has(q)&&d(q)<40){q.x+=3000;q.z+=3000}});   // 모일 사람 말고 근처 행인은 멀리 보내 카메라 앞을 지나가지 않게
 if(process.env.STILL){   // STILL=t: 그 순간 자세로 멈춰 머리·손을 가까이 5방향(뒤·뒤옆·옆·앞옆·앞) 찍기(out_0~4.png, 2026-12-13)
  await p.evaluate(c=>{for(const q of __peds)q.x+=5000;window.__hf={t:0,c:Object.assign({},__HS.c,c)};window.__hf.t=c.__t/window.__hf.c.f},Object.assign(JSON.parse(process.env.CJ||'{}'),{__t:+process.env.STILL}));
  const vs=[0,.7,1.57,2.4,3.14];for(let i=0;i<vs.length;i++){await p.evaluate(v=>{__walker.camYaw=__walker.h+v},vs[i]);await p.clock.runFor(1500);await p.waitForTimeout(200);
   const c=await p.evaluate(()=>{const v=new THREE.Vector3();__walker.P.K.B.head.getWorldPosition(v);v.project(__cam());return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]});
   await p.screenshot({path:out.replace(/\.mp4$/,'')+'_'+i+'.png',clip:{x:Math.max(0,c[0]-65),y:Math.max(0,c[1]-60),width:130,height:130}})}
  console.log(JSON.stringify({still:1,errs}));await b.close();return}
 await shot(12);await p.evaluate(c=>{const w=__walker,fx=Math.sin(w.h),fz=Math.cos(w.h);for(const q of __peds){const dx=q.x-w.x,dz=q.z-w.z,d=dx*fx+dz*fz;if(d<0&&Math.hypot(dx,dz)<30){q.x-=2*d*fx;q.z-=2*d*fz}}   // 카메라 쪽(뒤) 행인은 앞으로 옮겨 모일 때 카메라 앞을 지나가지 않게
  Object.assign(__HS.c,c);if(window.__bessFit==='dress')__HS.cd=Object.assign({},__HS.c);__BS()},JSON.parse(process.env.CJ||'{}')).catch(e=>errs.push(e.message));const fans=await p.evaluate(()=>__peds.filter(q=>q.state==='fan').length);await shot(N-12);
 const secs=k*.04;
 const wav=await p.evaluate(async secs=>{const o=window.__oac;if(!o)return null;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
  const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
  w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
  let pk=0;for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));pk=Math.max(pk,Math.abs(s));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
  window.__pk=pk;let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs).catch(e=>{errs.push('소리: '+e.message);return null});
 const pk=await p.evaluate(()=>window.__pk||0);await b.close();
 const args=['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%04d.png')];
 if(wav){fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));args.push('-i',path.join(tmp,'a.wav'),'-c:a','aac','-b:a','128k','-ar','44100','-shortest')}
 args.push('-vf','scale=720:-2,format=yuv420p','-c:v','libx264','-crf','21',out);execFileSync('ffmpeg',args);
 fs.rmSync(tmp,{recursive:true,force:true});console.log(JSON.stringify({saved:out,ch:CH,secs,fans,sound:wav?'있음(최대 '+pk.toFixed(3)+')':'없음',errs}))})();
