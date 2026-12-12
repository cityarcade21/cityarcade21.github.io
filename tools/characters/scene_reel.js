// 동작·대사·자막 릴스(2026-12-12 "단체5", 사용자 요청 "사진 돌리는 거 말고 동작을 하고 대사도 하고 자막도 넣고"). 15초, 1080×1920, 장면 6개를 잇는다.
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/scene_reel.js <저장.mp4> <목소리폴더> [fps 30]
//   목소리폴더: kay·deepdark·pixie·oak·bess·jack·blackred·ember.wav (게임 목소리 설정 그대로 kokoro-onnx로 만든다. 대사는 아래 SHOTS의 say)
//   확인용: ONLY=0,40,120 (그 프레임만 <저장>_번호.png), SHOT=2 (그 장면만)
// 동작은 pose_lib.js 자세(키포즈) 사이를 섞어 만든다. 사람마다 kps(키포즈들)와 fn(t → {w:[키포즈별 무게], yaw, dx, dz, dy, air, head, spine})을 적는다.
//   팔은 키포즈마다 IK로 풀어 팔 값을 섞고, 몸은 프레임마다 가장 낮은 점을 땅에 붙인다(lowY). fn 안에서 sm(부드럽게)·pu(올랐다 내림)·S·C·PI를 쓴다.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const {P}=require('./pose_lib.js'),{BUILD}=require('./scene_photo.js');
const [,,OUT='scene_reel.mp4',VD='.',FPS='30']=process.argv,PORT=process.env.PORT||8802,fps=+FPS;
const HT={kay:16.7,pixie:15.4,bess:17,jack:18.2,blackred:18.7,navis:17.5,deepdark:17.9,ember:16.9,oak:21.2};
const SW=o=>{if(!o)return o;const r={};for(const k in o)r[k==='l'?'r':k==='r'?'l':k]=o[k];return r};
function mirror(p){const q=JSON.parse(JSON.stringify(p));for(const k of ['ik','hand','legs','cl'])if(q[k])q[k]=SW(q[k]);
  for(const k of ['spine','head','hip','pel'])if(q[k])q[k]=[q[k][0],-(q[k][1]||0),-(q[k][2]||0)];if(q.flat==='l'||q.flat==='r')q.flat=q.flat==='l'?'r':'l';
  for(const t of Object.values(q.ik||{}))if(t&&typeof t==='object'){if(t.d)t.d=[-t.d[0],t.d[1],t.d[2]];for(const k of ['w','p','e'])if(t[k])t[k]=[-t[k][0],t[k][1],t[k][2]]}return q}
const kp=(n,ov)=>({...JSON.parse(JSON.stringify(typeof n==='string'?P[n].p:n)),...(ov||{})});
// 한 사람: kps는 왼쪽에 선 사람 기준으로 적고, mir:1이면 좌우를 바꾼다. 얼굴은 몸 돌림의 45%만큼 카메라 쪽으로
function who(id,x,yaw,kps,fn,o={}){kps=kps.map(k=>{let q=o.mir?mirror(k):JSON.parse(JSON.stringify(k));delete q.prop;delete q.glove;if(id==='pixie'){if(q.ik)delete q.ik.r;if(q.hand)delete q.hand.r}const h=q.head||[0,0,0];q.head=[h[0],(h[1]||0)-.45*yaw,h[2]||0];return q});
  return {id,x,z:o.z||0,yaw,t:o.ph||0,w:{fin:7,fins:null},...kps[0],kps,fn,prop:o.prop,talk:o.talk}}
const GL=c=>[{b:'hand_l',k:'glove',s:.8,c},{b:'hand_r',k:'glove',s:.8,c}];
const run=P.run.p,guard=P.guard.p,jab=P.jab.p,club=P.clubarms.p;
const SHOTS=[
 {d:2.2,stage:'park',span:10,people:[who('kay',0,-18,[run,mirror(run)],`t=>{const ph=t*2*PI*1.6,c=.5+.5*C(ph);return {w:[c,1-c],dz:-9+t*6,air:1.3*Math.abs(C(ph))}}`,{talk:[.35,1.5]})],
  say:[['kay',.35,'Catch me if you can!','잡을 수 있으면 잡아 봐!']]},
 {d:2.5,stage:'gym',span:17,people:[
   who('navis',-3.9,50,[guard,jab],`t=>{const j=Math.max(pu(t,.25,.1,.22),pu(t,.75,.1,.22),pu(t,1.2,.1,.22));return {w:[1-j,j],spine:[-12*pu(t,1.72,.1,.5),0,0],head:[-10*pu(t,1.72,.1,.5),0,0],dy:.35*Math.abs(S(t*PI*4))}}`,{prop:GL(0xd92b2b)}),
   who('blackred',3.9,-50,[guard,kp('guard',{spine:[-20,0,12],head:[-8,0,8]}),jab],`t=>{const d=Math.max(pu(t,.2,.12,.25),pu(t,.7,.12,.25),pu(t,1.15,.12,.25)),c=pu(t,1.66,.09,.32);return {w:[Math.max(0,1-d-c),d,c],dy:.35*Math.abs(S(t*PI*4+1))}}`,{mir:1,prop:GL(0xf0c020),talk:[1.2,2.4]})],
  say:[['blackred',1.15,'Too slow.','너무 느려.']],sfx:[['whoosh',.25],['whoosh',.75],['whoosh',1.2],['whoosh',1.66]]},
 {d:2.6,stage:'club',span:19,people:[
   who('pixie',-3.8,18,[club,kp('clubarms',{legs:{r:[8,4,22,0]},hip:[0,0,-9],spine:[0,0,5],head:[-10,0,-8]})],`t=>{const c=.5+.5*C(t*2*PI*1.5);return {w:[c,1-c],air:1.8*Math.abs(S(t*2*PI*1.5))}}`,{mir:1,talk:[.15,.7]}),
   who('oak',4.0,-16,[P.disco.p,{legs:{l:[12,10,28,0]},flat:1,hip:[0,0,-9],head:[10,0,12],ik:{r:{n:'low',d:[1.5,0,0]},l:'hip'},hand:{r:'point'}}],`t=>{const c=sm(.5+.62*C(t*2*PI));return {w:[c,1-c]}}`,{talk:[.9,2.4]})],
  say:[['pixie',.15,'Wheee!','야호!'],['oak',.9,'I am dancing.','나는 춤추는 중이다.']]},
 {d:2.9,stage:'rooftop',span:14,people:[who('bess',0,0,[P.spin.p,P.jazz.p],`t=>{const k=sm((t-.8)/.3);return {w:[1-k,k],yaw:360*sm(t/1.0),dy:t>1.1?.25*S((t-1.1)*PI*2):0}}`,{talk:[.95,2.7]})],
  say:[['bess',.95,'Ta-da! Flawless.','짜잔! 완벽해.']]},
 {d:2.6,stage:'cafe',span:16,people:[
   who('jack',-3.6,28,[P.coffee.p,kp('coffee',{head:[-2,0,0],spine:[4,0,0],ik:{r:{n:'hold',d:[-.6,3.2,3.6]},l:'hang'},hand:{r:'grip',l:'relax'}})],`t=>{const k=sm((t-.1)/.3)-sm((t-1.5)/.4);return {w:[1-k,k],head:[0,0,6*sm((t-1.6)/.4)]}}`,{prop:[{b:'hand_r',k:'cup'}],talk:[.25,1.0]}),
   who('deepdark',3.6,-28,[P.hiphand.p,{flat:1,hip:[0,0,4],spine:[-6,0,0],head:[-4,-32,0],ik:{r:'fwd',l:'hip'},hand:{r:'open'}}],`t=>{const k=sm((t-.85)/.25);return {w:[1-k,k]}}`,{mir:1,talk:[1.05,2.5]})],
  say:[['jack',.25,'Coffee?','커피 한잔?'],['deepdark',1.05,'I only drink red.','난 빨간 것만 마셔.']]},
 {d:2.2,stage:'street',span:10,up:2,flash:1.55,people:[who('ember',0,-14,[P.hiphand.p,P.selfie.p],`t=>{const k=sm((t-.1)/.45);return {w:[1-k,k]}}`,{prop:[{b:'hand_r',k:'phone'}],talk:[.45,1.35]})],
  say:[['ember',.45,'Say cheese!','자, 치즈!']],sfx:[['click',1.55]]}];
const DUR=SHOTS.reduce((a,s)=>a+s.d,0);
// 카메라: 세로 화면에서 머리가 y 380, 발이 y 1480쯤 오게(자막은 그 아래쪽 글자 안전 영역)
for(const S of SHOTS){const tn=Math.tan(17*Math.PI/180),Hs=Math.max(...S.people.map(p=>HT[p.id]))+(S.up||0),z=Math.max(Hs/(.573*2*tn),S.span*1.08/2/(tn*.5625)),ly=2*z*tn*.271;S.cam={y:+(ly+1.8).toFixed(1),z:+z.toFixed(1),ly:+ly.toFixed(1),lz:0,fov:34}}
const SP=fs.mkdtempSync(path.join(os.tmpdir(),'reel-')),SR=44100;
const wav=(f,a)=>{const n=a.length,b=Buffer.alloc(44+n*4);b.write('RIFF',0);b.writeUInt32LE(36+n*4,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(2,22);b.writeUInt32LE(SR,24);b.writeUInt32LE(SR*4,28);b.writeUInt16LE(4,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(n*4,40);
 for(let i=0;i<n;i++){const v=Math.max(-1,Math.min(1,a[i]))*32767|0;b.writeInt16LE(v,44+i*4);b.writeInt16LE(v,46+i*4)}fs.writeFileSync(f,b)};
let rs=1;const rnd=()=>(rs=(rs*16807)%2147483647)/2147483647*2-1;
{const a=new Float32Array(SR*.22);for(let i=0;i<a.length;i++){const t=i/SR;a[i]=rnd()*(Math.exp(-t*90)+(t>.07?.8*Math.exp(-(t-.07)*70):0))*.9+Math.sin(2*Math.PI*1900*t)*Math.exp(-t*60)*.3}wav(path.join(SP,'click.wav'),a)}
{const a=new Float32Array(SR*.2);let y=0;for(let i=0;i<a.length;i++){const t=i/SR;y+=(rnd()-y)*(.08+.5*t/.2);a[i]=y*Math.sin(Math.PI*t/.2)**2*.5}wav(path.join(SP,'whoosh.wav'),a)}
// 대사: 앞뒤 빈 곳을 자르고 길이를 재서 자막 시간을 정한다
const vo=[],subs=[];let T0=0;
for(const S of SHOTS){S.t0=T0;for(const [id,t,en,ko] of S.say){const w=path.join(SP,id+'.wav');execFileSync('ffmpeg',['-loglevel','error','-y','-i',path.join(VD,id+'.wav'),'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','2',w]);
   const d=+execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',w]).toString();vo.push([T0+t,w]);subs.push({s:T0+t-.05,e:Math.min(T0+S.d,T0+t+d+.35),en,ko});console.log(id,(T0+t).toFixed(2),'~',(T0+t+d).toFixed(2),en)}
  for(const [k,t] of S.sfx||[])vo.push([T0+t,path.join(SP,k+'.wav')]);T0+=S.d}
const ENGINE=({S,subs})=>{const G=__GP,T=G.T,PI=Math.PI,Sn=Math.sin,C=Math.cos,S_=Sn,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),pu=(t,t0,a,b)=>t<t0?0:t<t0+a?sm((t-t0)/a):Math.max(0,1-sm((t-t0-a)/b));
  const sh=G.sc.children.filter(m=>m.isMesh&&m.material.map&&m.geometry.type==='PlaneGeometry'&&m.material.transparent);
  for(const Pn of G.P){const o=Pn.o,K=Pn.K,W=Pn.W,rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;
    const rest=s=>s==='r'&&W.wand?{r:W.wand.r,f:W.wand.f,e:W.wand.e,t:W.wand.t||0}:{r:W.arm,f:W.fwd,e:W.el,t:0};
    Pn.KP=o.kps.map(q=>{W._x={head:q.head,spine:q.spine,legs:q.legs,pel:q.pel,hip:q.hip,cl:q.cl,hand:q.hand,flat:q.flat};W.pl=null;W.pr=null;G.poseX(K,W,o.t,null,0);K.root.updateMatrixWorld(true);const arms={};
      for(const s of ['l','r']){if(q.ik&&q.ik[s]){G.solveArm(K,W,s,q.ik[s],o.t,null,0);arms[s]={...W['p'+s]}}else arms[s]=rest(s)}return {q,arms}});
    K.root.position.copy(rp);K.root.rotation.y=ry;{const S=Sn;Pn.fn=eval(o.fn)}Pn.sh=sh.find(m=>Math.abs(m.position.x-(o.x||0))<.01&&Math.abs(m.position.z-(o.z||0))<.01)}
  const d=document.createElement('div');d.innerHTML='<div id="fl" style="position:absolute;inset:0;background:#fff;opacity:0;z-index:4"></div><div id="sub" style="position:absolute;left:30px;width:415px;bottom:215px;text-align:center;z-index:5;font-family:\'Noto Sans CJK KR\',sans-serif;font-weight:900;line-height:1.25"><div id="en" style="font-size:34px;color:#fff;-webkit-text-stroke:8px #111;paint-order:stroke fill"></div><div id="ko" style="font-size:26px;color:#ffe066;-webkit-text-stroke:6px #111;paint-order:stroke fill;margin-top:2px"></div></div>';document.body.appendChild(d);
  const fl=document.getElementById('fl'),en=document.getElementById('en'),ko=document.getElementById('ko'),cz=S.cam.z;
  window.__frame=tt=>{const t=S.flash&&tt>S.flash?S.flash:tt;
    for(const Pn of G.P){const o=Pn.o,W=Pn.W,K=Pn.K,r=Pn.fn(t),w=r.w,num=(get,n)=>{const out=new Array(n).fill(0);Pn.KP.forEach((k,i)=>{const a=get(k.q);if(a&&w[i])for(let j=0;j<n;j++)out[j]+=w[i]*(a[j]||0)});return out};
      const x={head:num(q=>q.head,3),spine:num(q=>q.spine,3),pel:num(q=>q.pel,3),hip:num(q=>q.hip,3),legs:{l:num(q=>q.legs&&q.legs.l,5),r:num(q=>q.legs&&q.legs.r,5)},cl:{l:num(q=>q.cl&&q.cl.l,2),r:num(q=>q.cl&&q.cl.r,2)}},top=Pn.KP[w.indexOf(Math.max(...w))].q;x.hand=top.hand;x.flat=top.flat;
      if(r.head)x.head=x.head.map((v,i)=>v+r.head[i]);if(r.spine)x.spine=x.spine.map((v,i)=>v+r.spine[i]);
      if(o.talk&&t>=o.talk[0]&&t<=o.talk[1]){x.head[0]+=4*Math.max(0,Sn((t-o.talk[0])*PI*6));x.head[2]+=2}   // 말할 때 고개 까딱
      for(const s of ['l','r']){const a={r:0,f:0,e:0,t:0};Pn.KP.forEach((k,i)=>{for(const c in a)a[c]+=w[i]*k.arms[s][c]});W['p'+s]=a}
      W._x=x;G.poseX(K,W,o.t+t,null,0);K.root.rotation.y=((o.yaw||0)+(r.yaw||0))*PI/180;const px=(o.x||0)+(r.dx||0),pz=(o.z||0)+(r.dz||0),air=(r.air!=null?r.air:Pn.KP.reduce((a,k,i)=>a+w[i]*(k.q.air||0),0))+(r.dy||0);
      K.root.position.set(px,0,pz);K.root.position.y=-G.lowY(K)+air;if(Pn.sh){Pn.sh.position.x=px;Pn.sh.position.z=pz;Pn.sh.scale.setScalar(Math.max(.5,1-air/12))}}
    const g=S.t0+tt,sb=subs.find(q=>g>=q.s&&g<q.e);en.textContent=sb?sb.en:'';ko.textContent=sb?sb.ko:'';
    fl.style.opacity=S.flash&&tt>=S.flash?Math.max(0,.95*Math.exp(-(tt-S.flash)*6)):0;
    G.cam.position.z=cz*(1-.05*tt/S.d);G.cam.lookAt(0,S.cam.ly,0);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),fr=path.join(SP,'f');fs.mkdirSync(fr);
 const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null,one=process.env.SHOT;let n=0;
 for(const [si,S] of SHOTS.entries()){const N=Math.round((S.t0+S.d)*fps)-Math.round(S.t0*fps);if((one!=null&&+one!==si)||(only&&!only.some(i=>i>=n&&i<n+N))){n+=N;continue}
  const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
  const sc={stage:S.stage,cam:S.cam,props:S.props||[],title:'',nofloor:true,t0:S.t0,d:S.d,flash:S.flash,people:S.people};
  await p.addInitScript(s=>{window.__scene=s},sc);await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});
  const t=await p.title();console.log('장면',si,S.stage,t,JSON.stringify(await p.evaluate(()=>window.__info)));
  await p.evaluate(`(${BUILD.toString()})({sc:window.__scene,T:THREE,G:window.__GP})`);await p.evaluate(`(${ENGINE.toString()})(${JSON.stringify({S:sc,subs})})`);
  for(let i=0;i<N;i++,n++){if(only&&!only.includes(n))continue;await p.evaluate(t=>__frame(t),i/fps);await p.screenshot({path:path.join(fr,String(n).padStart(5,'0')+'.png')})}
  await p.close()}
 await b.close();
 if(only||one!=null){if(only){for(const f of fs.readdirSync(fr))fs.copyFileSync(path.join(fr,f),path.resolve(OUT+'_'+f));console.log('frames only');return}}
 const a=path.join(SP,'a.wav'),vj=path.join(SP,'vo.json');fs.writeFileSync(vj,JSON.stringify(vo));execFileSync('python3',[path.join(__dirname,'group_video_sound.py'),a,String(DUR),vj],{env:{...process.env,CALM:process.env.CALM||'1'}});
 execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',String(fps),'-pattern_type','glob','-i',path.join(fr,'*.png'),'-i',a,'-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',path.resolve(OUT)]);
 fs.rmSync(SP,{recursive:true,force:true});console.log('저장',OUT,DUR+'초')})();
