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
