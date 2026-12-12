// 롱폼(유튜브 자기소개) 세 사람 사진: POSE=tools/longform/pose_trio.json FOV=42 node tools/longform/trio_shot.js <저장폴더> <장면JSON>. 실제 사이트 맨해튼 브라이언트 파크에 케이(cocktail_01)·세리나(ember)·베스(dress)를 세워 찍는다. 장면 = [[이름,[카메라],[보는곳],[[x,z,몸돌림도]x3]]]
const {chromium}=require('playwright');const S=process.argv[2];
const POSE=process.env.POSE?JSON.parse(require('fs').readFileSync(process.env.POSE,'utf8')):null,FOV=+(process.env.FOV||50);
const SHOTS=JSON.parse(process.argv[3]);   // [[tag,[cx,cy,cz],[lx,ly,lz],[[x,z],[x,z],[x,z]]]]
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1280,height:720}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/cityarcade21\.github\.io\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null}};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.github.io/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
const CH=(process.env.CH||'kay,ember,bess').split(','),FIT=(process.env.FIT||'').split(',');
for(const [tag,c,l,pos] of SHOTS){const d=await p.evaluate(async([c,l,pos,CH,POSE,FOV,FIT])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,walker=window.__walker;
  if(window.__trio)window.__trio.forEach(r=>sc.remove(r));window.__trio=[];
  if(walker.P)walker.P.root.visible=false;
  sc.traverse(o=>{if(o.isMesh)o.visible=true});if(walker.P)walker.P.root.traverse(o=>o.visible=false);
  const rc=new T.Raycaster();rc.camera=new T.PerspectiveCamera();
  for(let i=0;i<3;i++){QS.set('char',CH[i]);QS.set('fit',FIT[i]||(CH[i]==='bess'?'dress':'cocktail_01'));reset();const _r=Math.random;Math.random=()=>0;const M=await kayModel();Math.random=_r;const {root,K}=kayInst(M);
    const [x,z,yo]=pos[i];rc.set(new T.Vector3(x,60,z),new T.Vector3(0,-1,0));const h=rc.intersectObjects(sc.children,true).filter(q=>q.object.isMesh&&!window.__trio.includes(q.object));
    root.position.set(x,h.length?h[0].point.y:0,z);root.rotation.y=Math.atan2(c[0]-x,c[2]-z)+(yo||0)*Math.PI/180;sc.add(root);window.__trio.push(root);kayWalk(K,0,0);if(POSE&&POSE[CH[i]])for(const [bn,ax,dg,w] of POSE[CH[i]]){const bo=K.B[bn];if(!bo)continue;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(w){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)}root.updateMatrixWorld(true)}
  const r=window.__R,cv=r.domElement,cam=new T.PerspectiveCamera(FOV,cv.width/cv.height,.1,1500);cam.position.set(...c);cam.lookAt(...l);r.render(sc,cam);return cv.toDataURL()},[c,l,pos,CH,POSE,FOV,FIT]);
 require('fs').writeFileSync(S+'/trio_'+tag+'.png',Buffer.from(d.split(',')[1],'base64'))}
console.log(e.slice(0,5));await b.close()})();
