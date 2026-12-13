// 머리카락 점검 그림(2026-12-13 어려운 일 19): node hair_view.js <저장소> <모델 폴더> <model.json> <out.png> [views]  머리만, 묶은 자세, group.js와 같은 머리카락 재질 2겹. env W(칸 크기) WIRE=1
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [,,REPO,DIR,MODEL,OUT,VIEWS]=process.argv;
const V=VIEWS?JSON.parse(VIEWS):[[-35,-25,1.9],[-80,-5,1.9],[-80,-30,1.9],[0,5,1.9],[0,40,1.4],[-140,0,1.9],[35,-25,1.9],[-20,-45,1.6]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const W=+(process.env.W||600),H=W,C=4,R=Math.ceil(V.length/C);const p=await b.newPage({viewport:{width:W*C,height:H*R}});
 p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>console.log(m.text()));
 await p.route('http://local/**',r=>{let u=new URL(r.request().url()).pathname;let f=u.startsWith('/m/')?path.join(DIR,u.slice(3)):u=='/'?null:path.join(REPO,u);
  if(!f)return r.fulfill({status:200,contentType:'text/html',body:'<body style="margin:0;background:#888"><script src="/lib/three.min.js"></script>'});
  if(!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,body:fs.readFileSync(f)})});
 await p.goto('http://local/');
 await p.evaluate(async({MODEL,V,W,H,C,R,WIRE})=>{const T=THREE;const M=await (await fetch('/m/'+MODEL)).json();
  const rn=new T.WebGLRenderer({antialias:true});rn.setSize(W*C,H*R);rn.outputEncoding=T.sRGBEncoding;document.body.appendChild(rn.domElement);rn.autoClear=false;
  const sc=new T.Scene();sc.background=new T.Color(0x8a8780);sc.add(new T.HemisphereLight(0xffffff,0x554433,0.75));const dl=new T.DirectionalLight(0xfff0e0,0.9);dl.position.set(2,6,5);sc.add(dl);
  const L=new T.TextureLoader();let pend=0;await new Promise(res=>{for(const m of M.meshes){if(!['hair','body','earrings'].includes(m.name))continue;
   const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);g.computeVertexNormals();
   pend++;const t=L.load('/m/'+m.tex,()=>{if(--pend==0)res()},undefined,()=>{if(--pend==0)res()});t.encoding=T.sRGBEncoding;t.anisotropy=8;
   const mat=new T.MeshStandardMaterial({map:t,roughness:0.75});
   if(m.col){const c=[];for(const v of m.col)c.push(v,v,v);g.setAttribute('color',new T.Float32BufferAttribute(c,3));mat.vertexColors=true}
   if(m.name=='hair'){mat.roughness=0.82;mat.alphaTest=0.55;const soft=mat.clone();soft.transparent=true;soft.alphaTest=0.04;soft.depthWrite=false;
    const gb=g.clone();const na=gb.attributes.normal.array;for(let q=0;q<na.length;q++)na[q]=-na[q];
    for(const [mt,ord] of [[soft,5],[mat,3]]){mt.side=T.FrontSide;const bk=mt.clone();bk.side=T.BackSide;const a=new T.Mesh(gb,bk);a.renderOrder=ord;sc.add(a);const f=new T.Mesh(g,mt);f.renderOrder=ord;sc.add(f)}
    if(WIRE){const w=new T.Mesh(g,new T.MeshBasicMaterial({color:0x2030ff,wireframe:true,transparent:true,opacity:0.5}));w.renderOrder=9;sc.add(w)}
   }else sc.add(new T.Mesh(g,mat))}});
  const cam=new T.PerspectiveCamera(28,1,0.1,100);rn.clear();
  V.forEach((v,i)=>{const [az,el,d,cx,cy,cz]=v;const c=new T.Vector3(cx||0,cy||7.6,cz||0.4),a=az*Math.PI/180,e=el*Math.PI/180,D=d*3;
   cam.position.set(c.x+D*Math.sin(a)*Math.cos(e),c.y+D*Math.sin(e),c.z+D*Math.cos(a)*Math.cos(e));cam.lookAt(c);
   const x=(i%C)*W,y=(R-1-Math.floor(i/C))*H;rn.setViewport(x,y,W,H);rn.setScissor(x,y,W,H);rn.setScissorTest(true);rn.render(sc,cam)});
 },{MODEL,V,W,H,C,R,WIRE:process.env.WIRE==='1'});
 await p.waitForTimeout(300);await p.screenshot({path:OUT});await b.close()})();
