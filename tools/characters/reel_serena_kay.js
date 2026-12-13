// 릴스 "세리나가 K에게: 안 작아"(2026-12-13 사용자 선택: 대사 C, 장소 Room1009). 1080×1920, 소리 포함.
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/reel_serena_kay.js <저장.mp4> <목소리폴더> [fps 30]
// 목소리폴더: kay.wav("I wish they were bigger." af_bella 1.05) · ember.wav("They're hot. Trust me, I know heat." af_sarah 1.0), kokoro-onnx
// 배경: room1009/rooms/<ROOM 기본 macau>.svg. ONLY=0,45,90 처럼 주면 그 프레임만 png로 남긴다(미리보기).
// 흐름: 0.4 K 고개 숙여 자기 가슴 내려다보며 한숨 대사 / 2.4 세리나가 K 쪽으로 돌아 손 허리, 대사 / 4.6 K가 세리나를 돌아봄, 세리나는 고개 돌려 딴청
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const [,,OUT='reel_serena_kay.mp4',VD='.',FPS='30']=process.argv,PORT=process.env.PORT||8802,fps=+FPS,DUR=+(process.env.DUR||7),ROOM=process.env.ROOM||'macau';
const SP=fs.mkdtempSync(path.join(os.tmpdir(),'rsk-'));
const VOT={kay:.45,ember:2.5},vo=[],turn={},PCM={};
for(const id in VOT){const w=path.join(SP,id+'.wav');execFileSync('ffmpeg',['-loglevel','error','-y','-i',path.join(VD,id+'.wav'),'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','2',w]);
 const d=+execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',w]).toString();vo.push([VOT[id],w]);turn[id]={s:VOT[id],e:VOT[id]+d};
 const pcm=execFileSync('ffmpeg',['-v','error','-i',w,'-ac','1','-ar','16000','-f','f32le','-'],{maxBuffer:1<<26});PCM[id]=Array.from(new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2));console.log(id,VOT[id],'~',(VOT[id]+d).toFixed(2))}
const SUB=[[turn.kay.s-.1,turn.kay.e+.5,'K','I wish they were bigger.'],[turn.ember.s-.1,turn.ember.e+.9,'SERENA',"They're hot.<br>Trust me, I know heat."]];
// 동작: h=[숙임,돌림,기울임], sp=허리, arms 목표 이름
const EV={
 kay:[{t:.35,h:[+(process.env.KP||34),0,-6],arms:{l:'hip',r:'hip'},d:.5},{t:turn.kay.e+.2,h:[10,0,0],d:.5},{t:turn.ember.e+.1,h:[-6,0,5],d:.35}],
 ember:[{t:2.2,h:[2,0,0],arms:{l:'hip'},d:.45},{t:turn.ember.e+.35,h:[-4,-38,4],sp:[0,6,0],arms:{l:'hip',r:'chin'},d:.5}]};
const track={};for(const id in EV){let arms={},h=[0,0,0],sp=[0,0,0];const L=[{t:0,arms:{},h,sp,d:.3}];
 for(const e of EV[id]){arms={...arms,...(e.arms||{})};for(const k in arms)if(arms[k]==null)delete arms[k];h=e.h||h;sp=e.sp||sp;L.push({t:e.t,arms:{...arms},h,sp,d:e.d||.35})}track[id]=L}
// 마주 섬(2026-12-13 사용자): 세리나는 카메라 정면, K는 세리나 앞에서 등을 보임
const people=[{id:'kay',x:+(process.env.KX||1.6),z:+(process.env.KZ||5.2),yaw:180,t:0,w:{fin:7,fins:null}},{id:'ember',x:0,z:0,yaw:0,t:.9,w:{fin:7,fins:null}}];
// 컷: [시작초, 카메라 종류]. A=K 등 너머로 세리나 정면, Kc=K 얼굴 정면 단독, S=옆모습 둘, Ec=세리나 얼굴 정면 단독, B=세리나 어깨 너머로 K 정면
const CUTS=[[0,'A'],[turn.kay.s-.05,'Kc'],[turn.kay.e+.25,'S'],[turn.ember.s-.05,'Ec'],[turn.ember.e+.15,'B'],[turn.ember.e+1.2,'A']];
const CAM={z0:40,y:13,ly:10,fov:34};
const scene={people,title:'',rise:0,nofloor:1,cam:{z:CAM.z0,y:CAM.y,ly:CAM.ly,fov:CAM.fov}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});console.log(await p.title());
 await p.addScriptTag({url:`http://127.0.0.1:${PORT}/tools/characters/mouth.js`});
 if((process.env.STAGE||'bedroom')==='bedroom')await p.evaluate(`(${require('./reel_room3d.js').toString()})()`);   // 3D 침실
 await p.addStyleTag({content:`html,body{background:${(process.env.STAGE||'bedroom')?'#1a1416':''} url(${process.env.BG||'/room1009/rooms/'+ROOM+'.svg'}) center/cover no-repeat!important}#t{display:none}
  .sub{position:absolute;left:30px;right:95px;bottom:192px;text-align:center;font:800 25px/1.25 'Lilita One',Arial Black,sans-serif;color:#fff;text-shadow:0 2px 0 #000,0 0 10px rgba(0,0,0,.85);opacity:0;z-index:5}
  .sub b{display:block;font-size:15px;letter-spacing:4px;color:#ffcf6a;margin-bottom:4px}.sub.e b{color:#ff6a4a}
  #vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%);z-index:2;pointer-events:none}`});
 await p.evaluate(SUB=>{document.body.insertAdjacentHTML('beforeend','<div id="vg"></div>'+SUB.map((s,i)=>`<div class="sub ${s[2]==='K'?'k':'e'}" id="s${i}"><b>${s[2]}</b>${s[3]}</div>`).join(''))},SUB);
 // 입 모양(목소리 → 초당 60칸)
 await p.evaluate(({PCM,turn})=>{const G=__GP;for(const P of G.P){const id=P.o.id,bn=P.K.M.meshes.find(m=>m.name==='body').pos.length;let body=null;P.K.root.traverse(o=>{if(o.isSkinnedMesh&&!body&&o.geometry.attributes.position.count===bn)body=o});
   P.mo=body?Mouth.setup(P.K.M,body.geometry,P.K.B.head,{id,srgb:1}):null;if(PCM[id])P.tr=Mouth.track(Mouth.feats(new Float32Array(PCM[id]),16000,60),60,.8);P.ts=turn[id]?turn[id].s:null}},{PCM,turn});
 // 카메라 자리: 머리 위치 기준
 await p.evaluate(()=>{const G=__GP,T=G.T;G.sc.updateMatrixWorld(true);const hp=id=>{const P=G.P.find(q=>q.o.id===id),v=new T.Vector3();P.K.B.head.getWorldPosition(v);return [v.x,v.y+.6,v.z]};const K=hp('kay'),E=hp('ember'),a=(v,d)=>v.map((x,i)=>x+d[i]),m=K.map((x,i)=>(x+E[i])/2);
  window.SH={A:{pos:a(K,[-4.6,1.2,14]),look:a(E,[.6,-3.4,0]),fov:30,dr:[.5,0,-1.2]},Kc:{pos:a(K,[-6,-2.6,-6.6]),look:a(K,[0,-1.3,0]),fov:24,dr:[.2,0,.6]},S:{pos:a(m,[26,-2,0]),look:a(m,[0,-4,0]),fov:34,dr:[-1.5,0,0]},
   Ec:{pos:a(E,[-5.2,.4,9.5]),look:a(E,[0,-1.3,0]),fov:24,dr:[.2,0,-.6]},B:{pos:a(E,[8,1.2,-12]),look:a(K,[0,-3.4,0]),fov:34,dr:[.4,0,.8]}}});
 // 팔 자세 미리 풀기
 await p.evaluate(track=>{const G=__GP;for(const P of G.P){const id=P.o.id,K=P.K,W=P.W,R={};const rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;
   for(const s of ['l','r'])R[s]=W['p'+s]?{...W['p'+s]}:{r:W.arm,f:W.fwd,e:W.el,t:0};
   const C={},sv=(s,g)=>{const k=s+g;if(!C[k]){G.solveArm(K,W,s,g,P.o.t,null,0);C[k]={...W['p'+s]};W['p'+s]={...R[s]}}return C[k]};
   for(const e of track[id])for(const s in e.arms)e[s+'P']=sv(s,e.arms[s]);
   K.root.position.copy(rp);K.root.rotation.y=ry;P.R=R;P.TR=track[id]}},track);
 await p.evaluate(({DUR,CAM,SUB,CUTS})=>{const G=__GP,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),L=(a,b,k)=>({r:a.r+(b.r-a.r)*k,f:a.f+(b.f-a.f)*k,e:a.e+(b.e-a.e)*k,t:a.t+(b.t-a.t)*k}),S=Math.sin;
  window.__frame=t=>{for(const P of G.P){const W=P.W,o=P.o,ph=o.t;let arms={l:P.R.l,r:P.R.r},h=[0,0,0],sp=[0,0,0];
    for(const e of P.TR){if(t<e.t)break;const k=sm((t-e.t)/e.d);h=h.map((x,i)=>x+(e.h[i]-x)*k);sp=sp.map((x,i)=>x+(e.sp[i]-x)*k);
     for(const s of ['l','r']){const a=e.arms[s]?e[s+'P']:P.R[s];arms[s]=L(arms[s],a,k)}}
    let op=0,rd=0;if(P.tr&&P.ts!=null){const i=Math.floor((t-P.ts)*60);if(i>=0&&i<P.tr.open.length){op=P.tr.open[i];rd=P.tr.round[i]}}
    const talk=op>0?2.5*op:0,idle=[.6*S(t*1.1*Math.PI+ph),.7*S(t*.9*Math.PI+ph+1)];
    W.pl=arms.l;W.pr=arms.r;const h0=o.head||[0,0,0],s0=o.spine||[0,0,0];W._x={head:[h0[0]+h[0]+talk,h0[1]+h[1],h0[2]+h[2]+idle[1]],spine:[s0[0]+sp[0],s0[1]+sp[1],s0[2]+sp[2]+idle[0]]};
    G.poseX(P.K,W,o.t+t,null,0);if(P.mo)P.mo.set(op,rd)}
   SUB.forEach((s,i)=>{const el=document.getElementById('s'+i),a=Math.min(sm((t-s[0])/.15),1-sm((t-s[1])/.2));el.style.opacity=a;el.style.transform=`translateY(${(1-sm((t-s[0])/.2))*10}px)`});
   let ci=0;for(let i=0;i<CUTS.length;i++)if(t>=CUTS[i][0])ci=i;const c0=CUTS[ci][0],c1=ci+1<CUTS.length?CUTS[ci+1][0]:DUR,u=(t-c0)/(c1-c0),V=window.SH[CUTS[ci][1]];
   G.cam.fov=V.fov;G.cam.updateProjectionMatrix();G.cam.position.set(...V.pos.map((x,i)=>x+V.dr[i]*u));G.cam.lookAt(...V.look);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}},{DUR,CAM,SUB,CUTS});
 const N=Math.round(DUR*fps),fr=path.join(SP,'f');fs.mkdirSync(fr);const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
 for(let i=0;i<N;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>__frame(t),i/fps);await p.screenshot({path:path.join(fr,String(i).padStart(5,'0')+'.png')});if(i%60===0)console.log('frame',i)}
 await b.close();
 if(only){for(const f of fs.readdirSync(fr))fs.copyFileSync(path.join(fr,f),path.resolve(OUT+'_'+f));console.log('frames only');return}
 const a=path.join(SP,'a.wav'),vj=path.join(SP,'vo.json');fs.writeFileSync(vj,JSON.stringify(vo));execFileSync('python3',[path.join(__dirname,'group_video_sound.py'),a,String(DUR),vj],{env:{...process.env,CALM:'1'}});
 execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',String(fps),'-i',path.join(fr,'%05d.png'),'-i',a,'-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',path.resolve(OUT)]);
 fs.rmSync(SP,{recursive:true,force:true});console.log('saved',OUT)})();
