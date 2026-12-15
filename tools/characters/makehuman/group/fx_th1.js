// 극장판 갇힘(극장8) 효과: SPARK(i,t) 오른손 검지 끝 작은 불꽃이 피어올랐다가 피식 꺼지고 연기 한 줄기(t: 불꽃 시작부터 초, null이면 끔)
// SITY(i) 몸 높이를 처음 값으로 되돌림(yoga 앉기 뒤 다음 프레임 서기용)
window.SITY=(i)=>{const m=__S.MS[i];m.g2.position.y=m.g2.userData.y0;m.g2.updateWorldMatrix(true,true)};
(()=>{if(window.__FXT)return;window.__FXT=1;const {T,sc}=__S;
 const rt=(draw)=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');draw(g);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t};
 const soft=rt(g=>{const gr=g.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.35,'rgba(255,255,255,0.6)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)});
 const tear=rt(g=>{const gr=g.createRadialGradient(64,84,0,64,84,44);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.5,'rgba(255,255,255,0.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.moveTo(64,6);g.bezierCurveTo(98,60,104,120,64,124);g.bezierCurveTo(24,120,30,60,64,6);g.fill()});
 const puff=rt(g=>{let s=3;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let k=0;k<10;k++){const x=44+r()*40,y=44+r()*40,R=16+r()*22;const gr=g.createRadialGradient(x,y,0,x,y,R);gr.addColorStop(0,'rgba(255,255,255,0.4)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)}});
 const mk=(map,col,add,ro)=>{const s=new T.Sprite(new T.SpriteMaterial({map,color:col,blending:add?T.AdditiveBlending:T.NormalBlending,depthWrite:false,transparent:true}));s.visible=false;s.renderOrder=ro;sc.add(s);return s};
 const core=mk(tear,0xffe7a0,true,24),outer=mk(tear,0xff7a1e,true,23),halo=mk(soft,0xffa040,true,22);
 const EM=[...Array(10)].map(()=>mk(soft,0xffb050,true,25)),SM=[...Array(16)].map(()=>mk(puff,0x8a8784,false,21));
 const PL=new T.PointLight(0xff8a30,0,2.2,1.6);sc.add(PL);
 const hsh=(k,j)=>{const x=Math.sin(k*127.1+j*311.7)*43758.5453;return x-Math.floor(x)};
 window.SPARK=(i,t)=>{[core,outer,halo,...EM,...SM].forEach(s=>s.visible=false);PL.intensity=0;if(t==null||t<0)return;
  const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const BB=m.BB;
  const a=BB['index_03_r'].getWorldPosition(new T.Vector3()),b=BB['index_02_r'].getWorldPosition(new T.Vector3());
  const tip=a.clone().add(a.clone().sub(b).setLength(0.022));
  // 크기: 0~0.25 피어오름, 0.25~0.95 깜빡이며 흔들림, 0.95~1.2 피식 줄어듦
  const fl=0.8+0.2*Math.sin(t*41)*Math.sin(t*29+1);let k=0;
  if(t<0.25)k=t/0.25;else if(t<0.95)k=(0.85+0.15*Math.sin(t*23))*(t>0.6&&t<0.68?0.45:1);else if(t<1.2)k=Math.max(0,1-(t-0.95)/0.25)*0.6;
  if(k>0.01){const h=0.075*k*fl,w=0.045*k;
   core.visible=outer.visible=halo.visible=true;
   core.position.copy(tip).add(new T.Vector3(0,h*0.32,0));core.scale.set(w*0.55,h*0.75,1);core.material.opacity=0.95;
   outer.position.copy(tip).add(new T.Vector3(0.002*Math.sin(t*17),h*0.45,0));outer.scale.set(w,h,1);outer.material.opacity=0.85;
   halo.position.copy(tip).add(new T.Vector3(0,h*0.3,0));halo.scale.setScalar(0.16*k*fl+0.02);halo.material.opacity=0.55*k;
   PL.position.copy(tip).add(new T.Vector3(0,0.04,0.02));PL.intensity=1.6*k*fl}
  // 꺼질 때 튀는 불티
  EM.forEach((s,j)=>{const b0=0.95+hsh(j,1)*0.15,age=t-b0;if(age<0||age>0.6)return;s.visible=true;
   s.position.copy(tip).add(new T.Vector3((hsh(j,2)-0.5)*0.12*age*3,0.12*age*2-0.9*age*age,(hsh(j,3)-0.5)*0.12*age*3));s.scale.setScalar(0.012);s.material.opacity=1-age/0.6});
  // 연기 한 줄기
  SM.forEach((s,j)=>{const b0=1.0+j*0.09,age=t-b0;if(age<0)return;const life=1.8;if(age>life)return;s.visible=true;
   const sw=0.025*Math.sin(age*3+j)*age;
   s.position.copy(tip).add(new T.Vector3(sw,0.03+0.22*age,0.01*age));s.scale.setScalar(0.035+0.06*age);s.material.rotation=hsh(j,5)*6;
   s.material.opacity=Math.min(1,age/0.15)*0.42*(1-age/life)});
 };
})();
// 얼굴 보조 조명(극장9 사용자: 천장 전구 하나라 웃을 때 코 옆·볼 아래 그늘이 팔자주름처럼 보임) FACEFILL(i,세기) — 머리에서 카메라 쪽 0.7, 조금 위에 약한 점 조명. null이면 끔
(()=>{if(window.__FF)return;window.__FF=1;const {T,sc}=__S;const L=new T.PointLight(0xfff1e0,0,2.2,2);L.castShadow=false;sc.add(L);
 window.FACEFILL=(i,k)=>{if(i==null||!k){L.intensity=0;return}const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const h=m.BB.head.getWorldPosition(new T.Vector3());
  const c=__S.cam.position.clone().sub(h);c.y=Math.max(c.y,0);c.normalize();L.position.copy(h).addScaledVector(c,0.7);L.position.y+=0.12;L.intensity=k}})();
