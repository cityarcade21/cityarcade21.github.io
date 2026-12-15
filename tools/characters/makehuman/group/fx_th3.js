// 극장판 3회 "흑마법"(2026-12-13 극장8): 콘크리트 방 바깥(지하 복도). OUTSIDE(1)이면 바깥 벽(z 2.32, 방 앞벽의 바깥면)·복도, 0이면 방 안
// CRACK(k 0~1 금 퍼짐, g 검붉은 빛) · HOLE(on) 벽 가운데가 무너져 뚫림 + 바닥 잔해 · DUST(t 무너진 뒤 초) · DARKMAGIC(i,k) 두 손 검붉은 빛
// TEAR(i,u 0~1 볼을 따라 흐름) · TOOL(i,'hammer'|'drill'|null) · SPARKS(on) 드릴 불티
// garage.js 뒤에 붙인다(GARAGE(0)으로 정비소를 끈 뒤 OUTSIDE를 켬)
(()=>{if(window.__TH3)return;window.__TH3=1;const {T,sc}=__S;
 const ROOM=sc.children.filter(o=>o.visible&&!o.isSkinnedMesh&&!(o.isGroup&&o.children.some(c=>c.isSkinnedMesh))&&!o.isCamera&&!o.isLight&&!o.isSprite);
 const g=new T.Group();g.visible=false;sc.add(g);
 let sd=21;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
 const tex=(w,h,draw)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');draw(x,w,h);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=8;return {t,c,x}};
 const M=o=>new T.MeshStandardMaterial(Object.assign({roughness:0.9,metalness:0},o));
 // 복도: 바닥·옆벽·천장, 형광등 하나(차가운 빛)
 const fl=new T.Mesh(new T.PlaneGeometry(9,5),M({color:0x2e2e32}));fl.rotation.x=-Math.PI/2;fl.position.set(0,0.004,4.6);fl.receiveShadow=true;g.add(fl);
 const sw=(x,ry)=>{const p=new T.Mesh(new T.PlaneGeometry(5,3),M({color:0x3a3a3e}));p.position.set(x,1.5,4.6);p.rotation.y=ry;g.add(p)};sw(-3.0,Math.PI/2);sw(3.0,-Math.PI/2);
 const back=new T.Mesh(new T.PlaneGeometry(9,3),M({color:0x323236}));back.position.set(0,1.5,7.0);back.rotation.y=Math.PI;g.add(back);
 const ce=new T.Mesh(new T.PlaneGeometry(9,5),M({color:0x3a3a3e}));ce.rotation.x=Math.PI/2;ce.position.set(0,3.0,4.6);g.add(ce);
 const tube=new T.Mesh(new T.BoxGeometry(1.2,0.04,0.1),new T.MeshBasicMaterial({color:0xe8f0ff}));tube.position.set(0.3,2.96,4.2);g.add(tube);
 const L1=new T.PointLight(0xdfe8ff,0,8,1.3);L1.position.set(0.3,2.8,4.2);sc.add(L1);
 // 바깥 벽: 금 그림을 칠하는 캔버스(CRACK이 다시 칠함)
 const W=tex(1024,640,()=>{});const base=document.createElement('canvas');base.width=1024;base.height=640;{const x=base.getContext('2d');x.fillStyle='#5e5c58';x.fillRect(0,0,1024,640);
  for(let i=0;i<9000;i++){const v=80+rnd()*40|0;x.fillStyle=`rgba(${v},${v-2},${v-6},0.3)`;x.fillRect(rnd()*1024,rnd()*640,2,2)}
  x.fillStyle='rgba(40,40,40,0.5)';for(let i=0;i<5;i++)for(let j=0;j<3;j++){x.beginPath();x.arc(100+i*205,110+j*210,7,0,7);x.fill()}
  x.strokeStyle='rgba(70,70,70,0.5)';x.lineWidth=2;for(let i=1;i<5;i++){x.beginPath();x.moveTo(i*205,0);x.lineTo(i*205,640);x.stroke()}}
 const cracks=[];{const seg=(x0,y0,a,n,d)=>{let x=x0,y=y0;const pts=[[x,y]];for(let i=0;i<n;i++){a+=(rnd()-0.5)*0.9;x+=Math.cos(a)*d;y+=Math.sin(a)*d;pts.push([x,y]);if(rnd()<0.18&&n>4)seg(x,y,a+(rnd()<.5?1:-1)*(0.6+rnd()*0.6),n/2|0,d*0.8)}cracks.push(pts)};
  for(let k=0;k<11;k++)seg(512,330,k/11*6.283+rnd()*0.3,16,26)}
 window.CRACK=(k,gl)=>{const x=W.x;x.drawImage(base,0,0);if(k>0){x.lineCap='round';
  for(const pts of cracks){const n=Math.max(1,Math.floor(pts.length*Math.min(1,k)));
   if(gl>0){x.strokeStyle=`rgba(200,20,40,${0.55*gl})`;x.lineWidth=11;x.beginPath();x.moveTo(...pts[0]);for(let i=1;i<n;i++)x.lineTo(...pts[i]);x.stroke()}
   x.strokeStyle=gl>0?`rgb(${40+200*gl|0},${10+20*gl|0},${20+30*gl|0})`:'#2a2826';x.lineWidth=3.5;x.beginPath();x.moveTo(...pts[0]);for(let i=1;i<n;i++)x.lineTo(...pts[i]);x.stroke()}}
  W.t.needsUpdate=true;wallM.emissiveIntensity=gl>0?0.9*gl:0};
 const wallM=M({map:W.t,emissive:0xffffff,emissiveMap:W.t,emissiveIntensity:0});
 // 벽은 네 조각(가운데 구멍 1.3×1.7 자리)과 가운데 막음 조각
 const WZ=2.32,mk=(w,h,x,y,u0,v0,u1,v1)=>{const ge=new T.PlaneGeometry(w,h);const uv=ge.attributes.uv;for(let i=0;i<uv.count;i++){uv.setXY(i,u0+(u1-u0)*uv.getX(i),v0+(v1-v0)*uv.getY(i))}const p=new T.Mesh(ge,wallM);p.position.set(x,y,WZ);p.receiveShadow=true;g.add(p);return p};
 const WW=4.6,WH=2.75,HX0=-0.65,HX1=0.65,HY0=0,HY1=1.7,U=x=>(x+WW/2)/WW,V=y=>y/WH;
 mk(HX0+WW/2,WH,(-WW/2+HX0)/2,WH/2,0,0,U(HX0),1);mk(WW/2-HX1,WH,(HX1+WW/2)/2,WH/2,U(HX1),0,1,1);mk(HX1-HX0,WH-HY1,0,(HY1+WH)/2,U(HX0),V(HY1),U(HX1),1);
 const plug=mk(HX1-HX0,HY1-HY0,0,(HY0+HY1)/2,U(HX0),V(HY0),U(HX1),V(HY1));
 // 구멍 가장자리 두께 + 잔해
 const conc=M({color:0x55534f});const rub=new T.Group();rub.visible=false;g.add(rub);
 for(let i=0;i<46;i++){const s=0.06+rnd()*0.22;const b=new T.Mesh(new T.DodecahedronGeometry(s,0),conc);const a=rnd()*Math.PI,r=0.2+rnd()*1.3;b.position.set(Math.cos(a)*r*0.9,s*0.6,WZ+(rnd()<0.75?Math.sin(a)*r*0.7:-Math.sin(a)*r*0.5));b.rotation.set(rnd()*3,rnd()*3,rnd()*3);b.castShadow=true;rub.add(b)}
 const edge=new T.Group();edge.visible=false;g.add(edge);for(const [w,h,x,y] of [[0.2,1.7,HX0-0.02,0.85],[0.2,1.7,HX1+0.02,0.85],[1.5,0.2,0,HY1+0.02]]){const b=new T.Mesh(new T.BoxGeometry(w,h,0.28),conc);b.position.set(x,y,WZ-0.12);edge.add(b)}
 window.HOLE=(on)=>{plug.visible=!on;rub.visible=edge.visible=!!on};
 window.OUTSIDE=(on)=>{g.visible=!!on;ROOM.forEach(o=>o.visible=!on);L1.intensity=on?0.5:0;if(!on){HOLE(0)}};
 window.ROOMSEE=(on)=>{ROOM.forEach(o=>o.visible=!!on)};   // 구멍 너머로 방 안이 보이게
 // 먼지
 const soft=tex(128,128,(x)=>{const gr=x.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,0.8)');gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.fillRect(0,0,128,128)}).t;
 const DS=[...Array(40)].map(()=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:0xb8b2a8,depthWrite:false,transparent:true}));s.visible=false;s.renderOrder=18;sc.add(s);return s});
 const hs=(k,j)=>{const x=Math.sin(k*127.1+j*311.7)*43758.5453;return x-Math.floor(x)};
 window.DUST=(t)=>{DS.forEach((s,k)=>{if(t==null||t<0||t>6){s.visible=false;return}s.visible=true;const a=hs(k,1)*6.283,sp=0.4+hs(k,2)*0.9;
  s.position.set(Math.cos(a)*sp*Math.min(t,2)*0.8,0.3+hs(k,3)*1.6+0.15*t,WZ+0.1+Math.abs(Math.sin(a))*sp*Math.min(t,2)*0.7);s.scale.setScalar(0.5+0.35*t+hs(k,4)*0.4);s.material.opacity=0.28*Math.max(0,1-t/6)})};
 // 흑마법 빛(두 손)
 const DM=[...Array(60)].map(()=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:0x9a0820,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.visible=false;s.renderOrder=22;sc.add(s);return s});
 const DK=[...Array(30)].map(()=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:0x140008,depthWrite:false,transparent:true}));s.visible=false;s.renderOrder=21;sc.add(s);return s});
 const PL=new T.PointLight(0xff1030,0,3,1.5);sc.add(PL);
 window.DARKMAGIC=(i,k,t)=>{DM.concat(DK).forEach(s=>s.visible=false);PL.intensity=0;if(!k)return;const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);
  const w=n=>m.BB[n].getWorldPosition(new T.Vector3());const P=[w('hand_l').lerp(w('middle_01_l'),0.7),w('hand_r').lerp(w('middle_01_r'),0.7)];
  DM.forEach((s,j)=>{const p=P[j%2],a=hs(j,1)*6.283,r=(0.03+0.12*hs(j,2))*(1+0.3*Math.sin(t*5+j));s.visible=true;s.position.set(p.x+Math.cos(a)*r,p.y+Math.sin(a)*r+0.05*Math.sin(t*3+j),p.z+0.03*hs(j,3));s.scale.setScalar((0.04+0.08*hs(j,4))*k);s.material.opacity=0.8*k});
  DK.forEach((s,j)=>{const p=P[j%2],u=(t*0.6+hs(j,5))%1;s.visible=true;s.position.set(p.x+(hs(j,6)-0.5)*0.15,p.y+u*0.45,p.z+(hs(j,7)-0.5)*0.1);s.scale.setScalar((0.05+0.1*u)*k);s.material.opacity=0.5*(1-u)*k});
  PL.position.copy(P[0].clone().lerp(P[1],0.5));PL.intensity=2.2*k};
 // 눈물 한 방울(왼눈 아래에서 볼을 따라)
 const tearM=new T.MeshStandardMaterial({color:0xd8ecff,roughness:0.05,metalness:0.1,transparent:true,opacity:0.8,emissive:0x405870});
 const tear=new T.Mesh(new T.SphereGeometry(0.0042,12,10),tearM);tear.scale.set(1,1.5,1);tear.visible=false;tear.renderOrder=30;sc.add(tear);
 const trail=new T.Mesh(new T.CylinderGeometry(0.0009,0.0009,1,6),tearM);trail.visible=false;sc.add(trail);
 window.TEAR=(i,u)=>{tear.visible=trail.visible=false;if(u==null||u<0)return;const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const h=m.BB.head;
  const E=window.TEARP||[0.36,0.17,0.72],D=window.TEARD||[0.12,-0.06,-0.3];   /* 누운 얼굴: 눈꼬리에서 관자놀이 쪽으로 */   // 머리뼈 기준(모델 단위): 왼눈 아래 → 볼
  const p0=h.localToWorld(new T.Vector3(...E)),p1=h.localToWorld(new T.Vector3(E[0]+D[0],E[1]+D[1],E[2]+D[2]));const p=p0.clone().lerp(p1,Math.min(1,u));
  tear.position.copy(p);tear.visible=true;const mid=p0.clone().lerp(p,0.5);trail.position.copy(mid);trail.scale.set(1,Math.max(0.0001,p.distanceTo(p0)),1);trail.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),p.clone().sub(p0).normalize());trail.visible=u>0.05};
 // 공구
 const TL={};const mt=M({color:0x9aa0a6,metalness:0.8,roughness:0.3});
 const mkT={hammer:()=>{const q=new T.Group();const hd=new T.Mesh(new T.BoxGeometry(0.4,1.4,0.4),mt);hd.position.y=0;hd.rotation.z=Math.PI/2;hd.position.set(0,3.0,0);const hn=new T.Mesh(new T.CylinderGeometry(0.12,0.14,3.0,10),M({color:0x7a5030}));hn.position.y=1.5;q.add(hd,hn);return q},
  drill:()=>{const q=new T.Group();const b=new T.Mesh(new T.BoxGeometry(0.5,0.6,1.6),M({color:0xe0a020,roughness:0.5}));b.position.set(0,-0.55,0.35);const gr=new T.Mesh(new T.BoxGeometry(0.3,1.1,0.4),M({color:0x222}));gr.position.set(0,0.1,0);const bit=new T.Mesh(new T.CylinderGeometry(0.05,0.03,1.0,8),mt);bit.rotation.x=Math.PI/2;bit.position.set(0,-0.55,1.65);q.add(b,gr,bit);return q}};
 window.TOOL=(i,kind)=>{const m=__S.MS[i];m.tl=m.tl||{};for(const k in m.tl)m.tl[k].visible=false;if(!kind)return;if(!m.tl[kind]){m.tl[kind]=mkT[kind]();m.g2.add(m.tl[kind])}const q=m.tl[kind];q.visible=true;
  const BB=m.BB;const loc=n=>{BB[n].updateWorldMatrix(true,false);return m.g2.worldToLocal(BB[n].getWorldPosition(new T.Vector3()))};const h=loc('hand_r'),md=loc('middle_01_r'),ix=loc('index_01_r'),pk=loc('pinky_01_r');
  const ax=ix.clone().sub(pk).normalize(),dir=md.clone().sub(h).normalize();q.position.copy(h.clone().lerp(md,0.6));
  const y=ax.clone().negate(),z=dir.clone().sub(y.clone().multiplyScalar(dir.dot(y))).normalize(),x=new T.Vector3().crossVectors(y,z);q.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z));if(kind==='drill'){q.updateWorldMatrix(true,false);window.__TIP=q.localToWorld(new T.Vector3(0,-0.55,2.15))}};
 const SP=[...Array(24)].map(()=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:0xffc060,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.visible=false;sc.add(s);return s});
 window.SPARKS=(p,t)=>{if(p==='tip')p=window.__TIP?[window.__TIP.x,window.__TIP.y,window.__TIP.z]:null;SP.forEach((s,k)=>{if(!p){s.visible=false;return}const a=hs(k,1)*6.283,u=(t*3+hs(k,2))%1;s.visible=true;s.position.set(p[0]+Math.cos(a)*u*0.25,p[1]+Math.sin(a)*u*0.2-0.2*u*u,p[2]+u*0.15);s.scale.setScalar(0.025*(1-u)+0.005);s.material.opacity=1-u})};
})();
// 잭 무릎 꿇기 바닥 맞춤(극장9): yoga의 groundFrame이 잭(셔츠 아래 몸 없음·바지 따로)을 바닥 밑 0.8쯤에 묻었음 → 뼈 자리로 맞춤(무릎 0.05·발목 0.08이 가장 낮게)
window.GROUNDM=(i)=>{use(i);const {g2,T,BB}=__S;g2.updateWorldMatrix(true,true);const y=n=>{BB[n].updateWorldMatrix(true,false);return BB[n].getWorldPosition(new T.Vector3()).y};
 const mn=Math.min(y('calf_l')-0.05,y('calf_r')-0.05,y('foot_l')-0.08,y('foot_r')-0.08);BB.pelvis.position.y+=-mn/g2.scale.y;g2.updateWorldMatrix(true,true)};
