// 하이힐 발 확인 사진: node tools/heel_feet_shot.js <폴더> (뿌리에서 python3 -m http.server 8830 --bind 127.0.0.1 먼저). 옷 목록은 아래 [[id,0],...]에서 바꿈. 칸 c<i>_front/oblique/side.png
const {chromium}=require('playwright');const OUT=process.argv[2];const C=520;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:C,height:C},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(po=>{window.__PO=po},+process.env.PO||0);await p.goto('http://localhost:8830/dance/index.html?t=0.1');await p.waitForFunction(()=>window.__ready,null,{timeout:120000});
await p.evaluate(async(C)=>{window.__freeze=1;window.requestAnimationFrame=()=>0;await new Promise(r=>setTimeout(r,300));
 const of=window.fetch;window.fetch=async(u,o)=>{const r=await of(u,o);if(!window.__FEET||!/(hero_game|outfits\/(cocktail|kal))\.json/.test(String(u)))return r;const j=await r.json();
  for(const m of j.meshes){if(m.name==='body'&&m.feetIdx){let F=m.feetIdx;if(window.__FEET===2){const P=m.pos,G=[];for(let t=0;t<F.length;t+=3){const a=F[t],bb=F[t+1],c=F[t+2];if(Math.min(P[a][2],P[bb][2],P[c][2])>0.95)continue;G.push(a,bb,c)}F=G}m.idx=m.idx.concat(F)}
   if(m.name==='skin'){const P=m.pos,I=[];for(let t=0;t<m.idx.length;t+=3){const a=m.idx[t],bb=m.idx[t+1],c=m.idx[t+2];if(Math.max(P[a][1],P[bb][1],P[c][1])<-7.33)continue;I.push(a,bb,c)}m.idx=I}}
  return new Response(JSON.stringify(j))};
 const L=await (await of('../chars/kay/outfits/list.json')).json();const F=id=>L.find(x=>x.id===id);
 const G=[];let x=-15;
 for(const [id,feet] of [['cocktail_01',0],['kal_01',0],['bunny_01',0]]){window.__FEET=feet;const fit=Object.assign({},F(id),{id:id+'_'+feet,heels:F(id).heels?F(id).heels[0]:undefined,acc:[]});
  const M=await Dance.load('kay','hero_game.json',fit);const K=makeGirl(M);K.root.position.set(x,0,0);x+=10;G.push(K)}
 window.__FEET=0;
 for(const o of S.children)if(!o.isLight)o.visible=false;for(const e of document.body.querySelectorAll('*'))if(e!==R.domElement&&!e.contains(R.domElement))e.style.visibility='hidden';R.domElement.style.visibility='visible';
 if(window.__PO)G.forEach(K=>K.root.traverse(o=>{if(o.isMesh&&o.name==='heels'){const ms=[].concat(o.material);ms.forEach(m=>{m.polygonOffset=true;m.polygonOffsetFactor=window.__PO*-4;m.polygonOffsetUnits=window.__PO*-40})}}));
 G.forEach(K=>{S.add(K.root);K.root.visible=true});S.background=new THREE.Color(0x303034);R.setPixelRatio(2);R.setSize(C,C);R.domElement.style.position='fixed';R.domElement.style.left='0';R.domElement.style.top='0';
 await new Promise(r=>setTimeout(r,2500));window.__G=G;window.__cam=new THREE.OrthographicCamera(-1,1,1,-1,.1,200)},C);
for(let i=0;i<3;i++)for(const [n,ry] of [['front',0],['oblique',-0.7],['side',-Math.PI/2]]){
 await p.evaluate(([i,ry])=>{__G.forEach((K,j)=>{K.root.rotation.y=ry;Dance.stand(K,0)});const K=__G[i];K.root.updateMatrixWorld(true);const v=new THREE.Vector3();K.B.foot_l.getWorldPosition(v);const w=new THREE.Vector3();K.B.foot_r.getWorldPosition(w);
  const c=__cam,cx=K.root.position.x,cy=(v.y+w.y)/2-.2,z=2.4;c.left=-z;c.right=z;c.top=z;c.bottom=-z;c.position.set(cx,cy,60);c.lookAt(cx,cy,0);c.updateProjectionMatrix();R.render(S,c)},[i,ry]);
 console.log(JSON.stringify(await p.evaluate(i=>{const K=__G[i],v=new THREE.Vector3();K.B.foot_l.getWorldPosition(v);let n=0;K.root.traverse(o=>{if(o.isMesh)n++});return [v.toArray().map(x=>+x.toFixed(2)),n,K.root.parent===S,K.root.scale.x,__cam.left,__cam.top]},i)));await p.screenshot({path:`${OUT}/c${i}_${n}.png`})}
await b.close()})();
