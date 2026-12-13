// 9·10화 효과 (2026-12-13 감독10). fx_ep2~8.js 뒤에 HELPX로 붙인다
// FIGURE([x,z], 세기 0~1, 높이 m) 화로 불 속에서 솟는 소녀 모양 불꽃(목소리의 주인). 세기 0이면 숨김
// EMBR(인물, u, [x,y,z]) 불씨가 목표에서 인물 오른손바닥으로 돌아옴(u 0~1 날아옴, 1~1.6 손바닥에서 퍼짐)
(()=>{if(window.__FX9)return;window.__FX9=1;const {T,sc}=__S;
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.3,'rgba(255,255,255,0.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64);
 const soft=new T.CanvasTexture(c);const mk=(col,ord)=>{const s=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.renderOrder=ord;s.visible=false;sc.add(s);return s};
 // 소녀 모양: 머리·목·어깨·몸통, 아래는 불꽃 혀로 흩어짐
 const fc=document.createElement('canvas');fc.width=256;fc.height=512;const q=fc.getContext('2d');
 const girl=(s,col,bl,noFill)=>{q.save();q.translate(128,512);q.scale(s,s);if(bl)q.filter=`blur(${bl}px)`;q.fillStyle=col;q.beginPath();
  q.moveTo(-70,0);q.bezierCurveTo(-60,-80,-78,-150,-66,-230);   // 왼쪽 허리 → 옆구리
  q.bezierCurveTo(-60,-280,-78,-300,-72,-330);q.bezierCurveTo(-60,-350,-30,-352,-18,-362);   // 어깨
  q.lineTo(-16,-384);q.bezierCurveTo(-44,-392,-44,-470,0,-474);q.bezierCurveTo(44,-470,44,-392,16,-384);   // 목·머리
  q.lineTo(18,-362);q.bezierCurveTo(30,-352,60,-350,72,-330);q.bezierCurveTo(78,-300,60,-280,66,-230);q.bezierCurveTo(78,-150,60,-80,70,0);
  for(let k=6;k>=0;k--){const x=-70+k*140/6;q.lineTo(x+10,-30-((k*37)%25));q.lineTo(x,0)}   // 아래 불꽃 혀
  q.closePath();if(!noFill)q.fill();q.restore()};
 const girl2=()=>{q.save();q.shadowColor='rgba(255,90,0,1)';q.shadowBlur=28;girl(0.92,'rgba(255,120,20,0.95)',0);q.restore();   // 바깥 붉은 번짐 + 몸
  q.save();q.translate(0,0);q.beginPath();q.globalCompositeOperation='source-atop';const lg=q.createLinearGradient(0,512,0,60);lg.addColorStop(0,'rgba(255,225,130,1)');lg.addColorStop(0.45,'rgba(255,150,40,1)');lg.addColorStop(1,'rgba(240,90,15,1)');q.fillStyle=lg;q.fillRect(0,0,256,512);
  const rg=q.createRadialGradient(128,300,10,128,300,120);rg.addColorStop(0,'rgba(255,240,180,0.6)');rg.addColorStop(1,'rgba(255,255,240,0)');q.fillStyle=rg;q.fillRect(0,0,256,512);q.restore()};
 girl2();
 // 둘레 불꽃 혀(머리·어깨·옆구리에서 위로) + 안쪽 일렁이는 줄
 const tongue=(x,y,s,col)=>{q.save();q.translate(x,y);q.scale(s,s);q.beginPath();q.moveTo(0,-60);q.bezierCurveTo(10,-34,20,-18,16,0);q.bezierCurveTo(12,14,-12,14,-16,0);q.bezierCurveTo(-20,-18,-10,-34,0,-60);q.closePath();q.fillStyle=col;q.filter='blur(2px)';q.fill();q.restore()};
 const TP=[[128,80,0.5],[108,96,0.45],[148,96,0.45],[102,178,0.55],[154,178,0.55],[72,206,0.85],[184,206,0.85],[66,270,0.65],[190,270,0.65],[64,340,0.55],[192,340,0.55],[66,420,0.5],[190,420,0.5]];
 TP.forEach(([x,y,s])=>{tongue(x,y,s*1.1,'rgba(255,90,10,0.85)');tongue(x,y+4,s*0.65,'rgba(255,200,80,0.95)')});
 q.save();q.globalCompositeOperation='source-atop';for(let k=0;k<40;k++){const x=40+Math.random()*176,y=80+Math.random()*420;q.strokeStyle=`rgba(255,${120+Math.random()*80|0},20,${0.25+Math.random()*0.3})`;q.lineWidth=2+Math.random()*4;q.beginPath();q.moveTo(x,y);q.bezierCurveTo(x+8,y-20,x-8,y-40,x+4,y-60-Math.random()*40);q.stroke()}q.restore();
 const ftex=new T.CanvasTexture(fc);
 const fig=new T.Sprite(new T.SpriteMaterial({map:ftex,transparent:true,depthWrite:false,toneMapped:false}));fig.renderOrder=46;fig.visible=false;sc.add(fig);
 const glow=mk(0xff8a30,45);const fl=new T.PointLight(0xff9a50,0,5,1.3);sc.add(fl);
 const wisp=[];for(let k=0;k<10;k++)wisp.push(mk(0xffb060,47));
 window.FIGURE=(xz,k,h)=>{fig.visible=glow.visible=false;wisp.forEach(s=>s.visible=false);fl.intensity=0;if(!(k>0.01))return;const tt=window.__T||0;h=h||1.0;
  const w=1+0.05*Math.sin(tt*13),hh=1+0.04*Math.sin(tt*9+1);fig.visible=true;fig.position.set(xz[0],0.1+h*hh/2,xz[1]);fig.scale.set(h*0.5*w,h*hh,1);fig.material.opacity=Math.min(1,k);fig.material.rotation=0.03*Math.sin(tt*7);
  glow.visible=true;glow.position.set(xz[0],0.1+h*0.6,xz[1]);glow.scale.setScalar(1.6*h*k);glow.material.opacity=0.3*k;fl.position.set(xz[0],0.2+h*0.7,xz[1]);fl.intensity=1.3*k;
  wisp.forEach((s,j)=>{const ph=(tt*0.8+j/10)%1;s.visible=true;s.position.set(xz[0]+0.18*Math.sin(j*2.4+tt*2),0.2+h*(0.3+ph*0.9),xz[1]+0.1*Math.cos(j*1.7));s.scale.setScalar(0.04*(1-ph)*k+0.01);s.material.opacity=0.7*(1-ph)*k})};
 const em=mk(0xffb050,49),emh=mk(0xff6a10,48),et=[];for(let k=0;k<8;k++)et.push(mk(0xff8a30,47));const burst=[];for(let k=0;k<14;k++)burst.push(mk(0xffc070,49));
 const el=new T.PointLight(0xff9040,0,2.5,1.6);sc.add(el);
 window.EMBR=(i,u,src)=>{em.visible=emh.visible=false;et.forEach(s=>s.visible=false);burst.forEach(s=>s.visible=false);el.intensity=0;if(u==null||u<0)return;
  const m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const wp=n=>m.BB[n].getWorldPosition(new T.Vector3());
  const palm=wp('hand_r').lerp(wp('middle_01_r'),0.6);const S=new T.Vector3(...src);
  const at=x=>S.clone().lerp(palm,x).add(new T.Vector3(0,0.12*Math.sin(Math.PI*x),0));
  if(u<1){const p=at(u);em.visible=emh.visible=true;em.position.copy(p);emh.position.copy(p);em.scale.setScalar(0.05);emh.scale.setScalar(0.16);em.material.opacity=1;emh.material.opacity=0.85;
   et.forEach((s,j)=>{const x=u-0.04*(j+1);if(x<0)return;s.visible=true;s.position.copy(at(x));s.scale.setScalar(0.08*(1-j/8)+0.015);s.material.opacity=0.55*(1-j/8)});el.position.copy(p);el.intensity=1.8}
  else{const a=Math.max(0,1-(u-1)/0.6);if(a<=0)return;burst.forEach((s,j)=>{const an=j/14*Math.PI*2;const r=0.02+0.12*(u-1)/0.6;s.visible=true;s.position.set(palm.x+r*Math.cos(an),palm.y+r*Math.sin(an),palm.z);s.scale.setScalar(0.04*a+0.006);s.material.opacity=a});
   el.position.copy(palm);el.intensity=2.4*a}};
})();
