// node crowd_kind_shot.js <쿼리> <저장> <종류> : 길 행인이 아닌 사람 묶음을 종류별로 가까이서 찍는다
// 종류: sit(공원 벤치) solo(노점·공연·마부) moma(MoMA 줄) bus(버스 정류장) photo(파리 사진 찍는 사람) stand(가장 큰 묶음)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:600}});const e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>{if(/INVALID|shader|GL_/i.test(m.text())&&!/ReadPixels/.test(m.text()))e.push(m.text().slice(0,300))});
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
await p.goto('http://127.0.0.1:8765/'+process.argv[2]);await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(9000);
const r=await p.evaluate(kind=>{const T=THREE,mat=__ped.PED.torso.material,own=new Set([...Object.values(__ped.PED),...Object.values(__ped.PEDX||{})]),sets=[],m=new T.Matrix4(),q=new T.Vector3(),qq=new T.Quaternion(),s=new T.Vector3();
 __scene.updateMatrixWorld(true);__scene.traverse(o=>{if(o.isInstancedMesh&&o.material===mat&&!own.has(o)&&o.geometry.attributes.aPS)sets.push(o)});
 const torso=sets.filter(o=>o.geometry.attributes.position.count===__ped.PED.torso.geometry.attributes.position.count),base=__ped.PED.legL.geometry.attributes.position.count;
 const out={n:torso.map(o=>o.count)};let pos=null,h=0;const inst=(o,i)=>{o.getMatrixAt(i,m);m.premultiply(o.matrixWorld);m.decompose(q,qq,s);const e=new T.Euler().setFromQuaternion(qq,'YXZ');return {p:q.clone(),h:e.y,s:s.x}};
 if(kind==='moma'){const a=__momaQ[4];pos=new T.Vector3(a.x,1,a.z);h=a.h}
 else if(kind==='bus'){const S=(window.__busPpl||[]).find(S=>S.C);out.bus=(window.__busPpl||[]).length;if(S){pos=new T.Vector3(S.p[2][0],1.1,S.p[2][1]);h=S.p[2][2]}}
 else if(kind==='photo'){let ph=null;__scene.traverse(o=>{if(o.isInstancedMesh&&o.geometry.parameters&&Math.abs(o.geometry.parameters.width-.09)<1e-6)ph=ph||o});out.ph=ph?ph.count:-1;if(ph)for(let i=0;i<ph.count&&!pos;i++){const a=inst(ph,i);if(a.s>.5){pos=a.p;pos.y=1;h=a.h}}}
 else{let c=torso.filter(o=>kind==='solo'?o.instanceMatrix.count===1:o.instanceMatrix.count>1);
  if(kind==='sit')c=c.filter(o=>{const l=sets.find(x=>x.geometry.attributes.iMask===o.geometry.attributes.iMask&&x.geometry.attributes.position.count===base+35);return !!l});
  c.sort((a,b)=>b.count-a.count);const o=c[+(new URLSearchParams(location.search).get('k')||0)];if(o){const a=inst(o,+(new URLSearchParams(location.search).get('i')||0));out.cnt=o.count;pos=a.p;h=a.h;out.sc=+a.s.toFixed(2);out.cand=c.length}}
 if(!pos)return out;__scene.traverse(o=>{if(o.isGroup||(o.isMesh&&o.material===mat))o.visible=true});out.pos=[+pos.x.toFixed(1),+pos.y.toFixed(2),+pos.z.toFixed(1)];const cam=new T.PerspectiveCamera(40,1.5,.1,1500),d=+(new URLSearchParams(location.search).get('d')||4.2),Q=new URLSearchParams(location.search),a=Q.get('abs')!==null?+Q.get('abs'):h+.5;cam.position.set(pos.x+Math.sin(a)*d,1.7,pos.z+Math.cos(a)*d);cam.lookAt(pos.x,1,pos.z);__R.render(__scene,cam);out.img=__R.domElement.toDataURL();return out},process.argv[4]||'stand');
if(r.img){require('fs').writeFileSync(process.argv[3],Buffer.from(r.img.split(',')[1],'base64'));delete r.img}console.log(JSON.stringify(r),e.slice(0,4));await b.close()})();
