// 8화 "아래" 효과 (2026-12-13 촬영9). fx_ep2~7.js 뒤에 HELPX로 붙인다
// ROOM8(on, 흰빛) 계단 아래 둥근 돌방으로 바꿈(콘크리트 방·전구 줄·생수병 숨김, 바닥을 돌판으로). 흰빛: 계단 쪽에서 들어오는 빛 0~1
// HEARTH([x,z], 불 0~1) 방 가운데 돌 화로(재). 불이 붙으면 불꽃 여럿 + 주황 점광
// DOORS8([[빛,열림,붉음],x3]) 벽(-z 쪽)에 새겨진 아치 문 셋(0 가운데, 1 왼쪽, 2 오른쪽). 빛: 홈이 주황으로 빛남, 열림: 안이 밝아지며 위로 오르는 계단 빛, 붉음: 거절할 때 붉게 번쩍
(()=>{if(window.__FX8)return;window.__FX8=1;const {T,sc}=__S;
 const R8=1.85,H8=2.6;window.R8=R8;
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 let seed=31;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
 const tex=(w,h,draw,rep)=>{const cv=document.createElement('canvas');cv.width=w;cv.height=h;const q=cv.getContext('2d');draw(q,w,h);const t=new T.CanvasTexture(cv);t.encoding=T.sRGBEncoding;t.wrapS=t.wrapT=T.RepeatWrapping;if(rep)t.repeat.set(...rep);t.anisotropy=8;return t};
 // 돌 블록 벽(줄눈 어둡게, 돌마다 밝기 다름)
 const stone=(q,w,h,rows,base)=>{q.fillStyle='#1d1b18';q.fillRect(0,0,w,h);const rh=h/rows;
  for(let r=0;r<rows;r++){let x=-rnd()*80;while(x<w){const bw=70+rnd()*110;const v=base+(rnd()-.5)*26;q.fillStyle=`rgb(${v+6},${v+2},${v-4})`;q.fillRect(x+3,r*rh+3,bw-6,rh-6);
   for(let k=0;k<30;k++){q.fillStyle=`rgba(${rnd()<.5?'20,18,15':'170,160,145'},${0.05+rnd()*0.1})`;q.fillRect(x+3+rnd()*(bw-8),r*rh+3+rnd()*(rh-8),2+rnd()*6,2+rnd()*6)}x+=bw}}
  const id=q.getImageData(0,0,w,h),a=id.data;for(let i=0;i<a.length;i+=4){const n=(rnd()-.5)*18;a[i]+=n;a[i+1]+=n;a[i+2]+=n}q.putImageData(id,0,0);
  const gg=q.createLinearGradient(0,h*0.7,0,h);gg.addColorStop(0,'rgba(10,10,8,0)');gg.addColorStop(1,'rgba(10,10,8,0.6)');q.fillStyle=gg;q.fillRect(0,h*0.7,w,h*0.3)};
 const wallT=tex(2048,512,(q,w,h)=>stone(q,w,h,13,78),[5,1]);
 const flT=tex(1024,1024,(q,w,h)=>{q.fillStyle='#141210';q.fillRect(0,0,w,h);   // 크기 다른 판돌(격자 아님)
  for(let k=0;k<70;k++){const x=rnd()*w,y=rnd()*h,r=50+rnd()*70,v=62+(rnd()-.5)*22;q.fillStyle=`rgb(${v},${v-3},${v-8})`;q.beginPath();for(let a=0;a<6.3;a+=0.9){const rr=r*(0.75+rnd()*0.35);q.lineTo(x+Math.cos(a)*rr,y+Math.sin(a)*rr)}q.closePath();q.fill();q.strokeStyle='#141210';q.lineWidth=7;q.stroke()}
  const id=q.getImageData(0,0,w,h),a=id.data;for(let i=0;i<a.length;i+=4){const n=(rnd()-.5)*16;a[i]+=n;a[i+1]+=n;a[i+2]+=n}q.putImageData(id,0,0)},[2,2]);
 const G8=new T.Group();G8.visible=false;sc.add(G8);
 const wallM=new T.MeshStandardMaterial({map:wallT,roughness:0.95,side:T.BackSide});
 const wall=new T.Mesh(new T.CylinderGeometry(R8,R8,H8,64,1,true),wallM);wall.position.y=H8/2;wall.receiveShadow=true;G8.add(wall);
 const ceil=new T.Mesh(new T.CircleGeometry(R8,48),new T.MeshStandardMaterial({color:0x2a2724,roughness:1,side:T.DoubleSide}));ceil.rotation.x=Math.PI/2;ceil.position.y=H8;G8.add(ceil);
 const flM=new T.MeshStandardMaterial({map:flT,roughness:0.9});const fl8=new T.Mesh(new T.CircleGeometry(R8,48),flM);fl8.rotation.x=-Math.PI/2;fl8.position.y=0.002;fl8.receiveShadow=true;G8.add(fl8);
 // 계단 입구(+z 쪽 벽): 어두운 아치 구멍 + 위로 오르는 계단, 흰빛
 const stM=new T.MeshStandardMaterial({color:0x5a5650,roughness:0.9});
 const hole=new T.Mesh(new T.ShapeGeometry((()=>{const p=new T.Shape();p.moveTo(-0.42,0);p.lineTo(-0.42,1.55);p.absarc(0,1.55,0.42,Math.PI,0,true);p.lineTo(0.42,0);return p})()),new T.MeshBasicMaterial({color:0x050506,toneMapped:false}));hole.position.set(0,0,R8-0.02);hole.rotation.y=Math.PI;G8.add(hole);
 for(let j=0;j<4;j++){const b=new T.Mesh(new T.BoxGeometry(0.78,0.17*(j+1),0.26),stM);b.position.set(0,0.085*(j+1),R8-0.4+0.26*j);b.castShadow=b.receiveShadow=true;G8.add(b)}
 const wl=new T.PointLight(0xdff2ff,0,5,1.3);wl.position.set(0,1.6,R8-0.35);sc.add(wl);const wg=mk(0xe6f6ff,20);wg.position.set(0,1.4,R8-0.25);
 // 화로: 돌 테 + 재 + 불꽃
 const HG=new T.Group();HG.visible=false;sc.add(HG);
 const rockM=new T.MeshStandardMaterial({color:0x2a2622,roughness:1,flatShading:true});   // 화로: 거친 돌 열두 개를 둥글게
 for(let k=0;k<13;k++){const a=k/13*Math.PI*2,r=0.36;const b=new T.Mesh(new T.DodecahedronGeometry(0.085+rnd()*0.03,0),rockM);b.position.set(Math.cos(a)*r,0.07+rnd()*0.03,Math.sin(a)*r);b.scale.set(1,0.8+rnd()*0.4,1.1);b.rotation.set(rnd()*3,rnd()*3,rnd()*3);b.castShadow=b.receiveShadow=true;HG.add(b)}
 const ashT=tex(256,256,(q,w,h)=>{q.fillStyle='#2e2c2a';q.fillRect(0,0,w,h);for(let k=0;k<900;k++){const v=30+rnd()*60;q.fillStyle=`rgba(${v},${v},${v-4},0.7)`;q.beginPath();q.arc(rnd()*w,rnd()*h,1+rnd()*4,0,7);q.fill()}});
 const ashM=new T.MeshStandardMaterial({map:ashT,roughness:1});const ash=new T.Mesh(new T.CircleGeometry(0.33,28),ashM);ash.rotation.x=-Math.PI/2;ash.position.y=0.05;HG.add(ash);
 const fc=document.createElement('canvas');fc.width=64;fc.height=128;const fq=fc.getContext('2d');
 const drop=(s_,col)=>{fq.save();fq.translate(32,92);fq.scale(s_,s_);fq.beginPath();fq.moveTo(0,-84);fq.bezierCurveTo(14,-50,28,-28,26,-4);fq.bezierCurveTo(24,20,-24,20,-26,-4);fq.bezierCurveTo(-28,-28,-14,-50,0,-84);fq.closePath();fq.fillStyle=col;fq.filter='blur(3px)';fq.fill();fq.restore()};
 drop(1,'rgba(255,80,0,0.85)');drop(0.72,'rgba(255,160,30,0.95)');drop(0.45,'rgba(255,235,150,1)');drop(0.22,'rgba(255,255,240,1)');
 const ftex=new T.CanvasTexture(fc);const FL=[];for(let k=0;k<7;k++){const s=new T.Sprite(new T.SpriteMaterial({map:ftex,transparent:true,depthWrite:false,toneMapped:false}));s.renderOrder=40+k;s.visible=false;sc.add(s);FL.push(s)}
 const FH=mk(0xff8a20,39);const hl=new T.PointLight(0xff9040,0,6,1.3);sc.add(hl);
 const OFF=[[0,0],[0.12,0.05],[-0.11,0.06],[0.05,-0.12],[-0.07,-0.1],[0.15,-0.06],[-0.15,-0.02]];
 window.HEARTH=(xz,f)=>{HG.position.set(xz[0],0,xz[1]);FL.forEach(s=>s.visible=false);FH.visible=false;hl.intensity=0;const fon=G8.visible;HG.visible=fon;if(!fon||!(f>0.01))return;
  const tt=window.__T||0;FL.forEach((s,k)=>{const [ox,oz]=OFF[k];const big=(k==0?1.35:0.85)*f;const w=1+0.12*Math.sin(tt*21+k*1.7),h=1+0.18*Math.sin(tt*15+k*2.3);
   s.visible=true;s.position.set(xz[0]+ox,0.08+0.15*big*h,xz[1]+oz);s.scale.set(0.17*big*w,0.34*big*h,1);s.material.rotation=0.1*Math.sin(tt*11+k)});
  FH.visible=true;FH.position.set(xz[0],0.33,xz[1]);FH.scale.setScalar(1.1*f);FH.material.opacity=0.35*f;hl.position.set(xz[0],0.7,xz[1]);hl.intensity=(3.2+0.35*Math.sin(tt*19))*f;
  ashM.emissive=new T.Color(0x401000);ashM.emissiveIntensity=f};
 // 문 셋: 아치 모양 홈(빛나는 선) + 안쪽 판(열리면 밝은 빛 + 위로 오르는 계단 그림)
 const ANG=[Math.PI,Math.PI-0.72,Math.PI+0.72];const DW=0.62,DH=1.55;
 const arch=(w,h)=>{const s=new T.Shape();s.moveTo(-w/2,0);s.lineTo(-w/2,h-w/2);s.absarc(0,h-w/2,w/2,Math.PI,0,true);s.lineTo(w/2,0);s.lineTo(-w/2,0);return s};
 const inT=tex(256,512,(q,w,h)=>{const lg=q.createLinearGradient(0,h,0,0);lg.addColorStop(0,'#fff6e0');lg.addColorStop(1,'#ffffff');q.fillStyle=lg;q.fillRect(0,0,w,h);
  for(let j=0;j<7;j++){const y=h-(j+1)*h/9;q.fillStyle=`rgba(200,170,120,${0.5-j*0.06})`;q.fillRect(w*(0.1+j*0.03),y,w*(0.8-j*0.06),6)}});
 const D8=ANG.map((a,i)=>{const gp=new T.Group();const r=R8-0.03;gp.position.set(Math.sin(a)*r,0,Math.cos(a)*r);gp.rotation.y=a+Math.PI;G8.add(gp);
  const pts=arch(DW,DH).getPoints(40).map(p=>new T.Vector3(p.x,p.y,0));const cur=new T.CatmullRomCurve3(pts.slice(0,-1),false);
  const grooveM=new T.MeshStandardMaterial({color:0x221f1b,roughness:1,emissive:0xff7a20,emissiveIntensity:0});const gv=new T.Mesh(new T.TubeGeometry(cur,120,0.022,6,false),grooveM);gv.position.z=0.005;gp.add(gv);
  const glowM=new T.MeshBasicMaterial({color:0xff8a30,transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false});const gl=new T.Mesh(new T.TubeGeometry(cur,120,0.06,6,false),glowM);gl.position.z=0.01;gp.add(gl);
  const inM=new T.MeshBasicMaterial({map:inT,transparent:true,opacity:0,depthWrite:false,toneMapped:false});const inn=new T.Mesh(new T.ShapeGeometry(arch(DW-0.04,DH-0.02)),inM);inn.position.z=0.004;gp.add(inn);
  const pl=new T.PointLight(0xffd9a0,0,4,1.4);sc.add(pl);const halo=mk(0xfff0d0,21);
  return {gp,grooveM,glowM,inM,pl,halo,a}});
 window.DOORS8=(st)=>{D8.forEach((d,i)=>{d.pl.intensity=0;d.halo.visible=false;if(!G8.visible)return;const [gw,op,rd]=st[i]||[0,0,0];
   const col=new T.Color(0xff7a20).lerp(new T.Color(0xff1a10),rd||0);d.grooveM.emissive.copy(col);d.grooveM.emissiveIntensity=1.6*gw;d.glowM.color.copy(col);d.glowM.opacity=0.5*gw;d.inM.opacity=op;
   const r=R8-0.4;const p=new T.Vector3(Math.sin(d.a)*r,1.0,Math.cos(d.a)*r);if(op>0.01){d.pl.position.copy(p);d.pl.intensity=1.6*op;d.halo.visible=true;d.halo.position.set(Math.sin(d.a)*(R8-0.1),0.9,Math.cos(d.a)*(R8-0.1));d.halo.scale.setScalar(1.3*op);d.halo.material.opacity=0.45*op}
   else if(gw>0.01){d.pl.position.copy(p);d.pl.intensity=0.35*gw}})};
 window.DOORP8=(i,h)=>{const a=ANG[i],r=R8-0.03;return [Math.sin(a)*r,h??0.9,Math.cos(a)*r]};
 // 방 바꾸기
 let OLD=null;
 window.ROOM8=(on,white)=>{const fl=__S.floor;
  if(!OLD){OLD={hide:[],mat:fl.material};sc.children.forEach(o=>{if(o.isMesh&&!o.isSkinnedMesh&&o.geometry&&o.geometry.type=='BoxGeometry'&&o.geometry.parameters.width>4)OLD.hide.push(o);
   if(o.isGroup&&o!==G8&&o!==HG){let lathe=false;o.traverse(x=>{if(x.geometry&&x.geometry.type=='LatheGeometry')lathe=true});if(lathe)OLD.hide.push(o)}})}
  G8.visible=!!on;OLD.hide.forEach(o=>o.visible=!on);fl.visible=!on;wl.intensity=0;wg.visible=false;
  if(on)sc.traverse(o=>{if(o.isPointLight&&Math.abs(o.position.x)<1e-3&&Math.abs(o.position.z)<1e-3&&o.position.y>2)o.intensity=0});   // 위층 전구 점광 끔(DARK 뒤에 부름)
  if(on&&white>0.01){wl.intensity=2.4*white;wg.visible=true;wg.scale.setScalar(1.6*white);wg.material.opacity=0.5*white}};
})();
