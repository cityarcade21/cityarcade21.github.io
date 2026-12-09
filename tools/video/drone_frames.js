// 밤 하늘: SKY='[[0,"#03040f"],...]' FC='#1a1630' 환경 변수, 포트는 PORT. 맨해튼 드론 시점 프레임 찍기(2026-12-09, 노을 하늘을 직접 그리고 바닥을 넓힘). 서버 8802 켜고: node tools/video/drone_frames.js <폴더> <프레임수> <시각> "[카메라 시작x,y,z, 끝x,y,z, 보는곳 시작x,y,z, 끝x,y,z]" [W] [H]. 소리는 ffmpeg 바람·도시 소리를 합침
const {chromium}=require('playwright'),fs=require('fs');
const [,,DIR,N,HOUR,PATH,W='540',H='960']=process.argv;const P=JSON.parse(PATH);fs.mkdirSync(DIR,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto(`http://127.0.0.1:${process.env.PORT||8802}/?city=manhattan&hour=${HOUR}&wx=${process.env.WX||'clear'}${process.env.Q||''}`);await p.waitForTimeout(4000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});await p.waitForTimeout(9000);
await p.evaluate(e=>{if(e.SKY)window.SKYC=JSON.parse(e.SKY);if(e.FC)window.FC=e.FC;window.DETAIL=!!e.D;if(e.FN)window.FN=e.FN;if(e.DW)window.DARKW=e.DW;if(e.FF)window.FF=e.FF},{SKY:process.env.SKY,FC:process.env.FC,D:process.env.DETAIL,FN:process.env.FN,DW:process.env.DARKW,FF:process.env.FF});await p.evaluate(()=>{try{STY.skyline=false}catch(e){console.log('nosty')}});await p.waitForTimeout(3000);
const info=await p.evaluate(([W,H,process_FOV])=>{const T=THREE,r=window.__R,s=window.__scene;window.__cam=new T.PerspectiveCamera(+(process_FOV||58),W/H,1,6000);r.setPixelRatio(1);r.setSize(W,H,false);
  s.traverse(o=>{if(o.isMesh&&o.geometry.type==='PlaneGeometry'&&o.geometry.parameters.width>=6000)o.scale.multiplyScalar(8)});if(window.DARKW)s.traverse(o=>{if(!o.isMesh||!o.material||!o.material.color)return;const bb=new T.Box3().setFromObject(o),z=bb.getSize(new T.Vector3());const c=o.material.color;if(z.y<3&&Math.max(z.x,z.z)>700&&c.b>c.r+.15){o.material=o.material.clone();o.material.color.set(window.DARKW);if(o.material.specular)o.material.specular.setScalar(.15);if(o.material.emissive)o.material.emissive.setScalar(0);if(o.material.map)o.material.map=null;o.material.needsUpdate=true}});
  window.__sky.visible=false;{const c=document.createElement('canvas');c.width=8;c.height=1024;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,1024);
  (window.SKYC||[[0,'#141a40'],[.25,'#2e3270'],[.38,'#6a4f8e'],[.45,'#c9668a'],[.485,'#f39a86'],[.5,'#ffc79a'],[.51,'#8a5a78'],[1,'#2a1e36']]).forEach(([a,b])=>g.addColorStop(a,b));x.fillStyle=g;x.fillRect(0,0,8,1024);
  const m=new T.Mesh(new T.SphereGeometry(5000,32,32),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),side:T.BackSide,fog:false,depthWrite:false}));m.renderOrder=-2;s.add(m);window.__sky2=m}
  return {fog:s.fog&&[s.fog.near,s.fog.far,s.fog.density],bg:!!s.background}},[+W,+H,process.env.FOV]);
console.log(JSON.stringify(info));
for(let i=0;i<+N;i++){const t=+N>1?i/(+N-1):0;const d=await p.evaluate(([P,t,W,H])=>{const T=THREE,r=window.__R,s=window.__scene,c=window.__cam;const L=(a,b)=>a+(b-a)*(t*t*(3-2*t)*.0+t);
  s.traverse(o=>{if(o.isMesh||o.isPoints||o.isSprite||o.isInstancedMesh)o.visible=true;if(o.isMesh)o.frustumCulled=false;if(window.DETAIL&&o.isMesh&&o.material&&o.material.userData&&o.material.userData.src)o.visible=false});if(s.fog){s.fog.near=+(window.FN||1400);s.fog.far=+(window.FF||4200)}
  c.position.set(L(P[0],P[3]),L(P[1],P[4]),L(P[2],P[5]));c.lookAt(L(P[6],P[9]),L(P[7],P[10]),L(P[8],P[11]));
  window.__sky.visible=false;window.__sky2.position.copy(c.position);window.__sky2.updateMatrixWorld(true);if(s.fog)s.fog.color.set(window.FC||'#7a5a86');r.setSize(W,H,false);r.render(s,c);return r.domElement.toDataURL('image/jpeg',.92)},[P,t,+W,+H]);
  fs.writeFileSync(`${DIR}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
console.log('errors',e.slice(0,3));await b.close()})();
