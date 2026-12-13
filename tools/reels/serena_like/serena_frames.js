// 세리나 얼굴 프레임: node serena_frames.js <line.mp3> <outdir> <dur초> <말 시작초>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const BGC=+(process.env.BG||0x3a2030);const [,,mp3,OUT,DUR,T0]=process.argv,SR=16000,FPS=30,W=1080,H=1080;fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:W,height:H}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8811/tools/characters/mouth_test.html');await p.waitForFunction('window.__ready',null,{timeout:120000});await p.evaluate(c=>__mt.r.setClearColor(c,1),BGC);if(process.env.SMILE){await p.evaluate(fs.readFileSync(process.env.INJ,'utf8'));await p.evaluate(()=>__smileOn('ember'))}
const pcm=execFileSync('ffmpeg',['-v','error','-i',mp3,'-ac','1','-ar',SR,'-f','f32le','-']),x=Array.from(new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2));
const tr=await p.evaluate(([x,sr])=>{const t=Mouth.track(Mouth.feats(new Float32Array(x),sr,60),60,.8);return {o:Array.from(t.open),r:Array.from(t.round)}},[x,SR]);
const nf=Math.round(+DUR*FPS);for(let i=0;i<nf;i++){const t=i/FPS,k=Math.round((t-+T0)*60),g=a=>k>=0&&k<a.length?a[k]:0;
 if(process.env.SMILE){const u=Math.min(1,Math.max(0,(t-.25)/.6));await p.evaluate(v=>{window.__SMA=v},+process.env.SMILE*u*u*(3-2*u))}
 const d=await p.evaluate(([o,w,h])=>__mt.talk(o,w,h),[{id:'ember',t,open:g(tr.o),round:g(tr.r),nod:(process.env.NOD?+process.env.NOD:0)+.6*Math.sin(t*1.7),turn:(+process.env.TURN||0)+1.2*Math.sin(t*.9+1),tilt:(+process.env.TILT||0)+.8*Math.sin(t*1.3),zoom:+(process.env.ZOOM||.8),yaw:+(process.env.YAW||14)},W,H]);
 fs.writeFileSync(path.join(OUT,String(i).padStart(4,'0')+'.jpg'),Buffer.from(d.split(',')[1],'base64'))}
await b.close();console.log('frames',nf)})();
