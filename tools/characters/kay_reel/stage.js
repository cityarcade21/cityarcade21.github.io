/* 케이 팟캐스트 릴스 무대(2026-12-19, 브라우저용): tools/characters/mouth_test.html 위에서 window.KayStage를 만든다.
   setup(): 어두운 커튼 배경·따뜻한 조명·마이크, 표정(모델 json morph) 준비. 표정 값 표는 chars/face_expr.js(먼저 읽어 둘 것)
   frame(o,w,h): o={open,round,nod,turn,tilt,zoom,yaw,fy, W(표정 값) 또는 face(A01~B21), cap:{style,num,en[],ko[]}, capA(자막 진하기 0~1)} → 1080×1920 캔버스
   자막: 대사(style q)는 주황 굵은 기울임, 설명(n)은 흰 굵은 글씨에 *단어*만 주황, 아래 한글. 릴스 안전영역(위 250·아래 420·왼쪽 60·오른쪽 150) 안, 가로 가운데 X=495 */
window.KayStage=(()=>{let c,PARTS,T;const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;const g=cv.getContext('2d');
async function setup(){T=__mt.T;const sc=__mt.sc;c=await __mt.get('kay');
  const bc=document.createElement('canvas');bc.width=512;bc.height=1024;const bg=bc.getContext('2d');
  for(let x=0;x<512;x++){const f=.5+.5*Math.sin(x/512*Math.PI*2*9+Math.sin(x*.05)*.8),v=8+f*22;bg.fillStyle=`rgb(${v*1.15|0},${v*.82|0},${v*.62|0})`;bg.fillRect(x,0,1,1024)}
  const vg=bg.createRadialGradient(256,420,60,256,520,620);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.75)');bg.fillStyle=vg;bg.fillRect(0,0,512,1024);
  const tx=new T.CanvasTexture(bc);tx.encoding=T.sRGBEncoding;sc.background=tx;
  sc.children.filter(o=>o.isLight).forEach(l=>{if(l.isHemisphereLight){l.intensity=.55;l.groundColor.set(0x3a2a24)}else{l.intensity=.75;l.color.set(0xffe2c4)}});
  const hp=c.K.B.head.getWorldPosition(new T.Vector3()),s0=c.K.B.head.getWorldScale(new T.Vector3()).x,rq=c.K.root.getWorldQuaternion(new T.Quaternion()),L=c.mo.L*s0;
  const blk=new T.MeshStandardMaterial({color:0x2b2b2b,roughness:.55,metalness:.3}),foam=new T.MeshStandardMaterial({color:0x333333,roughness:1});
  const mic=new T.Group(),bodyM=new T.Mesh(new T.CylinderGeometry(.1*L,.1*L,.7*L,24),blk),head=new T.Mesh(new T.CylinderGeometry(.13*L,.13*L,.42*L,24),foam);
  head.position.y=.55*L;mic.add(bodyM,head);const arm=new T.Mesh(new T.CylinderGeometry(.035*L,.035*L,4*L,10),blk);arm.rotation.z=Math.PI/2.6;arm.position.set(1.7*L,-.9*L,0);mic.add(arm);
  mic.rotation.set(.55,0,.75);mic.position.set(1.05*L,-1.55*L,1.0*L);mic.position.applyQuaternion(rq).add(hp);mic.quaternion.premultiply(rq);sc.add(mic);
  PARTS=[];for(const mm of c.M.meshes){if(!mm.morph)continue;let ge=null;c.K.root.traverse(o=>{if(!ge&&o.isSkinnedMesh&&o.geometry.attributes.position.count===mm.pos.length&&(mm.name!=='body'||o===c.body))ge=o.geometry});
    if(ge)PARTS.push({mm,g:ge,body:mm.name==='body',b0:Float32Array.from(mm.name==='body'?c.mo.o0:ge.attributes.position.array)})}
  c.mo.cover()}
// 표정 번호 → 값(입 값 1.2배, 본게임과 같음). mouth-open은 따로 돌려줌
function W(code){const W0=code&&FACE_EXPR.W[code]||{},o={};for(const k in W0)o[k]=k==='mouth-open'?Math.min(1,W0[k]*(FACE_EXPR.MK||1)):W0[k]*(k.startsWith('mouth-')?FACE_EXPR.MG:1);return o}
let lastKey='';
function applyFace(w){const key=JSON.stringify(w);if(key===lastKey)return;lastKey=key;
  for(const P of PARTS){const a=P.g.attributes.position.array;a.set(P.b0);for(const k in w){const D=P.mm.morph[k],v=w[k];if(!D||!v||k==='mouth-open')continue;for(let q=0;q<D.i.length;q++){const j=3*D.i[q];a[j]+=D.d[3*q]*v;a[j+1]+=D.d[3*q+1]*v;a[j+2]+=D.d[3*q+2]*v}}
    if(P.body)c.mo.o0.set(a);P.g.attributes.position.needsUpdate=true}}
function rich(t,y,sz,f,col,hi,a){const X=495,MW=850;g.font=f.replace('SZ',sz);const seg=t.split('*').map((s,i)=>({s,c:i%2?hi:col}));const w=seg.reduce((s,q)=>s+g.measureText(q.s).width,0),k=Math.min(1,MW/w);
  g.save();g.globalAlpha=a;g.lineJoin='round';g.translate(X,y);g.scale(k,1);let x=-w/2;g.textAlign='left';for(const q of seg){g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=18;g.lineWidth=sz*.16;g.strokeStyle='#1a0d05';g.strokeText(q.s,x,0);g.shadowBlur=0;g.fillStyle=q.c;g.fillText(q.s,x,0);x+=g.measureText(q.s).width}g.restore()}
function caption(cap,a){if(!cap||a<=0)return;const SER='italic 900 SZpx "Liberation Serif",serif',SAN='bold SZpx "Liberation Sans",sans-serif',KO='bold SZpx "WenQuanYi Zen Hei",sans-serif',OR='#ffa53a';let y=1060;
  if(cap.style==='q'){if(cap.num){rich(cap.num,y,100,SER,OR,OR,a);y+=118}(cap.en||[]).forEach(t=>{rich(t,y,92,SER,OR,OR,a);y+=100})}
  else{y+=40;(cap.en||[]).forEach(t=>{rich(t,y,84,SAN,'#ffffff',OR,a);y+=96})}
  y+=8;(cap.ko||[]).forEach(t=>{rich(t,y,66,KO,'#ffffff',OR,a);y+=80})}
async function frame(o){const w=o.W||W(o.face),eo=w['mouth-open']||0;applyFace(w);const fy=o.fy??.28,H2=Math.round(2*Math.max(fy,1-fy)*1920);   // 얼굴 높이 fy가 위·아래 어느 쪽이든 화면을 다 덮게
  const url=await __mt.talk({id:'kay',t:o.t||0,open:Math.max(o.open||0,eo),round:o.round||0,zoom:o.zoom??.55,yaw:o.yaw||0,nod:o.nod||0,turn:o.turn||0,tilt:o.tilt||0},1080,H2);
  const im=new Image();im.src=url;await im.decode();g.drawImage(im,0,-(H2/2-fy*1920));caption(o.cap,o.capA??1);
  if(window.__safe){g.strokeStyle='rgba(0,255,120,.8)';g.lineWidth=4;g.setLineDash([18,12]);g.strokeRect(60,250,1080-60-150,1920-250-420);g.setLineDash([])}
  return cv}
return {setup,frame,W}})();
