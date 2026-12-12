// 9명이 게임 목소리로 한 줄씩 말하는 확인 영상(소리 포함, 2026-12-12 입벌림개선1). 입은 목소리 파일의 소리 세기로 움직인다(tools/characters/mouth.js Mouth.track).
// node tools/characters/mouth_talk.js <저장.mp4> [인물,쉼표] [대사 키=welcome_0] [주소]   (서버: python3 -m http.server 8802 --bind 127.0.0.1, ffmpeg 필요)
// 환경값: W H(720×900) ZOOM(1) YAW(12) PEAK(.8 가장 큰 음절에서 벌리는 정도) FRAMES=폴더(프레임 jpg도 남김)
const {chromium}=require('playwright'),{execFileSync,spawn}=require('child_process'),fs=require('fs'),path=require('path');
const out=process.argv[2],ids=(process.argv[3]||'jack,kay,blackred,pixie,navis,deepdark,ember,oak,bess').split(','),key=process.argv[4]||'welcome_0',base=process.argv[5]||'http://127.0.0.1:8802';
const W=+(process.env.W||720),H=+(process.env.H||900),FPS=30,SR=16000,root=path.resolve(__dirname,'../..');
const WHO={jack:['JACK','JACK_LINES'],kay:['KAY','KAY_LINES'],blackred:['BLACKRAY','BLACKRED_LINES'],pixie:['PIXIE','PIXIE_LINES'],navis:['NAVIS','NAVIS_LINES'],deepdark:['DEEPDARK','DEEPDARK_LINES'],ember:['SERENA','SERENA_LINES'],oak:['OAK','OAK_LINES'],bess:['BESS','BESS_LINES']};
// 자막: docs/<이름>_LINES.md에서 '출발 welcome' 같은 제목 아래 n번째 줄 "영어 (한글)"
function lineText(id){const [k,i]=key.split('_'),md=fs.readFileSync(path.join(root,'docs',WHO[id][1]+'.md'),'utf8').split('\n');let on=0;
  for(const l of md){if(/^#+ /.test(l))on=new RegExp('\\b'+k+'\\b').test(l);else if(on){const m=l.match(/^(\d+)\.\s*(?:[★⟳]\s*)?(.+?)\s*\(([^)]*)\)/);if(m&&+m[1]===+i+1)return [m[2],m[3]]}}return ['','']}
// 소리 분석: 60분의 1초마다 다섯 띠(150~500, 500~900, 900~1800, 1800~3200, 3200~7500Hz) 세기
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
  for(let len=2;len<=n;len<<=1){const a=-2*Math.PI/len;for(let i=0;i<n;i+=len)for(let k=0;k<len/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k),xr=re[i+k+len/2]*c-im[i+k+len/2]*s,xi=re[i+k+len/2]*s+im[i+k+len/2]*c;re[i+k+len/2]=re[i+k]-xr;im[i+k+len/2]=im[i+k]-xi;re[i+k]+=xr;im[i+k]+=xi}}}
function feats(file){const pcm=execFileSync('ffmpeg',['-v','error','-i',file,'-ac','1','-ar',SR,'-f','f32le','-'],{maxBuffer:1<<28}),x=new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2),N=512,hop=SR/60,F=[];
  for(let p=0;p<x.length;p+=hop){const re=new Float64Array(N),im=new Float64Array(N),s=Math.round(p)-N/2;for(let i=0;i<N;i++){const v=x[s+i]||0;re[i]=v*(.5-.5*Math.cos(2*Math.PI*i/N))}fft(re,im);
    const b=[0,0,0,0,0];for(let k=1;k<N/2;k++){const f=k*SR/N,e=re[k]*re[k]+im[k]*im[k];if(f<150||f>=7500)continue;b[f<500?0:f<900?1:f<1800?2:f<3200?3:4]+=e}F.push(b)}
  return {F,dur:x.length/SR}}
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:W,height:H}});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto(base+'/tools/characters/mouth_test.html');await p.waitForFunction('window.__ready');
  const tmp=fs.mkdtempSync(path.join(require('os').tmpdir(),'mt-')),clips=[];let T=0;
  for(const id of ids){const f=path.join(root,'sfx',id,key+'.mp3'),{F,dur}=feats(f),tr=await p.evaluate(([F,pk])=>{const t=Mouth.track(F,60,pk);return {open:Array.from(t.open),round:Array.from(t.round)}},[F,+(process.env.PEAK||.8)]);
    clips.push({id,f,t0:T+.45,dur,tr,txt:lineText(id)});T+=.45+dur+.55}
  const vid=path.join(tmp,'v.mp4'),ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',FPS,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18',vid],{stdio:['pipe','inherit','inherit']});
  const nf=Math.ceil(T*FPS);if(process.env.FRAMES)fs.mkdirSync(process.env.FRAMES,{recursive:true});
  for(let i=0;i<nf;i++){const t=i/FPS,c=clips.find(c=>t<c.t0+c.dur+.55)||clips[clips.length-1],u=t-c.t0,k=Math.round(u*60),g=a=>k>=0&&k<a.length?a[k]:0,o=g(c.tr.open);
    let em=0,n=0;for(let j=k-9;j<=k+9;j++){em+=j>=0&&j<c.tr.open.length?c.tr.open[j]:0;n++}em/=n;   // 고개: 말에 힘이 들어갈 때 살짝 끄덕
    const d=await p.evaluate(([o,w,h])=>__mt.talk(o,w,h),[{id:c.id,t:t,open:o,round:g(c.tr.round),nod:2.2*em+.5*Math.sin(t*1.7),turn:1.2*Math.sin(t*.9+1),tilt:.8*Math.sin(t*1.3),zoom:+(process.env.ZOOM||1),yaw:+(process.env.YAW||12),name:WHO[c.id][0],en:u>-.1?c.txt[0]:'',ko:u>-.1?c.txt[1]:''},W,H]);
    const buf=Buffer.from(d.split(',')[1],'base64');if(process.env.FRAMES)fs.writeFileSync(path.join(process.env.FRAMES,String(i).padStart(4,'0')+'.jpg'),buf);
    if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
  const a=['-v','error','-y','-i',vid];clips.forEach(c=>a.push('-i',c.f));
  const fl=clips.map((c,i)=>`[${i+1}:a]adelay=${Math.round(c.t0*1000)}:all=1[a${i}]`).join(';')+';'+clips.map((c,i)=>`[a${i}]`).join('')+`amix=inputs=${clips.length}:normalize=0[a]`;
  execFileSync('ffmpeg',[...a,'-filter_complex',fl,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-t',T.toFixed(2),out]);
  fs.rmSync(tmp,{recursive:true,force:true});console.log(out,T.toFixed(1)+'s',nf+' frames')})();
