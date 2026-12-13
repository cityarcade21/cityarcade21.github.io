(()=>{if(window.__ROOM)return;window.__ROOM=1;const {T,sc,floor}=__S;sc.fog=null;sc.background=new T.Color(0x1a1a1c);
const L=2.3,HT=2.75;
const tex=(w,h,draw,rep)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.wrapS=t.wrapT=T.RepeatWrapping;if(rep)t.repeat.set(...rep);t.anisotropy=8;return t};
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const grain=(g,w,h,base,amp,blot)=>{g.fillStyle=base;g.fillRect(0,0,w,h);
 for(let i=0;i<blot;i++){const x=rnd()*w,y=rnd()*h,r=20+rnd()*120;const gr=g.createRadialGradient(x,y,0,x,y,r);const d=rnd()<.5;gr.addColorStop(0,d?'rgba(40,38,34,0.10)':'rgba(255,255,250,0.07)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
 const id=g.getImageData(0,0,w,h),a=id.data;for(let i=0;i<a.length;i+=4){const n=(rnd()-.5)*amp;a[i]+=n;a[i+1]+=n;a[i+2]+=n}g.putImageData(id,0,0);
 for(let i=0;i<w*h/900;i++){g.fillStyle='rgba(30,30,30,'+(0.15+rnd()*0.3)+')';const r=0.6+rnd()*1.6;g.beginPath();g.arc(rnd()*w,rnd()*h,r,0,7);g.fill()}};
const DIRTY=(g,w,h,wall)=>{
 // 얼룩 덩어리
 for(let i=0;i<(wall?110:160);i++){const x=rnd()*w,y=wall?h*(0.3+rnd()*0.7):rnd()*h,r=30+rnd()*160;const gr=g.createRadialGradient(x,y,0,x,y,r);const c=rnd()<.3?'48,52,36':(rnd()<.5?'62,50,36':'30,30,28');gr.addColorStop(0,'rgba('+c+','+(0.15+rnd()*0.3)+')');gr.addColorStop(1,'rgba('+c+',0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r)}
 if(wall){ // 위에서 흘러내린 물때·녹물
  for(let i=0;i<24;i++){const x=rnd()*w,len=h*(0.25+rnd()*0.7),y0=rnd()*h*0.3,wd=4+rnd()*22;const rust=rnd()<.35;const gr=g.createLinearGradient(0,y0,0,y0+len);const c=rust?'110,62,28':'38,36,30';gr.addColorStop(0,'rgba('+c+','+(0.15+rnd()*0.3)+')');gr.addColorStop(1,'rgba('+c+',0)');g.fillStyle=gr;g.beginPath();g.moveTo(x,y0);for(let t=0;t<=1;t+=.1)g.lineTo(x+Math.sin(t*9+i)*4+wd*(0.5+0.5*t),y0+len*t);for(let t=1;t>=0;t-=.1)g.lineTo(x+Math.sin(t*9+i)*4,y0+len*t);g.fill()}
  // 바닥 쪽 곰팡이·습기
  const gr=g.createLinearGradient(0,h*0.6,0,h);gr.addColorStop(0,'rgba(36,40,28,0)');gr.addColorStop(1,'rgba(36,40,28,0.7)');g.fillStyle=gr;g.fillRect(0,h*0.6,w,h*0.4);
  for(let i=0;i<220;i++){g.fillStyle='rgba(22,28,18,'+(0.2+rnd()*0.4)+')';g.beginPath();g.arc(rnd()*w,h*(0.82+rnd()*0.18),1+rnd()*5,0,7);g.fill()}
  // 떨어져 나간 자리(철근 보임)
  for(let k=0;k<2;k++){const cx=100+rnd()*(w-200),cy=150+rnd()*(h-300),R0=45+rnd()*55;g.beginPath();for(let a=0;a<6.3;a+=.35){const r=R0*(0.6+rnd()*0.6);g.lineTo(cx+Math.cos(a)*r*1.3,cy+Math.sin(a)*r)}g.closePath();g.fillStyle='#5d5a52';g.fill();g.strokeStyle='rgba(20,20,18,0.8)';g.lineWidth=3;g.stroke();
   for(let n=0;n<180;n++){g.fillStyle='rgba('+(rnd()<.5?'30,28,25':'150,145,135')+','+(0.3+rnd()*0.5)+')';g.fillRect(cx+(rnd()-.5)*R0*2,cy+(rnd()-.5)*R0*1.4,2+rnd()*4,2+rnd()*4)}
   g.strokeStyle='#5a3418';g.lineWidth=7;g.beginPath();g.moveTo(cx-R0*1.1,cy-6);g.lineTo(cx+R0*1.1,cy-2);g.stroke();g.strokeStyle='rgba(140,80,40,0.7)';g.lineWidth=2;g.stroke();
   const rg=g.createLinearGradient(0,cy,0,cy+160);rg.addColorStop(0,'rgba(120,64,26,0.5)');rg.addColorStop(1,'rgba(120,64,26,0)');g.fillStyle=rg;g.fillRect(cx-R0*0.6,cy,R0*1.2,160)}
 }else{ // 바닥: 물웅덩이 자국·흙
  for(let i=0;i<5;i++){const x=rnd()*w,y=rnd()*h,r=60+rnd()*120;g.fillStyle='rgba(35,34,30,0.25)';g.beginPath();g.ellipse(x,y,r,r*0.6,rnd()*3,0,7);g.fill()}
  for(let i=0;i<6000;i++){g.fillStyle='rgba(50,44,36,'+(0.2+rnd()*0.4)+')';g.fillRect(rnd()*w,rnd()*h,1+rnd()*3,1+rnd()*3)}}
 // 금
 for(let i=0;i<(wall?9:7);i++){let x=rnd()*w,y=wall?rnd()*h*0.4:rnd()*h,a=wall?1.2+rnd()*0.7:rnd()*6.3;g.strokeStyle='rgba(18,17,15,0.85)';g.lineWidth=wall?1.5+rnd()*2:1+rnd()*1.2;g.beginPath();g.moveTo(x,y);const n=20+rnd()*40;for(let j=0;j<n;j++){a+=(rnd()-.5)*0.9;x+=Math.cos(a)*9;y+=Math.sin(a)*9;g.lineTo(x,y);if(rnd()<.07){g.stroke();g.lineWidth*=0.8;g.beginPath();g.moveTo(x,y)}}g.stroke()}
};

// 벽: 노출 콘크리트(거푸집 판 줄 + 구멍)
const mkWall=sd=>{seed=sd;return tex(2048,1224,(g,w,h)=>{grain(g,w,h,'#8b8a84',24,260);const px=w/4.6;
 g.strokeStyle='rgba(50,48,44,0.35)';g.lineWidth=2;for(let y=0;y<h;y+=px*0.9){g.beginPath();g.moveTo(0,y+1);g.lineTo(w,y+1);g.stroke()}for(let x=px*0.5;x<w;x+=px*1.8){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}
 for(let y=px*0.22;y<h;y+=px*0.45)for(let x=px*0.25;x<w;x+=px*0.6){const gr=g.createRadialGradient(x,y,2,x,y,12);gr.addColorStop(0,'#2b2a28');gr.addColorStop(.5,'#4a4844');gr.addColorStop(1,'rgba(120,118,112,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,12,0,7);g.fill()}
  {const gr=g.createLinearGradient(0,h*0.6,0,h);gr.addColorStop(0,'rgba(36,40,28,0)');gr.addColorStop(1,'rgba(36,40,28,0.7)');g.fillStyle=gr;g.fillRect(0,h*0.6,w,h*0.4)}
 })};
const floorT=(()=>{seed=99;return tex(2048,2048,(g,w,h)=>{grain(g,w,h,'#6c6b65',12,300);DIRTY(g,w,h,0)})})();
const W4=[11,23,37,51].map(s=>new T.MeshStandardMaterial({map:mkWall(s),roughness:0.95,side:T.BackSide}));
const room=new T.Mesh(new T.BoxGeometry(2*L,HT,2*L),[W4[0],W4[1],new T.MeshStandardMaterial({color:0x5f5e5a,roughness:1,side:T.BackSide}),new T.MeshStandardMaterial({visible:false}),W4[2],W4[3]]);
room.position.y=HT/2;room.receiveShadow=true;sc.add(room);
floorT.repeat.set(40/4.6,40/4.6);floorT.offset.set(0.152,0.152);floor.material=new T.MeshStandardMaterial({map:floorT,roughness:0.85});
// 천장 전구 하나
const cord=new T.Mesh(new T.CylinderGeometry(0.006,0.006,0.45),new T.MeshStandardMaterial({color:0x111111}));cord.position.set(0,HT-0.225,0);sc.add(cord);
const bulb=new T.Mesh(new T.SphereGeometry(0.045,16,12),new T.MeshBasicMaterial({color:0xfff1c8}));bulb.position.set(0,HT-0.48,0);sc.add(bulb);
const pl=new T.PointLight(0xffd9a0,1.5,8,1.4);pl.position.copy(bulb.position);sc.add(pl);
sc.traverse(o=>{if(o.isDirectionalLight&&o!==__S.sideL)o.intensity*=0.55;if(o.isHemisphereLight)o.intensity*=0.45;if(o===__S.sideL)o.intensity*=0.85});
// 생수병
{const mkB=(crush)=>{const g=new T.Group();
 const pm=new T.MeshStandardMaterial({color:0xcfe6f2,roughness:0.15,metalness:0.0,transparent:true,opacity:0.42,side:T.DoubleSide,depthWrite:false});
 const pts=[[0,0],[0.033,0],[0.035,0.01],[0.035,0.16],[0.03,0.19],[0.014,0.225],[0.013,0.24]].map(p=>new T.Vector2(p[0],p[1]));
 const body=new T.Mesh(new T.LatheGeometry(pts,24),pm);g.add(body);
 const lab=new T.Mesh(new T.CylinderGeometry(0.0358,0.0358,0.055,24,1,true),new T.MeshStandardMaterial({color:rnd()<.5?0x2f7fd0:0x3aa6c8,roughness:0.6,side:T.DoubleSide}));lab.position.y=0.095;g.add(lab);
 const cap=new T.Mesh(new T.CylinderGeometry(0.015,0.015,0.016,16),new T.MeshStandardMaterial({color:0x1b4fa0,roughness:0.5}));cap.position.y=0.248;g.add(cap);
 if(crush)g.scale.set(1.15,1,0.55);g.traverse(o=>{if(o.isMesh)o.castShadow=true});return g};
 const B=[[0.95,0.55,1.2,0],[1.25,-0.45,-0.6,1],[0.55,1.25,2.4,0],[-0.15,-1.35,0.3,0],[-1.45,1.05,1.9,1],[-1.65,-0.85,-1.2,0],[1.55,0.95,0.9,0],[0.1,1.6,-2.2,1]];
 for(const [x,z,ry,cr] of B){const b=mkB(cr);b.rotation.set(0,ry,Math.PI/2);b.position.set(x,0.036*(cr?0.6:1),z);sc.add(b)}
 for(const [x,z] of [[-1.95,1.55],[1.6,-1.2]]){const b=mkB(0);b.position.set(x,0,z);sc.add(b)}}

})()