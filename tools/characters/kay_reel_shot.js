// 케이 '팟캐스트 릴스' 시안 사진(2026-12-19): 어두운 커튼 + 마이크 + 영어·한글 자막, 칸 여러 개를 한 장에.
// node tools/characters/kay_reel_shot.js <저장.jpg> [장면.json] [칸 수]   (서버: python3 -m http.server 8802 --bind 127.0.0.1, 주소는 BASE)
// 장면.json이 없으면 구도 후보 4개(A~D). 장면 하나: {label, zoom, yaw, fy(얼굴 높이 비율), open(입 벌림), face(표정 번호 A01~B21, chars/face_expr.js W),
//   style:'q'(따옴표 대사: 주황 기울임, num '#1') | 'n'(설명: 흰 굵은 글씨, *단어*는 주황), en:[줄…], ko:[줄…]}
// 칸 하나는 1080×1920으로 그려 540×960으로 줄여 붙인다. SAFE=1이면 릴스 안전영역(위 250·아래 420·왼쪽 60·오른쪽 150)을 점선으로 그린다.
const {chromium}=require('playwright'),fs=require('fs');
const out=process.argv[2],base=process.env.BASE||'http://127.0.0.1:8802',COLS=+(process.argv[4]||0);
const FR=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3],'utf8')):[
  {label:'A 얼굴·어깨',zoom:.8,fy:.3},{label:'B 가슴 위',zoom:.55,fy:.28},{label:'C 허리 위(참고 릴스 구도)',zoom:.36,fy:.27},{label:'D 비스듬히 가슴 위',zoom:.52,yaw:-18,fy:.28}]
  .map(o=>Object.assign({open:.45,style:'q',num:'#1',en:['“Come here, tell','me everything'],ko:['“이리 와, 다 말해 봐']},o));
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:1950}});
  p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(base+'/tools/characters/mouth_test.html');await p.waitForFunction('window.__ready');
  if(process.env.SAFE)await p.evaluate(()=>{window.__safe=1});
  await p.addScriptTag({url:base+'/chars/face_expr.js'});
  const res=await p.evaluate(async([F,COLS])=>{const {T,sc}=__mt;const c=await __mt.get('kay');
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
    // 표정: 모델 json의 morph(몸·눈썹·속눈썹)를 점에 더한다. 몸은 입 모듈의 바탕(mo.o0)에도 넣는다(본게임 kayFace와 같은 방식)
    const PARTS=[];for(const mm of c.M.meshes){if(!mm.morph)continue;let g=null;c.K.root.traverse(o=>{if(!g&&o.isSkinnedMesh&&o.geometry.attributes.position.count===mm.pos.length&&(mm.name!=='body'||o===c.body))g=o.geometry});
      if(g)PARTS.push({mm,g,body:mm.name==='body',b0:Float32Array.from(mm.name==='body'?c.mo.o0:g.attributes.position.array)})}
    c.mo.cover();
    const face=code=>{const W0=code&&FACE_EXPR.W[code]||{},W={};for(const k in W0)W[k]=W0[k]*(k.startsWith('mouth-')&&k!=='mouth-open'?FACE_EXPR.MG:1);
      for(const P of PARTS){const a=P.g.attributes.position.array;a.set(P.b0);for(const k in W){const D=P.mm.morph[k],v=W[k];if(!D||!v||k==='mouth-open')continue;for(let q=0;q<D.i.length;q++){const j=3*D.i[q];a[j]+=D.d[3*q]*v;a[j+1]+=D.d[3*q+1]*v;a[j+2]+=D.d[3*q+2]*v}}
        if(P.body)c.mo.o0.set(a);P.g.attributes.position.needsUpdate=true}
      return Math.min(1,(W0['mouth-open']||0)*(FACE_EXPR.MK||1))};
    const outs=[];
    for(const o of F){const op=Math.max(o.open||0,face(o.face));const H2=Math.round(2*(1-o.fy)*1920),url=await __mt.talk({id:'kay',t:0,open:op,zoom:o.zoom,yaw:o.yaw||0,nod:o.nod||0},1080,H2);
      const im=new Image();im.src=url;await im.decode();const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;const g=cv.getContext('2d');g.drawImage(im,0,-(H2/2-o.fy*1920));
      // 자막: 가슴 높이, 안전영역 가운데(X=495). 대사는 주황 굵은 기울임, 설명은 흰 굵은 글씨에 *강조*만 주황. 아래에 한글
      const X=495,MW=850;g.lineJoin='round';
      const rich=(t,y,sz,f,col,hi)=>{g.font=f.replace('SZ',sz);const seg=t.split('*').map((s,i)=>({s,c:i%2?hi:col}));let w=seg.reduce((a,q)=>a+g.measureText(q.s).width,0);const k=Math.min(1,MW/w);
        g.save();g.translate(X,y);g.scale(k,1);let x=-w/2;g.textAlign='left';for(const q of seg){g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=18;g.lineWidth=sz*.16;g.strokeStyle='#1a0d05';g.strokeText(q.s,x,0);g.shadowBlur=0;g.fillStyle=q.c;g.fillText(q.s,x,0);x+=g.measureText(q.s).width}g.restore()};
      const SER='italic 900 SZpx "Liberation Serif",serif',SAN='bold SZpx "Liberation Sans",sans-serif',KO='bold SZpx "WenQuanYi Zen Hei",sans-serif',OR='#ffa53a';let y=1060;
      if(o.style==='q'){if(o.num){rich(o.num,y,100,SER,OR,OR);y+=118}o.en.forEach(t=>{rich(t,y,92,SER,OR,OR);y+=100})}
      else{y+=40;o.en.forEach(t=>{rich(t,y,84,SAN,'#ffffff',OR);y+=96})}
      y+=8;(o.ko||[]).forEach(t=>{rich(t,y,66,KO,'#ffffff',OR);y+=80});
      if(window.__safe){g.strokeStyle='rgba(0,255,120,.8)';g.lineWidth=4;g.setLineDash([18,12]);g.strokeRect(60,250,1080-60-150,1920-250-420);g.setLineDash([])}
      outs.push(cv.toDataURL('image/jpeg',.92))}
    // 한 장에(COLS칸씩 줄바꿈)
    const nc=COLS||F.length,nr=Math.ceil(F.length/nc),S=document.createElement('canvas'),cw=540,ch=960,top=56,gap=12;S.width=cw*nc+gap*(nc-1);S.height=(ch+top)*nr+gap*(nr-1);const sg=S.getContext('2d');sg.fillStyle='#111';sg.fillRect(0,0,S.width,S.height);
    for(let i=0;i<outs.length;i++){const im=new Image();im.src=outs[i];await im.decode();const x=i%nc*(cw+gap),y=(i/nc|0)*(ch+top+gap);sg.drawImage(im,x,y+top,cw,ch);sg.font='bold 28px "WenQuanYi Zen Hei",sans-serif';sg.fillStyle='#ffe27a';sg.textAlign='left';sg.fillText((i+1)+'. '+F[i].label,x+10,y+40,cw-20)}
    document.body.innerHTML='';document.body.style.background='#111';S.style.display='block';document.body.appendChild(S);return [S.width,S.height]},[FR,COLS]);
  await p.setViewportSize({width:res[0],height:res[1]});await p.screenshot({path:out,type:'jpeg',quality:90,clip:{x:0,y:0,width:res[0],height:res[1]}});console.log(out,res);await b.close()})();
