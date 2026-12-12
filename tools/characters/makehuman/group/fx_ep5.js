// 5화 "손" 효과 (2026-12-12 촬영7). fx_ep2~4.js 뒤에 HELPX로 붙인다
// KEY(i, 세기) 인물 오른손에 빛나는 열쇠(손바닥 위, 손가락 방향으로 놓임), KBEAM(i, 목표, 진행 0~1, 세기) 열쇠 → 바닥 빛줄기,
// HATCH(중심 [x,z], 폭, 깊이, 그린 비율 0~1, 밝기) 바닥에 빛나는 네모 문 윤곽 + 안쪽 은은한 빛
(()=>{if(window.__FX5)return;window.__FX5=1;const {T,sc}=__S;
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);
 const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 // 열쇠: 고리(점 14) + 몸통(점 10) + 이(점 4)
 const kc=[],kg=[];for(let k=0;k<28;k++){kc.push(mk(0x6fc8ff,30));kg.push(mk(0x8fdcff,29))}kc.forEach(s=>s.material.blending=T.NormalBlending);const kl=new T.PointLight(0xa8e6ff,0,1.6,1.6);sc.add(kl);
 let KP=null,KD=null;
 window.KEY=(i,k)=>{kc.concat(kg).forEach(s=>s.visible=false);kl.intensity=0;KP=null;if(!(k>0.01))return;
  const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const wp=n=>m.BB[n].getWorldPosition(new T.Vector3());
  const h=wp('hand_r'),md=wp('middle_01_r'),ix=wp('index_01_r'),pk=wp('pinky_01_r');const dir=md.clone().sub(h).normalize();const ax=ix.clone().sub(pk).normalize();
  const nrm=new T.Vector3().crossVectors(dir,ax).normalize().multiplyScalar(window.KNS??-1);
  const base=h.clone().lerp(md,0.9).add(nrm.clone().multiplyScalar(0.025));
  const pts=[];const R=0.022;for(let j=0;j<14;j++){const a=2*Math.PI*j/14;pts.push(base.clone().add(ax.clone().multiplyScalar(R*Math.cos(a))).add(dir.clone().multiplyScalar(-0.03+R*Math.sin(a))))}
  for(let j=0;j<10;j++)pts.push(base.clone().add(dir.clone().multiplyScalar(-0.008+0.011*j)));
  [[0.075,0.012],[0.075,0.022],[0.09,0.012],[0.09,0.022]].forEach(([a,b])=>pts.push(base.clone().add(dir.clone().multiplyScalar(a)).add(ax.clone().multiplyScalar(-b))));
  pts.forEach((p,j)=>{kc[j].visible=kg[j].visible=true;kc[j].position.copy(p);kg[j].position.copy(p);kc[j].scale.setScalar(0.013);kg[j].scale.setScalar(0.022);kc[j].material.opacity=k;kg[j].material.opacity=0.25*k});
  KP=base.clone().add(dir.clone().multiplyScalar(0.05));KD=dir.clone();kl.position.copy(KP).add(nrm.multiplyScalar(0.1));kl.intensity=0.9*k};
 const bm=[];for(let k=0;k<36;k++)bm.push(mk(0xe6f8ff,28));const bh=mk(0xbfeeff,29);
 window.KBEAM=(tgt,u,k)=>{bm.forEach(s=>s.visible=false);bh.visible=false;if(!(k>0.01)||!KP)return;const b=new T.Vector3(...tgt);const n=Math.floor(u*bm.length);
  for(let j=0;j<n;j++){const s=bm[j];s.visible=true;s.position.copy(KP).lerp(b,j/(bm.length-1));s.scale.setScalar(0.03);s.material.opacity=0.6*k}
  if(n>0){bh.visible=true;bh.position.copy(KP).lerp(b,(n-1)/(bm.length-1));bh.scale.setScalar(0.14);bh.material.opacity=k}};
 // 바닥 문
 const HC=[],HG=[];for(let k=0;k<90;k++){HC.push(mk(0xfff6dc,27));HG.push(mk(0x8fdcff,26))}
 const fc=document.createElement('canvas');fc.width=fc.height=128;const fg=fc.getContext('2d');const rg=fg.createRadialGradient(64,64,4,64,64,64);rg.addColorStop(0,'rgba(255,255,255,0.9)');rg.addColorStop(1,'rgba(255,255,255,0)');fg.fillStyle=rg;fg.fillRect(0,0,128,128);
 const inner=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:new T.CanvasTexture(fc),color:0x5fa8ff,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));inner.rotation.x=-Math.PI/2;inner.renderOrder=21;inner.visible=false;sc.add(inner);
 const hl=new T.PointLight(0x9fd8ff,0,3,1.5);sc.add(hl);
 window.HATCH=(cen,w,d,prog,gl)=>{HC.concat(HG).forEach(s=>s.visible=false);inner.visible=false;hl.intensity=0;if(!(prog>0))return;
  const x0=cen[0]-w/2,x1=cen[0]+w/2,z0=cen[1]-d/2,z1=cen[1]+d/2;const C=[[x0,z1],[x0,z0],[x1,z0],[x1,z1],[x0,z1]];const L=[];let tot=0;for(let j=0;j<4;j++){const l=Math.hypot(C[j+1][0]-C[j][0],C[j+1][1]-C[j][1]);L.push(l);tot+=l}
  const n=Math.floor(prog*HC.length);for(let q=0;q<n;q++){let s=q/(HC.length-1)*tot,j=0;while(j<3&&s>L[j]){s-=L[j];j++}const u=Math.min(1,s/L[j]);const x=C[j][0]+(C[j+1][0]-C[j][0])*u,z=C[j][1]+(C[j+1][1]-C[j][1])*u;
   HC[q].visible=HG[q].visible=true;HC[q].position.set(x,0.012,z);HG[q].position.set(x,0.02,z);HC[q].scale.setScalar(0.022);HG[q].scale.setScalar(0.07*(1+gl));HC[q].material.opacity=0.95;HG[q].material.opacity=0.4*(0.5+0.5*gl)}
  inner.visible=true;inner.position.set(cen[0],0.008,cen[1]);inner.scale.set(w*1.1,d*1.1,1);inner.material.opacity=0.3*gl*prog;hl.position.set(cen[0],0.25,cen[1]);hl.intensity=(0.3+0.7*gl)*prog};
})();
// DOORBACK(켜기) 문 안쪽(벽 뒤)에서 밖을 보는 컷: 벽 뒷면을 검게(문 구멍만 뚫림). 방 쪽에서는 안 보임
// FLAME(i, 세기) 인물 오른손 손바닥 위 작은 불씨(손 안에 묻히지 않게 위로 띄움)
(()=>{if(window.__FX5B)return;window.__FX5B=1;const {T,sc}=__S;const WZ=-2.266,X0=-0.45,X1=0.45,Y1=1.98;
 const bk=[[-4,X0,0,4],[X1,4,0,4],[X0,X1,Y1,4]].map(([a,b,c,d])=>{const m=new T.Mesh(new T.PlaneGeometry(b-a,d-c),new T.MeshBasicMaterial({color:0x05070c}));m.position.set((a+b)/2,(c+d)/2,WZ);m.rotation.y=Math.PI;m.visible=false;sc.add(m);return m});
 window.DOORBACK=(on)=>bk.forEach(m=>m.visible=!!on);
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 // 불꽃 그림(아래 둥글고 위로 뾰족한 물방울, 바깥 주황 → 안 노랑 → 심 흰빛)
 const fc=document.createElement('canvas');fc.width=64;fc.height=128;const q=fc.getContext('2d');
 const drop=(sc_,col)=>{q.save();q.translate(32,92);q.scale(sc_,sc_);q.beginPath();q.moveTo(0,-84);q.bezierCurveTo(14,-50,28,-28,26,-4);q.bezierCurveTo(24,20,-24,20,-26,-4);q.bezierCurveTo(-28,-28,-14,-50,0,-84);q.closePath();q.fillStyle=col;q.filter='blur(3px)';q.fill();q.restore()};
 drop(1,'rgba(255,80,0,0.85)');drop(0.72,'rgba(255,160,30,0.95)');drop(0.45,'rgba(255,235,150,1)');drop(0.22,'rgba(255,255,240,1)');
 const ftex=new T.CanvasTexture(fc);
 const FS=new T.Sprite(new T.SpriteMaterial({map:ftex,transparent:true,depthWrite:false,toneMapped:false}));FS.renderOrder=40;FS.visible=false;sc.add(FS);
 const FH=mk(0xff8a20,39);const fl=new T.PointLight(0xff9040,0,1.5,1.6);sc.add(fl);
 window.FLAME=(i,k)=>{FS.visible=FH.visible=false;fl.intensity=0;if(!(k>0.01))return;const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const wp=n=>m.BB[n].getWorldPosition(new T.Vector3());
  const p=wp('hand_r').lerp(wp('middle_01_r'),0.5).add(new T.Vector3(0,0.065,0));const tt=window.__T||0;const w=1+0.1*Math.sin(tt*23),h=1+0.15*Math.sin(tt*17+1);
  FS.visible=FH.visible=true;FS.position.copy(p);FS.scale.set(0.06*k*w,0.12*k*h,1);FS.material.rotation=0.08*Math.sin(tt*13);FH.position.copy(p);FH.scale.setScalar(0.25*k);FH.material.opacity=0.35*k;
  fl.position.copy(p);fl.intensity=1.8*k};
})();
