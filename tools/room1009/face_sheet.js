// 케이 표정 전체 바둑판(2026-12-19 "케이표정전체"): Room1009 케이에 표정 43개(FACE.MH, A01~B21)를 하나씩 씌워 얼굴을 찍고 7칸 바둑판 한 장으로.
// node tools/room1009/face_sheet.js <저장.jpg> [칸 수=7]   (서버: python3 -m http.server 8811 --bind 127.0.0.1, BASE로 바꿈)
// 칸마다 위에 번호·이름. 표정 목록은 room1009/face_mh.js. 확인용은 DSF=1, 사용자에게 보낼 때 DSF=2
const {chromium}=require('playwright');
const out=process.argv[2],COLS=+(process.argv[3]||7),dsf=+(process.env.DSF||1),CW=300,CH=340,TOP=34;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:dsf});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto((process.env.BASE||'http://127.0.0.1:8811/')+'room1009/?dbg&outfit='+(process.env.OUTFIT||'tee_01'));
await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:90000});
await p.evaluate(d=>{window.__D=d},process.env.D||1.4);
const list=await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}
 K.start();K.pose=null;K.post=null;K.g.rotation.y=0;K.gx=0;
 let hy=1.55;K.g.traverse(o=>{if(o.isBone&&o.name==='head'){const v=new THREE.Vector3();o.getWorldPosition(v);hy=v.y}});
 K.cam={d:+(window.__D||.62),y:hy+.05,ly:hy+.05};window.__hy=hy;
 return (R9.FACE.MH||[]).map(e=>({k:e.lab,n:e.nm,w:R9.FACE.SET[e.id]||{}}))});
if(!list.length){console.log('표정 목록(R9.FACE.MH)이 비어 있음');process.exit(1)}
const shots=[];
for(const e of [{k:'00',n:'무표정',w:{}},...list]){
 await p.evaluate(w=>{K.fc=true;R9.FACE.bl=0;R9.FACE.w=Object.assign({},w);R9.FACE.apply()},e.w);await p.waitForTimeout(250);
 shots.push({e,buf:(await p.screenshot({type:'jpeg',quality:90,clip:{x:(390-CW)/2,y:+(process.env.CY||525)-CH/2,width:CW,height:CH}})).toString('base64')})}
const rows=Math.ceil(shots.length/COLS),W=COLS*CW,H=rows*(CH+TOP);
await p.setViewportSize({width:W,height:H});
await p.setContent('<body style="margin:0;background:#111"></body>');
await p.evaluate(([S,COLS,CW,CH,TOP])=>{const cv=document.createElement('canvas');cv.width=COLS*CW;cv.height=Math.ceil(S.length/COLS)*(CH+TOP);cv.style.width=cv.width+'px';document.body.appendChild(cv);
 const g=cv.getContext('2d');g.fillStyle='#111';g.fillRect(0,0,cv.width,cv.height);
 return Promise.all(S.map((s,i)=>new Promise(r=>{const im=new Image();im.onload=()=>{const x=i%COLS*CW,y=(i/COLS|0)*(CH+TOP);g.drawImage(im,x,y+TOP,CW,CH);
  g.font='bold 20px "WenQuanYi Zen Hei",sans-serif';g.fillStyle='#ffe27a';g.fillText((i+1)+'. '+s.e.k+' '+s.e.n,x+8,y+24,CW-14);r()};im.src='data:image/jpeg;base64,'+s.buf})))},[shots,COLS,CW,CH,TOP]);
await p.screenshot({path:out,type:'jpeg',quality:90,fullPage:true});console.log(out,shots.length,'칸');await b.close()})();
