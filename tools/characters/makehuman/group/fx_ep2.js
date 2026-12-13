// 2화 효과 (2026-12-12 촬영4): PIXIE(위치, 세기, 꼬리 점들) 작은 빛 픽시, DOOR(그린 비율 0~1, 밝기) 벽에 빛나는 문 윤곽. mk_ep1.py에 HELPX로 붙인다
(()=>{if(window.__FX2)return;window.__FX2=1;const {T,sc}=__S;
 const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');const gr=g.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.25,'rgba(255,255,255,0.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128);
 const soft=new T.CanvasTexture(c);
 const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 const core=mk(0xffffff,26),halo=mk(0x9fe8ff,25),tr=[];for(let k=0;k<16;k++)tr.push(mk(0x8fdcff,24));
 const pl=new T.PointLight(0xa8e6ff,0,3.5,1.6);sc.add(pl);
 window.PIXIE=(p,k,trail)=>{core.visible=halo.visible=k>0.01;tr.forEach(s=>s.visible=false);pl.intensity=0;if(!(k>0.01))return;
  const fl=0.85+0.15*Math.sin(performance.now?0:0);core.position.set(...p);halo.position.set(...p);core.scale.setScalar(0.035*k);halo.scale.setScalar(0.16*k);core.material.opacity=1;halo.material.opacity=0.75*k;
  pl.position.set(...p);pl.intensity=0.9*k*(window.PIXL??1);
  (trail||[]).forEach((q,j)=>{if(j>=tr.length)return;const s=tr[j];s.visible=true;s.position.set(...q);const f=1-j/tr.length;s.scale.setScalar(0.05*f*k+0.008);s.material.opacity=0.55*f*k})};
 // 문 윤곽: 왼쪽 아래 → 위 → 오른쪽 → 아래
 const WZ=-2.262,X0=-0.45,X1=0.45,Y0=0.02,Y1=1.98;const SEG=[[[X0,Y0],[X0,Y1]],[[X0,Y1],[X1,Y1]],[[X1,Y1],[X1,Y0]]];
 const segL=SEG.map(([a,b])=>Math.hypot(b[0]-a[0],b[1]-a[1]));const TOT=segL.reduce((a,b)=>a+b,0);
 const mkLine=(w,col,op,ord)=>SEG.map(()=>{const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:w>0.05?soft:null,color:col,blending:T.AdditiveBlending,transparent:true,opacity:op,depthWrite:false}));m.renderOrder=ord;m.visible=false;sc.add(m);m.userData.w=w;return m});
 const CORE=mkLine(0.018,0xfff6dc,1,27),GLOW=mkLine(0.16,0x8fdcff,0.45,26);
 const wl=new T.PointLight(0x9fe0ff,0,4,1.4);wl.position.set(0,1.0,WZ+0.5);sc.add(wl);
 window.DOOR=(prog,glow)=>{let left=prog*TOT;wl.intensity=0;
  [CORE,GLOW].forEach((set,si)=>set.forEach((m,j)=>{const L=Math.max(0,Math.min(segL[j],left-segL.slice(0,j).reduce((a,b)=>a+b,0)));m.visible=L>0.001&&prog>0;if(!m.visible)return;
   const [a,b]=SEG[j];const dx=(b[0]-a[0])/segL[j],dy=(b[1]-a[1])/segL[j];const w=m.userData.w*(si?(1+glow*2.2):1);
   m.position.set(a[0]+dx*L/2,a[1]+dy*L/2,WZ+(si?0.003:0.006));m.scale.set(Math.abs(dx)>0.5?L+w*0.6:w,Math.abs(dy)>0.5?L+w*0.6:w,1);m.material.opacity=(si?0.45:1)*(0.6+0.4*glow)}));
  if(prog>0)wl.intensity=(0.6+2.6*glow)*(window.DOORL??1)};
})();
