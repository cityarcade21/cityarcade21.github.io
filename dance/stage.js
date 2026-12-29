/* 춤 무대 효과(2026-12-30 댄스게임13, 사용자 "네 가지 전부 적용": 네온 간판·조명봉 / 빛줄기+안개 / 바닥 반사. 치마 흔들림은 따로)
   StageFX.init(장면, 바닥 높이, 무대 상자, 바닥 앞 모서리) 한 번 → 매 프레임 StageFX.render(R,S,cam,시간,박자,켤지,숨길 것들)
   바닥 반사: 장면 전체를 바닥 기준으로 뒤집어 먼저 그리고, 깊이만 지운 뒤 반투명 바닥을 덮어 그림(관객·무대 상자는 빼고 그림).
   인물을 한 번 더 그리므로, 춤 화면이 느리면(평균 30ms 넘게 1.5초) 반사만 저절로 끔.
   시험: ?fx=0 전부 끔, ?fx=1 느려도 반사를 끄지 않음, ?refl=0 반사만 끔 */
window.StageFX=(()=>{const T=THREE,Q=new URLSearchParams(location.search),OFF=Q.get('fx')==='0',FORCE=Q.get('fx')==='1';
let g=null,sign=null,sy=0,fk='',beams=[],fogs=[],top=null,box=null,glow=[],G=0,refl=Q.get('refl')!=='0',slow=0,n=0;
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t};
const mat=(map,o,add,color)=>new T.MeshBasicMaterial({map,color:color||0xffffff,transparent:true,opacity:o,depthWrite:false,side:T.DoubleSide,blending:add?T.AdditiveBlending:T.NormalBlending,toneMapped:false});
const put=(w,h,m,x,y,z,ord)=>{const o=new T.Mesh(new T.PlaneGeometry(w,h),m);o.position.set(x,y,z);o.renderOrder=ord;g.add(o);return o};
function signTex(){return tex(1024,256,(c,w,h)=>{c.font='150px Bungee,"Arial Black",Arial,sans-serif';c.textAlign='center';c.textBaseline='middle';
  for(const [b,col] of [[60,'#ff2fa0'],[28,'#ff3fa8'],[10,'#ff8fd0']]){c.shadowBlur=b;c.shadowColor=col;c.fillStyle=col;c.fillText('HIP',w*.19,h/2,w*.3);c.fillText('CLUB',w*.79,h/2,w*.36)}
  c.shadowBlur=6;c.shadowColor='#fff';c.fillStyle='#fff';c.fillText('HIP',w*.19,h/2,w*.3);c.fillText('CLUB',w*.79,h/2,w*.36)})}
function init(S,G0,stg,sw){if(OFF)return;G=G0;box=stg;g=new T.Group();g.visible=false;S.add(g);
  /* ① 네온 간판·조명봉 */
  const st=signTex();sign=put(12.6,1.95,mat(st,1),0,G0+16.9,-9.4,-30)/* 낱말을 양옆으로 벌림: 가운데는 인물 머리와 위쪽 글자 자리 */;glow.push(sign.material);
  /* 글꼴이 늦게 오면 간판을 다시 그림 */
  if(document.fonts&&document.fonts.load)document.fonts.load('150px Bungee').then(()=>{const t=signTex();sign.material.map=t;fl.material.map=t}).catch(()=>{});
  const tube=tex(64,256,(c,w,h)=>{const r=c.createLinearGradient(0,0,w,0);r.addColorStop(0,'#fff0');r.addColorStop(.38,'#ffffff30');r.addColorStop(.46,'#fff');r.addColorStop(.54,'#fff');r.addColorStop(.62,'#ffffff30');r.addColorStop(1,'#fff0');c.fillStyle=r;c.fillRect(0,0,w,h);
    c.globalCompositeOperation='destination-in';const v=c.createLinearGradient(0,0,0,h);v.addColorStop(0,'#fff0');v.addColorStop(.05,'#fff');v.addColorStop(.95,'#fff');v.addColorStop(1,'#fff0');c.fillStyle=v;c.fillRect(0,0,w,h)});
  for(const [i,col] of [[-1,0x3fd8ff],[1,0xff3fa8]]){const m=mat(tube,1,false,col);glow.push(m);const o=put(2.2,15,m,i*sw,G0+8,-9.2,-29);o.userData.side=i}
  /* ② 빛줄기(위가 좁고 아래가 넓은 부채꼴)와 안개 */
  const bt=tex(256,512,(c,w,h)=>{const d=c.createImageData(w,h);for(let y=0;y<h;y++){const hw=(.05+.43*y/h)*w,f=(1-y/h)**1.15;for(let x=0;x<w;x++){const u=Math.abs(x-w/2)/hw,a=u<1?(1-u*u)**1.6*f:0,k=4*(y*w+x);d.data[k]=d.data[k+1]=d.data[k+2]=255;d.data[k+3]=a*255}}c.putImageData(d,0,0)});
  for(const [x,z,a,col] of [[-5,-7,.24,0x9fe4ff],[0,-8,0,0xffd0f0],[5,-7,-.24,0xff9fd8]]){const p=new T.Group();p.position.set(x,G0+26,z);g.add(p);const o=new T.Mesh(new T.PlaneGeometry(9,27),mat(bt,.42,true,col));o.position.y=-13.5;o.renderOrder=-20;p.add(o);p.userData={a,o};beams.push(p)}
  const ft=tex(128,128,(c,w)=>{const r=c.createRadialGradient(w/2,w/2,0,w/2,w/2,w/2);r.addColorStop(0,'#ffffff');r.addColorStop(.5,'#ffffff55');r.addColorStop(1,'#fff0');c.fillStyle=r;c.fillRect(0,0,w,w)});
  for(let i=0;i<5;i++){const o=put(13,4.2,mat(ft,.16,false,i%2?0xffc8ee:0xc8d8ff),0,G0+1.5,-8+i*.9,-10+i);o.userData={i};fogs.push(o)}
  /* ④ 바닥: 간판 빛이 뒤집혀 비친 자국 */
  const fl=put(10,5,mat(st,.3),0,G0+.03,3.6,-5);fl.rotation.x=-Math.PI/2;fl.scale.y=-1;glow.push(fl.material);fl.material.userData.k=.3;
  const m0=stg.material;top=m0.clone();top.color.set(0x12061f);top.transparent=true;top.opacity=.7;box.userData.m0=m0;box.userData.m1=[m0,m0,top,m0,m0,m0]}
function fit(cam){/* 조명봉은 화면 폭 안쪽에 들어오게 */const d=cam.position.z+9.2,hw=d*Math.tan(cam.fov*Math.PI/360)*cam.aspect;for(const o of g.children)if(o.userData.side)o.position.x=o.userData.side*Math.min(13,hw*.88);
  /* 간판은 위쪽 곡 제목(#song) 아래로: 글자 윗선이 제목 밑선보다 8px 넘게 아래에 오게 내림. 화면 크기나 제목 밑선이 바뀔 때만 다시 셈 */
  const e=document.getElementById('song'),b=e?e.getBoundingClientRect().bottom:0,k=innerWidth+'x'+innerHeight+':'+Math.round(b);if(k===fk)return;fk=k;
  sy=G+16.9;if(b>0){const v=new T.Vector3(),top=y=>{v.set(0,y+.62,-9.4).project(cam);return(1-v.y)/2*innerHeight};cam.updateMatrixWorld();while(top(sy)<b+8&&sy>G+9)sy-=.1}
  sign.position.y=sy}
function render(R,S,cam,t,beat,on,hide,dt){if(!g||!on){if(g&&g.visible){g.visible=false;box.material=box.userData.m0}R.render(S,cam);return}
  if(!g.visible){g.visible=true;slow=n=0}
  fit(cam);const p=.5+.5*Math.cos(beat*Math.PI*2);glow.forEach(m=>m.opacity=(m.userData.k||1)*(.82+.18*p));
  beams.forEach((b,i)=>{b.rotation.z=b.userData.a+.13*Math.sin(t*.7+i*2.1);b.userData.o.material.opacity=.34+.12*p});
  fogs.forEach((o,i)=>{o.position.x=5.5*Math.sin(t*.13+i*1.9);o.material.opacity=.13+.04*Math.sin(t*.4+i)});
  if(refl&&!FORCE&&dt>0){n++;slow+=dt;if(slow>1.5){if(slow/n>.03)refl=false;slow=n=0}}
  if(!refl){box.material=box.userData.m0;R.render(S,cam);return}
  const L=hide.concat(box,...fogs).map(o=>[o,o.visible]),ac=R.autoClear;for(const [o] of L)o.visible=false;
  S.scale.y=-1;S.position.y=2*G;R.render(S,cam);S.scale.y=1;S.position.y=0;for(const [o,v] of L)o.visible=v;
  box.material=box.userData.m1;R.autoClear=false;R.clearDepth();R.render(S,cam);R.autoClear=ac}
return{init,render,get refl(){return refl}}})();
