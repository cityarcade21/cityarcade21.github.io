// 롱폼 스틸 세트(2026-12-13 단셀5): SET(이름,옵션)으로 콘크리트 방 대신 다른 장소를 세운다. mk_ep1.py HELPX로 붙인다
// 이름: room(콘크리트 방, o.s=벽 좁힘 비율, o.bulb 밝기, o.door=[그린 비율,밝기], o.open=문 열림+아침 빛, o.mark 손바닥 자국, o.dust 회색 가루, o.lines 빛 줄기)
//       roof(밤 옥상 정원) apt(픽시 원룸, o.bowl='calm'|'boil', o.mirror) garage(잭 정비소) dorm(기숙사) navis(모니터 방) park(동트기 전 공원) bridge(새벽 다리) bench(아침 벤치)
// HOLD(i,'l'|'r',종류) 손에 소품(cup·wrench·phone·book), WINGS(i,꺾임) 투명 날개, SHRINKP(비율)
(()=>{if(window.__LF)return;window.__LF=1;const {T,sc,floor,MS}=__S;
 // 게임 모델은 몸 메시가 옷 속에서 잘려 있어 발이 바닥에 묻힘 → 모든 메시의 가장 낮은 점으로 다시 세움
 MS.forEach(m=>{let mn=1e9;for(const me of m.M.meshes)for(const p of me.pos)mn=Math.min(mn,Array.isArray(p)?p[1]:1e9);if(mn<1e8){m.g2.userData.y0=-mn*0.1+0.003;m.g2.position.y=m.g2.userData.y0}});
 MS.forEach((m,i)=>{if(i>=3&&m.BB.pelvis)m.BB.pelvis.userData.p0=m.BB.pelvis.position.clone()});
 MS.forEach(m=>m.g2.traverse(o=>{if(o.name=='gown_seat')o.visible=false}));   // 베스 드레스의 앉은 자세용 치마 조각은 숨김
 window.YRESET=()=>MS.forEach((m,i)=>{m.g2.position.y=m.g2.userData.y0;if(i>=3&&m.BB.pelvis&&m.BB.pelvis.userData.p0)m.BB.pelvis.position.copy(m.BB.pelvis.userData.p0);m.g2.updateWorldMatrix(true,true)});
 const keep=new Set([floor,...MS.map(m=>m.g2)]);sc.children.forEach(o=>{if(o.isLight&&!o.isPointLight)keep.add(o);if(o.isLight&&o.target)keep.add(o.target)});
 const tex=(w,h,draw)=>{const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=8;return t};
 const M=(c,o)=>new T.MeshStandardMaterial(Object.assign({color:c,roughness:0.8},o||{}));
 const B=(g,w,h,d,m,x,y,z,ry)=>{const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.set(x,y,z);if(ry)b.rotation.y=ry;b.castShadow=b.receiveShadow=true;g.add(b);return b};
 const C=(g,rt,rb,h,m,x,y,z,seg)=>{const b=new T.Mesh(new T.CylinderGeometry(rt,rb,h,seg||20),m);b.position.set(x,y,z);b.castShadow=true;g.add(b);return b};
 const Sph=(g,r,m,x,y,z)=>{const b=new T.Mesh(new T.SphereGeometry(r,20,14),m);b.position.set(x,y,z);b.castShadow=true;g.add(b);return b};
 const glowT=tex(128,128,(g)=>{const gr=g.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)});
 const spr=(g,col,s,x,y,z,op)=>{const m=new T.Sprite(new T.SpriteMaterial({map:glowT,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true,opacity:op??1}));m.scale.set(s,s,1);m.position.set(x,y,z);g.add(m);return m};
 let CR=null,ROOM=null,BUL=null,PL=null,F0=null,BG0=null,cur=null;const sets={};
 const init=()=>{if(CR)return;CR=sc.children.filter(o=>!keep.has(o));F0=floor.material;BG0=sc.background;
  sc.traverse(o=>{if(o.isMesh&&o.geometry.type=='BoxGeometry'&&Array.isArray(o.material))ROOM=o;if(o.isPointLight&&!PL&&o.parent===sc)PL=o;if(o.isMesh&&o.material&&o.material.isMeshBasicMaterial&&o.geometry.type=='SphereGeometry')BUL=o});
  CR=CR.filter(o=>o.visible&&(o.isPointLight?o===PL:true))};
 // ---------- 장소 만들기 ----------
 const sky=(top,bot,stars)=>tex(512,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,top);gr.addColorStop(1,bot);g.fillStyle=gr;g.fillRect(0,0,w,h);if(stars)for(let i=0;i<160;i++){g.fillStyle='rgba(255,255,255,'+(Math.random()*0.7)+')';g.fillRect(Math.random()*w,Math.random()*h*0.6,1.5,1.5)}});
 const dome=(g,t)=>{const s=new T.Mesh(new T.SphereGeometry(40,32,16),new T.MeshBasicMaterial({map:t,side:T.BackSide,fog:false}));g.add(s)};
 const windows=(lit)=>tex(256,512,(g,w,h)=>{g.fillStyle='#10141c';g.fillRect(0,0,w,h);for(let y=8;y<h;y+=22)for(let x=8;x<w;x+=20){const on=Math.random()<lit;g.fillStyle=on?(Math.random()<.5?'#ffd98a':'#ffe9b8'):'#1b2230';g.fillRect(x,y,12,14)}});
 const mk={};
 mk.roof=()=>{const g=new T.Group();dome(g,sky('#050a1c','#1d2c55',1));
  const ft=tex(512,512,(c,w,h)=>{c.fillStyle='#5a5650';c.fillRect(0,0,w,h);c.strokeStyle='#3b3834';c.lineWidth=3;for(let i=0;i<=8;i++){c.beginPath();c.moveTo(i*64,0);c.lineTo(i*64,h);c.stroke();c.beginPath();c.moveTo(0,i*64);c.lineTo(w,i*64);c.stroke()}});ft.wrapS=ft.wrapT=T.RepeatWrapping;ft.repeat.set(6,6);
  g.userData.floor=M(0xffffff,{map:ft,roughness:0.9});
  const wood=M(0x6b4a2e),soil=M(0x3a2a1c),leaf=M(0x2f5a2c,{roughness:0.9}),leaf2=M(0x3f7a38,{roughness:0.9}),fl=M(0xd96a8a);
  for(const [x,z,w] of [[-2.6,-2.4,2.2],[0.4,-2.6,2.6],[2.9,-1.6,1.2],[-3.2,0.4,1.2]]){B(g,w,0.55,0.7,wood,x,0.275,z);B(g,w-0.08,0.04,0.62,soil,x,0.56,z);for(let k=0;k<w*3;k++){const s=Sph(g,0.22+Math.random()*0.18,Math.random()<.5?leaf:leaf2,x-w/2+0.2+Math.random()*(w-0.4),0.75+Math.random()*0.25,z+(Math.random()-.5)*0.4);if(Math.random()<.4)Sph(g,0.05,fl,s.position.x,s.position.y+0.2,s.position.z+0.12)}}
  const rail=M(0x22252a,{metalness:0.6,roughness:0.4});B(g,12,0.05,0.05,rail,0,1.05,-3.4);for(let x=-6;x<=6;x+=0.6)B(g,0.04,1.05,0.04,rail,x,0.52,-3.4);
  const wt=windows(0.35);for(let k=0;k<26;k++){const w=2+Math.random()*4,h=6+Math.random()*22,x=-30+k*2.4+Math.random(),z=-14-Math.random()*14;const t=wt.clone();t.needsUpdate=true;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(w/3,h/6);const b=new T.Mesh(new T.BoxGeometry(w,h,w),new T.MeshBasicMaterial({map:t,fog:false}));b.position.set(x,h/2-6,z);g.add(b)}
  for(let k=0;k<14;k++){const x=-3.5+k*0.55,y=2.35+0.18*Math.sin(k*0.9);spr(g,0xffd27a,0.35,x,y,-3.2);Sph(g,0.025,new T.MeshBasicMaterial({color:0xfff0c0}),x,y,-3.2)}
  const pl=new T.PointLight(0xffc880,1.1,9,1.5);pl.position.set(0,2.4,-2.4);g.add(pl);const moon=new T.PointLight(0x8aa6ff,0.5,30,1);moon.position.set(4,8,6);g.add(moon);
  spr(g,0xdfe8ff,3.5,12,14,-30);return g};
 // 오후 옥상(2026-12-14 단셀10 사용자: "오후 시간대로"): 밤 옥상과 같은 화분·난간, 파란 하늘·낮 빌딩·햇빛
 mk.roofday=()=>{const g=new T.Group();dome(g,sky('#5f9fe0','#cfe3f4',0));
  const ft=tex(512,512,(c,w,h)=>{c.fillStyle='#77726a';c.fillRect(0,0,w,h);c.strokeStyle='#5d5850';c.lineWidth=3;for(let i=0;i<=8;i++){c.beginPath();c.moveTo(i*64,0);c.lineTo(i*64,h);c.stroke();c.beginPath();c.moveTo(0,i*64);c.lineTo(w,i*64);c.stroke()}});ft.wrapS=ft.wrapT=T.RepeatWrapping;ft.repeat.set(6,6);
  g.userData.floor=M(0xffffff,{map:ft,roughness:0.9});
  const wood=M(0x7a5634),soil=M(0x4a3524),leaf=M(0x3d7a36,{roughness:0.9}),leaf2=M(0x56963f,{roughness:0.9}),fl=M(0xe07a96);
  for(const [x,z,w] of [[-2.6,-2.4,2.2],[0.4,-2.6,2.6],[2.9,-1.6,1.2],[-3.2,0.4,1.2]]){B(g,w,0.55,0.7,wood,x,0.275,z);B(g,w-0.08,0.04,0.62,soil,x,0.56,z);for(let k=0;k<w*3;k++){const s=Sph(g,0.22+Math.random()*0.18,Math.random()<.5?leaf:leaf2,x-w/2+0.2+Math.random()*(w-0.4),0.75+Math.random()*0.25,z+(Math.random()-.5)*0.4);if(Math.random()<.4)Sph(g,0.05,fl,s.position.x,s.position.y+0.2,s.position.z+0.12)}}
  const rail=M(0x2a2d33,{metalness:0.6,roughness:0.4});B(g,12,0.05,0.05,rail,0,1.05,-3.4);for(let x=-6;x<=6;x+=0.6)B(g,0.04,1.05,0.04,rail,x,0.52,-3.4);
  const facade=['#8d939c','#a8a196','#6f7884','#b9b2a6','#7d8a96'];
  for(let k=0;k<26;k++){const w=2+Math.random()*4,h=6+Math.random()*22,x=-30+k*2.4+Math.random(),z=-14-Math.random()*14;const fc=facade[k%facade.length];
   const t=tex(256,512,(c,W,H)=>{c.fillStyle=fc;c.fillRect(0,0,W,H);for(let y=8;y<H;y+=22)for(let xx=8;xx<W;xx+=20){const r=Math.random();c.fillStyle=r<.15?'#e8eef4':(r<.6?'#5d7a96':'#7d98b2');c.fillRect(xx,y,12,14)}});t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(w/3,h/6);
   const b=new T.Mesh(new T.BoxGeometry(w,h,w),new T.MeshBasicMaterial({map:t,fog:false,color:0xf2f2f2}));b.position.set(x,h/2-6,z);g.add(b)}
  for(let k=0;k<14;k++){const x=-3.5+k*0.55,y=2.35+0.18*Math.sin(k*0.9);Sph(g,0.025,M(0xeae2c8),x,y,-3.2)}   // 낮이라 전구는 꺼짐
  const hemi=new T.HemisphereLight(0xdcecff,0x8f8576,0.28);g.add(hemi);const sun=new T.DirectionalLight(0xfff0d8,0.55);sun.position.set(6,9,5);g.add(sun);g.add(sun.target);
  spr(g,0xfff6dc,7,14,16,-30,0.9);return g};
 const box=(g,w,h,d,col,map)=>{const m=M(col,{side:T.BackSide,map:map||null,roughness:0.95});const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.y=h/2;b.receiveShadow=true;g.add(b);return b};
 mk.apt=()=>{const g=new T.Group();sc.background=new T.Color(0x201418);
  const wp=tex(256,256,(c,w,h)=>{c.fillStyle='#d9b8b4';c.fillRect(0,0,w,h);c.fillStyle='rgba(255,255,255,0.25)';for(let y=0;y<h;y+=32)for(let x=(y/32%2)*16;x<w;x+=32){c.beginPath();c.arc(x,y,3,0,7);c.fill()}});wp.wrapS=wp.wrapT=T.RepeatWrapping;wp.repeat.set(4,2);
  box(g,5,2.6,5,0xffffff,wp);g.userData.floor=M(0x8a6a50,{roughness:0.7});
  const wood=M(0x7a5236),cloth=M(0xb7c6e6);B(g,1.0,0.75,0.6,wood,0.2,0.375,-1.6);   // 탁자
  const bowl=new T.Mesh(new T.CylinderGeometry(0.2,0.13,0.11,32,1,true),M(0xe8e2d8,{side:T.DoubleSide,roughness:0.3}));bowl.position.set(0.2,0.805,-1.6);g.add(bowl);
  const water=new T.Mesh(new T.CircleGeometry(0.19,32),new T.MeshBasicMaterial({color:0x7fb6d6}));water.rotation.x=-Math.PI/2;water.position.set(0.2,0.84,-1.6);g.add(water);g.userData.water=water;
  B(g,1.9,0.45,1.0,cloth,-1.4,0.225,-1.8);B(g,1.9,0.12,1.0,M(0xf2e6ee),-1.4,0.5,-1.8);   // 침대
  const fr=M(0x9a7a50,{metalness:0.4,roughness:0.4});B(g,0.9,1.7,0.05,fr,1.9,1.15,-2.45);
  const mir=new T.Mesh(new T.PlaneGeometry(0.8,1.6),new T.MeshStandardMaterial({color:0xcfe0ea,metalness:0.9,roughness:0.08}));mir.position.set(1.9,1.15,-2.42);g.add(mir);g.userData.mir=mir;
  const win=new T.Mesh(new T.PlaneGeometry(1.0,1.0),new T.MeshBasicMaterial({map:windows(0.5)}));win.position.set(-1.2,1.6,-2.48);g.add(win);B(g,1.1,0.06,0.08,fr,-1.2,1.08,-2.45);
  for(let k=0;k<12;k++){const x=-2.2+k*0.4;spr(g,0xffc0e0,0.25,x,2.3-0.08*Math.sin(k*0.8),-2.4)}
  const pl=new T.PointLight(0xffd0b0,1.3,8,1.4);pl.position.set(0,2.3,0);g.add(pl);return g};
 mk.garage=()=>{const g=new T.Group();sc.background=new T.Color(0x15171a);
  box(g,7,3.2,6,0x8a9096);g.userData.floor=M(0x5c5e60,{roughness:0.95});
  const red=M(0x9c1c1c,{metalness:0.5,roughness:0.35}),tire=M(0x111111),glass=M(0x223344,{metalness:0.8,roughness:0.1});
  B(g,3.8,0.55,1.7,red,0.6,0.55,-1.5);B(g,2.0,0.5,1.5,red,0.4,1.05,-1.5);B(g,1.9,0.42,1.52,glass,0.4,1.05,-1.5);
  for(const [x,z] of [[-0.6,-0.7],[1.8,-0.7],[-0.6,-2.3],[1.8,-2.3]]){const w=C(g,0.33,0.33,0.25,tire,0.6+x-0.6,0.33,z);w.rotation.x=Math.PI/2}
  const pb=M(0xb59a6a);B(g,3,1.2,0.04,pb,-1.5,1.6,-2.95);const tool=M(0x9aa3ab,{metalness:0.9,roughness:0.3});for(let k=0;k<9;k++)B(g,0.04,0.3+Math.random()*0.3,0.03,tool,-2.8+k*0.3,1.6,-2.92);
  B(g,0.7,1.0,0.5,M(0xb02020),-2.9,0.5,-2.3);   // 공구함
  for(const x of [-1.5,1.5]){const t=B(g,1.4,0.05,0.12,new T.MeshBasicMaterial({color:0xf0f6ff}),x,3.1,-0.5);spr(g,0xdfeaff,1.6,x,3.0,-0.5,0.6)}
  const pl=new T.PointLight(0xe8f0ff,1.4,10,1.2);pl.position.set(0,2.9,0);g.add(pl);
  const oil=tex(256,256,(c,w,h)=>{c.clearRect(0,0,w,h);for(let i=0;i<5;i++){const x=Math.random()*w,y=Math.random()*h,r=20+Math.random()*60;const gr=c.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(10,10,10,0.6)');gr.addColorStop(1,'rgba(10,10,10,0)');c.fillStyle=gr;c.fillRect(0,0,w,h)}});
  const o=new T.Mesh(new T.PlaneGeometry(4,3),new T.MeshBasicMaterial({map:oil,transparent:true,depthWrite:false}));o.rotation.x=-Math.PI/2;o.position.set(0.6,0.004,-1.2);g.add(o);
  const pg=new T.Group();Sph(pg,0.09,M(0x8a8f99),0,0.12,0);Sph(pg,0.05,M(0x6e7480),0.07,0.22,0);pg.position.set(2.6,0,0.6);g.add(pg);   // 비둘기
  return g};
 mk.dorm=()=>{const g=new T.Group();sc.background=new T.Color(0x10131a);box(g,5,2.7,5,0xc8ccd2);g.userData.floor=M(0x6a5a4a,{roughness:0.7});
  const wood=M(0x5a4030);B(g,1.6,0.05,0.7,wood,0.3,0.75,-1.9);for(const [x,z] of [[-0.45,-1.6],[1.05,-1.6],[-0.45,-2.2],[1.05,-2.2]])B(g,0.05,0.75,0.05,wood,x,0.375,z);
  const cols=[0x7a1e1e,0x1e3a7a,0x2a5a2a,0xc8a040,0x404040,0x6a2a6a];let y=0.775;for(let k=0;k<6;k++){B(g,0.32,0.07,0.24,M(cols[k]),-0.2,y+0.035,-2.0,k*0.2);y+=0.07}
  y=0.775;for(let k=0;k<4;k++){B(g,0.3,0.08,0.22,M(cols[(k+2)%6]),0.95,y+0.04,-2.05,-k*0.15);y+=0.08}
  for(const [x,z] of [[0.4,-1.75],[0.55,-1.85],[0.5,-2.1]])C(g,0.033,0.033,0.12,M(0x20c060,{metalness:0.7,roughness:0.3}),x,0.835,z);
  B(g,1.0,0.45,2.0,M(0x3a4a6a),-1.9,0.225,-1.4);B(g,0.45,0.05,0.45,wood,0.3,0.44,-1.12);for(const [x,z] of [[0.1,-0.92],[0.5,-0.92],[0.1,-1.32],[0.5,-1.32]])B(g,0.04,0.44,0.04,wood,x,0.22,z);B(g,0.45,0.5,0.04,wood,0.3,0.7,-0.9);const lamp=new T.PointLight(0xfff0d0,1.2,6,1.5);lamp.position.set(0.6,1.4,-1.8);g.add(lamp);spr(g,0xfff0c0,0.4,0.6,1.25,-1.95);
  const pl=new T.PointLight(0xd0dcff,0.6,9,1.2);pl.position.set(0,2.5,0.5);g.add(pl);return g};
 mk.navis=()=>{const g=new T.Group();sc.background=new T.Color(0x05070c);box(g,5,2.7,5,0x2a2e38);g.userData.floor=M(0x22252c);
  const map=tex(1024,576,(c,w,h)=>{c.fillStyle='#071423';c.fillRect(0,0,w,h);c.strokeStyle='rgba(80,180,255,0.35)';c.lineWidth=2;for(let i=0;i<60;i++){c.beginPath();const x=Math.random()*w,y=Math.random()*h;c.moveTo(x,y);c.lineTo(x+(Math.random()-.5)*400,y+(Math.random()-.5)*60);c.stroke()}
   c.strokeStyle='rgba(120,220,255,0.8)';c.lineWidth=4;c.beginPath();c.moveTo(480,0);c.bezierCurveTo(520,200,440,380,500,576);c.stroke();c.fillStyle='#ff2a2a';c.beginPath();c.arc(560,300,10,0,7);c.fill();c.strokeStyle='rgba(255,60,60,0.6)';c.lineWidth=3;c.beginPath();c.arc(560,300,26,0,7);c.stroke();
   c.fillStyle='#8fe0ff';c.font='bold 30px sans-serif';c.fillText('TRACE: K  //  SIGNAL LOST',30,50);c.fillText('LAST PING: GREENWICH VILLAGE',30,540)});
  const scr=new T.Mesh(new T.PlaneGeometry(1.8,1.0),new T.MeshBasicMaterial({map:map}));scr.position.set(0,1.45,-1.6);g.add(scr);B(g,1.9,1.1,0.05,M(0x111111),0,1.45,-1.64);
  B(g,1.8,0.05,0.7,M(0x1a1c22,{metalness:0.5}),0,0.75,-1.3);B(g,0.5,0.06,0.5,M(0x202228),0,0.44,-0.62);C(g,0.03,0.03,0.42,M(0x333333),0,0.21,-0.62);B(g,0.5,0.6,0.05,M(0x202228),0,0.78,-0.38);const pl=new T.PointLight(0x6ab8ff,1.6,5,1.4);pl.position.set(0,1.4,-1.0);g.add(pl);return g};
 const tree=(g,x,z,s)=>{const bark=M(0x3e2c1e),lf=M(0x24402a,{roughness:0.95});C(g,0.12*s,0.18*s,2.4*s,bark,x,1.2*s,z);for(let k=0;k<7;k++)Sph(g,(0.7+Math.random()*0.4)*s,lf,x+(Math.random()-.5)*1.2*s,(2.4+Math.random()*1.0)*s,z+(Math.random()-.5)*1.2*s)};
 mk.park=()=>{const g=new T.Group();dome(g,sky('#1a2348','#c98a7a',1));g.userData.floor=M(0x2e4a2a,{roughness:1});
  const path=new T.Mesh(new T.PlaneGeometry(1.6,30),M(0x7a7266));path.rotation.x=-Math.PI/2;path.rotation.z=0.5;path.position.set(1.5,0.003,0);path.receiveShadow=true;g.add(path);
  for(const [x,z,s] of [[-4,-5,1.3],[3,-7,1.5],[6,-3,1.1],[-7,-2,1.4],[-2,-9,1.6],[8,-8,1.3]])tree(g,x,z,s);
  for(const [x,z] of [[-2.6,1.2],[3.2,0.8]]){C(g,0.04,0.05,3.2,M(0x1a1a1a,{metalness:0.6}),x,1.6,z);spr(g,0xffd890,0.9,x,3.25,z)}
  const pl=new T.PointLight(0xffd8a0,1.0,10,1.3);pl.position.set(-2.6,3.1,1.2);g.add(pl);return g};
 mk.bridge=()=>{const g=new T.Group();dome(g,sky('#6a86b8','#ffb46a',0));g.userData.floor=M(0x7a5a3c,{roughness:0.85});
  const pk=tex(512,512,(c,w,h)=>{c.fillStyle='#7a5a3c';c.fillRect(0,0,w,h);for(let x=0;x<w;x+=32){c.fillStyle='rgba(0,0,0,'+(0.1+Math.random()*0.15)+')';c.fillRect(x,0,3,h)}});pk.wrapS=pk.wrapT=T.RepeatWrapping;pk.repeat.set(1,10);
  const deck=new T.Mesh(new T.PlaneGeometry(4,60),M(0xffffff,{map:pk}));deck.rotation.x=-Math.PI/2;deck.position.y=0.002;deck.receiveShadow=true;g.add(deck);
  const iron=M(0x2e3236,{metalness:0.5,roughness:0.5});for(const x of [-2,2]){B(g,0.06,0.06,60,iron,x,1.1,0);for(let z=-30;z<=30;z+=0.5)B(g,0.03,1.1,0.03,iron,x,0.55,z)}
  const stone=M(0x9a8a78,{roughness:1});B(g,1.2,16,3,stone,-3.4,6,-22);B(g,1.2,16,3,stone,3.4,6,-22);B(g,8,1.2,3,stone,0,12.5,-22);
  for(const x of [-2.6,2.6])for(let k=0;k<10;k++){const l=new T.Mesh(new T.CylinderGeometry(0.012,0.012,30),iron);l.position.set(x,7,-8+k*0.2);l.rotation.x=0.45+k*0.03;g.add(l)}
  const river=new T.Mesh(new T.PlaneGeometry(200,200),new T.MeshStandardMaterial({color:0xd89a50,metalness:0.6,roughness:0.25}));river.rotation.x=-Math.PI/2;river.position.y=-12;g.add(river);
  const wt=windows(0.2);for(let k=0;k<20;k++){const w=2+Math.random()*3,h=5+Math.random()*18;const b=new T.Mesh(new T.BoxGeometry(w,h,w),new T.MeshBasicMaterial({map:wt,color:0x8a8aa0,fog:false}));b.position.set(-40+k*4.5,h/2-12,-60-Math.random()*10);g.add(b)}
  spr(g,0xffd090,10,6,-4,-38);const sun=new T.DirectionalLight(0xffc080,0.9);sun.position.set(6,3,-20);g.add(sun);return g};
 mk.bench=()=>{const g=new T.Group();dome(g,sky('#8ab6e6','#e8f0f4',0));g.userData.floor=M(0x5a7a46,{roughness:1});
  const wood=M(0x8a5a32),iron=M(0x222222,{metalness:0.6});for(let k=0;k<3;k++)B(g,1.8,0.04,0.12,wood,0,0.45,-0.05+k*0.14-0.14);for(let k=0;k<2;k++)B(g,1.8,0.1,0.03,wood,0,0.7+k*0.16,-0.27,0);
  for(const x of [-0.8,0.8]){B(g,0.05,0.45,0.4,iron,x,0.225,-0.08);B(g,0.05,0.5,0.05,iron,x,0.7,-0.27)}
  for(const [x,z,s] of [[-4,-5,1.3],[3,-6,1.5],[-1,-8,1.2],[6,-4,1.1]])tree(g,x,z,s);return g};
 // ---------- 방 효과 ----------
 let fx=null;const fxg=()=>{if(!fx){fx=new T.Group();fx.userData.lffx=1;sc.add(fx)}return fx};
 const handT=tex(256,256,(c)=>{c.clearRect(0,0,256,256);c.fillStyle='rgba(20,12,6,0.85)';c.beginPath();c.ellipse(128,160,48,58,0,0,7);c.fill();for(const [x,y,r,l] of [[78,96,13,-0.5],[104,70,13,-0.15],[134,64,13,0.05],[162,76,12,0.25],[188,130,12,0.9]]){c.save();c.translate(x,y);c.rotate(l);c.beginPath();c.ellipse(0,-10,r,34,0,0,7);c.fill();c.restore()}
  const gr=c.createRadialGradient(128,140,40,128,140,120);gr.addColorStop(0,'rgba(60,30,10,0.0)');gr.addColorStop(1,'rgba(40,20,8,0)');c.fillStyle=gr;c.fillRect(0,0,256,256)});
 const DUST=(o)=>{if(o.dust){const g=fxg(),[cx,cz,r]=o.dust;for(let k=0;k<420;k++){const a=Math.random()*7,h=Math.random()*2.2,rr=r*(0.6+Math.random()*0.6);spr(g,k%3?0x9a9aa0:0xc8c8d0,0.05+Math.random()*0.14,cx+Math.cos(a+h*1.4)*rr,h,cz+Math.sin(a+h*1.4)*rr,0.35+Math.random()*0.4)}}};
 window.SET=(name,o)=>{init();o=o||{};if(cur)cur.visible=false;sc.children.filter(x=>x.userData&&x.userData.lffx).forEach(x=>sc.remove(x));fx=null;
  const room=name=='room';CR.forEach(x=>x.visible=room);sc.background=room?BG0:sc.background;floor.material=F0;floor.visible=true;
  if(room){const s=o.s??1;ROOM.scale.set(s,1,(1+s)/2);ROOM.position.z=(1-s)*2.3/2;if(BUL&&PL){const k=o.bulb??1;PL.intensity=(PL.userData.i0??(PL.userData.i0=PL.intensity))*k;BUL.material.color.setHex(k<0.5?0x6b5a40:0xfff1c8)}
   window.WALLZ=-2.27*s;
   if(o.open){const g=fxg(),W=-2.27*s+0.01;const dw=new T.Mesh(new T.PlaneGeometry(0.92,2.0),new T.MeshBasicMaterial({color:0xfff6dc}));dw.position.set(o.open[0]||0,1.0,W);g.add(dw);
    const dp=B(g,0.9,1.96,0.05,M(0xbfb8ac),0,0.98,0);dp.geometry.translate(0.45,0,0);dp.position.set((o.open[0]||0)-0.46,0.98,W+0.03);dp.rotation.y=-Math.PI+0.14;
    const kn=Sph(g,0.03,M(0xd8b860,{metalness:0.8,roughness:0.3}),0,0,0);dp.add(kn);kn.position.set(0.8,0,0.05);
    const L1=new T.SpotLight(0xfff0d0,6,9,0.7,0.6,1.2);L1.position.set(o.open[0]||0,1.4,W-1.5);L1.target.position.set(o.open[0]||0,0,W+3);g.add(L1,L1.target);spr(g,0xfff4d8,2.6,o.open[0]||0,1.1,W+0.05,0.55);
    const shaft=new T.Mesh(new T.PlaneGeometry(0.95,3),new T.MeshBasicMaterial({color:0xfff2c8,transparent:true,opacity:0.18,depthWrite:false,blending:T.AdditiveBlending}));shaft.rotation.x=-Math.PI/2;shaft.position.set(o.open[0]||0,0.006,W+1.5);g.add(shaft)}
   if(o.mark){const g=fxg();const m=new T.Mesh(new T.PlaneGeometry(0.34,0.34),new T.MeshBasicMaterial({map:handT,transparent:true,depthWrite:false}));m.rotation.x=-Math.PI/2;m.rotation.z=o.mark[2]||0;m.position.set(o.mark[0],0.004,o.mark[1]);g.add(m);
    for(let k=0;k<10;k++)spr(g,0xff7a30,0.05,o.mark[0]+(Math.random()-.5)*0.25,0.02+Math.random()*0.05,o.mark[1]+(Math.random()-.5)*0.25,0.5)}
   DUST(o);
   if(o.lines){const g=fxg();for(const [a,b] of o.lines){const A=new T.Vector3(...a),Bv=new T.Vector3(...b),d=Bv.clone().sub(A),n=Math.ceil(d.length()/0.03);for(let k=0;k<=n;k++){const p=A.clone().add(d.clone().multiplyScalar(k/n));spr(g,0xffe6a0,0.07,p.x,p.y,p.z,0.9);if(k%4==0)spr(g,0xffc860,0.22,p.x,p.y,p.z,0.25)}}}
   if(o.glow){const g=fxg();for(const p of o.glow){spr(g,0xfff0b0,0.25,...p,0.9);spr(g,0xffc860,0.6,...p,0.35)}const L=new T.PointLight(0xffd890,1.2,3,1.5);L.position.set(...o.glow[0]);g.add(L)}
   cur=null;return}
  sets[name]=sets[name]||(()=>{const g=mk[name]();sc.add(g);return g})();cur=sets[name];cur.visible=true;if(cur.userData.floor)floor.material=cur.userData.floor;DUST(o);
  if(name=='apt'&&cur.userData.water){const w=cur.userData.water;if(o.bowlimg){new T.TextureLoader().load(o.bowlimg,t=>{t.encoding=T.sRGBEncoding;w.material=new T.MeshBasicMaterial({map:t,color:0xbfe2f2});window.__BOWLOK=1})}
   else w.material=new T.MeshBasicMaterial({color:o.bowl=='boil'?0x6a6a70:0x7fb6d6});
   if(o.bowl=='boil'){const g=fxg();for(let k=0;k<40;k++){const a=Math.random()*7,r=Math.random()*0.16;Sph(g,0.01+Math.random()*0.02,M(0x8a8a90,{roughness:0.3}),0.2+Math.cos(a)*r,0.845,-1.6+Math.sin(a)*r)}for(let k=0;k<30;k++)spr(g,0x56565a,0.12+Math.random()*0.2,0.2+(Math.random()-.5)*0.3,0.9+Math.random()*0.5,-1.6+(Math.random()-.5)*0.3,0.3)}}
  if(name=='apt'&&o.bowl=='calm'){const g=fxg();spr(g,0x9fe0ff,0.5,0.2,0.86,-1.6,0.5);const L=new T.PointLight(0x9fd8ff,0.8,2,1.5);L.position.set(0.2,1.0,-1.6);g.add(L)}};
 // ---------- 소품 ----------
 window.HOLD=(i,s,kind)=>{const m=MS[i];m.props=m.props||{};const key=s+kind;Object.values(m.props).forEach(p=>{if(p.userData.s==s)p.visible=false});if(!kind)return;
  let p=m.props[key];if(!p){p=new T.Group();p.userData.s=s;
   if(kind=='cup'){C(p,0.045,0.035,0.13,M(0xf2efe8),0,0.0,0);C(p,0.047,0.047,0.03,M(0x6a4a30),0,0.05,0);C(p,0.048,0.048,0.012,M(0x222222),0,0.07,0)}
   if(kind=='wrench'){B(p,0.03,0.25,0.012,M(0xb8c0c8,{metalness:0.9,roughness:0.25}),0,0.0,0);B(p,0.07,0.04,0.012,M(0xb8c0c8,{metalness:0.9,roughness:0.25}),0,0.14,0)}
   if(kind=='book'){B(p,0.2,0.27,0.05,M(0x2a1030),0,0,0);B(p,0.18,0.25,0.052,M(0xc8b080),0.012,0,0)}
   if(kind=='bar'){C(p,0.012,0.012,0.7,M(0x9a1010,{metalness:0.6,roughness:0.4}),0,0,0)}
   sc.add(p);m.props[key]=p}
  p.visible=true;m.g2.updateWorldMatrix(true,true);const BB=m.BB,wp=n=>BB[n].getWorldPosition(new T.Vector3());const sf=s=='l'?'_l':'_r';
  const h=wp('hand'+sf),md=BB['middle_01'+sf]?wp('middle_01'+sf):h.clone().add(new T.Vector3(0,-0.08,0));const c=h.clone().lerp(md,0.9);
  const ix=BB['index_01'+sf]?wp('index_01'+sf):c,pk=BB['pinky_01'+sf]?wp('pinky_01'+sf):c;const ax=ix.clone().sub(pk);if(ax.length()<1e-4)ax.set(0,1,0);ax.normalize();
  const dir=md.clone().sub(h).normalize(),pn=new T.Vector3().crossVectors(dir,ax).normalize();
  p.position.copy(c).add(pn.multiplyScalar(s=='l'?0.035:-0.035));if(kind=='cup'||kind=='bar')p.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),ax);else p.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),dir)};
 window.BOWLWAIT=()=>new Promise(r=>{const t0=Date.now();const f=()=>{if(window.__BOWLOK||Date.now()-t0>6000)r();else setTimeout(f,50)};f()});
 window.WINGS=(i,bent)=>{const m=MS[i];if(!m.wings){const g=new T.Group();const wt=tex(256,256,(c)=>{c.clearRect(0,0,256,256);const gr=c.createLinearGradient(0,0,256,256);gr.addColorStop(0,'rgba(220,250,255,0.75)');gr.addColorStop(1,'rgba(200,230,255,0.25)');c.fillStyle=gr;c.beginPath();c.ellipse(128,128,120,60,0,0,7);c.fill();c.strokeStyle='rgba(255,255,255,0.8)';c.lineWidth=3;c.stroke();for(let k=0;k<5;k++){c.beginPath();c.moveTo(10,128);c.lineTo(240,80+k*25);c.stroke()}});
   const wm=new T.MeshBasicMaterial({map:wt,transparent:true,side:T.DoubleSide,depthWrite:false});
   for(const [sx,up,sc_] of [[1,1,1],[-1,1,1],[1,-1,0.75],[-1,-1,0.75]]){const pv=new T.Group();const w=new T.Mesh(new T.PlaneGeometry(0.55*sc_,0.26*sc_),wm);w.position.x=0.27*sc_;pv.add(w);pv.rotation.set(0,sx>0?-0.5:Math.PI+0.5,up*0.45);pv.userData={sx,up};g.add(pv)}
   m.BB.spine_03.add(g);g.scale.setScalar(10);m.wings=g}
  const g=m.wings;g.visible=true;g.position.set(0,0.6,-1.2);g.rotation.set(0,0,0);g.children.forEach(pv=>{const w=pv.children[0];w.rotation.set(0,0,0);if(bent&&pv.userData.sx>0&&pv.userData.up>0){w.rotation.z=-0.5;w.position.y=-0.05}})};
})();
// 화면 높이가 880보다 크면(1920×1080 등) 같은 가로 구도를 지키고 위아래만 넓힘(2026-12-13 단셀7: 자막 뒤 반투명 배경용)
(()=>{const cam=__S.cam;if(cam.__fk)return;cam.__fk=1;const u=cam.updateProjectionMatrix.bind(cam);
 cam.updateProjectionMatrix=function(){const K=window.__RK||(__S.H/880)*(1920/__S.W);if(K>1.001){const f=this.fov;this.fov=2*Math.atan(Math.tan(f*Math.PI/360)*K)*180/Math.PI;u();this.fov=f}else u()}})();
// 엉덩이 춤 패치(2026-12-13 단셀7, 사용자 "엉덩이춤패치"): 메인 게임 승인판 엉덩이 춤(dance/hips.js의 kayShake)을 그대로 씀.
// HIPDANCE(i, 춤 시작 뒤 초, {speed 1.4~1.7, bounce 0~1, hand 'head'|'hip'|'knee'|'kik'|'up'}). setPose 뒤(post)에 부름. setPose가 매 프레임 뼈를 처음으로 되돌리므로 남는 것 없음
window.HIPDANCE=(i,t,o)=>{if(!window.DanceHips)return;const m=__S.MS[i],B=m.BB;window.__HK=window.__HK||{};let K=__HK[i];
 if(!K){K={B,root:m.g2,g2:m.g2,fk:{}};K.Lt=B.calf_l.position.length();K.Lc=B.foot_l.position.length();
  for(const s of ['l','r'])K.fk[s]=new __S.T.Vector3().copy(B['pinky_01_'+s].position).sub(B['index_01_'+s].position).normalize();K.py=B.pelvis.position.y;K.px0=B.pelvis.position.x;K.pz0=B.pelvis.position.z;__HK[i]=K}
 const H=DanceHips.HIPS;window.__hf={t,c:Object.assign({},H.c,{f:.55*(o.speed||1.5),k:1+3*(o.bounce??.5),hand:o.hand||'head'})};
 try{DanceHips.kayShake(K,{hs:1,hst:t},1/24)}finally{window.__hf=null}m.g2.updateWorldMatrix(true,true)};
// 손을 허벅지 겉에 딱 붙이기(2026-12-14 단셀8, 사용자: 비스듬한 컷에서 베스 손이 허벅지 옆에 떠 보임).
// HIPDANCE 뒤에 부름: 춤으로 골반·허벅지가 움직인 다음, 그 프레임의 실제 허벅지 살 표면을 찾아 손바닥을 대고 팔을 다시 푼다.
// THIGHHAND(i,{f:허벅지 위에서 몇 할 아래, side:바깥쪽으로 돌린 비율(0=정면), gap:손바닥 띄움(팔 길이 비율), palm:손목→손바닥 가운데(팔 길이 비율)})
window.THIGHHAND=(i,o)=>{o=o||{};const m=__S.MS[i],{T}=__S,B=m.BB,g2=m.g2;g2.updateWorldMatrix(true,true);
 const loc=n=>g2.worldToLocal(B[n].getWorldPosition(new T.Vector3()));const inv=new T.Matrix4().copy(g2.matrixWorld).invert();
 const {pos,nrm}=__BODY(i);const V=[],N=[];for(let j=0;j<pos.length;j+=3){V.push(g2.worldToLocal(new T.Vector3(pos[j],pos[j+1],pos[j+2])));N.push(new T.Vector3(nrm[j],nrm[j+1],nrm[j+2]).transformDirection(inv))}
 const K={};
 for(const s of ['l','r']){const sg=s=='l'?1:-1;const S=loc('upperarm_'+s),E0=loc('lowerarm_'+s),H0=loc('hand_'+s),L=E0.distanceTo(S)+H0.distanceTo(E0);
  const Hp=loc('thigh_'+s),Kp=loc('calf_'+s),A=Kp.clone().sub(Hp),Al=A.length();A.normalize();const C=Hp.clone().add(A.clone().multiplyScalar(Al*(o.f??0.36)));
  const d=new T.Vector3(sg*(o.side??0.45),0,1);d.sub(A.clone().multiplyScalar(d.dot(A))).normalize();
  let best=-1e9,bi=-1;const band=Al*0.06;
  for(let j=0;j<V.length;j++){const r=V[j].clone().sub(C),ax=r.dot(A);if(Math.abs(ax)>band)continue;const rad=r.clone().sub(A.clone().multiplyScalar(ax));if(rad.length()>Al*0.45)continue;
   if(sg*(V[j].x-(Hp.x*0.35))<0)continue;const sc=rad.dot(d);if(sc>best){best=sc;bi=j}}
  if(bi<0)continue;const P=V[bi],n=N[bi].clone();if(n.dot(d)<0.3)n.copy(d);n.normalize();
  const hd=A.clone().sub(n.clone().multiplyScalar(A.dot(n))).add(new T.Vector3(-sg*0.12,0,0)).normalize();
  const W=P.clone().add(n.clone().multiplyScalar(L*(o.gap??0.03))).sub(hd.clone().multiplyScalar(L*(o.palm??0.1)));
  K[s]={t:W.sub(S).multiplyScalar(1/L).toArray(),p:[sg,-0.2,-0.5],hd:hd.toArray(),hu:n.toArray(),cl:0}}
 IKAPPLY(i,K);if(o.avoid!==false&&window.AVOID)AVOID(i,K,{n:4})};
// MakeHuman 자료실 포즈(2026-12-14 단셀8, 사용자: "메이크휴먼 패치 적용하면 동작이 훨씬 괜찮아질 것"). tools/characters/pose_mh.js의 MH_LIB(이름 mh_…).
// MHPOSE(i, 이름, {m:거울, w:섞는 비율 0~1, keep:[그대로 둘 뼈]}) — group_photo.html poseMH와 같은 방법(뼈마다 세계 돌림 + 가리킬 방향 맞춤).
// 고개(neck_01·head)는 기본으로 그대로 둬서 바라보기(look)가 살아 있게 함. 발 높이는 바꾸기 전 가장 낮은 발에 맞춰 g2 높이를 고침
window.MHPOSE=(i,name,o)=>{o=o||{};const L=window.MH_LIB&&MH_LIB[name];if(!L)return;const m=__S.MS[i],{T}=__S,B=m.BB,g2=m.g2;let P=L.p.mh;if(o.m)P=mirrorMH(P);
 const w=o.w??1,keep=o.keep||['neck_01','head'];if(w<=0)return;
 if(!m.__BD){m.__BD={};for(const b of m.M.bones)m.__BD[b.name]=b}const BD=m.__BD;
 const MHB='Root,pelvis,thigh_l,calf_l,foot_l,ball_l,thigh_r,calf_r,foot_r,ball_r,spine_01,spine_02,spine_03,clavicle_l,clavicle_r,upperarm_l,lowerarm_l,hand_l,upperarm_r,lowerarm_r,hand_r,neck_01,head'.split(',');
 for(const f of ['thumb','index','middle','ring','pinky'])for(const k of '123')for(const s of 'lr')MHB.push(f+'_0'+k+'_'+s);
 const MHC={thigh:'calf',calf:'foot',foot:'ball',clavicle:'upperarm',upperarm:'lowerarm',lowerarm:'hand',hand:'middle_01'};
 g2.updateWorldMatrix(true,true);const low=()=>{let y=1e9;for(const n of ['foot_l','foot_r','ball_l','ball_r'])if(B[n])y=Math.min(y,B[n].getWorldPosition(new T.Vector3()).y);return y};const y0=low();
 const Wq={},d=new T.Vector3(),tg=new T.Vector3(),A=new T.Quaternion();
 for(const b of m.M.bones){const n=b.name,bd=b,pw=Wq[bd.parent]||new T.Quaternion(),k=MHB.indexOf(n),q=new T.Quaternion();
  if(!B[n])continue;
  if(k<0||P.q[4*k]===9||keep.includes(n)){Wq[n]=pw.clone().multiply(B[n].quaternion);continue}
  q.set(P.q[4*k],P.q[4*k+1],P.q[4*k+2],P.q[4*k+3]).normalize();const a=P.a&&P.a[n];
  if(a){const s=n.slice(-2),b0=n.slice(0,-2),fm=/^(\w+)_0([12])$/.exec(b0),cn=MHC[b0]?MHC[b0]+s:fm?fm[1]+'_0'+(+fm[2]+1)+s:null,c=cn&&BD[cn]?BD[cn].head:bd.tail;
   d.set(c[0]-bd.head[0],c[1]-bd.head[1],c[2]-bd.head[2]);if(d.lengthSq()>1e-8){d.normalize().applyQuaternion(q);q.premultiply(A.setFromUnitVectors(d,tg.set(a[0],a[1],a[2]).normalize()))}}
  const loc=pw.clone().invert().multiply(q);if(w<1)B[n].quaternion.slerp(loc,w);else B[n].quaternion.copy(loc);Wq[n]=pw.clone().multiply(B[n].quaternion)}
 g2.updateWorldMatrix(true,true);if(o.ground!==false){const dy=y0-low();const s=g2.scale.y||1;const par=g2.parent;g2.position.y+=dy/(par?par.getWorldScale(new T.Vector3()).y:1);g2.updateWorldMatrix(true,true)}};
