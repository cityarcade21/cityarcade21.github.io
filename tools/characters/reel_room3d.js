// 3D 침실(2026-12-13 세리나·K 릴스, 사용자 요청: "방이 넓고 침대는 부분만 보임, 배경도 3D, 자연스럽게").
// group_photo.html 장면(window.__GP)에 넣는다. 인물 키 약 17, 발은 y 0, 카메라는 z+ 쪽에서 본다.
module.exports=function(){const G=__GP,T=G.T,sc=G.sc;
 const tex=(w,h,draw,rx=1,ry=1)=>{const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.encoding=T.sRGBEncoding;t.anisotropy=8;return t};
 let s=11;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const M=(o)=>new T.MeshStandardMaterial(Object.assign({roughness:.85,metalness:0},o));
 const box=(w,h,d,m,x,y,z,ry=0)=>{const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.set(x,y,z);b.rotation.y=ry;sc.add(b);return b};
 // 바닥: 밝은 오크 마루
 const wood=tex(512,512,(g,w,h)=>{for(let i=0;i<8;i++){const y=i*h/8,base=[178,138,98].map(v=>v+(rnd()*24-12));g.fillStyle=`rgb(${base})`;g.fillRect(0,y,w,h/8);
   for(let k=0;k<40;k++){g.strokeStyle=`rgba(90,55,30,${.05+rnd()*.08})`;g.beginPath();const yy=y+rnd()*h/8;g.moveTo(0,yy);g.bezierCurveTo(w*.3,yy+rnd()*6-3,w*.6,yy+rnd()*6-3,w,yy+rnd()*4-2);g.stroke()}
   g.fillStyle='rgba(60,35,20,.55)';g.fillRect(0,y,w,1.5);const cut=rnd()*w;g.fillRect(cut,y,1.5,h/8)}},6,12);
 const fl=new T.Mesh(new T.PlaneGeometry(140,140),M({map:wood,roughness:.6}));fl.rotation.x=-Math.PI/2;fl.rotation.z=Math.PI/2;sc.add(fl);
 // 벽: 따뜻한 회백색, 아래 걸레받이
 const wall=M({color:0xc9b6a2,roughness:.95});const BZ=-42,RX=34;
 box(140,60,1,wall,0,30,BZ-.5);box(1,60,140,wall,-RX-.5,30,0);box(1,60,140,wall,RX+.5,30,0);
 const trim=M({color:0xf7f3ee});box(140,1.2,.6,trim,0,.6,BZ+.2);box(.6,1.2,140,trim,-RX+.2,.6,0);box(.6,1.2,140,trim,RX-.2,.6,0);
 // 큰 창(뒷벽 왼쪽), 밤 하늘과 먼 불빛 + 얇은 커튼
 const night=tex(512,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#0b1230');gr.addColorStop(.7,'#25305e');gr.addColorStop(1,'#4a3f6a');g.fillStyle=gr;g.fillRect(0,0,w,h);
   for(let i=0;i<26;i++){const bw=14+rnd()*30,bh=60+rnd()*200,x=rnd()*w;g.fillStyle='#141a36';g.fillRect(x,h-bh,bw,bh);for(let y=h-bh+6;y<h-4;y+=9)for(let xx=x+3;xx<x+bw-3;xx+=6)if(rnd()<.35){g.fillStyle=`rgba(255,${200+rnd()*40|0},140,.85)`;g.fillRect(xx,y,2.5,3.5)}}});
 const win=new T.Mesh(new T.PlaneGeometry(30,30),new T.MeshBasicMaterial({map:night}));win.position.set(-12,22,BZ+.05);sc.add(win);
 const fr=M({color:0xf4f0ea,roughness:.5});box(31.5,1.2,1.2,fr,-12,37,BZ+.4);box(31.5,1.2,1.2,fr,-12,7,BZ+.4);box(1.2,31,1.2,fr,-27.4,22,BZ+.4);box(1.2,31,1.2,fr,3.4,22,BZ+.4);box(.8,30,.8,fr,-12,22,BZ+.4);
 box(34,.8,2.4,fr,-12,6.4,BZ+1);
 const cur=M({color:0xf3ece2,transparent:true,opacity:.92,roughness:1,side:T.DoubleSide});
 for(const cx of [-30,5.6]){const g=new T.PlaneGeometry(7,40,24,1),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,Math.sin(p.getX(i)*1.6)*.7);g.computeVertexNormals();const m=new T.Mesh(g,cur);m.position.set(cx,21,BZ+2);sc.add(m)}
 box(46,.5,.5,M({color:0x9a8a78,metalness:.4,roughness:.4}),-12,41.5,BZ+2);
 // 침대(오른쪽, 화면 밖으로 잘려 일부만 보임). 머리판은 뒷벽 쪽
 const BX=19,BZc=-16;const linen=tex(256,256,(g,w,h)=>{g.fillStyle='#f4efe7';g.fillRect(0,0,w,h);for(let k=0;k<300;k++){g.fillStyle=`rgba(150,130,110,${rnd()*.05})`;g.fillRect(rnd()*w,rnd()*h,2,2)}});
 box(22,2.6,30,M({color:0x6e5040,roughness:.7}),BX,1.6,BZc);                 // 받침
 box(21,3.4,29,M({map:linen,roughness:1}),BX,4.6,BZc);                     // 매트리스
 const dg=new T.BoxGeometry(21.6,1.6,19,8,1,8),dp=dg.attributes.position;for(let i=0;i<dp.count;i++){const x=dp.getX(i),z=dp.getZ(i);if(dp.getY(i)>0)dp.setY(i,dp.getY(i)+Math.sin(x*.5)*.25+Math.cos(z*.4)*.25)}dg.computeVertexNormals();
 const duv=new T.Mesh(dg,M({color:0xb9a58c,roughness:1}));duv.position.set(BX,6.9,BZc+5);sc.add(duv);       // 이불(베이지)
 box(21.8,4,1.2,M({color:0xb9a58c,roughness:1}),BX,5,BZc+14.6);
 box(23,15,1.6,M({color:0x8a6a55,roughness:.8}),BX,7.5,BZc-15.4);           // 머리판
 for(const dx of [-5,5]){const pg=new T.SphereGeometry(1,20,12);const pm=new T.Mesh(pg,M({color:0xfbf8f3,roughness:1}));pm.scale.set(4.4,1.4,2.6);pm.position.set(BX+dx,7.4,BZc-12);pm.rotation.x=-.25;sc.add(pm)}
 // 러그
 const rug=new T.Mesh(new T.CircleGeometry(15,48),M({color:0x8f7f6c,roughness:1}));rug.rotation.x=-Math.PI/2;rug.scale.set(1.3,.75,1);rug.position.set(-1,.05,1);sc.add(rug);
 // 빛: 따뜻한 방 불 + 창 쪽 푸른 빛, 그림자 대신 발밑 부드러운 그늘
 sc.children.filter(o=>o.isHemisphereLight||o.isDirectionalLight).forEach(o=>o.intensity*=.42);
 const pl=new T.PointLight(0xffc890,.55,140,1.2);pl.position.set(6,30,10);sc.add(pl);const wl=new T.PointLight(0x7f8fd0,.35,80,1.5);wl.position.set(-12,22,BZ+8);sc.add(wl);
 const sh=tex(128,128,(g,w,h)=>{const gr=g.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);gr.addColorStop(0,'rgba(0,0,0,.55)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
 for(const P of G.P){const m=new T.Mesh(new T.PlaneGeometry(9,5),new T.MeshBasicMaterial({map:sh,transparent:true,depthWrite:false}));m.rotation.x=-Math.PI/2;m.position.set(P.K.root.position.x,.08,P.K.root.position.z);sc.add(m)}
 sc.fog=new T.Fog(0x2a2024,120,260);document.body.style.background='#1a1416'};
