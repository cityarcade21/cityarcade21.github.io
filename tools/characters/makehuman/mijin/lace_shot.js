// 미진 레이스 속옷 입은 사진 한 장(1 정면 · 2 비스듬히 · 3 옆 · 4 뒤, 2×2, 2배) — 2026-12-26 미진5
// 저장소 뿌리에서 python3 -m http.server 8830 --bind 127.0.0.1 을 켜고:  node tools/characters/makehuman/mijin/lace_shot.js <저장 폴더(스크래치)> [색: white | lightpink]
//  → <폴더>/mijin_lace_<색>_<한국 시간>.jpg. 사진은 커밋하지 않음. 댄스 화면에서 옷(chars/mijin/outfits/lace.json)을 입혀 서 있는 자세로 찍음. 끝나면 서버를 끈다
const {chromium}=require('playwright');const OUT=process.argv[2],COL=process.argv[3]||'white',W=520,H=900;
const TOP='../lace_top_'+COL+'.png',BOT=COL==='white'?'../../mayparker/uni/lace_bot_white.png':'../lace_bot_'+COL+'.png';   // 그림 경로는 chars/mijin/outfits/ 기준(흰색 아랫옷은 메이 것을 같이 씀)
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));p.on('response',r=>{if(r.status()>=400)console.log(r.status(),r.url())});
await p.goto('http://localhost:8830/dance/index.html?t=0.1');await p.waitForFunction(()=>window.__ready,null,{timeout:120000});
await p.evaluate(async([W,H,TOP,BOT])=>{window.__freeze=1;await new Promise(r=>setTimeout(r,300));
 const M=await Dance.load('mijin','mijin_game.json',{id:'lace',shape:'lace',name:'x',en:'x',tex:{lacetop:TOP,lacebot:BOT}});
 for(const o of S.children)if(!o.isLight)o.visible=false;for(const e of document.body.querySelectorAll('*'))if(e!==R.domElement&&!e.contains(R.domElement))e.style.visibility='hidden';R.domElement.style.visibility='visible';
 const K=makeGirl(M);S.add(K.root);K.root.position.set(0,0,0);Dance.stand(K,0);K.root.updateMatrixWorld(true);
 const bb=new THREE.Box3().setFromObject(K.root),hh=(bb.max.y-bb.min.y)*.54,cy=(bb.max.y+bb.min.y)/2,c=new THREE.OrthographicCamera(-hh*W/H,hh*W/H,cy+hh,cy-hh,.1,200);c.position.set(0,0,60);c.lookAt(0,0,59);c.updateProjectionMatrix();
 S.background=new THREE.Color(0x303034);R.setPixelRatio(2);R.setSize(W,H);window.__cam=c;window.__K=K;await new Promise(r=>setTimeout(r,2500))},[W,H,TOP,BOT]);
const shots=[];for(const ry of [0,-0.6,-Math.PI/2,Math.PI]){await p.evaluate(ry=>{__K.root.rotation.y=ry;Dance.stand(__K,0);R.render(S,__cam)},ry);shots.push((await p.screenshot()).toString('base64'))}
const q=await b.newPage({viewport:{width:W*2,height:H*2},deviceScaleFactor:2});
await q.setContent('<body style="margin:0;background:#303034"><div style="display:grid;grid-template-columns:'+W+'px '+W+'px">'+shots.map((s,i)=>'<div style="position:relative"><img style="display:block;width:'+W+'px" src="data:image/png;base64,'+s+'"><b style="position:absolute;left:14px;top:10px;color:#fff;font:700 30px sans-serif">'+(i+1)+'</b></div>').join('')+'</div>');
const t=new Date(Date.now()+9*3600e3).toISOString().replace(/[-:T]/g,'').slice(0,14),f=OUT+'/mijin_lace_'+COL+'_'+t.slice(0,8)+'_'+t.slice(8)+'.jpg';await q.screenshot({path:f,type:'jpeg',quality:90});console.log(f);await b.close()})();
