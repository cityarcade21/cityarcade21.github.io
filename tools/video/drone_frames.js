// 밤 하늘: SKY='[[0,"#03040f"],...]' FC='#1a1630' 환경 변수, 포트는 PORT. 맨해튼 드론 시점 프레임 찍기(2026-12-09, 노을 하늘을 직접 그리고 바닥을 넓힘). 서버 8802 켜고: node tools/video/drone_frames.js <폴더> <프레임수> <시각> "[카메라 시작x,y,z, 끝x,y,z, 보는곳 시작x,y,z, 끝x,y,z]" [W] [H]. 소리는 ffmpeg 바람·도시 소리를 합침. 릴스용 추가 환경 변수(2026-12-09 PO7): SIM=fps(게임 시계를 프레임마다 1/fps초씩 넘겨 사람·차·비가 제 속도로 움직임), CROWD=반지름(카메라 시작 땅 둘레로 행인·차를 모음), CARS=추가 차 수, EASE=lin|io|out|in, SHAKE=손떨림 m, WIN=창문 불 세기(0~1), WINC=창문 불 색. 프레임마다 지평선 높이를 <폴더>/hz.json에 적음
const {chromium}=require('playwright'),fs=require('fs');
const [,,DIR,N,HOUR,PATH,W='540',H='960']=process.argv;const P=JSON.parse(PATH);fs.mkdirSync(DIR,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/\/index\.html|:\d+\/(\?|$)/,async r=>{if(r.request().resourceType()!=='document')return r.continue();const res=await r.fetch();let b=await res.text();b=b.replace('setupStalls();initPeds();','setupStalls();initPeds();window.__G={player,traffic,peds,spawnTraffic,trafficLogical,placePed,DEDGES,edgeAt,PRECIP,ENV};');r.fulfill({response:res,body:b})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto(`http://127.0.0.1:${process.env.PORT||8802}/?city=manhattan&hour=${HOUR}&wx=${process.env.WX||'clear'}${process.env.Q||''}`);await p.waitForTimeout(4000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});await p.waitForTimeout(9000);
await p.evaluate(e=>{if(e.SKY)window.SKYC=JSON.parse(e.SKY);if(e.FC)window.FC=e.FC;window.DETAIL=!!e.D;if(e.FN)window.FN=e.FN;if(e.DW)window.DARKW=e.DW;if(e.FF)window.FF=e.FF;if(e.WIN)window.WIN=e.WIN;if(e.WINC)window.WINC=e.WINC},{SKY:process.env.SKY,FC:process.env.FC,D:process.env.DETAIL,FN:process.env.FN,DW:process.env.DARKW,FF:process.env.FF,WIN:process.env.WIN,WINC:process.env.WINC});await p.evaluate(()=>{try{STY.skyline=false}catch(e){console.log('nosty')}});await p.waitForTimeout(3000);
const info=await p.evaluate(([W,H,process_FOV])=>{const T=THREE,r=window.__R,s=window.__scene;window.__cam=new T.PerspectiveCamera(+(process_FOV||58),W/H,1,6000);r.setPixelRatio(1);r.setSize(W,H,false);
  s.traverse(o=>{if(o.isMesh&&o.geometry.type==='PlaneGeometry'&&o.geometry.parameters.width>=6000)o.scale.multiplyScalar(8)});if(window.DARKW)s.traverse(o=>{if(!o.isMesh||!o.material||!o.material.color)return;const bb=new T.Box3().setFromObject(o),z=bb.getSize(new T.Vector3());const c=o.material.color;if(z.y<3&&Math.max(z.x,z.z)>700&&c.b>c.r+.15){o.material=o.material.clone();o.material.color.set(window.DARKW);if(o.material.specular)o.material.specular.setScalar(.15);if(o.material.emissive)o.material.emissive.setScalar(0);if(o.material.map)o.material.map=null;o.material.needsUpdate=true}});
  window.__sky.visible=false;{const c=document.createElement('canvas');c.width=8;c.height=1024;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,1024);
  (window.SKYC||[[0,'#141a40'],[.25,'#2e3270'],[.38,'#6a4f8e'],[.45,'#c9668a'],[.485,'#f39a86'],[.5,'#ffc79a'],[.51,'#8a5a78'],[1,'#2a1e36']]).forEach(([a,b])=>g.addColorStop(a,b));x.fillStyle=g;x.fillRect(0,0,8,1024);
  const m=new T.Mesh(new T.SphereGeometry(5000,32,32),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),side:T.BackSide,fog:false,depthWrite:false}));m.renderOrder=-2;s.add(m);window.__sky2=m}
  return {fog:s.fog&&[s.fog.near,s.fog.far,s.fog.density],bg:!!s.background}},[+W,+H,process.env.FOV]);
console.log(JSON.stringify(info));
const SIM=+(process.env.SIM||0),CR=+(process.env.CROWD||0);
if(SIM)await p.evaluate(([P,CR,CARS])=>{const r=window.__R,o=r.render.bind(r);r.render=(a,b)=>{if(window.__mine)o(a,b)};window.__Q=[];window.__now=performance.now()+200;window.requestAnimationFrame=cb=>{window.__Q.push(cb);return 1};
  if(CR){const G=window.__G;const cx=P[0],cz=P[2],dx=P[6]-P[0],dz=P[8]-P[2],l=Math.hypot(dx,dz)||1;G.player.x=cx-dx/l*60;G.player.z=cz-dz/l*60;G.player.vx=G.player.vz=0;G.player.v=0;G.player.mesh.visible=false;
    for(let k=0;k<CARS;k++)G.spawnTraffic();
    const near=G.DEDGES.filter(e=>{const m=G.edgeAt(e,e.len/2);return Math.hypot(m.x-cx,m.z-cz)<CR+e.len/2});
    for(const t of G.traffic){if(t.bus)t.mesh.visible=false;if(t.special||t.bus||!near.length)continue;for(let k=0;k<60;k++){const e=near[Math.floor(Math.random()*near.length)];t.e=e;t.dir=e.ow?1:(Math.random()<.5?1:-1);t.s=Math.random()*e.len;G.trafficLogical(t);if(Math.hypot(t.lx-cx,t.lz-cz)<CR&&Math.hypot(t.lx-cx,t.lz-cz)>16)break}t.x=t.lx;t.z=t.lz;t.h=t.lh;t.vx=t.vz=0;t.v=t.cruise*.7}
    for(const q of G.peds){for(let k=0;k<30;k++){G.placePed(q,true);if(Math.hypot(q.x-cx,q.z-cz)<CR*.8)break}}}
},[P,CR,+(process.env.CARS||0)]);
const step=async n=>{for(let i=0;i<n;i++)await p.evaluate(F=>{const q=window.__Q;window.__Q=[];window.__now+=1000/F;q.forEach(cb=>{try{cb(window.__now)}catch(e){}})},SIM)};
if(SIM)await step(Math.round(SIM*1.2));
const HZ=[];
for(let i=0;i<+N;i++){if(SIM&&i)await step(1);const t0=+N>1?i/(+N-1):0,E=process.env.EASE||'lin',t=E==='io'?t0*t0*(3-2*t0):E==='out'?1-(1-t0)*(1-t0):E==='in'?t0*t0:t0,SH=+(process.env.SHAKE||0),ti=i/(SIM||25);
  const sh=[0,1,2,3,4,5].map(k=>SH*(Math.sin(ti*(1.7+k*.61)*6.283+k*2.1)*.6+Math.sin(ti*(3.9+k*.37)*6.283+k*.7)*.4)*(k>2?2.5:1));
  const res=await p.evaluate(([P,t,W,H,sh])=>{const T=THREE,r=window.__R,s=window.__scene,c=window.__cam;const L=(a,b)=>a+(b-a)*t;
  s.traverse(o=>{if(o.isMesh||o.isPoints||o.isSprite||o.isInstancedMesh)o.visible=true;if(o.isMesh)o.frustumCulled=false;if(window.DETAIL&&o.isMesh&&o.material&&o.material.userData&&o.material.userData.src)o.visible=false});if(s.fog){s.fog.near=+(window.FN||1400);s.fog.far=+(window.FF||4200)}
  c.position.set(L(P[0],P[3])+sh[0],L(P[1],P[4])+sh[1],L(P[2],P[5])+sh[2]);c.lookAt(L(P[6],P[9])+sh[3],L(P[7],P[10])+sh[4],L(P[8],P[11])+sh[5]);c.updateMatrixWorld(true);try{const G=window.__G;if(G.ENV.wx==='rain'||G.ENV.wx==='storm')G.PRECIP.step(0,c.position,G.ENV.wx)}catch(e){}
  if(window.WIN!=null)s.traverse(o=>{const m=o.material;if(!o.isMesh||!m||Array.isArray(m)||!m.emissiveMap)return;m.emissiveIntensity=+window.WIN;if(window.WINC)m.emissive.set(window.WINC)});window.__sky.visible=false;window.__sky2.position.copy(c.position);window.__sky2.updateMatrixWorld(true);if(s.fog)s.fog.color.set(window.FC||'#7a5a86');r.setSize(W,H,false);window.__mine=1;r.render(s,c);window.__mine=0;const f=new T.Vector3();c.getWorldDirection(f);f.y=0;f.normalize().multiplyScalar(4000).add(c.position);f.y=c.position.y;f.project(c);return [r.domElement.toDataURL('image/jpeg',.92),(1-f.y)/2]},[P,t,+W,+H,sh]);const d=res[0];HZ.push(res[1]);
  fs.writeFileSync(`${DIR}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
fs.writeFileSync(`${DIR}/hz.json`,JSON.stringify(HZ));console.log('errors',e.slice(0,3));await b.close()})();
