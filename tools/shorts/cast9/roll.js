// 9명 소개 — 무대에 다 같이 서고, 말하는 사람을 줌인(2026-12-12 개인쇼츠3). roll.py voice가 만든 <작업>/tl.json을 읽어 <작업>/raw/00000.png…를 찍는다.
// 서버를 저장소 뿌리에서 8802로 켜고: node tools/shorts/cast9/roll.js <작업폴더>   (ONLY=10,200 이면 그 프레임만)
// 장면은 tools/characters/group_photo.html(단체사진), 입은 tools/characters/mouth.js(목소리 소리로 음절마다 벌림)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const W=path.resolve(process.argv[2]),PORT=process.env.PORT||8802,T=JSON.parse(fs.readFileSync(W+'/tl.json')),FPS=T.fps,SR=16000;
// 자리(2026-12-12 사용자 선택 A: 줄 맞추지 않고 앞뒤로 겹쳐 섬, 평평한 바닥): [x, z, 몸 돌림]
const POS={oak:[-3,-14,5],deepdark:[5,-11,-12],blackred:[-7.5,-9,15],navis:[1.5,-6,-5],jack:[-4.5,-3,12],ember:[6.5,-2,-15],kay:[-1.2,2,6],bess:[4.2,4,-10],pixie:[-6,5,14]};
const CALM={pixie:{},blackred:{l:'hip',r:'hip'},oak:{l:'hip',r:'hip'},deepdark:{},jack:{l:'hip'},navis:{l:'hip',r:'hip'},ember:{l:'hip'},kay:{l:'clasp',r:'clasp'},bess:{l:'skirt',r:'skirt'}};
const BLACK=T.lines.find(l=>l.shot==='black').s-.25,N=Math.ceil(BLACK*FPS);
// 소리 다섯 띠(mouth_talk.js와 같음)
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
  for(let len=2;len<=n;len<<=1){const a=-2*Math.PI/len;for(let i=0;i<n;i+=len)for(let k=0;k<len/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k),xr=re[i+k+len/2]*c-im[i+k+len/2]*s,xi=re[i+k+len/2]*s+im[i+k+len/2]*c;re[i+k+len/2]=re[i+k]-xr;im[i+k+len/2]=im[i+k]-xi;re[i+k]+=xr;im[i+k]+=xi}}}
function feats(file){const pcm=execFileSync('ffmpeg',['-v','error','-i',file,'-ac','1','-ar',SR,'-f','f32le','-'],{maxBuffer:1<<28}),x=new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2),n=512,hop=SR/60,F=[];
  for(let p=0;p<x.length;p+=hop){const re=new Float64Array(n),im=new Float64Array(n),s=Math.round(p)-n/2;for(let i=0;i<n;i++){const v=x[s+i]||0;re[i]=v*(.5-.5*Math.cos(2*Math.PI*i/n))}fft(re,im);
    const b=[0,0,0,0,0];for(let k=1;k<n/2;k++){const f=k*SR/n,e=re[k]*re[k]+im[k]*im[k];if(f<150||f>=7500)continue;b[f<500?0:f<900?1:f<1800?2:f<3200?3:4]+=e}F.push(b)}return F}
const people=Object.entries(POS).map(([id,[x,z,yaw]],n)=>({id,x,z,y:0,yaw,t:n*.9,w:{fin:7,fins:null},head:[0,-yaw*.6,0]}));
const scene={people,title:'',cam:{z:100,y:31,ly:12.5,fov:19}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});console.log(await p.title());
 await p.addScriptTag({url:'/tools/characters/mouth.js'});
 const tracks=T.lines.map(l=>feats(l.wav));
 await p.evaluate(({CALM,tracks,lines})=>{const G=__GP;
  for(const P of G.P){const id=P.o.id,K=P.K,Wd=P.W,rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;   // 팔은 자리에 세우기 전에 푼다
   const R={};for(const s of ['l','r'])R[s]=Wd['p'+s]?{...Wd['p'+s]}:s==='r'&&Wd.wand?{r:Wd.wand.r,f:Wd.wand.f,e:Wd.wand.e,t:Wd.wand.t}:{r:Wd.arm,f:Wd.fwd,e:Wd.el,t:0};
   for(const s of ['l','r']){const g=CALM[id][s];if(g){G.solveArm(K,Wd,s,g,P.o.t,null,0);R[s]={...Wd['p'+s]}}}
   K.root.position.copy(rp);K.root.rotation.y=ry;P.R=R;
   const M=K.M,bn=M.meshes.find(m=>m.name==='body').pos.length;let body=null;K.root.traverse(o=>{if(o.isSkinnedMesh&&!body&&o.geometry.attributes.position.count===bn)body=o});
   P.mo=Mouth.setup(M,body.geometry,K.B.head,{id,srgb:1});P.look=0}
  window.__tr=lines.map((l,i)=>{const t=Mouth.track(tracks[i],60,.8);return {open:Array.from(t.open),round:Array.from(t.round)}});
  // 머리 자리(쉬는 자세) 재기: 줌인 카메라 목표
  const v=new G.T.Vector3();window.__H={};for(const P of G.P){P.W.pl=P.R.l;P.W.pr=P.R.r;P.W._x={head:P.o.head,spine:[0,0,0]};G.poseX(P.K,P.W,P.o.t,null,0);P.K.root.updateMatrixWorld(true);P.K.B.head.getWorldPosition(v);__H[P.o.id]=v.toArray()}
 },{CALM,tracks,lines:T.lines});
 await p.evaluate(({lines})=>{const G=__GP,TH=G.T,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),H=__H,v=new TH.Vector3();
  const WIDE={p:[0,31,100],l:[0,12.5,0]},close=id=>{const h=H[id],d=[WIDE.p[0]-h[0],WIDE.p[1]-h[1],WIDE.p[2]-h[2]],n=Math.hypot(...d);return {p:h.map((x,i)=>x+d[i]/n*25),l:[h[0],h[1]-1.3,h[2]]}};
  const shotAt=k=>{const l=lines[k];return l.shot==='wide'?WIDE:close(l.id)},dur=l=>l.shot==='whip'?.2:l.shot==='wide'?.7:.5;
  const mix=(a,b,k)=>({p:a.p.map((x,i)=>x+(b.p[i]-x)*k),l:a.l.map((x,i)=>x+(b.l[i]-x)*k)});
  const camAt=t=>{let c=WIDE;for(let k=0;k<lines.length;k++){const l=lines[k];if(l.shot==='black')break;const st=k===0?0:l.s-dur(l)*.6-.05;if(t<st)break;
     let tg=shotAt(k);if(k===0){const e=sm((t-l.s)/(l.e-l.s+.5));tg=mix(WIDE,close(l.id),.55*e)}   // 처음: 모두 보이다가 블랙레이 쪽으로 천천히
     if(l.shot==='wide'&&k>0)tg=WIDE;c=mix(c,tg,sm((t-st)/dur(l)))}return c};
  window.__frame=t=>{let sp=null;for(const l of lines)if(t>=l.s-.15&&t<=l.e+.35)sp=l;
   for(const P of G.P){const id=P.o.id,o=P.o,ph=o.t;let op=0,rd=0,nod=0;
    for(let k=0;k<lines.length;k++){const l=lines[k];if(l.id!==id||t<l.s||t>l.e)continue;const tr=__tr[k],j=Math.round((t-l.s)*60);op=tr.open[j]||0;rd=tr.round[j]||0;
     let em=0;for(let q=j-9;q<=j+9;q++)em+=tr.open[q]||0;nod=1.4*em/19}
    P.mo.set(op,rd);
    const tgt=sp&&sp.id!==id?Math.max(-28,Math.min(28,(H[sp.id][0]-H[id][0])*2.2)):0;P.look+=(tgt-P.look)*.18;   // 말하는 사람 쪽으로 고개
    const h=o.head;P.W.pl=P.R.l;P.W.pr=P.R.r;
    P.W._x={head:[h[0]+nod,h[1]+P.look,h[2]],spine:[0,0,0]};
    G.poseX(P.K,P.W,o.t,null,0)}   // 시간을 멈춘 자세(2026-12-12 사용자: 계속 건들거려 어색함)
   const c=camAt(t);G.cam.position.fromArray(c.p);G.cam.lookAt(...c.l);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}},{lines:T.lines});
 const raw=W+'/raw';fs.mkdirSync(raw,{recursive:true});const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
 for(let i=0;i<N;i++){await p.evaluate(t=>__frame(t),i/FPS);if(only&&!only.includes(i))continue;await p.screenshot({path:path.join(raw,String(i).padStart(5,'0')+'.png')});if(i%120===0)console.log('frame',i,'/',N)}
 await b.close();console.log('raw',N)})();
