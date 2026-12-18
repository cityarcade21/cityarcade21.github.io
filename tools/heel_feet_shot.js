// 하이힐 발 확인 사진: node tools/heel_feet_shot.js <폴더> [옷 shape...] (뿌리에서 python3 -m http.server 8830 --bind 127.0.0.1 먼저)
// shape 없으면 heels 있는 케이 옷 20벌. 칸 c<i>_front/oblique/side.png (i = shape 순서), 끝에 순서를 JSON으로 출력
const {chromium}=require('playwright');const OUT=process.argv[2];const C=520;
const IDS=process.argv.length>3?process.argv.slice(3):'brasuit bunny cocktail kal longtee officer offknit turtleneck mh1239 mh138 mh140 mh26 mh27 mh294 mh295 mh3239 mh338 mh3440 mh3453 mh674'.split(' ');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:C,height:C},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:'+(process.env.PORT||8830)+'/dance/index.html?t=0.1');await p.waitForFunction(()=>window.__ready,null,{timeout:120000});
const n=await p.evaluate(async([C,IDS])=>{window.__freeze=1;window.requestAnimationFrame=()=>0;await new Promise(r=>setTimeout(r,300));
 const L=(await (await fetch('../chars/kay/outfits/list.json')).json()).concat(await (await fetch('../chars/kay/outfits/dance_list.json')).json());
 const G=[];let x=-15;
 for(const sh of IDS){const it=L.find(o=>o.shape===sh&&o.heels)||L.find(o=>o.shape===sh)||{id:sh,shape:sh,tex:{}};
  const fit=Object.assign({},it,{id:'hf_'+sh,heels:it.heels?it.heels[0]:undefined,acc:[]});
  try{const M=await Dance.load('kay','hero_game.json',fit);const K=makeGirl(M);K.root.position.set(x,0,0);G.push(K)}catch(e){console.log('ERR load',sh);G.push(null)}x+=10}
 for(const o of S.children)if(!o.isLight)o.visible=false;for(const e of document.body.querySelectorAll('*'))if(e!==R.domElement&&!e.contains(R.domElement))e.style.visibility='hidden';R.domElement.style.visibility='visible';
 G.forEach(K=>{if(K){S.add(K.root);K.root.visible=true}});S.background=new THREE.Color(0x303034);R.setPixelRatio(2);R.setSize(C,C);R.domElement.style.position='fixed';R.domElement.style.left='0';R.domElement.style.top='0';
 await new Promise(r=>setTimeout(r,2500));window.__G=G;window.__cam=new THREE.OrthographicCamera(-1,1,1,-1,.1,200);return G.length},[C,IDS]);
for(let i=0;i<n;i++)for(const [nm,ry] of [['front',0],['oblique',-0.7],['side',-Math.PI/2]]){
 const ok=await p.evaluate(([i,ry])=>{const K=__G[i];if(!K)return false;__G.forEach(K=>{if(K){K.root.rotation.y=ry;Dance.stand(K,0)}});K.root.updateMatrixWorld(true);const v=new THREE.Vector3();K.B.foot_l.getWorldPosition(v);const w=new THREE.Vector3();K.B.foot_r.getWorldPosition(w);
  const c=__cam,cx=K.root.position.x,cy=(v.y+w.y)/2-.2,z=2.4;c.left=-z;c.right=z;c.top=z;c.bottom=-z;c.position.set(cx,cy,60);c.lookAt(cx,cy,0);c.updateProjectionMatrix();R.render(S,c);return true},[i,ry]);
 if(ok)await p.screenshot({path:`${OUT}/c${i}_${nm}.png`})}
console.log(JSON.stringify(IDS));await b.close()})();
