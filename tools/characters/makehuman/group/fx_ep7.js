// 7화 "남는 것" 효과 (2026-12-12 촬영8). fx_ep2~6.js 뒤에 HELPX로 붙인다
// TIARA(i, k, [x,z], 방향(도), 띄움(m), 빛) 인물 i의 'tiara' 메시를 머리에서 떼어 바닥 [x,z]로 옮김. k 0이면 머리 자리(+띄움), 1이면 바닥에 세워 둠. k<0이면 원래대로 머리에
// HOPEN([x,z], 폭, 깊이, 열림 0~1, 아래 빛) 바닥 문 뚜껑이 문 쪽 모서리를 축으로 열리고, 바닥에 구멍 + 아래로 내려가는 계단 + 아래에서 올라오는 빛
(()=>{if(window.__FX7)return;window.__FX7=1;const {T,sc}=__S;
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 // ---- 티아라 ----
 let TI=null;const tg=mk(0xffe6a0,31);tg.material.depthTest=false;const tl=new T.PointLight(0xffd890,0,2.2,1.6);sc.add(tl);
 // 바인드 자세(모델이 처음 서 있던 자세)의 꼭짓점을 그대로 씀: 위 = +y, 앞 = +z. 머리에 있을 때 변환 = 머리 뼈 × 뼈역 × 바인드
 const prep=(i)=>{const m=__S.MS[i];const me=m.g2.children.find(o=>o.name=='tiara');if(!me)return null;const hb=m.BB.head;const bi=me.skeleton.bones.indexOf(hb);
  const P=me.geometry.attributes.position,n=P.count,ctr=new T.Vector3();let mn=1e9;for(let j=0;j<n;j++){ctr.x+=P.getX(j);ctr.y+=P.getY(j);ctr.z+=P.getZ(j);mn=Math.min(mn,P.getY(j))}ctr.multiplyScalar(1/n);
  const geo=new T.BufferGeometry();geo.setAttribute('position',P);if(me.geometry.index)geo.setIndex(me.geometry.index);if(me.geometry.attributes.uv)geo.setAttribute('uv',me.geometry.attributes.uv);if(me.geometry.attributes.normal)geo.setAttribute('normal',me.geometry.attributes.normal);else geo.computeVertexNormals();
  const mat=me.material.clone();if('skinning' in mat)mat.skinning=false;if('morphTargets' in mat)mat.morphTargets=false;const st=new T.Mesh(geo,mat);st.castShadow=true;st.matrixAutoUpdate=false;st.visible=false;sc.add(st);
  return {me,st,ctr,mn,hb,bi}};
 window.TIARA=(i,k,xz,yaw,lift,glow)=>{tg.visible=false;tl.intensity=0;if(k<0){if(TI){TI.me.visible=true;TI.st.visible=false}return}
  if(!TI)TI=prep(i);if(!TI)return;TI.me.visible=false;TI.st.visible=true;const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const me=TI.me;
  const M0=TI.hb.matrixWorld.clone().multiply(me.skeleton.boneInverses[TI.bi]).multiply(me.bindMatrix);   // 'attached' 묶음: 메시 × 바인드역은 서로 지워짐
  const hp=new T.Vector3(),hq=new T.Quaternion(),hs=new T.Vector3();M0.decompose(hp,hq,hs);
  const g2q=new T.Quaternion(),g2s=new T.Vector3(),g2p=new T.Vector3();m.g2.matrixWorld.decompose(g2p,g2q,g2s);const s=g2s.x;
  const tq=new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),yaw*Math.PI/180);
  const cw=TI.ctr.clone().multiplyScalar(s).applyQuaternion(tq);const tp=new T.Vector3(xz[0]-cw.x,-TI.mn*s+0.004,xz[1]-cw.z);
  const q=hq.clone().slerp(tq,k),p=hp.clone().lerp(tp,k);p.y+=lift;TI.st.matrix.compose(p,q,hs.clone().lerp(new T.Vector3(s,s,s),k));TI.st.matrixWorldNeedsUpdate=true;
  const cc=TI.ctr.clone().applyMatrix4(TI.st.matrix);window.__TIP=cc.toArray();
  if(glow>0.01){tg.visible=true;tg.position.copy(cc);tg.scale.setScalar(0.35*glow);tg.material.opacity=0.55*glow;tl.position.copy(cc).add(new T.Vector3(0,0.12,0));tl.intensity=0.45*glow}};
 // ---- 바닥 문 열기 ----
 let H=null;
 const build=(cen,w,d)=>{const fl=__S.floor;const x0=cen[0]-w/2,x1=cen[0]+w/2,z0=cen[1]-d/2,z1=cen[1]+d/2;
  const sh=new T.Shape();sh.moveTo(-20,-20);sh.lineTo(20,-20);sh.lineTo(20,20);sh.lineTo(-20,20);sh.lineTo(-20,-20);
  const ho=new T.Path();ho.moveTo(x0,-z1);ho.lineTo(x0,-z0);ho.lineTo(x1,-z0);ho.lineTo(x1,-z1);ho.lineTo(x0,-z1);sh.holes.push(ho);
  const geo=new T.ShapeGeometry(sh);const pa=geo.attributes.position,uv=new Float32Array(pa.count*2);for(let j=0;j<pa.count;j++){uv[j*2]=(pa.getX(j)+20)/40;uv[j*2+1]=(pa.getY(j)+20)/40}geo.setAttribute('uv',new T.BufferAttribute(uv,2));
  const old=fl.geometry;const D=600;
  const wm=new T.MeshStandardMaterial({color:0x2e2d2b,roughness:0.95,side:T.BackSide});const pit=new T.Mesh(new T.BoxGeometry(w,1.8,d),wm);pit.position.set(cen[0],-0.9,cen[1]);pit.receiveShadow=true;sc.add(pit);
  const sm=new T.MeshStandardMaterial({color:0x66655f,roughness:0.9});const steps=[];
  for(let j=0;j<5;j++){const top=-0.17*(j+1),zz=z1-0.12*j-0.06;const b=new T.Mesh(new T.BoxGeometry(w*0.96,1.8+top,0.12),sm);b.position.set(cen[0],(top-1.8)/2,zz);b.receiveShadow=b.castShadow=true;sc.add(b);steps.push(b)}
  const lidM=new T.MeshStandardMaterial({color:0x55534e,roughness:0.9});const pv=new T.Group();pv.position.set(cen[0],0,z0);sc.add(pv);
  const lid=new T.Mesh(new T.BoxGeometry(w,0.03,d),lidM);lid.position.set(0,0.015,d/2);lid.castShadow=lid.receiveShadow=true;pv.add(lid);
  const ul=new T.PointLight(0xd8f0ff,0,4,1.4);ul.position.set(cen[0],-1.4,cen[1]);sc.add(ul);
  const gl=mk(0xcfeeff,22);gl.position.set(cen[0],0.05,cen[1]);
  const fc=document.createElement('canvas');fc.width=8;fc.height=128;const q=fc.getContext('2d');const lg=q.createLinearGradient(0,0,0,128);lg.addColorStop(0,'rgba(255,255,255,0)');lg.addColorStop(1,'rgba(255,255,255,1)');q.fillStyle=lg;q.fillRect(0,0,8,128);
  const shm=new T.MeshBasicMaterial({map:new T.CanvasTexture(fc),color:0xcfeeff,blending:T.AdditiveBlending,transparent:true,depthWrite:false,side:T.DoubleSide});
  const shaft=[0,1].map(r=>{const p=new T.Mesh(new T.PlaneGeometry(w*0.9,1.6),shm);p.position.set(cen[0],0.8,cen[1]);p.rotation.y=r*Math.PI/2;p.renderOrder=22;sc.add(p);return p});
  const bot=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshBasicMaterial({color:0xe8f8ff}));bot.rotation.x=-Math.PI/2;bot.position.set(cen[0],-1.75,cen[1]);sc.add(bot);
  H={fl,old,geo,parts:[pit,...steps,bot],pv,ul,gl,shaft,shm,bot}};
 window.HOPEN=(cen,w,d,k,glow)=>{if(!(k>0)){if(H){H.fl.geometry=H.old;H.parts.forEach(o=>o.visible=false);H.pv.visible=false;H.ul.intensity=0;H.gl.visible=false;H.shaft.forEach(o=>o.visible=false)}return}
  if(!H)build(cen,w,d);H.fl.geometry=H.geo;H.parts.forEach(o=>o.visible=true);H.pv.visible=true;H.pv.rotation.x=-k*1.95;
  H.ul.intensity=0.35*glow;H.gl.visible=glow>0.01;H.gl.scale.setScalar(0.6+0.3*glow);H.gl.material.opacity=Math.min(0.4,0.1*glow);H.shaft.forEach(o=>o.visible=glow>0.01);H.shm.opacity=Math.min(0.3,0.03*glow);H.bot.material.color.setScalar(Math.min(1,0.15+0.12*glow))};
})();
