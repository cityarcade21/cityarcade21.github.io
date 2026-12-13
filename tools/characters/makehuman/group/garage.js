// 잭의 정비소(극장판 2회, 2026-12-13): 그리니치 빌리지 블리커 스트리트, 정비소 위층에 잭이 산다. GARAGE(1)이면 정비소, 0이면 콘크리트 방
// 안: x -3~3, 뒤 벽 z -4, 앞은 올린 셔터(z 1.6) 너머 보도·길·맞은편 붉은 벽돌 건물. 차(보닛 열림)·작업대·공구판·낡은 라디오·빨간 공구함·타이어
// PROP(i,'phone'|'cupcake'|'bag'|null, 손) 손에 든 물건
(()=>{if(window.__GAR)return;window.__GAR=1;const {T,sc}=__S;
 const ROOM=sc.children.filter(o=>!o.isSkinnedMesh&&!(o.isGroup&&o.children.some(c=>c.isSkinnedMesh))&&!o.isCamera&&!o.isLight);   // 지금까지 장면에 있는 콘크리트 방(바닥 포함)
 const RLIGHT=sc.children.filter(o=>o.isPointLight);
 const g=new T.Group();g.visible=false;sc.add(g);
 const tex=(w,h,draw,rep)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');draw(x,w,h);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.wrapS=t.wrapT=T.RepeatWrapping;if(rep)t.repeat.set(...rep);t.anisotropy=8;return t};
 let sd=11;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
 const M=(o)=>new T.MeshStandardMaterial(Object.assign({roughness:0.8,metalness:0},o));
 const box=(w,h,d,m,x,y,z,par)=>{const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.set(x,y,z);b.castShadow=b.receiveShadow=true;(par||g).add(b);return b};
 const cyl=(r1,r2,h,m,x,y,z,rx,rz,par,seg)=>{const b=new T.Mesh(new T.CylinderGeometry(r1,r2,h,seg||24),m);b.position.set(x,y,z);if(rx)b.rotation.x=rx;if(rz)b.rotation.z=rz;b.castShadow=b.receiveShadow=true;(par||g).add(b);return b};
 // 바닥: 기름 얼룩 콘크리트
 const floorT=tex(1024,1024,(x,w,h)=>{x.fillStyle='#77746e';x.fillRect(0,0,w,h);for(let i=0;i<5000;i++){const v=100+rnd()*40|0;x.fillStyle=`rgba(${v},${v-3},${v-8},0.25)`;x.fillRect(rnd()*w,rnd()*h,2,2)}
  for(let i=0;i<14;i++){const cx=rnd()*w,cy=rnd()*h,r=30+rnd()*110;const gr=x.createRadialGradient(cx,cy,0,cx,cy,r);gr.addColorStop(0,'rgba(30,26,22,0.55)');gr.addColorStop(1,'rgba(30,26,22,0)');x.fillStyle=gr;x.fillRect(0,0,w,h)}
  x.strokeStyle='rgba(50,48,44,0.6)';x.lineWidth=3;for(let i=1;i<4;i++){x.beginPath();x.moveTo(i*w/4,0);x.lineTo(i*w/4,h);x.stroke();x.beginPath();x.moveTo(0,i*h/4);x.lineTo(w,i*h/4);x.stroke()}},[3,3]);
 const fl=new T.Mesh(new T.PlaneGeometry(6.2,5.8),M({map:floorT,roughness:0.9}));fl.rotation.x=-Math.PI/2;fl.position.set(0,0.002,-1.2);fl.receiveShadow=true;g.add(fl);
 // 벽: 페인트 칠한 벽돌(아래는 짙은 초록 띠)
 const wallT=tex(1024,512,(x,w,h)=>{x.fillStyle='#8a8476';x.fillRect(0,0,w,h);const bw=64,bh=24;for(let r=0;r<h/bh;r++)for(let c=-1;c<w/bw+1;c++){const v=150+rnd()*18|0;x.fillStyle=`rgb(${v},${v-6},${v-20})`;x.fillRect(c*bw+(r%2?bw/2:0)+2,r*bh+2,bw-4,bh-4)}
  x.fillStyle='#2f4a3c';x.fillRect(0,h*0.72,w,h*0.28);for(let i=0;i<40;i++){x.fillStyle='rgba(60,50,40,0.12)';x.fillRect(rnd()*w,h*0.6+rnd()*h*0.4,3+rnd()*30,40+rnd()*80)}},[2,1]);
 const wm=M({map:wallT,roughness:0.95});
 const wall=(w,h,x,y,z,ry)=>{const p=new T.Mesh(new T.PlaneGeometry(w,h),wm);p.position.set(x,y,z);p.rotation.y=ry;p.receiveShadow=true;g.add(p)};
 wall(6.2,3.3,0,1.65,-4.0,0);wall(5.6,3.3,-3.1,1.65,-1.2,Math.PI/2);wall(5.6,3.3,3.1,1.65,-1.2,-Math.PI/2);
 const ceil=new T.Mesh(new T.PlaneGeometry(6.2,5.6),M({color:0x8d8a84}));ceil.rotation.x=Math.PI/2;ceil.position.set(0,3.3,-1.2);g.add(ceil);
 // 앞: 셔터 올림(위 0.6m만 보임) + 양옆 기둥
 const shT=tex(256,256,(x,w,h)=>{for(let i=0;i<16;i++){x.fillStyle=i%2?'#9aa0a3':'#b6bcbf';x.fillRect(0,i*16,w,16)}});
 box(6.2,0.55,0.08,M({map:shT,metalness:0.4,roughness:0.5}),0,3.0,1.6);box(0.5,3.3,0.4,wm,-2.85,1.65,1.6);box(0.5,3.3,0.4,wm,2.85,1.65,1.6);
 // 간판(정비소 이름은 짓지 않고 "AUTO REPAIR")
 const signT=tex(512,96,(x,w,h)=>{x.fillStyle='#1d2a4a';x.fillRect(0,0,w,h);x.fillStyle='#f0e6c8';x.font='bold 60px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('AUTO  REPAIR',w/2,h/2+3)});
 const sign=new T.Mesh(new T.PlaneGeometry(2.6,0.48),M({map:signT,roughness:0.6}));sign.position.set(0,3.55,1.82);g.add(sign);box(6.4,0.7,0.1,wm,0,3.65,1.78);
 // 밖: 보도·길·맞은편 건물·가로등
 const sw=new T.Mesh(new T.PlaneGeometry(14,2.2),M({color:0xa19d95,roughness:0.95}));sw.rotation.x=-Math.PI/2;sw.position.set(0,0.06,2.75);sw.receiveShadow=true;g.add(sw);
 box(14,0.06,0.12,M({color:0x8c8880}),0,0.03,3.85);
 const rd=new T.Mesh(new T.PlaneGeometry(14,8),M({color:0x3d3e42,roughness:0.95}));rd.rotation.x=-Math.PI/2;rd.position.set(0,0.0,7.9);g.add(rd);
 const brT=tex(1024,1024,(x,w,h)=>{x.fillStyle='#7a3b2c';x.fillRect(0,0,w,h);const bw=48,bh=18;for(let r=0;r<h/bh;r++)for(let c=-1;c<w/bw+1;c++){const v=rnd()*30|0;x.fillStyle=`rgb(${128+v},${58+v/2},${44+v/3})`;x.fillRect(c*bw+(r%2?bw/2:0)+2,r*bh+2,bw-3,bh-3)}
  for(let fy=0;fy<3;fy++)for(let fx=0;fx<5;fx++){const X=40+fx*200,Y=80+fy*320;x.fillStyle='#e9e4d8';x.fillRect(X-8,Y-8,136,216);x.fillStyle=fy==2?'#4a5866':'#2a3442';x.fillRect(X,Y,120,200);x.fillStyle='#e9e4d8';x.fillRect(X+57,Y,6,200);x.fillRect(X,Y+96,120,6)}},[1,1]);
 const bld=new T.Mesh(new T.PlaneGeometry(14,10),M({map:brT}));bld.position.set(0,5,11.5);bld.rotation.y=Math.PI;g.add(bld);
 const sky=new T.Mesh(new T.PlaneGeometry(40,20),new T.MeshBasicMaterial({color:0xcfe0ee}));sky.position.set(0,12,14);sky.rotation.y=Math.PI;g.add(sky);
 cyl(0.06,0.07,4.2,M({color:0x22282a,metalness:0.5}),3.6,2.1,3.6);box(0.7,0.12,0.25,M({color:0x22282a}),3.3,4.2,3.6);
 // 차(보닛 열린 옛 세단, 청록) — 왼쪽
 const car=new T.Group();car.position.set(-1.35,0,-1.4);car.rotation.y=0.08;g.add(car);
 const paint=M({color:0x2f6f74,roughness:0.35,metalness:0.35}),chrome=M({color:0xd8dadc,metalness:0.9,roughness:0.2}),glass=M({color:0x2a3a44,roughness:0.1,metalness:0.2,transparent:true,opacity:0.7}),tire=M({color:0x151515,roughness:0.9});
 box(1.8,0.55,4.4,paint,0,0.62,0,car);box(1.55,0.5,2.1,paint,0,1.15,-0.25,car);box(1.5,0.42,2.0,glass,0,1.15,-0.25,car);
 box(1.82,0.1,4.42,chrome,0,0.36,0,car);
 for(const [x,z] of [[-0.86,1.35],[0.86,1.35],[-0.86,-1.4],[0.86,-1.4]]){cyl(0.34,0.34,0.24,tire,x,0.34,z,0,Math.PI/2,car);cyl(0.2,0.2,0.26,chrome,x,0.34,z,0,Math.PI/2,car)}
 const hood=box(1.7,0.05,1.2,paint,0,1.25,1.95,car);hood.rotation.x=-1.0;box(1.5,0.3,1.0,M({color:0x2a2a2a,metalness:0.6,roughness:0.5}),0,0.9,1.65,car);   // 열린 보닛 + 엔진
 cyl(0.1,0.1,0.02,M({color:0xfff6d8,emissive:0x443c28}),-0.6,0.66,2.21,Math.PI/2,0,car);cyl(0.1,0.1,0.02,M({color:0xfff6d8,emissive:0x443c28}),0.6,0.66,2.21,Math.PI/2,0,car);
 // 작업대 + 공구판(뒤 벽)
 const wood=M({color:0x8a6440,roughness:0.7});box(2.6,0.08,0.7,wood,1.4,0.92,-3.6);for(const x of [0.2,2.6])box(0.08,0.9,0.6,M({color:0x3a3a3a,metalness:0.5}),x,0.46,-3.6);
 const pegT=tex(512,256,(x,w,h)=>{x.fillStyle='#b89a6a';x.fillRect(0,0,w,h);x.fillStyle='#6d5a3c';for(let i=8;i<w;i+=16)for(let j=8;j<h;j+=16){x.beginPath();x.arc(i,j,2,0,7);x.fill()}
  x.fillStyle='#d03a2a';x.fillRect(30,40,14,90);x.fillRect(20,30,34,22);x.fillStyle='#9aa3a8';for(let k=0;k<7;k++){x.fillRect(90+k*22,40,8,70+k*6);x.beginPath();x.arc(94+k*22,38,9,0,7);x.fill()}
  x.fillStyle='#222';x.fillRect(270,50,90,16);x.fillRect(300,66,16,60);x.fillStyle='#e0b020';x.fillRect(390,40,40,110);x.fillStyle='#9aa3a8';x.fillRect(440,60,50,10);x.fillRect(440,90,60,10);x.fillRect(440,120,45,10)});
 const peg=new T.Mesh(new T.PlaneGeometry(2.6,1.3),M({map:pegT}));peg.position.set(1.4,1.75,-3.98);g.add(peg);
 // 낡은 라디오(작업대 위, 재즈)
 const rad=new T.Group();rad.position.set(0.7,1.1,-3.55);g.add(rad);box(0.42,0.26,0.18,M({color:0x6b4a2c,roughness:0.5}),0,0,0,rad);
 const grT=tex(128,64,(x,w,h)=>{x.fillStyle='#d8c8a0';x.fillRect(0,0,w,h);x.strokeStyle='#8a7a5a';x.lineWidth=2;for(let i=4;i<w*0.6;i+=6){x.beginPath();x.moveTo(i,4);x.lineTo(i,h-4);x.stroke()}x.fillStyle='#3a2a18';x.beginPath();x.arc(w*0.82,h*0.5,14,0,7);x.fill()});
 const face=new T.Mesh(new T.PlaneGeometry(0.36,0.2),M({map:grT}));face.position.set(0,0,0.091);rad.add(face);box(0.04,0.1,0.04,chrome,0.18,0.17,0,rad);
 // 공구들·공구함·타이어·통
 box(0.25,0.07,0.08,M({color:0xd03a2a}),1.6,0.995,-3.5);box(0.3,0.04,0.04,chrome,2.1,0.98,-3.45);
 const red=M({color:0xb02a22,roughness:0.45,metalness:0.3});box(0.7,1.1,0.5,red,2.6,0.55,-1.6);for(let i=0;i<5;i++)box(0.6,0.012,0.02,chrome,2.6,0.25+i*0.2,-1.34);
 for(let i=0;i<3;i++)cyl(0.33,0.33,0.22,tire,2.55,0.11+i*0.22,-0.4,0,0,g);
 cyl(0.28,0.28,0.85,M({color:0x2a5a8a,metalness:0.3,roughness:0.5}),-2.7,0.43,-3.5);
 // 형광등 + 따뜻한 빛
 for(const z of [-2.8,-0.8]){box(1.4,0.05,0.12,M({color:0xffffff,emissive:0xfff4e0,emissiveIntensity:1}),0,3.25,z)}
 const L1=new T.PointLight(0xfff0dc,0,9,1.2);L1.position.set(0,3.0,-2.0);const L2=new T.PointLight(0xfff0dc,0,9,1.2);L2.position.set(0.5,2.9,0.2);const L3=new T.DirectionalLight(0xffe8c8,0);L3.position.set(-2,6,9);
 sc.add(L1,L2,L3,L3.target);
 window.GARAGE=(on)=>{g.visible=!!on;ROOM.forEach(o=>o.visible=!on);RLIGHT.forEach(o=>o.visible=!on);L1.intensity=L2.intensity=on?0.35:0;L3.intensity=on?0.25:0};
 // 손에 든 물건
 const P={};const mk={phone:()=>{const q=new T.Group();box(0.72,1.5,0.08,M({color:0x111214,roughness:0.3}),0,0,0,q);const s=new T.Mesh(new T.PlaneGeometry(0.64,1.36),M({color:0x9ec4e8,emissive:0x405a78,roughness:0.2}));s.position.z=0.045;q.add(s);return q},
  cupcake:()=>{const q=new T.Group();cyl(0.32,0.24,0.42,M({color:0xe8a0b8}),0,0,0,0,0,q,16);const top=new T.Mesh(new T.SphereGeometry(0.38,16,10,0,Math.PI*2,0,Math.PI/2),M({color:0xfff2f6,roughness:0.6}));top.position.y=0.2;q.add(top);const ch=new T.Mesh(new T.SphereGeometry(0.1,10,8),M({color:0xc01830,roughness:0.3}));ch.position.y=0.56;q.add(ch);return q},
  bag:()=>{const q=new T.Group();box(1.6,0.9,0.7,M({color:0x6a2a20,roughness:0.6}),0,-0.6,0,q);box(1.62,0.08,0.72,chrome,0,-0.15,0,q);box(0.6,0.06,0.06,M({color:0x222}),0,0.05,0,q);return q}};
 window.PROP=(i,kind,side,flip,al,off)=>{const m=__S.MS[i];m.props=m.props||{};for(const k in m.props)m.props[k].visible=false;if(!kind)return;
  if(!m.props[kind]){m.props[kind]=mk[kind]();m.props[kind].traverse(o=>{if(o.isMesh)o.castShadow=true});m.g2.add(m.props[kind])}const q=m.props[kind];q.visible=true;
  const s=side||'r',BB=m.BB;m.g2.updateWorldMatrix(true,true);const loc=n=>{BB[n].updateWorldMatrix(true,false);return m.g2.worldToLocal(BB[n].getWorldPosition(new T.Vector3()))};
  const h=loc('hand_'+s),md=loc('middle_01_'+s),ix=loc('index_01_'+s),pk=loc('pinky_01_'+s);const dir=md.clone().sub(h).normalize(),ax=ix.clone().sub(pk).normalize();
  const pn=new T.Vector3().crossVectors(dir,ax).normalize().multiplyScalar((s=='r'?-1:1)*(kind=='phone'?-1:1)*(flip?-1:1));   /* 휴대폰은 손바닥 쪽(반대면 손등 뒤로 나옴) */
  if(kind=='bag'){q.position.copy(h.clone().lerp(md,0.5));q.quaternion.identity();return}
  q.position.copy(h.clone().lerp(md,kind=='phone'?(al??0.55):0.8).add(pn.multiplyScalar(kind=='cupcake'?0.32:kind=='phone'?(off??0.1):0.1)));
  if(kind=='phone'){const z=pn.clone().normalize(),y=dir.clone().sub(z.clone().multiplyScalar(dir.dot(z))).normalize(),x=new T.Vector3().crossVectors(y,z);q.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z))}else q.quaternion.identity()};   /* 직교 축(예전엔 비뚤어져 휴대폰이 옆으로 삐져나옴) */
})();
// MSCALE(i,k): 사람 i 크기 k배 + 바닥 높이를 모든 조각의 가장 낮은 점으로(group.js는 body만 봐서 잭이 바닥에 묻혔음)
window.MSCALE=(i,k)=>{const m=__S.MS[i];if(m.__k===k)return;m.__k=k;let mn=1e9;for(const q of m.M.meshes)if(!q.alpha)for(const p of q.pos)mn=Math.min(mn,p[1]);/* 몸통·바지·신발 중 가장 낮은 점(잭 body 조각은 셔츠 아래가 없음) */m.g2.scale.setScalar(0.1*k);m.g2.userData.y0=-mn*0.1*k+0.003;m.g2.position.y=m.g2.userData.y0;m.g2.updateWorldMatrix(true,true)};
HANDS.phone={f:[40,44,48,52],t:18,s:-4};   // 휴대폰 쥔 손(어려운 일 22): grip(52~68)은 주먹처럼 보이고 relax는 손가락이 휴대폰을 뚫음
