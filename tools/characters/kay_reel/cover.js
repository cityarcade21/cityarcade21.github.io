// 케이 팟캐스트 릴스 커버(2026-12-20): 무대(stage.js) 위에 케이(얼굴 화면 가운데쯤) + 제목(프로필 3:4 안쪽 위, y 340~740) + 한글 한 줄.
// node tools/characters/kay_reel/cover.js <저장.jpg> <커버.json> [한 장씩 저장할 폴더]   (서버 8802)
// 커버 하나: {label, face, fy(.5), zoom(.55), lines:[[글, 'sans'|'serif', 색(w|o), 크기]…], ko}. 여러 개면 나란히 붙인 시안 한 장. SAFE=1이면 3:4 잘림·제목 자리 점선
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,out,file,dir]=process.argv,base=process.env.BASE||'http://127.0.0.1:8802',C=JSON.parse(fs.readFileSync(file,'utf8'));
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:1950}});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto(base+'/tools/characters/mouth_test.html');await p.waitForFunction('window.__ready');
  await p.addScriptTag({url:base+'/chars/face_expr.js'});await p.addScriptTag({url:base+'/tools/characters/kay_reel/stage.js'});await p.evaluate(()=>KayStage.setup());
  if(process.env.SAFE)await p.evaluate(()=>{window.__cs=1});
  const urls=await p.evaluate(async C=>{const R=[];for(const o of C){const cv=await KayStage.frame({face:o.face,open:o.open??.12,fy:o.fy??.5,zoom:o.zoom??.55,cap:null});const g=cv.getContext('2d');
    // 제목 위 어둡게(글자 잘 읽히게)
    const gr=g.createLinearGradient(0,0,0,900);gr.addColorStop(0,'rgba(0,0,0,.55)');gr.addColorStop(.5,'rgba(0,0,0,.45)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,1080,900);
    const F={sans:'900 SZpx "Liberation Sans",sans-serif',serif:'italic 900 SZpx "Liberation Serif",serif',ko:'bold SZpx "WenQuanYi Zen Hei",sans-serif'},COL={w:'#ffffff',o:'#ffa53a'};
    const draw=(t,y,sz,f,col)=>{g.font=f.replace('SZ',sz);const w=g.measureText(t).width,k=Math.min(1,900/w);g.save();g.translate(540,y);g.scale(k,1);g.textAlign='center';g.lineJoin='round';
      g.shadowColor='rgba(0,0,0,.9)';g.shadowBlur=22;g.lineWidth=sz*.17;g.strokeStyle='#1a0d05';g.strokeText(t,0,0);g.shadowBlur=0;g.fillStyle=col;g.fillText(t,0,0);g.restore()};
    let y=o.y0||430;for(const [t,f,c,sz] of o.lines){draw(t,y,sz,F[f],COL[c]);y+=sz*1.12}if(o.ko)draw(o.ko,y+14,64,F.ko,'#ffffff');
    if(window.__cs){g.strokeStyle='rgba(60,140,255,.9)';g.lineWidth=5;g.setLineDash([24,16]);g.strokeRect(0,240,1080,1440);g.strokeStyle='rgba(0,255,120,.8)';g.strokeRect(90,340,900,400);g.setLineDash([])}
    R.push(cv.toDataURL('image/jpeg',.93))}return R},C);
  if(dir){fs.mkdirSync(dir,{recursive:true});urls.forEach((u,i)=>fs.writeFileSync(path.join(dir,'cover_'+String.fromCharCode(65+i)+'.jpg'),Buffer.from(u.split(',')[1],'base64')))}
  const res=await p.evaluate(async([U,L])=>{const S=document.createElement('canvas'),cw=540,ch=960,top=56,gap=12;S.width=U.length*cw+(U.length-1)*gap;S.height=ch+top;const g=S.getContext('2d');g.fillStyle='#111';g.fillRect(0,0,S.width,S.height);
    for(let i=0;i<U.length;i++){const im=new Image();im.src=U[i];await im.decode();g.drawImage(im,i*(cw+gap),top,cw,ch);g.font='bold 28px "WenQuanYi Zen Hei",sans-serif';g.fillStyle='#ffe27a';g.fillText((i+1)+'. '+L[i],i*(cw+gap)+10,40,cw-20)}
    document.body.innerHTML='';document.body.style.background='#111';S.style.display='block';document.body.appendChild(S);return [S.width,S.height]},[urls,C.map(o=>o.label)]);
  await p.setViewportSize({width:res[0],height:res[1]});await p.screenshot({path:out,type:'jpeg',quality:90,clip:{x:0,y:0,width:res[0],height:res[1]}});console.log(out,res);await b.close()})();
