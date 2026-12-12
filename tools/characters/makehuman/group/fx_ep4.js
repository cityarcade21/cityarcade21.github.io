// 4화 "노크" 효과 (2026-12-12 촬영6). fx_ep2.js·fx_ep3.js 뒤에 HELPX로 붙인다
// DOORCOL(색, 섞기 0~1) 문 윤곽 색 바꾸기(불을 먹은 문), AMBER(위치, 세기, 꼬리, [인물,뼈,섞기]) 주황 빛 친구(틈 속 두 눈의 주인), BEAM(인물, 목표, 진행 0~1, 세기) 티아라 → 목표 빛줄기
(()=>{if(window.__FX4)return;window.__FX4=1;const {T,sc}=__S;
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);
 const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 let lines=null;
 window.DOORCOL=(hex,m)=>{if(!lines){lines=[];sc.traverse(o=>{if(o.isMesh&&o.userData&&o.userData.w!==undefined)lines.push(o)});lines.forEach(o=>o.userData.c0=o.material.color.clone())}
  const tc=new T.Color(hex);lines.forEach(o=>o.material.color.copy(o.userData.c0).lerp(tc,m))};
 const core=mk(0xfff0c0,26),halo=mk(0xffa040,25),tr=[];for(let k=0;k<12;k++)tr.push(mk(0xff9a30,24));const pl=new T.PointLight(0xffa850,0,3,1.6);sc.add(pl);
 window.AMBER=(p,k,trail,att)=>{core.visible=halo.visible=k>0.01;tr.forEach(s=>s.visible=false);pl.intensity=0;if(!(k>0.01))return;let q=new T.Vector3(...p);
  if(att){const m=__S.MS[att[0]];m.g2.updateWorldMatrix(true,true);const b=m.BB[att[1]].getWorldPosition(new T.Vector3());const o=new T.Vector3(b.x-m.g2.position.x,0,b.z-m.g2.position.z).normalize();b.add(o.multiplyScalar(0.04)).add(new T.Vector3(0,0.11,0));q.lerp(b,att[2])}
  core.position.copy(q);halo.position.copy(q);const big=(att?1+0.6*att[2]:1)*(att?(window.AMBK||1):1);core.scale.setScalar(0.03*k*big);halo.scale.setScalar(0.14*k*big);halo.material.opacity=0.8*k;pl.position.copy(q);pl.intensity=0.8*k;
  (trail||[]).forEach((t,j)=>{if(j>=tr.length||att)return;const s=tr[j];s.visible=true;s.position.set(...t);const f=1-j/tr.length;s.scale.setScalar(0.045*f*k+0.008);s.material.opacity=0.5*f*k})};
 const bm=[];for(let k=0;k<40;k++)bm.push(mk(0xfff4d0,28));const bh=mk(0xffe0a0,29);
 window.BEAM=(i,tgt,u,k)=>{bm.forEach(s=>s.visible=false);bh.visible=false;if(!(k>0.01))return;const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);
  const a=m.BB.head.localToWorld(new T.Vector3(...(window.GLP||[0,1.25,0.55])));const b=new T.Vector3(...tgt);const n=Math.floor(u*bm.length);
  for(let j=0;j<n;j++){const s=bm[j];s.visible=true;s.position.copy(a).lerp(b,j/(bm.length-1));s.scale.setScalar(0.035);s.material.opacity=0.7*k}
  if(n>0){bh.visible=true;bh.position.copy(a).lerp(b,(n-1)/(bm.length-1));bh.scale.setScalar(0.12);bh.material.opacity=k}};
})();
