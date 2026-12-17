// node crowd_shot.js <쿼리> <저장> : 길 행인이 아닌 pedMat 사람 묶음(공원·호숫가) 가운데 하나를 가까이서 찍는다
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:600}});const e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>{if(/INVALID|shader|GL_/i.test(m.text())&&!/ReadPixels/.test(m.text()))e.push(m.text().slice(0,300))});
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
await p.goto('http://127.0.0.1:8765/'+process.argv[2]);await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(9000);
const r=await p.evaluate(()=>{const T=THREE,mat=__ped.PED.torso.material,own=new Set([...Object.values(__ped.PED),...Object.values(__ped.PEDX)]),found=[];
 __scene.traverse(o=>{if(o.isInstancedMesh&&o.material===mat&&!own.has(o)&&o.count>3)found.push(o)});
 const out={sets:found.map(o=>o.count+(o.geometry.attributes.aPS?'a':'n')),lake:window.__lakePeople?window.__lakePeople.walk:null};if(!found.length)return out;
 const pick=found.sort((a,b)=>b.count-a.count)[0],m=new T.Matrix4(),v=new T.Vector3();let best=null;
 for(let i=0;i<pick.count;i++){pick.getMatrixAt(i,m);const q=new T.Vector3().setFromMatrixPosition(m);let n=0;for(let j=0;j<pick.count;j+=3){pick.getMatrixAt(j,m);v.setFromMatrixPosition(m);if(v.distanceTo(q)<9)n++}if(!best||n>best.n)best={q,n}}
 __scene.traverse(o=>{if(o.isMesh)o.visible=true});const cam=new T.PerspectiveCamera(40,1.5,.1,1500);cam.position.set(best.q.x+6,best.q.y+2.2,best.q.z+6);cam.lookAt(best.q.x,best.q.y,best.q.z);__R.render(__scene,cam);out.img=__R.domElement.toDataURL();return out});
if(r.img){require('fs').writeFileSync(process.argv[3],Buffer.from(r.img.split(',')[1],'base64'));delete r.img}console.log(JSON.stringify(r),e.slice(0,4));await b.close()})();
