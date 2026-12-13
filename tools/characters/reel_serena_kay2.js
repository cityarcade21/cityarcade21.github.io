// 릴스 2 "세리나: 나 가슴 안 작아"(2026-12-13 사용자 요청). 세리나가 코트를 벌리지만 K 등에 가려 안 보임. 호흡 길게, 카메라 여러 각도.
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/reel_serena_kay2.js <저장.mp4> <목소리폴더> [fps 30]
// 목소리폴더(kokoro-onnx): ember1.wav "My chest isn't small." af_sarah 1.0 · kay1.wav "Who said it was? Nobody said your chest was small." af_bella 1.05
//   · ember2.wav "Wanna see?" af_sarah 1.0 · kay2.wav "Oh my God! Don't! Put it back on, quick!" af_bella 1.1
// 배경은 3D 침실(tools/characters/reel_room3d.js). ONLY=0,45,90 처럼 주면 그 프레임만 png로(미리보기).
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const [,,OUT='reel_serena_kay2.mp4',VD='.',FPS='30']=process.argv,PORT=process.env.PORT||8802,fps=+FPS;
const SP=fs.mkdtempSync(path.join(os.tmpdir(),'rsk2-'));
// 대사 차례(앞 대사 끝 + 쉼). 호흡을 길게(사용자 요청)
const ORDER=[['ember1','ember',1.4],['kay1','kay',1.2],['ember2','ember',1.3],['kay2','kay',.95]],vo=[],L={},PCM={};let t=0;
for(const [k,id,gap] of ORDER){const w=path.join(SP,k+'.wav');execFileSync('ffmpeg',['-loglevel','error','-y','-i',path.join(VD,k+'.wav'),'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','2',w]);
 const d=+execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',w]).toString();
 if(k==='kay2')t+=.65;   // 코트 벌린 뒤 K가 얼어붙는 틈
 const s=t+gap;vo.push([s,w]);L[k]={id,s,e:s+d};t=s+d;
 const pcm=execFileSync('ffmpeg',['-v','error','-i',w,'-ac','1','-ar','16000','-f','f32le','-'],{maxBuffer:1<<26});PCM[k]=Array.from(new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2));console.log(k,s.toFixed(2),'~',(s+d).toFixed(2))}
const COAT=L.ember2.e+.45,CLOSE=L.kay2.e+.45,DUR=+(process.env.DUR||15);
const SUB=[['ember1','SERENA',"My chest isn't small."],['kay1','K','Who said it was?<br>Nobody said your chest was small.'],['ember2','SERENA','Wanna see?'],['kay2','K',"Oh my God! Don't!<br>Put it back on, quick!"]].map(([k,n,s])=>[L[k].s-.1,L[k].e+.6,n,s]);
// 동작: h=[숙임,돌림,기울임], sp=허리[숙임,돌림,기울임], arms 목표(이름 또는 {n,d})
const OPEN={l:{n:'chest',d:[1.7,.2,.9]},r:{n:'chest',d:[-1.7,.2,.9]}};   // 코트 자락을 잡고 양옆으로 벌림
const EV={
 ember:[{t:L.ember1.s-.15,h:[-7,0,3],arms:{l:'hip'},d:.4},{t:L.ember1.e+.3,h:[0,0,0],d:.6},{t:L.ember2.s-.2,h:[-3,0,9],d:.4},
   {t:COAT,h:[+(process.env.EP||1),+(process.env.EYW||0),2],sp:[-3,0,0],arms:OPEN,d:.55},{t:CLOSE,h:[2,-16,0],sp:[0,0,0],arms:{l:'hip',r:null},d:.6}],
 kay:[{t:L.ember1.e+.25,h:[-2,0,-9],d:.5},{t:L.kay1.s,h:[0,0,5],arms:{l:'shrug',r:'shrug'},d:.4},{t:L.kay1.e+.3,h:[0,0,0],arms:{l:null,r:null},d:.6},
   {t:COAT+.15,h:[+(process.env.KP2||26),+(process.env.KYW||0),0],sp:[-5,0,0],arms:{l:'fwd',r:'fwd'},d:.3},{t:CLOSE+.1,h:[8,0,0],sp:[0,0,0],arms:{l:null,r:null},d:.7}]};
const track={};for(const id in EV){let arms={},h=[0,0,0],sp=[0,0,0];const T0=[{t:0,arms:{},h,sp,d:.3}];
 for(const e of EV[id]){arms={...arms,...(e.arms||{})};for(const k in arms)if(arms[k]==null)delete arms[k];h=e.h||h;sp=e.sp||sp;T0.push({t:e.t,arms:{...arms},h,sp,d:e.d||.35})}track[id]=T0}
const people=[{id:'kay',x:1.6,z:5.2,yaw:180,t:0,w:{fin:7,fins:null}},{id:'ember',x:0,z:0,yaw:0,t:.9,w:{fin:7,fins:null}}];
// 컷: A=K 등 너머 세리나 정면, A2=K 등 바로 뒤(K 몸이 세리나 가슴을 가림), Kc=K 얼굴 단독, S=옆모습 둘, Sw=옆 넓게, Ec=세리나 얼굴 단독, Ec2=더 가까이, B=세리나 등 너머 K 정면, H=위에서 비스듬히
const CUTS=[[0,'H'],[.5,'A'],[L.ember1.s,'Ec'],[L.ember1.e+.35,'Kc'],[L.kay1.s+1.2,'S'],[L.kay1.e+.4,'A'],[L.ember2.s-.2,'Ec2'],[COAT-.05,'A2'],[L.kay2.s-.1,'Kc'],[L.kay2.s+1.0,'B'],[CLOSE+.2,'Sw']];
const scene={people,title:'',rise:0,nofloor:1,cam:{z:40,y:13,ly:10,fov:34}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});console.log(await p.title());
 await p.addScriptTag({url:`http://127.0.0.1:${PORT}/tools/characters/mouth.js`});
 await p.evaluate(`(${require('./reel_room3d.js').toString()})()`);
 await p.addStyleTag({content:`html,body{background:#1a1416!important}#t{display:none}
  .sub{position:absolute;left:30px;right:95px;bottom:192px;text-align:center;font:800 25px/1.25 'Lilita One',Arial Black,sans-serif;color:#fff;text-shadow:0 2px 0 #000,0 0 10px rgba(0,0,0,.85);opacity:0;z-index:5}
  .sub b{display:block;font-size:15px;letter-spacing:4px;color:#ffcf6a;margin-bottom:4px}.sub.e b{color:#ff6a4a}
  #vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%);z-index:2;pointer-events:none}`});
 await p.evaluate(SUB=>{document.body.insertAdjacentHTML('beforeend','<div id="vg"></div>'+SUB.map((s,i)=>`<div class="sub ${s[2]==='K'?'k':'e'}" id="s${i}"><b>${s[2]}</b>${s[3]}</div>`).join(''))},SUB);
 // 입 모양: 대사마다 목소리 → 초당 60칸
 await p.evaluate(({PCM,L})=>{const G=__GP;for(const P of G.P){const id=P.o.id,bn=P.K.M.meshes.find(m=>m.name==='body').pos.length;let body=null;P.K.root.traverse(o=>{if(o.isSkinnedMesh&&!body&&o.geometry.attributes.position.count===bn)body=o});
   P.mo=body?Mouth.setup(P.K.M,body.geometry,P.K.B.head,{id,srgb:1}):null;P.clips=[];for(const k in L)if(L[k].id===id)P.clips.push({s:L[k].s,tr:Mouth.track(Mouth.feats(new Float32Array(PCM[k]),16000,60),60,.8)})}},{PCM,L});
 await p.evaluate(([x,y,f])=>{if(x!=null)window.AX=+x;if(y!=null)window.AY=+y;window.FORCE=f||null},[process.env.AX,process.env.AY,process.env.FORCE]);
 // 카메라 자리: 머리·가슴 위치 기준
 await p.evaluate(()=>{const G=__GP,T=G.T;G.sc.updateMatrixWorld(true);const bp=(id,b,dy=0)=>{const P=G.P.find(q=>q.o.id===id),v=new T.Vector3();P.K.B[b].getWorldPosition(v);return [v.x,v.y+dy,v.z]};
  const K=bp('kay','head',.6),E=bp('ember','head',.6),Kc=bp('kay','spine_03'),Ec=bp('ember','spine_03'),a=(v,d)=>v.map((x,i)=>x+d[i]),m=K.map((x,i)=>(x+E[i])/2);
  const dir=Kc.map((x,i)=>x-Ec[i]),n=Math.hypot(...dir),u=dir.map(x=>x/n),A2=a(Kc,[u[0]*15-u[2]*(window.AX??-6.4),u[1]*15+(window.AY??3),u[2]*15+u[0]*(window.AX??-6.4)]);   // 세리나 가슴 → K 등 → 카메라가 한 줄
  window.SH={A:{pos:a(K,[-4.6,1.2,14]),look:a(E,[.6,-3.4,0]),fov:30,dr:[.5,0,-1.2]},A2:{pos:A2,look:a(E,[0,-2.6,0]),fov:32,dr:[0,.2,-.8]},
   Kc:{pos:a(K,[-6,-2.6,-6.6]),look:a(K,[0,-1.3,0]),fov:24,dr:[.2,0,.5]},S:{pos:a(m,[24,-2,0]),look:a(m,[0,-3,0]),fov:30,dr:[-1.2,0,0]},Sw:{pos:a(m,[-28,2,3]),look:a(m,[0,-5,0]),fov:36,dr:[1.5,0,0]},
   Ec:{pos:a(E,[-5.2,.4,9.5]),look:a(E,[0,-1.3,0]),fov:24,dr:[.2,0,-.6]},Ec2:{pos:a(E,[-3.8,.2,7.6]),look:a(E,[0,-.9,0]),fov:22,dr:[.1,0,-.4]},
   B:{pos:a(E,[8,1.2,-12]),look:a(K,[0,-3.4,0]),fov:34,dr:[.4,0,.8]},H:{pos:a(m,[14,14,22]),look:a(m,[0,-6,0]),fov:34,dr:[-2,-1,-2]}}
  // 코트 장면 후보 각도(FORCE=V0..V9로 한 각도만 찍기, 2026-12-13 사용자 "그 신이 핵심이라 스샷 10장"). 모두 세리나 가슴은 K 몸에 가림
  const V=(d,ax,ay,fov,ly=-2.6,lk=E)=>({pos:a(Kc,[u[0]*d-u[2]*ax,u[1]*d+ay,u[2]*d+u[0]*ax]),look:a(lk,[0,ly,0]),fov,dr:[0,0,0]});
  Object.assign(SH,{V0:V(15,-4.2,3,32),V1:V(15,4.6,3,32),V2:V(13,-4.4,-3.5,34,-1.2),V3:V(15,-3.6,8,32,-3.4),V4:V(9,-2.6,2.6,22,-1.4),
   V5:V(26,-5.5,4,34,-6),V6:SH.Kc,V7:SH.B,V8:{pos:a(E,[-2.5,9,-9]),look:a(K,[0,-4,0]),fov:36,dr:[0,0,0]},V9:V(7.5,-3.2,2.2,18,-.9)})});
 // 팔 자세 미리 풀기
 await p.evaluate(track=>{const G=__GP;for(const P of G.P){const id=P.o.id,K=P.K,W=P.W,R={};const rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;
   for(const s of ['l','r'])R[s]=W['p'+s]?{...W['p'+s]}:{r:W.arm,f:W.fwd,e:W.el,t:0};
   const C={},sv=(s,g)=>{const k=s+JSON.stringify(g);if(!C[k]){G.solveArm(K,W,s,g,P.o.t,null,0);C[k]={...W['p'+s]};W['p'+s]={...R[s]}}return C[k]};
   for(const e of track[id])for(const s in e.arms)e[s+'P']=sv(s,e.arms[s]);
   K.root.position.copy(rp);K.root.rotation.y=ry;P.R=R;P.TR=track[id]}},track);
 await p.evaluate(({DUR,SUB,CUTS})=>{const G=__GP,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),Lr=(a,b,k)=>({r:a.r+(b.r-a.r)*k,f:a.f+(b.f-a.f)*k,e:a.e+(b.e-a.e)*k,t:a.t+(b.t-a.t)*k}),S=Math.sin;
  window.__frame=t=>{for(const P of G.P){const W=P.W,o=P.o,ph=o.t;let arms={l:P.R.l,r:P.R.r},h=[0,0,0],sp=[0,0,0];
    for(const e of P.TR){if(t<e.t)break;const k=sm((t-e.t)/e.d);h=h.map((x,i)=>x+(e.h[i]-x)*k);sp=sp.map((x,i)=>x+(e.sp[i]-x)*k);
     for(const s of ['l','r']){const a=e.arms[s]?e[s+'P']:P.R[s];arms[s]=Lr(arms[s],a,k)}}
    let op=0,rd=0;for(const c of P.clips){const i=Math.floor((t-c.s)*60);if(i>=0&&i<c.tr.open.length){op=c.tr.open[i];rd=c.tr.round[i]}}
    const talk=op>0?2.5*op:0,idle=[.6*S(t*1.1*Math.PI+ph),.7*S(t*.9*Math.PI+ph+1)];
    W.pl=arms.l;W.pr=arms.r;const h0=o.head||[0,0,0],s0=o.spine||[0,0,0];W._x={head:[h0[0]+h[0]+talk,h0[1]+h[1],h0[2]+h[2]+idle[1]],spine:[s0[0]+sp[0],s0[1]+sp[1],s0[2]+sp[2]+idle[0]]};
    G.poseX(P.K,W,o.t+t,null,0);if(P.mo)P.mo.set(op,rd)}
   SUB.forEach((s,i)=>{const el=document.getElementById('s'+i),a=Math.min(sm((t-s[0])/.15),1-sm((t-s[1])/.2));el.style.opacity=a;el.style.transform=`translateY(${(1-sm((t-s[0])/.2))*10}px)`});
   let ci=0;for(let i=0;i<CUTS.length;i++)if(t>=CUTS[i][0])ci=i;const c0=CUTS[ci][0],c1=ci+1<CUTS.length?CUTS[ci+1][0]:DUR,u=(t-c0)/(c1-c0),V=window.SH[window.FORCE||CUTS[ci][1]];
   G.cam.fov=V.fov;G.cam.updateProjectionMatrix();G.cam.position.set(...V.pos.map((x,i)=>x+V.dr[i]*u));G.cam.lookAt(...V.look);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}},{DUR,SUB,CUTS});
 const N=Math.round(DUR*fps),fr=path.join(SP,'f');fs.mkdirSync(fr);const only=process.env.ONLY?process.env.ONLY.split(',').map(x=>Math.round(+x*(x.includes('.')||process.env.SEC?fps:1))):null;
 for(let i=0;i<N;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>__frame(t),i/fps);await p.screenshot({path:path.join(fr,String(i).padStart(5,'0')+'.png')});if(i%60===0)console.log('frame',i)}
 await b.close();console.log('DUR',DUR,'CUTS',JSON.stringify(CUTS.map(c=>[+c[0].toFixed(2),c[1]])));
 if(only){for(const f of fs.readdirSync(fr))fs.copyFileSync(path.join(fr,f),path.resolve(OUT+'_'+f));console.log('frames only');return}
 const a=path.join(SP,'a.wav'),vj=path.join(SP,'vo.json');fs.writeFileSync(vj,JSON.stringify(vo));execFileSync('python3',[path.join(__dirname,'group_video_sound.py'),a,String(DUR),vj],{env:{...process.env,CALM:'1'}});
 execFileSync('ffmpeg',['-loglevel','error','-y','-framerate',String(fps),'-i',path.join(fr,'%05d.png'),'-i',a,'-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',path.resolve(OUT)]);
 fs.rmSync(SP,{recursive:true,force:true});console.log('saved',OUT)})();
