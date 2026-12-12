// 롱폼 후보 시안(2026-12-12 롱폼2): node tools/longform/cand.js <후보.json> <저장접두어> [영상초 fps]
// 후보.json = {who:'s'|'b', shot:[카메라 거리,높이,보는높이,옆각], cands:[{name, pose:[[뼈,축,도,wd]...], anim:"JS 식(t,c,rot) 매 장"}]}
// 사진: 후보마다 <접두어>_A.png …, 영상: 후보마다 <접두어>_A_%04d.jpg
const {chromium}=require('playwright'),fs=require('fs');
const [CF,OUT,SEC='0',FPS='30']=process.argv.slice(2);const CD=JSON.parse(fs.readFileSync(CF,'utf8'));
const POSE=JSON.parse(fs.readFileSync(__dirname+'/pose_trio.json','utf8'));const VW=+(CD.w||640),VH=+(CD.h||900);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:VW,height:VH}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/cityarcade21\.github\.io\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null}};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.github.io/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
await p.evaluate(async([POSE,CD,VW,VH])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  sc.traverse(o=>{if(o.isMesh)o.visible=true});if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  const CAM=[244.2,1.55,816.3],POS={k:[243.45,814.2,22],s:[244.05,813.8,0],b:[244.8,814.2,-22]},CH={k:'kay',s:'ember',b:'bess'},C={};
  for(const w of (CD.all?['k','s','b']:[CD.who])){QS.set('char',CH[w]);QS.set('fit',w==='b'?'dress':w==='s'?'coat':'cocktail_01');reset();const _r=Math.random;Math.random=()=>0;const M=await kayModel();Math.random=_r;
    const {root,K}=kayInst(M);const [x,z,yo]=POS[w];root.position.set(x,0,z);root.rotation.y=Math.atan2(CAM[0]-x,CAM[2]-z)+yo*Math.PI/180;sc.add(root);kayWalk(K,0,0);
    const rc=new T.Raycaster();rc.camera=new T.PerspectiveCamera();rc.set(new T.Vector3(x,60,z),new T.Vector3(0,-1,0));const h=rc.intersectObjects(sc.children,true).filter(q=>q.object.isMesh);if(h.length)root.position.y=h[0].point.y;
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w]={root,K,rot,ry:root.rotation.y,px:root.position.x,pz:root.position.z,base:Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]))};
    if(w!==CD.who){for(const [bn,ax,dg,wd] of POSE[CH[w]])rot(bn,ax,dg,wd)}}
  window.requestAnimationFrame=()=>0;const r=window.__R;r.setSize(VW,VH,false);const cam=new T.PerspectiveCamera(CD.fov||30,VW/VH,.1,1500);
  window.__shot=(ci,t)=>{const c=C[CD.who],cd=CD.cands[ci],B=c.K.B;for(const n in c.base)B[n].quaternion.copy(c.base[n]);c.root.rotation.y=c.ry;c.root.position.x=c.px;c.root.position.z=c.pz;
    for(const [bn,ax,dg,wd] of (cd.pose||[]))c.rot(bn,ax,dg,wd);
    if(cd.anim)new Function('t','c','rot','T',cd.anim)(t,c,c.rot,T);
    c.root.updateMatrixWorld(true);const [d,hy,ly,ang]=CD.shot,[x,z]=POS[CD.who],a=Math.atan2(CAM[0]-x,CAM[2]-z)+(ang||0)*Math.PI/180;
    cam.position.set(x+Math.sin(a)*d,c.root.position.y+hy,z+Math.cos(a)*d);cam.lookAt(x,c.root.position.y+ly,z);r.render(sc,cam);return r.domElement.toDataURL('image/jpeg',.92)};
},[POSE,CD,VW,VH]);
const N=Math.round(+SEC*+FPS);
for(let ci=0;ci<CD.cands.length;ci++){const L='ABCD'[ci];
  if(!N){const d=await p.evaluate(([c])=>window.__shot(c,0),[ci]);fs.writeFileSync(`${OUT}_${L}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
  else for(let i=0;i<N;i++){const d=await p.evaluate(([c,t])=>window.__shot(c,t),[ci,i/ +FPS]);fs.writeFileSync(`${OUT}_${L}_${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}
console.log('끝',errs.slice(0,3));await b.close()})();
