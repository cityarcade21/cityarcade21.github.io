// 게임에 있는 차 종류를 전부 한 장에 그린다(게임 파일은 그대로. 받아 온 index.html에 내보내는 한 줄만 끼움).
// 쓰는 법: 저장소 맨 위에서 python3 -m http.server 8802 --bind 127.0.0.1 켜고
//   node tools/tests/newcars/all_types.js <저장.png> [주소=http://127.0.0.1:8802/] [배율=1]
const {chromium}=require('playwright'),fs=require('fs');
const out=process.argv[2]||'all_types.png',url=process.argv[3]||'http://127.0.0.1:8802/',scale=+(process.argv[4]||1);
// [만드는 식, 이름, 설명, 카메라 거리 배율]
const LIST=[
 ["makeCar(0xd23a3a,'traffic','coupe')",'쿠페','길 차'],["makeCar(0xf6c21c,'traffic','sedan')",'세단','길 차 · 택시(노랑)'],
 ["makeCar(0x3f7fd0,'traffic','hatch')",'해치백','길 차'],["makeCar(0x8a8f99,'traffic','suv')",'SUV','길 차'],
 ["makeCar(0xc96a2a,'traffic','pickup')",'픽업','길 차'],["makeCar(0xf4f1ea,'traffic','golf')",'골프 닮은 해치백','길 차 · 늘 흰색'],
 ["makeCar(0x0f1a33,'traffic','rrover')",'레인지로버 닮은 큰 SUV','길 차 · 늘 네이비 (새로 넣음)'],
 ["makeCar(0x15161b,'traffic','suburban')",'큰 검정 SUV(FBI 차 닮음)','길 차 · 10대 중 1대쯤 · 경광등 깜박임'],
 ["makeBig('cyber',buildCyber)",'사이버트럭 닮은 픽업','길 차 · 드물게',1.15],
 ["makeCar(0xeef0f5,'police','coupe')",'경찰차','추격'],
 ["makeCar(0xc8102e,'player','roadster')",'로드스터','주인공 차'],["makeCar(0x7fd4d0,'player','tbird')",'클래식 컨버터블','주인공 차'],
 ["makeCar(0xe8b7c8,'player','eldo')",'대형 컨버터블','주인공 차'],
 ["makeTruck('ambulance')",'구급차','특수 차량',1.3],["makeTruck('fire')",'소방차','특수 차량',1.5],
 ["makeTruck('kebab')",'케밥 트럭','특수 차량',1.3],["makeTruck('icecream')",'아이스크림 트럭','특수 차량',1.3],
 ["makeBig('bus',()=>buildBus(BUS||DD_BUS.manhattan))",'2층버스','버스가 있는 도시',2.2],
];
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']}),pg=await b.newPage();
  pg.on('pageerror',e=>console.log('Error',e.message));
  await pg.route(u=>/\/(index\.html)?(\?.*)?$/.test(u.pathname+u.search),async r=>{const res=await r.fetch();
    r.fulfill({response:res,body:(await res.text()).replace('function makeCar(','window.__ev=s=>eval(s);function makeCar(')})});
  await pg.goto(url,{waitUntil:'domcontentloaded',timeout:60000});await pg.waitForFunction(()=>typeof window.__ev==='function',null,{timeout:60000});
  const shots=await pg.evaluate(({LIST,scale})=>{const W=640*scale,H=400*scale,r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);const o=[];
    for(const [expr,,,k=1] of LIST){const s=new THREE.Scene();s.background=new THREE.Color(0xaab6c8);s.add(new THREE.HemisphereLight(0xffffff,0x8a8f99,.95));
      const d=new THREE.DirectionalLight(0xffffff,.55);d.position.set(4,7,6);s.add(d);
      s.add(new THREE.Mesh(new THREE.PlaneGeometry(90,90).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xd0d4da})));
      try{const c=window.__ev(expr);s.add(c.g||c);const cam=new THREE.PerspectiveCamera(32,W/H,.1,300);cam.position.set(4.4*k,1.9*k,6.6*k);cam.lookAt(0,.75*k,.2);r.render(s,cam);o.push(r.domElement.toDataURL('image/png'))}
      catch(e){o.push(null);console.log('skip',expr,e.message)}}
    return o},{LIST,scale});
  const cells=LIST.map((l,i)=>shots[i]?`<div><img src="${shots[i]}"><b>${l[1]}</b><i>${l[2]}</i></div>`:'').join('');
  LIST.forEach((l,i)=>{if(!shots[i])console.log('FAIL 못 그림:',l[1])});
  const p2=await b.newPage({viewport:{width:1280,height:800},deviceScaleFactor:scale});
  await p2.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:1280px}h1{font-size:34px;margin:18px 20px 10px}.g{display:grid;grid-template-columns:1fr 1fr}.g div{padding-bottom:14px}img{width:640px;display:block}b{display:block;font-size:28px;margin:8px 20px 0}i{display:block;font-style:normal;font-size:21px;color:#444;margin:2px 20px}</style><h1>게임의 전체 차종 (${shots.filter(Boolean).length}가지)</h1><div class=g>${cells}</div>`);
  await p2.screenshot({path:out,fullPage:true});console.log('sheet',out,shots.filter(Boolean).length+'/'+LIST.length);await b.close()})();
