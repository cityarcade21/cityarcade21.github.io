// 1화(불길) 장면 도구 (2026-12-12 촬영4). mk_ep1.py가 helpers에 붙인다
// PLACE([[x,z,도],..]) 세 사람 세우기, FIRE(i,t) 손바닥 불길·벽에 부딪혀 흩어짐·연기(t: 불 시작부터 초, null이면 끔), GLINT(i,k) 티아라 반짝임, CAMUP([x,y,z]) 카메라 위쪽, SHOWBULB(on)
window.PLACE=(P)=>{__S.MS.forEach((m,i)=>{const [x,z,d]=P[i];m.g2.position.x=x;m.g2.position.z=z;m.g2.rotation.y=d*__S.D2R;m.g2.updateWorldMatrix(true,true)})};
window.CAMUP=(u)=>{__S.cam.up.set(...(u||[0,1,0]))};
window.SHOWBULB=(on)=>{__S.sc.traverse(o=>{if(o.isMesh&&!o.isSkinnedMesh&&o.parent===__S.sc&&Math.abs(o.position.x)<1e-4&&Math.abs(o.position.z)<1e-4&&o.position.y>2)o.visible=!!on})};
(()=>{if(window.__FX)return;window.__FX=1;const {T,sc}=__S;
 const rt=(draw)=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');draw(g);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t};
 const soft=rt(g=>{const gr=g.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.35,'rgba(255,255,255,0.6)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)});
 const puff=rt(g=>{let s=5;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let k=0;k<14;k++){const x=40+r()*48,y=40+r()*48,R=18+r()*26;const gr=g.createRadialGradient(x,y,0,x,y,R);gr.addColorStop(0,'rgba(255,255,255,0.35)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)}});
 const star=rt(g=>{const gr=g.createRadialGradient(64,64,0,64,64,20);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128);g.globalCompositeOperation='lighter';
  for(const [w,h] of [[128,5],[5,128]]){const l=g.createLinearGradient(64-w/2,64-h/2,64+w/2,64+h/2);l.addColorStop(0,'rgba(255,255,255,0)');l.addColorStop(0.5,'rgba(255,255,255,1)');l.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=l;g.fillRect(64-w/2,64-h/2,w,h)}});
 const N=340,NS=60;const F=[],S=[];
 for(let k=0;k<N;k++){const m=new T.SpriteMaterial({map:soft,blending:T.AdditiveBlending,depthWrite:false,transparent:true});const s=new T.Sprite(m);s.visible=false;s.renderOrder=20;sc.add(s);F.push(s)}
 for(let k=0;k<NS;k++){const m=new T.SpriteMaterial({map:puff,color:0x3c3a38,depthWrite:false,transparent:true});const s=new T.Sprite(m);s.visible=false;s.renderOrder=19;sc.add(s);S.push(s)}
 const glow=[0,1].map(()=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:0xffb050,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.visible=false;s.renderOrder=21;sc.add(s);return s});
 const gl=new T.Sprite(new T.SpriteMaterial({map:star,color:0xfff4d8,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));gl.visible=false;gl.renderOrder=22;sc.add(gl);
 const bg=new T.Sprite(new T.SpriteMaterial({map:soft,color:0xffe0a0,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));bg.renderOrder=23;bg.position.set(0,2.27,0);bg.scale.setScalar(0.32);sc.add(bg);window.BULBGLOW=(k,on)=>{bg.visible=!!(on&&k>0.5);bg.material.opacity=0.8};
 const L1=new T.PointLight(0xff8a30,0,5,1.6),L2=new T.PointLight(0xff7020,0,6,1.4);sc.add(L1,L2);
 const hsh=(k,j)=>{const x=Math.sin(k*127.1+j*311.7)*43758.5453;return x-Math.floor(x)};
 const col=new T.Color();
 window.FIRE=(i,t)=>{for(const s of F)s.visible=false;for(const s of S)s.visible=false;glow.forEach(s=>s.visible=false);L1.intensity=0;L2.intensity=0;if(t==null)return;
  const m=__S.MS[i];const {BB}=m;m.g2.updateWorldMatrix(true,true);
  const wp=n=>BB[n].getWorldPosition(new T.Vector3());
  const palm=[wp('hand_l').lerp(wp('middle_01_l'),0.6),wp('hand_r').lerp(wp('middle_01_r'),0.6)];if(window.FIREHAND){const q=palm[window.FIREHAND=='l'?0:1];palm[0]=q.clone();palm[1]=q.clone()}
  const WZ=window.WALLZ??-2.27,E0=0.0,E1=window.FIREEND??2.3;const dir=new T.Vector3(...(window.FIREDIR||[0,0.02,-1])).normalize();
  const on=t>=E0&&t<E1+0.15;const fl=0.75+0.25*Math.sin(t*37)*Math.sin(t*23+1);
  if(on){const a=Math.min(1,t/0.12)*(t>E1?Math.max(0,1-(t-E1)/0.15):1);palm.forEach((p,j)=>{glow[j].visible=true;glow[j].position.copy(p).add(dir.clone().multiplyScalar(0.05));glow[j].scale.setScalar(0.2*fl*a+0.04);glow[j].material.opacity=0.7*a});
   L1.position.copy(palm[0]).lerp(palm[1],0.5).add(dir.clone().multiplyScalar(0.25));L1.intensity=2.6*fl*a}
  let hitN=0;const hc=new T.Vector3();
  for(let k=0;k<N;k++){const b=E0+k/N*(E1-E0),age=t-b;if(age<0)continue;const j=k%2,st=palm[j];
   const sp=3.2+hsh(k,1)*0.8;const v=dir.clone().multiplyScalar(sp).add(new T.Vector3((hsh(k,2)-0.5)*0.3,(hsh(k,3)-0.5)*0.22,0)).add(new T.Vector3(j?-0.08:0.08,0,0));
   const th=(st.z-WZ)/(-v.z);const life=th+0.35+hsh(k,4)*0.3;if(age>life)continue;const s=F[k];s.visible=true;let sz,fr;
   if(age<th){s.position.copy(st).add(v.clone().multiplyScalar(age));s.position.y+=0.18*age*age;sz=0.05+0.2*age/th;fr=0.1+0.45*age/th}
   else{const hp=st.clone().add(v.clone().multiplyScalar(th));hp.y+=0.18*th*th;hp.z=WZ+0.04;const u=age-th,an=hsh(k,5)*6.283;const rv=1.5+hsh(k,6)*1.2;
    s.position.set(hp.x+Math.cos(an)*rv*u*(1-0.6*u),hp.y+Math.sin(an)*rv*u*0.8*(1-0.6*u)+0.35*u*u,WZ+0.06+0.25*u);sz=0.1+0.22*u;fr=0.35+0.6*u/(life-th);hitN++;hc.add(hp)}
   const f=Math.min(1,fr);col.setRGB(1,Math.max(0.08,0.62-f*0.62),Math.max(0,0.18-f*0.6));s.material.color.copy(col);
   s.material.opacity=Math.min(1,age/0.04)*Math.max(0,1-Math.max(0,age-(life-0.2))/0.2)*(age<th?0.2:0.32)*fl;s.scale.setScalar(sz)}
  if(hitN){hc.multiplyScalar(1/hitN);L2.position.set(hc.x,hc.y,WZ+0.45);L2.intensity=3.2*fl*Math.min(1,hitN/40)}
  const C=window.SMOKEC??new T.Vector3(0,1.5,WZ+0.05);const SE=E1+0.2,SC=window.SMOKEEND??(E1+1.6);
  for(let k=0;k<NS;k++){const b=0.9+k/NS*(E1-0.6),age=t-b;if(age<0)continue;const s=S[k];
   const an=hsh(k,7)*6.283,r0=hsh(k,8)*0.35;const gf=t<SE?1:Math.max(0,1-(t-SE)/(SC-SE));if(gf<=0)continue;s.visible=true;
   s.position.set(C.x+Math.cos(an)*(r0+0.25*age),C.y+Math.sin(an)*(r0+0.18*age)*0.8+0.12*age,C.z+0.1+0.22*age);
   s.scale.setScalar(0.22+0.22*age);s.material.opacity=Math.min(1,age/0.3)*0.22*gf;s.material.rotation=hsh(k,9)*6}
 };
 window.GLINT=(i,k)=>{gl.visible=k>0.01;if(!gl.visible)return;const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const h=m.BB.head;
  const p=h.localToWorld(new T.Vector3(...(window.GLP||[0,1.25,0.55])));gl.position.copy(p);gl.scale.setScalar(0.14*k);gl.material.opacity=k;gl.material.rotation=k*0.6};
})();
