window.PDIK0={l:['pelvis',[.17,.12,-.1],[.5,-.3,-1]],r:['pelvis',[-.17,.12,-.1],[-.5,-.3,-1]]};
window.PDIK={l:['thigh_l',[.1,-.1,-.06],[1,-.4,.5]],r:['thigh_r',[-.1,-.1,-.06],[-1,-.4,.5]]};
window.PDA=function(o){if(!window.__pdl){window.__pdl=1;console.log("PDA first",o,!!(window.K&&window.K.wornM))}const K=window.K;if(!K)return;const PP=window.PDPART,RX=PP?new RegExp('^'+PP+'$'):/pants|offpt|shorts/;const MS=K.wornM||[].concat(...Object.entries(K.baseMs||{}).filter(([n])=>RX.test(n)).map(([,v])=>v));const me=MS.find(m=>RX.test(m.userData.part||m.name||''))||(K.wornM?null:MS[0]);if(!me)return;const g=me.geometry,P=g.attributes.position,A=P.array;
 if(!me.userData.pd){const B=Float32Array.from(A);let cy=1e9;for(let i=0;i<B.length;i+=3)if(Math.abs(B[i])<.08)cy=Math.min(cy,B[i+1]);let ymn=1e9;for(let i=1;i<B.length;i+=3)ymn=Math.min(ymn,B[i]);const Yd=Math.max(cy-.35,ymn+.12),L={};
  for(const s of [-1,1]){let n=0,sx=0,sz=0;for(let i=0;i<B.length;i+=3)if(Math.abs(B[i+1]-Yd)<.2&&Math.sign(B[i])==s){sx+=B[i];sz+=B[i+2];n++}const cx=sx/n,cz=sz/n;let r=0;for(let i=0;i<B.length;i+=3)if(Math.abs(B[i+1]-Yd)<.2&&Math.sign(B[i])==s)r=Math.max(r,Math.hypot(B[i]-cx,B[i+2]-cz));L[s]={cx,cz,r}}
  let ym=-1e9;for(let i=1;i<B.length;i+=3)ym=Math.max(ym,B[i]);
  const sm=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t)},T=new Float32Array(B.length),W=new Float32Array(B.length/3);let z0=1e9,z1=-1e9;for(let i=2;i<B.length;i+=3){z0=Math.min(z0,B[i]);z1=Math.max(z1,B[i])}const ZC=(z0+z1)/2;
  for(let i=0;i<B.length;i+=3){const x=B[i],y=B[i+1],z=B[i+2],w=y>Yd?sm(.45,-.2,z-ZC):0;W[i/3]=w;if(!w){T[i]=x;T[i+1]=y;T[i+2]=z;continue}
   const f=Math.min(1,(y-Yd)/(ym-Yd)),y2=Yd+(y-Yd)*.1+.06*Math.sin(Math.PI*f);let xx=x,zz=z;
   if(y2<cy+.15){const s=Math.sign(x)||1,l=L[s],dx=x-l.cx,dz=z-l.cz,d=Math.hypot(dx,dz)||1,R=l.r+.1*(.4+.6*Math.sin(Math.PI*f));xx=l.cx+dx/d*R;zz=l.cz+dz/d*R}T[i]=xx;T[i+1]=y2;T[i+2]=zz}
  const m0=me.material;me.material=Array.isArray(m0)?m0.map(m=>{m=m.clone();m.side=2;return m}):Object.assign(m0.clone(),{side:2});
  let xm=0;for(const s of [-1,1])xm=Math.max(xm,Math.abs(L[s].cx)+L[s].r);me.userData.pd={B,T,W,Yd,ym,xm,o:0}}
 const D=me.userData.pd;if(Math.abs(D.o-o)<.003&&!(o===0&&D.o))return;D.o=o;
 for(let i=0;i<A.length;i+=3){const Wv=D.W[i/3],w=Wv*Math.pow(o,2.2-1.2*Wv);A[i]=D.B[i]+(D.T[i]-D.B[i])*w;A[i+1]=D.B[i+1]+(D.T[i+1]-D.B[i+1])*w;A[i+2]=D.B[i+2]+(D.T[i+2]-D.B[i+2])*w}
 P.needsUpdate=true;g.computeVertexNormals();
 // 내려간 만큼 몸 보이기: 원래 허리선(ym)에서 Yd 쪽으로
 if(K.bodyFull){const yc=D.ym-(D.ym-D.Yd)*o;K.bodyFull(o>.55?D.xm*.85:0,yc+.05,D.ym-.08,window.CHW=='kay'?-1:undefined)}};
