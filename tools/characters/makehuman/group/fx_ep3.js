// 3화 효과 (2026-12-12 촬영5): HANDLE(중심, 그린 비율 0~1, 밝기) 문 오른쪽에 빛나는 작은 동그라미 손잡이. fx_ep2.js 뒤에 HELPX로 붙인다
(()=>{if(window.__FX3)return;window.__FX3=1;const {T,sc}=__S;
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);const N=40,R=0.065;
 const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 const core=[],glow=[];for(let k=0;k<N;k++){core.push(mk(0xfff6dc,27));glow.push(mk(0x8fdcff,26))}
 const pl=new T.PointLight(0x9fe0ff,0,1.5,1.6);sc.add(pl);
 window.HANDLE=(cen,prog,gl)=>{const n=Math.floor(prog*N+1e-6);pl.intensity=0;
  for(let k=0;k<N;k++){const v=k<n&&prog>0;core[k].visible=glow[k].visible=v;if(!v)continue;const a=2*Math.PI*k/N;
   const p=[cen[0]+R*Math.cos(a),cen[1]+R*Math.sin(a),cen[2]+0.006];core[k].position.set(...p);glow[k].position.set(p[0],p[1],p[2]-0.002);
   core[k].scale.setScalar(0.014);glow[k].scale.setScalar(0.03*(1+gl*0.8));core[k].material.opacity=0.9;glow[k].material.opacity=0.35*(0.6+0.4*gl)}
  if(prog>0){pl.position.set(cen[0],cen[1],cen[2]+0.25);pl.intensity=0.5+1.2*gl}};
})();
// 새 3화 "틈" 효과 (2026-12-12 촬영6): HBAR(중심, 각도, 세기) 손잡이 가로 막대(돌아감), EMBER(i, u, 목표) 세리나 오른손 → 목표 작은 불씨(u 0~1, 1 넘으면 터짐),
// GAP(폭, 밝기) 문 오른쪽 틈(어두운 안쪽 + 문짝 가장자리 빛 + 바닥으로 쏟아지는 푸른 빛), EYES(세기, 감김 0~1) 틈 안 두 점
(()=>{if(window.__FX3B)return;window.__FX3B=1;const {T,sc}=__S;
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);
 const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 // 손잡이 막대
 const bar=[];for(let k=0;k<12;k++)bar.push(mk(0xfff6dc,28));
 window.HBAR=(cen,ang,k)=>{bar.forEach((s,j)=>{s.visible=k>0.01;if(!s.visible)return;const r=(j/11-0.5)*0.12;s.position.set(cen[0]+r*Math.cos(ang),cen[1]+r*Math.sin(ang),cen[2]+0.008);s.scale.setScalar(0.016);s.material.opacity=0.9*k})};
 // 불씨
 const em=mk(0xffb050,29),emh=mk(0xff6a10,28),et=[];for(let k=0;k<8;k++)et.push(mk(0xff8a30,27));const burst=[];for(let k=0;k<14;k++)burst.push(mk(0xffc070,29));
 const el=new T.PointLight(0xff9040,0,2.5,1.6);sc.add(el);
 window.EMBER=(i,u,tgt)=>{em.visible=emh.visible=false;et.forEach(s=>s.visible=false);burst.forEach(s=>s.visible=false);el.intensity=0;if(u==null||u<0)return;
  const m=__S.MS[i];const {BB}=m;m.g2.updateWorldMatrix(true,true);const wp=n=>BB[n].getWorldPosition(new T.Vector3());
  const palm=wp('hand_r').lerp(wp('middle_01_r'),0.6);const Q=new T.Vector3(...tgt);
  const at=x=>palm.clone().lerp(Q,x).add(new T.Vector3(0,0.06*Math.sin(Math.PI*x),0));
  if(u<1){const p=at(u);em.visible=emh.visible=true;em.position.copy(p);emh.position.copy(p);em.scale.setScalar(0.03);emh.scale.setScalar(0.09);em.material.opacity=1;emh.material.opacity=0.8;
   et.forEach((s,j)=>{const x=u-0.035*(j+1);if(x<0)return;s.visible=true;s.position.copy(at(x));s.scale.setScalar(0.05*(1-j/8)+0.01);s.material.opacity=0.5*(1-j/8)});el.position.copy(p);el.intensity=1.4}
  else{const a=Math.max(0,1-(u-1)/0.6);if(a<=0)return;burst.forEach((s,j)=>{const an=j/14*Math.PI*2;const r=0.02+0.09*(u-1)/0.6;s.visible=true;s.position.set(Q.x+r*Math.cos(an),Q.y+r*Math.sin(an),Q.z+0.02);s.scale.setScalar(0.03*a+0.005);s.material.opacity=a});
   em.visible=true;em.position.copy(Q);em.scale.setScalar(0.18*a);em.material.opacity=a;el.position.set(Q.x,Q.y,Q.z+0.2);el.intensity=2.2*a}};
 // 문틈
 const WZ=-2.262,X1=0.45,Y0=0.02,Y1=1.98;
 const dark=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({color:0x0b1a33,depthWrite:false,transparent:true,opacity:1}));dark.renderOrder=24;dark.visible=false;sc.add(dark);
 const deep=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:soft,color:0x2a5fa0,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));deep.renderOrder=25;deep.visible=false;sc.add(deep);
 const edge=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({color:0xcff2ff,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));edge.renderOrder=27;edge.visible=false;sc.add(edge);
 const fc=document.createElement('canvas');fc.width=64;fc.height=256;const fg=fc.getContext('2d');const lg=fg.createLinearGradient(0,0,0,256);lg.addColorStop(0,'rgba(255,255,255,0.95)');lg.addColorStop(1,'rgba(255,255,255,0)');fg.fillStyle=lg;fg.fillRect(0,0,64,256);
 const sg=fg.createLinearGradient(0,0,64,0);sg.addColorStop(0,'rgba(0,0,0,1)');sg.addColorStop(0.25,'rgba(0,0,0,0)');sg.addColorStop(0.75,'rgba(0,0,0,0)');sg.addColorStop(1,'rgba(0,0,0,1)');fg.globalCompositeOperation='destination-out';fg.fillStyle=sg;fg.fillRect(0,0,64,256);
 const spill=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:new T.CanvasTexture(fc),color:0x7fc4ff,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));spill.rotation.x=-Math.PI/2;spill.renderOrder=22;spill.visible=false;sc.add(spill);
 const gl=new T.PointLight(0x7fc0ff,0,5,1.3);sc.add(gl);
 window.GAP=(w,b)=>{dark.visible=deep.visible=edge.visible=spill.visible=w>0.002;gl.intensity=0;if(!dark.visible)return;const xm=X1-w/2;
  dark.position.set(xm,(Y0+Y1)/2,WZ+0.004);dark.scale.set(w,Y1-Y0,1);
  deep.position.set(xm,(Y0+Y1)/2,WZ+0.005);deep.scale.set(w*0.9,(Y1-Y0)*0.95,1);deep.material.opacity=0.55*b;
  edge.position.set(X1-w,(Y0+Y1)/2,WZ+0.007);edge.scale.set(0.012,Y1-Y0,1);edge.material.opacity=0.6+0.4*b;
  const L=0.6+5*w;spill.position.set(xm,0.006,WZ+L/2);spill.scale.set(w*1.6+0.08,L,1);spill.material.opacity=Math.min(1,0.25+2.2*w)*b;
  gl.position.set(xm,0.9,WZ+0.35);gl.intensity=Math.min(2.2,0.6+9*w)*b};   // 활짝 열려도 얼굴이 하얗게 날지 않게
 const eye=[mk(0xffd27a,29),mk(0xffd27a,29)],eyeh=[mk(0xff9a3a,28),mk(0xff9a3a,28)];
 window.EYES=(k,cl,p)=>{[...eye,...eyeh].forEach(s=>s.visible=false);if(!(k>0.01))return;const op=1-(cl||0);
  [-1,1].forEach((sd,j)=>{const x=p[0]+sd*0.03*(window.EYESC??1)**0.5,y=p[1];eye[j].visible=eyeh[j].visible=true;eye[j].position.set(x,y,WZ+0.01);eyeh[j].position.set(x,y,WZ+0.009);
   const ES=window.EYESC??1;eye[j].scale.set(0.022*ES,0.022*ES*Math.max(0.08,op),1);eyeh[j].scale.setScalar(0.06*ES);eye[j].material.opacity=k;eyeh[j].material.opacity=0.45*k*Math.max(0.2,op)})};
})();
// SEAM(세기) 닫힌 문 오른쪽 틈새·문 아래로 새어 나오는 픽시 빛(안에 갇힌 픽시가 두드릴 때 깜빡) (2026-12-12 촬영6)
(()=>{if(window.__FX3C)return;window.__FX3C=1;const {T,sc}=__S;
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);const WZ=-2.262,X0=-0.45,X1=0.45;
 const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 const R=[],B=[];for(let k=0;k<26;k++)R.push(mk(0xbfeeff,28));for(let k=0;k<16;k++)B.push(mk(0xbfeeff,28));const F=[];for(let k=0;k<5;k++)F.push(mk(0x8fd4ff,22));
 const pl=new T.PointLight(0x9fe0ff,0,3,1.5);pl.position.set(0.35,0.6,WZ+0.4);sc.add(pl);
 window.SEAM=(k)=>{R.concat(B,F).forEach(s=>s.visible=false);pl.intensity=0;if(!(k>0.01))return;
  R.forEach((s,j)=>{const y=0.05+j*0.075;const f=Math.exp(-(((y-1.2)/0.6)**2));s.visible=true;s.position.set(X1-0.004,y,WZ+0.01);s.scale.set(0.12,0.18,1);s.material.opacity=Math.min(1,k*(0.35+0.9*f))});
  B.forEach((s,j)=>{const x=X0+0.05+j*0.055;s.visible=true;s.position.set(x,0.03,WZ+0.02);s.scale.set(0.2,0.09,1);s.material.opacity=Math.min(1,k*0.9)});F.forEach((s,j)=>{s.visible=true;s.position.set(X0+0.15+j*0.2,0.012,WZ+0.18);s.scale.set(0.45,0.3,1);s.material.opacity=0.45*k});
  pl.intensity=4*k};
})();
