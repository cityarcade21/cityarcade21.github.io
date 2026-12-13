// 9명 소개 — 무대에 다 같이 서고, 말하는 사람을 줌인(2026-12-12 개인쇼츠3). roll.py voice가 만든 <작업>/tl.json을 읽어 <작업>/raw/00000.png…를 찍는다.
// 서버를 저장소 뿌리에서 8802로 켜고: node tools/shorts/cast9/roll.js <작업폴더>   (ONLY=10,200 이면 그 프레임만)
// 장면은 tools/characters/group_photo.html(단체사진), 입은 tools/characters/mouth.js(목소리 소리로 음절마다 벌림)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const W=path.resolve(process.argv[2]),PORT=process.env.PORT||8802,T=JSON.parse(fs.readFileSync(W+'/tl.json')),FPS=T.fps,SR=16000;
// 자리(2026-12-12 사용자 선택 A: 줄 맞추지 않고 앞뒤로 겹쳐 섬, 평평한 바닥): [x, z, 몸 돌림]
const POS={oak:[-3,-14,5],deepdark:[5,-11,-12],blackred:[-7.5,-9,15],navis:[1.5,-6,-5],jack:[-4.5,-3,12],ember:[6.5,-2,-15],kay:[-1.2,2,6],bess:[4.2,4,-10],pixie:[-6,5,14]};
const CALM={pixie:{},blackred:{l:'hip',r:'hip'},oak:{l:'hip',r:'hip'},deepdark:{},jack:{l:'hip'},navis:{l:'hip',r:'hip'},ember:{l:'hip'},kay:{l:'clasp',r:'clasp'},bess:{l:'skirt',r:'skirt'}};
// 손동작(2026-12-12 사용자: "꼼짝 않고 있으니 어색, 가끔 움직이고 손동작도"). 줄 번호: [[대사 안 비율, {팔}],..] → 대사 끝 0.3초 뒤 평소 자세로
// 2026-12-13 사용자: 블랙레이 "와. 말 많네."(예전 14번) 삭제 → 그 뒤 번호 하나씩 당김
const GEST={0:[[.05,{r:'fwd'}],[.6,{l:'fwd',r:'fwd'}]],2:[[0,{r:'fwd'}]],3:[[0,{l:'shrug',r:'shrug'}]],4:[[.3,{l:'hip'}]],5:[[0,{l:'point'}]],6:[[0,{l:'hip',r:'hip'}]],
 7:[[0,{l:'wave'}],[.5,{l:'chest'}]],8:[[0,{l:'fold',r:'fold'}]],9:[[0,{l:'wave'}]],11:[[.45,{r:'chin'}]],12:[[0,{r:'fwd'}]],13:[[0,{l:'fold',r:'fold'}]],
 14:[[.3,{r:'fwd'}]],15:[[0,{l:'fold',r:'fold'}]],16:[[.05,{r:'chest'}],[.5,{r:'fwd'}]],17:[[0,{l:'clasp',r:'clasp'}]],18:[[0,{l:'hip',r:'hip'}],[.5,{l:'present',r:'chest'}]],19:[[0,{l:'fwd',r:'fwd'}]],20:[[0,{r:'fwd'}]]};
// 듣는 사람: 가끔 자세 바꿈·반응 [대사 번호, 그 대사 시작에서 몇 초, 인물, {팔}|'alt'] (빈 {}는 평소 자세로)
const NOFOLD={kay:1};   // 케이는 팔짱(fold) 금지(2026-12-13 사용자: 팔 엇갈림이 이상함)
const ALT={pixie:{l:'hip'},blackred:{l:'fold',r:'fold'},oak:{l:'clasp',r:'clasp'},deepdark:{l:'hip'},jack:{l:'hip',r:'hip'},navis:{l:'fold',r:'fold'},ember:{l:'fold',r:'fold'},kay:{l:'hip',r:'hip'},bess:{l:'clasp',r:'clasp'}};
const REACT=[[2,0,'kay',{r:'face'}],[4,-.4,'kay',{}],[3,.4,'navis','alt'],[7,0,'kay','alt'],[8,0,'pixie',{l:'hip'}],[10,0,'jack','alt'],[11,0,'ember','alt'],[13,0,'bess',{r:'face'}],[14,0,'bess',{}],
 [14,0,'navis',{}],[15,.3,'deepdark',{l:'hip',r:'hip'}],[16,0,'jack',{}],[16,0,'ember',{}],[16,.3,'kay',{r:'chin'}],[17,.5,'blackred','alt'],[18,0,'kay',{}]];
// 움직임(2026-12-12 사용자: "미끄러지듯 2D 같다, 블랙레이가 사람을 뚫고 나옴") → 몸 돌리기(turn)와 진짜 걷기(walk: 가는 쪽으로 돌아서 팔다리 저으며 걷고 다시 돌아섬)
// turn: [대사 번호, 몇 초 뒤, 인물, 'turn', 몸 돌림 더함(도), 걸리는 초] / walk: [대사 번호, 몇 초 뒤, 인물, 'walk', [[x,z],..] 지나갈 자리, 끝 몸 돌림]
const MOVE=[[4,.4,'jack','turn',-22,1.2],[5,0,'kay','turn',-14,.8],[7,.3,'ember','turn',16,1.2],[10,.1,'kay','walk',[[-3.7,4]],10],[13,0,'navis','turn',14,1.2],
 [14,.2,'jack','turn',22,1.2],[16,.4,'ember','turn',-28,1.2],[16,.8,'deepdark','turn',-14,1.2],[17,0,'oak','turn',-12,1.0],
 [19,.3,'blackred','walk',[[-11.8,-7.5],[-12,2.5],[-7.2,6.3]],12]];   // 블랙레이: 무리 바깥(왼쪽)으로 돌아 픽시가 비운 앞자리로
const FLY=9;   // 픽시: "안녕~!"과 함께 날아서 나감
const WAVE=[19,0];   // "시간 끝! 다들 수고했어!"에서 블랙레이 빼고 다 같이 손 흔들기
const BLACK=T.lines.find(l=>l.shot==='black').s-.25,N=Math.ceil(BLACK*FPS);
// 소리 다섯 띠(mouth_talk.js와 같음)
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
  for(let len=2;len<=n;len<<=1){const a=-2*Math.PI/len;for(let i=0;i<n;i+=len)for(let k=0;k<len/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k),xr=re[i+k+len/2]*c-im[i+k+len/2]*s,xi=re[i+k+len/2]*s+im[i+k+len/2]*c;re[i+k+len/2]=re[i+k]-xr;im[i+k+len/2]=im[i+k]-xi;re[i+k]+=xr;im[i+k]+=xi}}}
function feats(file){const pcm=execFileSync('ffmpeg',['-v','error','-i',file,'-ac','1','-ar',SR,'-f','f32le','-'],{maxBuffer:1<<28}),x=new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2),n=512,hop=SR/60,F=[];
  for(let p=0;p<x.length;p+=hop){const re=new Float64Array(n),im=new Float64Array(n),s=Math.round(p)-n/2;for(let i=0;i<n;i++){const v=x[s+i]||0;re[i]=v*(.5-.5*Math.cos(2*Math.PI*i/n))}fft(re,im);
    const b=[0,0,0,0,0];for(let k=1;k<n/2;k++){const f=k*SR/n,e=re[k]*re[k]+im[k]*im[k];if(f<150||f>=7500)continue;b[f<500?0:f<900?1:f<1800?2:f<3200?3:4]+=e}F.push(b)}return F}
const EV={};for(const id in POS)EV[id]=[];
T.lines.forEach((l,k)=>{const g=GEST[k];if(!g)return;const d=l.e-l.s;for(const [f,a] of g)EV[l.id].push([l.s-.15+f*d,a]);const nx=T.lines[k+1];if(!(nx&&nx.id===l.id&&GEST[k+1]))EV[l.id].push([l.e+.3,{}])});
for(const [k,o,id,a] of REACT)EV[id].push([T.lines[k].s+o,a==='alt'?ALT[id]:a]);
const MV=MOVE.map(([k,o,id,ty,a,b])=>({id,t:T.lines[k].s+o,ty,a,b})),FL={t:T.lines[FLY].s+.35,d:1.7},WV=[T.lines[WAVE[0]].s,T.lines[WAVE[0]].e];for(const id in EV){if(NOFOLD[id])EV[id]=EV[id].map(([t,g])=>[t,Object.fromEntries(Object.entries(g).map(([s,v])=>[s,v==='fold'?'hip':v]))]);EV[id].sort((a,b)=>a[0]-b[0]);}
const people=Object.entries(POS).map(([id,[x,z,yaw]],n)=>({id,x,z,y:0,yaw,t:n*.9,w:{fin:7,fins:null},head:[0,-yaw*.6,0]}));
const scene={people,title:'',cam:{z:100,y:31,ly:12.5,fov:19}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});console.log(await p.title());
 await p.addScriptTag({url:'/tools/characters/mouth.js'});
 const tracks=T.lines.map(l=>feats(l.wav));
 await p.evaluate(({CALM,tracks,lines,GOALS})=>{const G=__GP;
  for(const P of G.P){const id=P.o.id,K=P.K,Wd=P.W,rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;   // 팔은 자리에 세우기 전에 푼다
   const R={};for(const s of ['l','r'])R[s]=Wd['p'+s]?{...Wd['p'+s]}:s==='r'&&Wd.wand?{r:Wd.wand.r,f:Wd.wand.f,e:Wd.wand.e,t:Wd.wand.t}:{r:Wd.arm,f:Wd.fwd,e:Wd.el,t:0};
   const R0={l:{...R.l},r:{...R.r}};P.S={};for(const g of GOALS[id])for(const s of ['l','r']){const gg=g==='wave'?['wave@-22','wave@22']:[g];P.S[s+g]=gg.map(x=>{G.solveArm(K,Wd,s,x,P.o.t,null,0);const v={...Wd['p'+s]};Wd['p'+s]={...R0[s]};return v})}
   P.R0=R0;for(const s of ['l','r']){const g=CALM[id][s];if(g)R[s]=P.S[s+g][0]}
   K.root.position.copy(rp);K.root.rotation.y=ry;P.R=R;
   const M=K.M,bn=M.meshes.find(m=>m.name==='body').pos.length;let body=null;K.root.traverse(o=>{if(o.isSkinnedMesh&&!body&&o.geometry.attributes.position.count===bn)body=o});
   P.mo=Mouth.setup(M,body.geometry,K.B.head,{id,srgb:1});P.look=0}
  window.__tr=lines.map((l,i)=>{const t=Mouth.track(tracks[i],60,.8);return {open:Array.from(t.open),round:Array.from(t.round)}});
  // 머리 자리(쉬는 자세) 재기: 줌인 카메라 목표
  const v=new G.T.Vector3();window.__H={};for(const P of G.P){P.W.pl=P.R.l;P.W.pr=P.R.r;P.W._x={head:P.o.head,spine:[0,0,0]};G.poseX(P.K,P.W,P.o.t,null,0);P.K.root.updateMatrixWorld(true);P.K.B.head.getWorldPosition(v);__H[P.o.id]=v.toArray()}
 },{CALM,tracks,lines:T.lines,GOALS:Object.fromEntries(Object.keys(POS).map(id=>[id,[...new Set(['wave',...Object.values(CALM[id]),...Object.values(ALT[id]),...REACT.filter(r=>r[2]===id&&r[3]!=='alt').flatMap(r=>Object.values(r[3])),...T.lines.flatMap((l,k)=>l.id===id&&GEST[k]?GEST[k].flatMap(g=>Object.values(g[1])):[])])]]))});
 await p.evaluate(({lines,EV,WAVE,MV,FL,POS})=>{const G=__GP,TH=G.T,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),H0=__H,DG=Math.PI/180;
  // ---- 무대: 그림자 조명·나무 바닥·뒤 벽(카메라가 움직일 때 깊이가 보이게) ----
  const r=G.r;r.shadowMap.enabled=true;r.shadowMap.type=TH.PCFSoftShadowMap;
  G.sc.children.filter(o=>o.isLight).forEach(o=>G.sc.remove(o));G.sc.add(new TH.HemisphereLight(0xdfe6ff,0x3a3046,.55));
  const key=new TH.DirectionalLight(0xfff0dc,.85);key.position.set(-35,70,60);key.castShadow=true;Object.assign(key.shadow.camera,{left:-35,right:35,top:35,bottom:-35,near:1,far:250});key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;G.sc.add(key);
  const rim=new TH.DirectionalLight(0x9db8ff,.55);rim.position.set(20,40,-60);G.sc.add(rim);
  const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new TH.CanvasTexture(c);t.encoding=TH.sRGBEncoding;return t};
  const ft=cv(512,512,(x,w,h)=>{x.fillStyle='#3a2a22';x.fillRect(0,0,w,h);for(let k=0;k<8;k++){x.fillStyle=k%2?'#41302a':'#36271f';x.fillRect(0,k*64,w,62);x.fillStyle='#1d140f';x.fillRect(0,k*64+62,w,2);x.fillRect((k*137)%w,k*64,2,64)}});
  ft.wrapS=ft.wrapT=TH.RepeatWrapping;ft.repeat.set(10,5);
  G.sc.children.filter(o=>o.isMesh&&o.geometry.type==='PlaneGeometry').forEach(o=>G.sc.remove(o));
  const fl=new TH.Mesh(new TH.PlaneGeometry(400,200),new TH.MeshLambertMaterial({map:ft}));fl.rotation.x=-Math.PI/2;fl.position.y=-.02;fl.receiveShadow=true;G.sc.add(fl);
  const wt=cv(1024,512,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#120d2a');g.addColorStop(1,'#3b2c6b');x.fillStyle=g;x.fillRect(0,0,w,h);
    for(let k=0;k<7;k++){const cx=80+k*144,rg=x.createRadialGradient(cx,h*.62,4,cx,h*.62,110);rg.addColorStop(0,'rgba(255,200,240,.55)');rg.addColorStop(1,'rgba(255,200,240,0)');x.fillStyle=rg;x.fillRect(cx-120,h*.62-120,240,240);
     x.fillStyle='rgba(255,255,255,.06)';x.fillRect(cx-3,0,6,h)}});
  const wall=new TH.Mesh(new TH.CylinderGeometry(70,70,90,48,1,true,-Math.PI*.42,Math.PI*.84),new TH.MeshBasicMaterial({map:wt,side:TH.BackSide}));wall.rotation.y=Math.PI;wall.position.set(0,40,40);G.sc.add(wall);
  for(const P of G.P){P.K.root.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=false;o.material.needsUpdate=true}})}
  // ---- 사람 상태(자리·몸 돌림·걷기) ----
  for(const P of G.P){P.b=P.K.root.position.clone();P.by=P.K.root.rotation.y/DG;P.hoff=[H0[P.o.id][0]-P.b.x,H0[P.o.id][1]-P.b.y,H0[P.o.id][2]-P.b.z]}
  const PB={};for(const P of G.P)PB[P.o.id]=P;const SPD=13,TI=.35,TO=.45,STRIDE=13;   // 걷는 빠르기(0.1m/초), 돌아서기·돌아오기 시간, 두 걸음 길이
  const ang=(a,b)=>{let d=b-a;while(d>180)d-=360;while(d<-180)d+=360;return d};
  const stAt=(id,t)=>{const P=PB[id];let x=P.b.x,z=P.b.z,y=P.by,ph=null,amp=0,walk=false,step=0;
   for(const m of MV){if(m.id!==id||t<m.t)continue;const u=t-m.t;
    if(m.ty==='turn'){const k=sm(u/m.b);y+=m.a*k;if(k<1)step=Math.sin(Math.PI*k)}
    else{const pts=[[x,z],...m.a];let segs=[],tot=0;for(let q=1;q<pts.length;q++){const l=Math.hypot(pts[q][0]-pts[q-1][0],pts[q][1]-pts[q-1][1]);segs.push(l);tot+=l}
     const dir=q=>Math.atan2(pts[q+1][0]-pts[q][0],pts[q+1][1]-pts[q][1])/DG,y0=y,tw=tot/SPD;
     if(u<TI){y=y0+ang(y0,dir(0))*sm(u/TI);step=Math.sin(Math.PI*u/TI)*.6}
     else if(u<TI+tw){let d=(u-TI)*SPD,q=0;while(q<segs.length-1&&d>segs[q]){d-=segs[q];q++}const f=Math.min(1,d/segs[q]);x=pts[q][0]+(pts[q+1][0]-pts[q][0])*f;z=pts[q][1]+(pts[q+1][1]-pts[q][1])*f;
      let yy=dir(q);if(q<segs.length-1&&segs[q]-d<3){yy=dir(q)+ang(dir(q),dir(q+1))*sm(1-(segs[q]-d)/3)*.5}if(q>0&&d<3)yy=dir(q)+ang(dir(q),dir(q-1))*sm(1-d/3)*.5;
      y=yy;walk=true;ph=(u-TI)*SPD/STRIDE;amp=Math.min(1,(u-TI)/.25,(TI+tw-u)/.25)}
     else{const e=pts[pts.length-1];x=e[0];z=e[1];const yl=dir(segs.length-1);y=yl+ang(yl,m.b)*sm((u-TI-tw)/TO);step=Math.sin(Math.PI*Math.min(1,(u-TI-tw)/TO))*.6}}}
   let fy=0;if(id==='pixie'&&t>FL.t){const k=sm((t-FL.t)/FL.d);x+=-20*k*k;fy=14*k;y+=-95*Math.min(1,(t-FL.t)/.4)}
   return {x,z,y,ph,amp,walk,step,fy}};
  let TNOW=0;const Hd=id=>{const P=PB[id],s=stAt(id,TNOW);return [s.x+P.hoff[0],P.b.y+P.hoff[1]+s.fy,s.z+P.hoff[2]]};
  // ---- 카메라: 비스듬히 들어가고, 앞사람에 가리지 않는 각도를 고름, 찍는 동안 천천히 돎 ----
  const WIDE={p:[0,31,100],l:[0,12.5,0]};
  const blocked=(cp,h,id,t)=>{for(const P of G.P){const o=P.o.id;if(o===id||(o==='pixie'&&t>FL.t+FL.d))continue;const s=stAt(o,t),top=P.b.y+P.hoff[1]+2.2;
    for(let q=1;q<20;q++){const f=q/20;for(const dy of [0,-3]){const X=cp[0]+(h[0]-cp[0])*f,Y=cp[1]+(h[1]+dy-cp[1])*f,Z=cp[2]+(h[2]-cp[2])*f;if(Y<top&&Math.hypot(X-s.x,Z-s.z)<1.9)return true}}}return false};
  const shot=k=>{const l=lines[k];if(l._c)return l._c;const t=l.s+.2;TNOW=t;const h=Hd(l.id),d0=[WIDE.p[0]-h[0],WIDE.p[1]-h[1],WIDE.p[2]-h[2]],n=Math.hypot(...d0),u=d0.map(v=>v/n),sy=stAt(l.id,t).y,sg=sy>=0?1:-1;
   let best=null;for(const a of [0,8*sg,-8*sg,14*sg,-14*sg]){const c=Math.cos(a*DG),sn=Math.sin(a*DG),dx=u[0]*c+u[2]*sn,dz=-u[0]*sn+u[2]*c,cp=[h[0]+dx*33,h[1]+u[1]*33,h[2]+dz*33];if(!blocked(cp,h,l.id,t)){best=a;break}}
   return l._c={a:best==null?0:best,dir:k%2?1:-1}};
  const close=(k,t)=>{const l=lines[k],c=shot(k);TNOW=t;const h=Hd(l.id),d0=[WIDE.p[0]-h[0],WIDE.p[1]-h[1],WIDE.p[2]-h[2]],n=Math.hypot(...d0),u=d0.map(v=>v/n),a=(c.a+c.dir*1*Math.min(3,(t-l.s)))*DG,cs=Math.cos(a),sn=Math.sin(a);
   const dx=u[0]*cs+u[2]*sn,dz=-u[0]*sn+u[2]*cs;return {p:[h[0]+dx*33,h[1]+u[1]*33,h[2]+dz*33],l:[h[0],h[1]-2.4,h[2]]}};
  const wideAt=t=>{const a=Math.sin(t*.1)*3*DG;return {p:[100*Math.sin(a),31,100*Math.cos(a)],l:[0,12.5,0]}};   // 넓게 볼 때도 천천히 좌우로
  // 블랙레이 끼어들기: 카메라는 소개하는 사람에 그대로, 블랙레이는 화면 밖 목소리·자막만(2026-12-13 사용자 A안. pair()는 둘이 한 화면 B안, 지금 안 씀)
  const isPair=k=>k>0&&lines[k].id==='blackred'&&lines[k].shot==='whip';
  const pair=(k,t)=>{TNOW=t;const a=Hd(lines[k-1].id),b=Hd('blackred'),m=[(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2],dx=a[0]-b[0],dz=a[2]-b[2];
   let best=null;for(let th=-35;th<=35;th+=5){const r=th*DG,lat=Math.abs(dx*Math.cos(r)-dz*Math.sin(r));if(lat<3)continue;if(!best||lat<best.lat)best={r,lat}}
   if(!best)best={r:0,lat:Math.abs(dx)};const D=Math.max(36,(best.lat*1.25+7)/.187),el=.18;
   return {p:[m[0]+Math.sin(best.r)*D*Math.cos(el),m[1]+D*Math.sin(el),m[2]+Math.cos(best.r)*D*Math.cos(el)],l:[m[0],m[1]-2.6,m[2]]}};
  const dur0=l=>l.shot==='whip'?.5:l.shot==='wide'?1.3:.9,dur=dur0,mix=(a,b,k)=>({p:a.p.map((x,i)=>x+(b.p[i]-x)*k),l:a.l.map((x,i)=>x+(b.l[i]-x)*k)});
  const camAt=t=>{let c=wideAt(t);for(let k=0;k<lines.length;k++){const l=lines[k];if(l.shot==='black')break;const st=k===0?0:l.s-dur(l)*.6-.05;if(t<st)break;
     let tg=l.shot==='wide'?wideAt(t):isPair(k)?close(k-1,t):close(k,t);if(k===0){const e=sm((t-l.s)/(l.e-l.s+.5));tg=mix(wideAt(t),close(k,t),.55*e)}
     c=mix(c,tg,sm((t-st)/dur(l)))}TNOW=t;return c};
  const L=(a,b,k)=>({r:a.r+(b.r-a.r)*k,f:a.f+(b.f-a.f)*k,e:a.e+(b.e-a.e)*k,t:a.t+(b.t-a.t)*k});
  // 사람마다 고개 돌림·손 흔들기의 빠르기와 시작 시간을 조금씩 다르게(2026-12-13 사용자: 다 같이 똑같이 움직이면 어색)
  const VR={};G.P.forEach((P,n)=>{const r=q=>{const x=Math.sin((n+1)*12.9898+q*78.233)*43758.5453;return x-Math.floor(x)};
   VR[P.o.id]={lag:.05+.45*r(1),rate:.08+.17*r(2),wd:.5*r(3),wr:.25+.35*r(4),hz:1.15+.8*r(5),ph:6.28*r(6),ar:.3+.25*r(7)}});
  const armOf=(P,s,g,t)=>{if(!g)return P.R[s];const v=P.S[s+g];if(!v)return P.R[s];if(v.length>1){const V=VR[P.o.id],o=.5+.5*Math.sin(t*2*Math.PI*V.hz+V.ph);return L(v[0],v[1],o)}return v[0]};
  window.__frame=t=>{TNOW=t;let sp=null;for(const l of lines)if(t>=l.s-.15&&t<=l.e+.35)sp=l;
   for(const P of G.P){const id=P.o.id,o=P.o,V=VR[id];let op=0,rd=0,nod=0;let spv=null;for(const l of lines)if(t-V.lag>=l.s-.15&&t-V.lag<=l.e+.35)spv=l;
    for(let k=0;k<lines.length;k++){const l=lines[k];if(l.id!==id||t<l.s||t>l.e)continue;const tr=__tr[k],j=Math.round((t-l.s)*60);op=tr.open[j]||0;rd=tr.round[j]||0;
     let em=0;for(let q=j-9;q<=j+9;q++)em+=tr.open[q]||0;nod=1.4*em/19}
    P.mo.set(op,rd);const S=stAt(id,t);
    let tgt=0;if(spv&&spv.id!==id){const hs=Hd(spv.id);tgt=Math.atan2(hs[0]-S.x,hs[2]-S.z)/DG-S.y;while(tgt>180)tgt-=360;while(tgt<-180)tgt+=360;tgt=Math.max(-40,Math.min(40,tgt))}
    else{tgt=Math.max(-30,Math.min(30,-S.y*.6))}   // 말하는 사람 쪽으로(아니면 카메라 쪽으로) 고개
    if(S.walk)tgt=0;P.look+=(tgt-P.look)*V.rate;
    const ev=EV[id];let cur={l:P.R.l,r:P.R.r};
    for(let k=0;k<ev.length;k++){const e=ev[k];if(t<e[0])break;const k2=sm((t-e[0])/V.ar);for(const s of ['l','r'])cur[s]=L(cur[s],armOf(P,s,e[1][s],t),k2)}
    if(id!=='blackred'&&id!=='pixie'&&t>WAVE[0]+V.wd&&t<WAVE[1]+.5+V.wd){const k2=sm((t-WAVE[0]-V.wd)/V.wr)*(1-sm((t-WAVE[1]-V.wd)/(V.wr+.1))),sd=id==='pixie'?'l':(o.x<0?'r':'l');cur[sd]=L(cur[sd],armOf(P,sd,'wave',t),k2)}
    let legs=null,bob=0,spine=[0,0,0];
    if(S.walk){const w=2*Math.PI*S.ph,A=S.amp,sw=Math.sin(w);   // 걷기: 다리 앞뒤, 앞으로 나가는 다리는 무릎 굽힘, 팔은 반대로 흔듦
     legs={l:[24*sw*A,0,A*32*Math.max(0,Math.cos(w)),0],r:[-24*sw*A,0,A*32*Math.max(0,-Math.cos(w)),0]};bob=.22*A*Math.abs(Math.cos(w));spine=[4*A,6*sw*A,0];
     const sw2=k=>({...P.R0[k],f:P.R0[k].f+(k==='l'?-1:1)*22*sw*A});cur={l:L(cur.l,sw2('l'),A),r:L(cur.r,sw2('r'),A)}}
    else if(S.step>0){const q=S.step;legs={l:[10*q,0,16*q,0],r:[0,0,0,0]};bob=.08*q}
    const h=o.head;P.W.pl=cur.l;P.W.pr=cur.r;
    P.W._x={head:[h[0]+nod,P.look,h[2]],spine,legs,flat:legs?1:0};
    P.K.root.position.set(S.x,P.b.y+bob+S.fy,S.z);P.K.root.rotation.y=S.y*DG;P.K.root.visible=!(id==='pixie'&&t>FL.t+FL.d);
    G.poseX(P.K,P.W,o.t,null,0)}
   const c=camAt(t);G.cam.position.fromArray(c.p);G.cam.lookAt(...c.l);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}},{lines:T.lines,EV,WAVE:WV,MV,FL,POS});
 const raw=W+'/raw';fs.mkdirSync(raw,{recursive:true});const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
 for(let i=0;i<N;i++){await p.evaluate(t=>__frame(t),i/FPS);if(only&&!only.includes(i))continue;await p.screenshot({path:path.join(raw,String(i).padStart(5,'0')+'.png')});if(i%120===0)console.log('frame',i,'/',N)}
 await b.close();console.log('raw',N)})();
