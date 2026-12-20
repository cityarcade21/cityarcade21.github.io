// 케이 팟캐스트 릴스 영상(2026-12-19, 소리 포함): 장면 표(json)의 줄마다 목소리 wav를 이어 붙이고, 입은 목소리로(Mouth.track), 표정·자막은 줄마다 바꾼다.
// node tools/characters/kay_reel/video.js <저장.mp4> <장면.json> <목소리폴더(00.wav…, voice.py가 만든 것)>   (서버: python3 -m http.server 8802 --bind 127.0.0.1)
// 환경값: FPS(30) FROM·TO(초, 일부만) FRAMES=폴더(프레임 jpg도 남김) BASE(주소)
const {chromium}=require('playwright'),{execFileSync,spawn}=require('child_process'),fs=require('fs'),path=require('path');
const [,,out,scn,vo]=process.argv,base=process.env.BASE||'http://127.0.0.1:8802',FPS=+(process.env.FPS||30),SR=16000;
const S=JSON.parse(fs.readFileSync(scn,'utf8'));
// 시간표: 처음 0.4초 쉼, 줄 사이 0.3초, 번호(#1…)가 바뀌는 곳은 0.6초, 끝 1.2초
let t=.4;const segs=S.map((s,i)=>{const f=path.join(vo,String(i).padStart(2,'0')+'.wav'),d=+execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',f]).toString();
  if(i){const p=S[i-1];t+=(s.num||'')!==(p.num||'')?.6:.3}const o={...s,f,t0:t,dur:d};t+=d;return o});const TOTAL=t+1.2;
// 소리 분석(mouth_talk.js와 같음): 60분의 1초마다 다섯 띠 세기
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
  for(let len=2;len<=n;len<<=1){const a=-2*Math.PI/len;for(let i=0;i<n;i+=len)for(let k=0;k<len/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k),xr=re[i+k+len/2]*c-im[i+k+len/2]*s,xi=re[i+k+len/2]*s+im[i+k+len/2]*c;re[i+k+len/2]=re[i+k]-xr;im[i+k+len/2]=im[i+k]-xi;re[i+k]+=xr;im[i+k]+=xi}}}
function feats(file){const pcm=execFileSync('ffmpeg',['-v','error','-i',file,'-ac','1','-ar',SR,'-f','f32le','-'],{maxBuffer:1<<28}),x=new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2),N=512,hop=SR/60,F=[];
  for(let p=0;p<x.length;p+=hop){const re=new Float64Array(N),im=new Float64Array(N),s=Math.round(p)-N/2;for(let i=0;i<N;i++){const v=x[s+i]||0;re[i]=v*(.5-.5*Math.cos(2*Math.PI*i/N))}fft(re,im);
    const b=[0,0,0,0,0];for(let k=1;k<N/2;k++){const f=k*SR/N,e=re[k]*re[k]+im[k]*im[k];if(f<150||f>=7500)continue;b[f<500?0:f<900?1:f<1800?2:f<3200?3:4]+=e}F.push(b)}return F}
(async()=>{const tmp=fs.mkdtempSync(path.join(require('os').tmpdir(),'kr-')),aud=path.join(tmp,'a.wav');
  // 소리 한 줄로 합치기
  const a=['-v','error','-y'];segs.forEach(s=>a.push('-i',s.f));
  const fl=segs.map((s,i)=>`[${i}:a]aresample=24000,adelay=${Math.round(s.t0*1000)}:all=1[a${i}]`).join(';')+';'+segs.map((s,i)=>`[a${i}]`).join('')+`amix=inputs=${segs.length}:normalize=0,apad,atrim=0:${TOTAL.toFixed(3)}[a]`;
  execFileSync('ffmpeg',[...a,'-filter_complex',fl,'-map','[a]','-ar','24000','-ac','1',aud]);
  const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:1950}});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto(base+'/tools/characters/mouth_test.html');await p.waitForFunction('window.__ready');
  await p.addScriptTag({url:base+'/chars/face_expr.js'});await p.addScriptTag({url:base+'/tools/characters/kay_reel/stage.js'});await p.evaluate(()=>KayStage.setup());
  const tr=await p.evaluate(F=>{const t=Mouth.track(F,60,.8);return {open:Array.from(t.open),round:Array.from(t.round)}},feats(aud));
  const vid=path.join(tmp,'v.mp4'),ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',FPS,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18',vid],{stdio:['pipe','inherit','inherit']});
  const F0=Math.round((+process.env.FROM||0)*FPS),F1=Math.min(Math.ceil(TOTAL*FPS),process.env.TO?Math.round(+process.env.TO*FPS):1e9);if(process.env.FRAMES)fs.mkdirSync(process.env.FRAMES,{recursive:true});
  const lerpW=(A,B,k)=>{const o={};for(const q of new Set([...Object.keys(A),...Object.keys(B)]))o[q]=(A[q]||0)*(1-k)+(B[q]||0)*k;return o};
  const WS=await p.evaluate(S=>S.map(s=>KayStage.W(s.face)),S);
  const st=Date.now();
  for(let i=F0;i<F1;i++){const tt=i/FPS;let si=0;for(let j=0;j<segs.length;j++)if(tt>=segs[j].t0-.2)si=j;const sg=segs[si];
    const kf=Math.min(1,Math.max(0,(tt-(sg.t0-.2))/.35)),W=si?lerpW(WS[si-1],WS[si],kf*kf*(3-2*kf)):WS[0];   // 표정은 말보다 0.2초 먼저 0.35초에 걸쳐 바뀜
    const k=Math.round(tt*60),gv=a=>k>=0&&k<a.length?a[k]:0;let em=0,n=0;for(let j=k-9;j<=k+9;j++){em+=j>=0&&j<tr.open.length?tr.open[j]:0;n++}em/=n;
    let ci=0;for(let j=0;j<segs.length;j++)if(tt>=segs[j].t0-.08)ci=j;const cs=segs[ci],capA=ci?1:Math.min(1,Math.max(0,(tt-(cs.t0-.08))/.12));   // 자막은 말 0.08초 전에 바뀜(첫 줄만 서서히)
    const d=await p.evaluate(async o=>(await KayStage.frame(o)).toDataURL('image/jpeg',.9),{t:tt,W,open:gv(tr.open),round:gv(tr.round),nod:2.2*em+.5*Math.sin(tt*1.7),turn:1.2*Math.sin(tt*.9+1),tilt:.8*Math.sin(tt*1.3),cap:cs,capA});
    const buf=Buffer.from(d.split(',')[1],'base64');if(process.env.FRAMES)fs.writeFileSync(path.join(process.env.FRAMES,String(i).padStart(4,'0')+'.jpg'),buf);
    if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%150===0)console.log('프레임',i,'/',F1,Math.round((Date.now()-st)/1000)+'초')}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
  execFileSync('ffmpeg',['-v','error','-y','-i',vid,'-ss',(F0/FPS).toFixed(3),'-i',aud,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',out]);
  fs.rmSync(tmp,{recursive:true,force:true});console.log(out,TOTAL.toFixed(1)+'초',(F1-F0)+'프레임')})();
