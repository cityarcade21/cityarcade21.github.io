// 케이 '팟캐스트 릴스' 시안 사진(2026-12-19): 어두운 커튼 + 마이크 + 주황 기울임 자막, 구도 후보 여러 개를 한 장에.
// node tools/characters/kay_reel_shot.js <저장.jpg> [주소]   (서버: python3 -m http.server 8802 --bind 127.0.0.1)
// 후보는 아래 CANDS. 칸 하나는 1080×1920으로 그려 540×960으로 줄여 붙인다.
const {chromium}=require('playwright');
const out=process.argv[2],base=process.argv[3]||'http://127.0.0.1:8802';
const CANDS=JSON.parse(process.env.CANDS||'null')||[
  {label:'A 얼굴·어깨',zoom:.8,yaw:0,open:.45,fy:.3},
  {label:'B 가슴 위',zoom:.55,yaw:0,open:.45,fy:.28},
  {label:'C 허리 위(참고 릴스 구도)',zoom:.36,yaw:0,open:.45,fy:.27},
  {label:'D 비스듬히 가슴 위',zoom:.52,yaw:-18,open:.45,fy:.28}];
// 릴스 안전영역(1080×1920): 위 250·아래 420·왼쪽 60·오른쪽 150(아이콘) 안에 글자를 둔다. 얼굴 높이는 fy(화면 높이 비율)
const CAP=JSON.parse(process.env.CAP||'null')||{num:'#1',lines:['“Come here, tell','me everything'],ko:['“이리 와, 다 말해 봐']};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:1950}});
  p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(base+'/tools/characters/mouth_test.html');await p.waitForFunction('window.__ready');
  if(process.env.SAFE)await p.evaluate(()=>{window.__safe=1});
  const res=await p.evaluate(async([C,cap])=>{const {T,sc,r}=__mt;const c=await __mt.get('kay');
    // 어두운 커튼 배경
    const bc=document.createElement('canvas');bc.width=512;bc.height=1024;const bg=bc.getContext('2d');
    for(let x=0;x<512;x++){const f=.5+.5*Math.sin(x/512*Math.PI*2*9+Math.sin(x*.05)*.8),v=8+f*22;bg.fillStyle=`rgb(${v*1.15|0},${v*.82|0},${v*.62|0})`;bg.fillRect(x,0,1,1024)}
    const vg=bg.createRadialGradient(256,420,60,256,520,620);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.75)');bg.fillStyle=vg;bg.fillRect(0,0,512,1024);
    const tx=new T.CanvasTexture(bc);tx.encoding=T.sRGBEncoding;sc.background=tx;
    // 조명: 따뜻한 앞 왼쪽 빛 + 약한 바닥빛
    sc.children.filter(o=>o.isLight).forEach(l=>{if(l.isHemisphereLight){l.intensity=.55;l.groundColor.set(0x3a2a24)}else{l.intensity=.75;l.color.set(0xffe2c4)}});
    // 마이크(머리뼈 기준 자리)
    const hp=c.K.B.head.getWorldPosition(new T.Vector3()),s0=c.K.B.head.getWorldScale(new T.Vector3()).x,rq=c.K.root.getWorldQuaternion(new T.Quaternion()),L=c.mo.L*s0;
    const blk=new T.MeshStandardMaterial({color:0x2b2b2b,roughness:.55,metalness:.3}),foam=new T.MeshStandardMaterial({color:0x333333,roughness:1});
    const mic=new T.Group(),bodyM=new T.Mesh(new T.CylinderGeometry(.1*L,.1*L,.7*L,24),blk),head=new T.Mesh(new T.CylinderGeometry(.13*L,.13*L,.42*L,24),foam);
    head.position.y=.55*L;mic.add(bodyM,head);const arm=new T.Mesh(new T.CylinderGeometry(.035*L,.035*L,4*L,10),blk);arm.rotation.z=Math.PI/2.6;arm.position.set(1.7*L,-.9*L,0);mic.add(arm);
    mic.rotation.set(.55,0,.75);mic.position.set(1.05*L,-1.55*L,1.0*L);mic.position.applyQuaternion(rq).add(hp);mic.quaternion.premultiply(rq);sc.add(mic);
    const outs=[];
    for(const o of C){const H2=Math.round(2*(1-o.fy)*1920),url=await __mt.talk({id:'kay',t:0,open:o.open,zoom:o.zoom,yaw:o.yaw,nod:o.nod||0},1080,H2);
      const im=new Image();im.src=url;await im.decode();const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;const g=cv.getContext('2d');g.drawImage(im,0,-(H2/2-o.fy*1920));
      // 자막: 참고 릴스처럼 가운데 조금 아래, 주황 굵은 기울임 + 검은 테두리·그림자
      const X=495,MW=850;g.textAlign='center';g.lineJoin='round';const draw=(t,y,sz,f,col)=>{g.font=f.replace('SZ',sz);g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=18;g.lineWidth=sz*.16;g.strokeStyle='#1a0d05';g.strokeText(t,X,y,MW);g.shadowBlur=0;g.fillStyle=col;g.fillText(t,X,y,MW)};
      const EN='italic 900 SZpx "Liberation Serif",serif',KO='bold SZpx "WenQuanYi Zen Hei",sans-serif';let y=1060;
      draw(cap.num,y,100,EN,'#ffa53a');y+=118;cap.lines.forEach(t=>{draw(t,y,96,EN,'#ffa53a');y+=104});y+=6;(cap.ko||[]).forEach(t=>{draw(t,y,70,KO,'#ffffff');y+=84});
      if(window.__safe){g.strokeStyle='rgba(0,255,120,.8)';g.lineWidth=4;g.setLineDash([18,12]);g.strokeRect(60,250,1080-60-150,1920-250-420);g.setLineDash([])}
      outs.push(cv.toDataURL('image/jpeg',.92))}
    // 한 장에 나란히
    const S=document.createElement('canvas'),cw=540,ch=960,top=56;S.width=cw*C.length+12*(C.length-1);S.height=ch+top;const sg=S.getContext('2d');sg.fillStyle='#111';sg.fillRect(0,0,S.width,S.height);
    for(let i=0;i<outs.length;i++){const im=new Image();im.src=outs[i];await im.decode();const x=i*(cw+12);sg.drawImage(im,x,top,cw,ch);sg.font='bold 30px "WenQuanYi Zen Hei",sans-serif';sg.fillStyle='#ffe27a';sg.textAlign='left';sg.fillText((i+1)+'. '+C[i].label,x+10,40)}
    document.body.innerHTML='';document.body.style.background='#111';S.style.display='block';document.body.appendChild(S);return [S.width,S.height]},[CANDS,CAP]);
  await p.setViewportSize({width:res[0],height:res[1]});await p.screenshot({path:out,type:'jpeg',quality:90,clip:{x:0,y:0,width:res[0],height:res[1]}});console.log(out,res);await b.close()})();
