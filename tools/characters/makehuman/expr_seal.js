// 입꼬리 틈 없애기(세리나표정1, 2026-12-14): 웃음 unit(입꼬리 당김 등)에서 윗입술 선만 올라가고 아랫입술 선이 덜 따라와 입꼬리에 입 안쪽 면(삼각형)이 보이는 것을,
//  아랫입술 선이 윗입술 선과 같이 움직이도록 아랫입술 살(선 아래 0.9×입 반폭까지, 입꼬리 쪽일수록 세게)에 보정 옮김을 더해 morph에 구워 넣는다. 입 선(c1 윗줄·c2 아랫줄)은 mouth.js가 찾은 것.
// node tools/characters/makehuman/expr_seal.js <인물 id> <game.json ...>   (서버 8811, 저장소 뿌리. 파일을 고쳐 씀. 두 번 돌리면 두 번 더해지니 한 번만)
const {chromium}=require('playwright'),fs=require('fs');const [,,ID,...FS]=process.argv;
const UNITS=(process.env.UNITS||'mouth-corner-puller,mouth-elevation,mouth-retraction,mouth-upward-retraction').split(','),DR=+(process.env.DR||0),FAL=+(process.env.FAL||.9);
const sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const f of FS){const M=JSON.parse(fs.readFileSync(f));const p=await b.newPage();await p.goto('http://127.0.0.1:8811/tools/characters/group_photo.html?x');
  await p.setContent('<script src="http://127.0.0.1:8811/lib/three.min.js"></script><script src="http://127.0.0.1:8811/tools/characters/mouth.js"></script>');
  const R=await p.evaluate(([M,ID])=>{const m=M.meshes.find(q=>q.name==='body'),g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(m.pos.flat()),3));
   const mo=Mouth.setup(M,g,null,{id:ID});return {c1:mo.c1,c2:mo.c2,hw:mo.hw}},[M,ID]);await p.close();
  const m=M.meshes.find(q=>q.name==='body'),P=m.pos,{c1,c2,hw}=R,ln=ch=>ch.map(i=>[P[i][0],i]).sort((a,b)=>a[0]-b[0]);const QU=ln(c1),QL=ln(c2);
  const itp=(q,x,fn)=>{if(x<=q[0][0])return fn(q[0][1]);for(let k=1;k<q.length;k++)if(x<=q[k][0]){const a=q[k-1],c=q[k],t=c[0]-a[0]<1e-7?1:(x-a[0])/(c[0]-a[0]);const fa=fn(a[1]),fc=fn(c[1]);return fa.map((v,j)=>v+(fc[j]-v)*t)}return fn(q[q.length-1][1])};
  const xs=QU.map(q=>q[0]),x0=Math.min(...xs),x1=Math.max(...xs);let rep=[];
  for(const u of UNITS){const mo=m.morph&&m.morph[u];if(!mo)continue;const D=new Map();for(let q=0;q<mo.i.length;q++)D.set(mo.i[q],[mo.d[3*q],mo.d[3*q+1],mo.d[3*q+2]]);const ds=i=>D.get(i)||[0,0,0];
   let n=0;for(let v=0;v<P.length;v++){const pp=P[v],dx=Math.abs(pp[0])/hw;if(dx>1.4)continue;const x=Math.min(x1,Math.max(x0,pp[0])),yl=itp(QL,x,i=>[P[i][1]])[0];
    if(pp[1]>yl+.02*hw||pp[1]<yl-FAL*hw)continue;const w=sm(0,1,1-(yl-pp[1])/(FAL*hw))*sm(DR,DR+.4,dx)*(1-sm(1.1,1.4,dx));if(w<1e-3)continue;
    const dU=itp(QU,x,ds),dL=itp(QL,x,ds),c=[0,1,2].map(j=>w*(dU[j]-dL[j]));if(Math.max(...c.map(Math.abs))<4e-4)continue;const o=ds(v);D.set(v,[o[0]+c[0],o[1]+c[1],o[2]+c[2]]);n++}
   const I=[...D.keys()].sort((a,b)=>a-b);mo.i=I;mo.d=I.flatMap(i=>D.get(i).map(v=>Math.round(v*1e4)/1e4));rep.push(u.replace('mouth-','')+' '+n)}
  fs.writeFileSync(f,JSON.stringify(M));console.log(f,rep.join(', '))}
 await b.close()})();
