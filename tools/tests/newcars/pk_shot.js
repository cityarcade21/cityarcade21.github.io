// 콜로라도 닮은 픽업 디자인 개선 후보 시안 찍기(게임 파일은 그대로). pk_patch.js의 바꿈 쌍과 pk_types.txt를 받아 온 index.html에 끼워 그린다.
// 쓰는 법: node tools/tests/newcars/sub_shot.js <저장 폴더> [주소=http://127.0.0.1:8802/] [배율=1] [종류들=pickup]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=process.argv[2]||'.',url=process.argv[3]||'http://127.0.0.1:8802/',scale=+(process.argv[4]||1),types=(process.argv[5]||'pickup').split(',');
const VIEWS={pfR:{p:[-4.1,1.2,6.7],t:[0,.9,.1],f:32},prR:{p:[-3.9,1.45,-7.0],t:[0,.9,-.1],f:32},pf2:{p:[-4.7,1.6,5.9],t:[0,.9,.1],f:32},pf:{p:[4.1,1.2,6.7],t:[0,.9,.1],f:32},pr:{p:[3.9,1.45,-7.0],t:[0,.9,-.1],f:32},front34:{p:[4.4,1.9,6.6],t:[0,.75,.2],f:32},rear34:{p:[4.4,2.0,-6.4],t:[0,.8,-.2],f:32},side:{p:[8.2,1.1,0],t:[0,.8,0],f:32},front:{p:[0,1.1,7],t:[0,.75,0],f:26},rear:{p:[0,1.2,-7],t:[0,.8,0],f:26}};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']}),pg=await b.newPage();
  pg.on('console',m=>{if(m.type()==='error')console.log('console',m.text().slice(0,200))});pg.on('pageerror',e=>console.log('Error',e.message));
  await pg.route(u=>/\/(index\.html)?(\?.*)?$/.test(u.pathname+u.search),async r=>{const res=await r.fetch();let t=await res.text();
    const pairs=[['function makeCar(','window.__makeCar=makeCar;function makeCar('],['  coupe:BASE_T,','  coupe:BASE_T,'+fs.readFileSync(__dirname+'/pk_types.txt','utf8')]].concat(require('./pk_patch.js'));
    for(const [a,c] of pairs){if(t.split(a).length!==2)console.log('FAIL 바꿀 곳이 '+(t.split(a).length-1)+'군데:',a.slice(0,60));t=t.replace(a,()=>c)}
    r.fulfill({response:res,body:t})});
  await pg.goto(url,{waitUntil:'domcontentloaded',timeout:60000});await pg.waitForFunction(()=>typeof window.__makeCar==='function',null,{timeout:60000});
  const shots=await pg.evaluate(({types,VIEWS,scale,color})=>{const W=640*scale,H=400*scale,r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);const o={};
    for(const type of types){const s=new THREE.Scene();s.background=new THREE.Color(0xaab6c8);s.add(new THREE.HemisphereLight(0xffffff,0x8a8f99,.95));
      const d=new THREE.DirectionalLight(0xffffff,.55);d.position.set(4,7,-6);s.add(d);
      s.add(new THREE.Mesh(new THREE.PlaneGeometry(60,60).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xd0d4da})));
      const c=window.__makeCar(color,'traffic',type);s.add(c.g);
      for(const k in VIEWS){const v=VIEWS[k],cam=new THREE.PerspectiveCamera(v.f,W/H,.1,200);cam.position.set(...v.p);cam.lookAt(...v.t);r.render(s,cam);o[type+'_'+k]=r.domElement.toDataURL('image/png')}}
    return o},{types,VIEWS,scale,color:parseInt(process.env.SUB_COLOR||'16181c',16)});
  for(const k in shots)fs.writeFileSync(path.join(out,k+'.png'),Buffer.from(shots[k].split(',')[1],'base64'));
  console.log('saved',Object.keys(shots).length);await b.close()})();
