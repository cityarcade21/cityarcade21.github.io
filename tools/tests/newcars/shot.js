// 골프(또는 다른 차) 시안용 그림 찍기. 게임 페이지를 열어 makeCar로 차만 따로 그린다.
// 쓰는 법: node tools/tests/golf_shot.js <저장 폴더> [차 종류=golf] [주소=http://127.0.0.1:8802/] [배율=1]
// 결과: <폴더>/<종류>_rear34.png, _rear.png, _side.png, _far.png(게임에서 보이는 거리), _front34.png, _front.png, _frontlow.png
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=process.argv[2]||'.',type=process.argv[3]||'golf',url=process.argv[4]||'http://127.0.0.1:8802/',scale=+(process.argv[5]||1);
const VIEWS={front34:{p:[4.4,1.9,6.6],t:[0,.75,.2],f:32},rear34:{p:[4.4,2.0,-6.4],t:[0,.8,-.2],f:32},side:{p:[8.2,1.1,0],t:[0,.8,0],f:32},front:{p:[0,1.1,7],t:[0,.75,0],f:26}};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']}),pg=await b.newPage();
  pg.on('console',m=>{if(m.type()==='error')console.log('console',m.text().slice(0,200))});
  pg.on('pageerror',e=>console.log('Error',e.message));
  // 엔진이 한 덩어리 함수 안에 있어서, 받아 오는 index.html에 makeCar를 밖으로 내보내는 한 줄만 끼워 넣는다(게임 파일은 그대로)
  await pg.route(u=>/\/(index\.html)?(\?.*)?$/.test(u.pathname+u.search),async r=>{const res=await r.fetch();r.fulfill({response:res,body:(await res.text()).replace('function makeCar(','window.__makeCar=makeCar;function makeCar(').replace('  coupe:BASE_T,','  coupe:BASE_T,'+require('fs').readFileSync(__dirname+'/types.txt','utf8'))})});
  await pg.goto(url,{waitUntil:'domcontentloaded',timeout:60000});await pg.waitForFunction(()=>typeof window.__makeCar==='function',null,{timeout:60000});
  const shots=await pg.evaluate(({type,VIEWS,scale})=>{const W=640*scale,H=400*scale,r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);
    const s=new THREE.Scene();s.background=new THREE.Color(0xaab6c8);s.add(new THREE.HemisphereLight(0xffffff,0x8a8f99,.95));
    const d=new THREE.DirectionalLight(0xffffff,.55);d.position.set(4,7,-6);s.add(d);
    const fl=new THREE.Mesh(new THREE.PlaneGeometry(60,60).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xd0d4da}));s.add(fl);
    const c=window.__makeCar(({golf:0xf4f1ea,rrover:0x343a42,taycan:0xb9bec6})[type]||0x8a8f99,'traffic',type);s.add(c.g);const o={};
    for(const k in VIEWS){const v=VIEWS[k],cam=new THREE.PerspectiveCamera(v.f,W/H,.1,200);cam.position.set(...v.p);cam.lookAt(...v.t);r.render(s,cam);o[k]=r.domElement.toDataURL('image/png')}
    return o},{type,VIEWS,scale});
  for(const k in shots)fs.writeFileSync(path.join(out,type+'_'+k+'.png'),Buffer.from(shots[k].split(',')[1],'base64'));
  console.log('saved',Object.keys(shots).join(' '));await b.close()})();
