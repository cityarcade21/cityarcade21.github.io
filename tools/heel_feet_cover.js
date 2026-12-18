// 하이힐 자세(게임 그대로)에서 구두가 덮는 발 삼각형 찾기 → stdout JSON {옷: [덮인 feet 삼각형 번호]}
const {chromium}=require('playwright');const IDS=process.argv.slice(2),ANY=process.env.ANY|0,DN=+process.env.DN||.1,TOP=process.env.TOP?process.env.TOP.split(',').map(Number):null;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:300,height:300}});p.on('pageerror',e=>console.error('ERR',e.message));
await p.goto('http://localhost:8830/dance/index.html?t=0.1');await p.waitForFunction(()=>window.__ready,null,{timeout:120000});
const out=await p.evaluate(async([IDS,ANY,DN,TOP])=>{window.__freeze=1;window.requestAnimationFrame=()=>0;
 const L=await (await fetch('../chars/kay/outfits/list.json')).json();const res={};
 for(const shape of IDS){const it=L.find(x=>x.shape===shape)||{id:shape,shape,tex:{}};const fit=Object.assign({},it,{id:'cov_'+shape,acc:[],heels:it.heels?it.heels[0]:undefined});
  let M;try{M=await Dance.load('kay','hero_game.json',fit)}catch(e){res[shape]='ERR';continue}const K=makeGirl(M);Dance.stand(K,0);K.root.updateMatrixWorld(true);
  let body=null,heels=null;K.root.traverse(o=>{if(o.isSkinnedMesh&&o.name==='body')body=o;if(o.isSkinnedMesh&&o.name==='heels')heels=o});
  if(!body||!heels){res[shape]=null;continue}
  const W=(m,i)=>{const v=new THREE.Vector3().fromBufferAttribute(m.geometry.attributes.position,i);(m.applyBoneTransform||m.boneTransform).call(m,i,v);return v.applyMatrix4(m.matrixWorld)};
  const hp=heels.geometry.attributes.position,hpos=[];for(let i=0;i<hp.count;i++)hpos.push(W(heels,i).toArray());
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(hpos.flat(),3));g.setIndex(heels.geometry.index?[...heels.geometry.index.array]:null);
  const sm=new THREE.Mesh(g,new THREE.MeshBasicMaterial({side:THREE.DoubleSide}));sm.updateMatrixWorld(true);
  const src=(await (await fetch('../chars/kay/hero_game.json')).json()).meshes.find(m=>m.name==='body');const F=src.feetIdx,vs=[...new Set(F)],cov={};
  const rc=new THREE.Raycaster(),UP=new THREE.Vector3(0,1,0),DN=new THREE.Vector3(0,-1,0);
  for(const v of vs){const q=W(body,v);if(TOP){const [R,M]=TOP;let top=-1e9;for(const h of hpos){if(Math.hypot(h[0]-q.x,h[2]-q.z)<R&&h[1]>top)top=h[1]}cov[v]=q.y<top+M;continue}rc.set(q,UP);rc.far=3;const up=rc.intersectObject(sm).length>0;rc.set(q,DN);rc.far=DN;const dn=rc.intersectObject(sm).length>0;cov[v]=up||dn}
  const C=[];for(let t=0;t<F.length/3;t++)if(ANY?(cov[F[3*t]]||cov[F[3*t+1]]||cov[F[3*t+2]]):(cov[F[3*t]]&&cov[F[3*t+1]]&&cov[F[3*t+2]]))C.push(t);res[shape]=C}
 return res},[IDS,ANY,DN,TOP]);
console.log(JSON.stringify(out));await b.close()})();
