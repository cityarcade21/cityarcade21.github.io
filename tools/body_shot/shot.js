const {chromium}=require('playwright');const OUT=process.argv[2];
const W=1300,H=1100,X0=-12,X1=12;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8830/dance/index.html?t=0.1');await p.waitForFunction(()=>window.__ready,null,{timeout:120000});
const info=await p.evaluate(async([W,H,X0,X1])=>{window.__freeze=1;await new Promise(r=>setTimeout(r,300));
 const bare={id:'_bare',shape:'_bare',name:'x',en:'x',tex:{}};
 const L=[['kay','_herobare.json',bare],['ember','bikini_game.json',bare],['bess','longtee_game.json',bare],['maypark','maybare_game.json',null],['midori','midori_game.json',null]];
 const Ms=await Promise.all(L.map(([c,f,fit])=>Dance.load(c,f,fit)));
 for(const o of S.children)if(!o.isLight)o.visible=false;for(const e of document.body.querySelectorAll('*'))if(e!==R.domElement&&!e.contains(R.domElement))e.style.visibility='hidden';R.domElement.style.visibility='visible';
 const G=[],names=[];Ms.forEach((M,i)=>{const K=makeGirl(M);K.root.position.set(X0+(X1-X0)*(i+.5)/5,0,0);K.root.rotation.y=0;if(L[i][0]==='midori'){K.root.scale.setScalar(1.0635);K.root.position.y=-7.628*(1-1.0635)}/* 발바닥을 바닥에(게임은 아직 떠 있음) */;S.add(K.root);G.push(K)});
 if(true){const tx=new THREE.TextureLoader().load('/chars/bess/_bodynude.jpg');tx.flipY=false;tx.encoding=THREE.sRGBEncoding;await new Promise(r=>setTimeout(r,1500));G[2].root.traverse(o=>{if(o.isMesh&&o.name==='body'){const ms=Array.isArray(o.material)?o.material:[o.material];ms.forEach(m=>{tx.flipY=m.map?m.map.flipY:false;tx.encoding=m.map?m.map.encoding:tx.encoding;m.map=tx;m.needsUpdate=true})}})}
 for(const K of G){let bm=null;K.root.traverse(o=>{if(o.isMesh&&o.name==='body')bm=o.material});K.root.traverse(o=>{if(o.isMesh&&o.name==='skin'&&bm){const B=Array.isArray(bm)?bm[0]:bm;const ms=Array.isArray(o.material)?o.material:[o.material];ms.forEach(m=>{m.map=B.map;m.color&&m.color.set(0xffffff);m.needsUpdate=true})}})}
 for(const K of G)Dance.stand(K,0);G.forEach(K=>K.root.traverse(o=>{if(o.isMesh&&/^(body|skin)$/.test(o.name)){const ms=Array.isArray(o.material)?o.material:[o.material];ms.forEach(m=>{m.side=THREE.DoubleSide;m.needsUpdate=true})}}));
 const c=new THREE.OrthographicCamera(X0,X1,0,0,.1,200),asp=W/H,hh=(X1-X0)/asp/2;c.top=9.8;c.bottom=c.top-2*hh;c.position.set(0,0,60);c.lookAt(0,0,60-1);c.updateProjectionMatrix();
 S.background=new THREE.Color(0x303034);R.setPixelRatio(2);R.setSize(W,H);window.__cam=c;window.__G=G;
 G.forEach(K=>K.root.traverse(o=>{if(o.isMesh)names.push(o.name)}));
 return {names:[...new Set(names)],top:c.top,bottom:c.bottom}},[W,H,X0,X1]);
console.log(JSON.stringify(info));console.log(JSON.stringify(await p.evaluate(()=>{for(const K of __G)Dance.stand(K,0);return __G.map(K=>{K.root.updateMatrixWorld(true);const v=new THREE.Vector3(),r={};for(const n of ['foot_l','foot_r','ball_l','calf_l','head'])if(K.B[n]){K.B[n].getWorldPosition(v);r[n]=+v.y.toFixed(3)}return r})})));
const VIEWS=[['front',0],['oblique',-0.6],['side',-Math.PI/2],['back',Math.PI]];
for(const [n,ry] of VIEWS){await p.evaluate(ry=>{__G.forEach(K=>{K.root.rotation.y=ry;K.root.traverse(o=>{if(o.isMesh&&(o.name==='tiara'||o.name==='glasses'))o.visible=false})});for(const K of __G)Dance.stand(K,0);R.render(S,__cam)},ry);await p.screenshot({path:OUT+'/v_'+n+'.png'})}
if(process.env.ZOOM){const Z=+process.env.ZOOM;for(const [n,ry] of [['front',0],['oblique',-0.6]]){for(let i=0;i<5;i++){await p.evaluate(([i,ry,Z,W,H])=>{const K=__G[i],c=__cam,v=new THREE.Vector3();__G.forEach((g,j)=>{g.root.visible=j===i;g.root.rotation.y=ry});for(const g of __G)Dance.stand(g,0);K.root.updateMatrixWorld(true);K.B.thigh_l.getWorldPosition(v);const y=v.y-1.0*K.root.scale.y,x=K.root.position.x,h=Z*H/W;c.left=x-Z;c.right=x+Z;c.top=y+h;c.bottom=y-h;c.updateProjectionMatrix();R.render(S,c)},[i,ry,Z,W,H]);await p.screenshot({path:OUT+'/z_'+n+'_'+i+'.png'})}}}
await b.close()})();
