// 받은 머리 37개를 세리나·K에게 씌워 한 칸씩 찍기(2026-12-14 세리나케이5). hair_swap.js 사용
// 저장소 뿌리에서 python3 -m http.server 8802 뒤: node tools/characters/hair_shot.js <맞춤 폴더 K> <맞춤 폴더 세리나> <머리 원본 폴더> <hairlab.txt> <출력 폴더>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const [,,FK,FE,HR,LAB,OUT]=process.argv,PORT=process.env.PORT||8802;fs.mkdirSync(OUT,{recursive:true});
const L=[['base','base','지금 머리']].concat(fs.readFileSync(LAB,'utf8').split('\n').filter(l=>/^[AB]\d/.test(l)).map(l=>{const t=l.split(' ');return [t[0],t[1],t.slice(2).join(' ')]}));
const scene={people:[{id:'kay',x:-3.2,z:0,yaw:0,t:0,w:{fin:7,fins:null}},{id:'ember',x:3.2,z:0,yaw:0,t:.9,w:{fin:7,fins:null}}],title:'',rise:0,nofloor:1,cam:{z:40,y:13,ly:10,fov:34}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:480,height:360},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.route('**/hairfit/**',r=>{const u=decodeURIComponent(new URL(r.request().url()).pathname.split('/hairfit/')[1]),[w,...rest]=u.split('/'),f=path.join(w==='K'?FK:w==='E'?FE:HR,...rest);fs.existsSync(f)?r.fulfill({body:fs.readFileSync(f)}):r.fulfill({status:404,body:''})});
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});
 await p.addScriptTag({url:`http://127.0.0.1:${PORT}/tools/characters/hair_swap.js`});await p.evaluate(`(${require('./reel_room3d.js').toString()})()`);await p.addStyleTag({content:'#t{display:none}'});
 for(const [lab,n,name] of L){const ok=await p.evaluate(async([n])=>{const G=__GP,out=[];for(const P of G.P){const w=P.o.id==='kay'?'K':'E';if(n==='base'){await HairSwap.set(P,null);continue}
   const j=await (await fetch(`/hairfit/${w}/${n}.json`)).json();out.push(await HairSwap.set(P,`/hairfit/${w}/${n}.json`,j.tex&&n!=="1404"?`/hairfit/H/${n}/${j.tex}`:null))}
   const T=G.T;G.sc.updateMatrixWorld(true);G.cam.fov=24;G.cam.updateProjectionMatrix();G.cam.position.set(0,15.6,19);G.cam.lookAt(0,14.4,0);G.r.render(G.sc,G.cam);return out},[n]);
  await p.screenshot({path:path.join(OUT,lab+'.png')});console.log(lab,n,JSON.stringify(ok))}
 await b.close()})();
