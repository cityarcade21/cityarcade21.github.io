// 3D 침실(2026-12-13 세리나·K 릴스, 사용자 요청: "방이 넓고 침대는 부분만 보임, 배경도 3D, 자연스럽게").
// group_photo.html 장면(window.__GP)에 넣는다. 인물 키 약 17, 발은 y 0, 카메라는 z+ 쪽에서 본다.
module.exports=function(DOOR){const G=__GP,T=G.T,sc=G.sc;
 const tex=(w,h,draw,rx=1,ry=1)=>{const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.encoding=T.sRGBEncoding;t.anisotropy=8;return t};
 let s=11;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const M=(o)=>new T.MeshStandardMaterial(Object.assign({roughness:.85,metalness:0},o));
 const box=(w,h,d,m,x,y,z,ry=0)=>{const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.set(x,y,z);b.rotation.y=ry;sc.add(b);return b};
 // 바닥: 밝은 오크 마루
 const wood=tex(512,512,(g,w,h)=>{for(let i=0;i<8;i++){const y=i*h/8,base=[178,138,98].map(v=>v+(rnd()*24-12));g.fillStyle=`rgb(${base})`;g.fillRect(0,y,w,h/8);
   for(let k=0;k<40;k++){g.strokeStyle=`rgba(90,55,30,${.05+rnd()*.08})`;g.beginPath();const yy=y+rnd()*h/8;g.moveTo(0,yy);g.bezierCurveTo(w*.3,yy+rnd()*6-3,w*.6,yy+rnd()*6-3,w,yy+rnd()*4-2);g.stroke()}
   g.fillStyle='rgba(60,35,20,.55)';g.fillRect(0,y,w,1.5);const cut=rnd()*w;g.fillRect(cut,y,1.5,h/8)}},6,12);
 const fl=new T.Mesh(new T.PlaneGeometry(140,140),M({map:wood,roughness:.6}));fl.rotation.x=-Math.PI/2;fl.rotation.z=Math.PI/2;sc.add(fl);
 // 벽: 따뜻한 회백색, 아래 걸레받이
 const wall=M({color:0xc9b6a2,roughness:.95});const BZ=-42,RX=34;
 box(140,60,1,wall,0,30,BZ-.5);box(1,60,140,wall,-RX-.5,30,0);if(!DOOR)box(140,60,1,wall,0,30,-BZ+.5);box(1,60,140,wall,RX+.5,30,0);
 const trim=M({color:0xf7f3ee});box(140,1.2,.6,trim,0,.6,BZ+.2);box(.6,1.2,140,trim,-RX+.2,.6,0);box(.6,1.2,140,trim,RX-.2,.6,0);

 // 앞벽 문(2026-12-13 세리나케이5, 사용자 "K가 벽 쪽으로 걸어가는 게 이상함 → 문으로 나가게"). DOOR=A 흰 패널·B 오크·C 호두·D 민짝. 문은 복도 쪽(+z)으로 열림, G.door.set(0~1)
 if(DOOR){const DX=2,DW=9.2,DH=22,FZ=-BZ,ST={A:{leaf:0xf4f1ec,frame:0xf7f3ee,h:0xc9a24a,pan:6,knob:1,rough:.5},B:{leaf:0xb98a5c,frame:0xa87a4e,h:0x222222,pan:0,grain:1,rough:.6},
   C:{leaf:0x5a3a26,frame:0x4a2f1f,h:0xd8b25a,pan:4,knob:0,rough:.45,grain:1},D:{leaf:0xe6e2dc,frame:0x2a2a2a,h:0xbfc3c8,pan:0,rough:.4,thin:1}}[DOOR]||{};
  const L0=DX-DW/2,R0=DX+DW/2;box(L0+70,60,1,wall,(L0-70)/2,30,FZ+.5);box(70-R0,60,1,wall,(R0+70)/2,30,FZ+.5);box(DW+1,60-DH,.98,wall,DX,DH+(60-DH)/2,FZ+.5);
  box(L0+34,1.2,.6,trim,(L0-34)/2,.6,FZ-.2);box(34-R0,1.2,.6,trim,(R0+34)/2,.6,FZ-.2);
  // 문틀(안쪽 면 테두리 + 두께)
  const fm=M({color:ST.frame,roughness:.5}),cw=ST.thin?.5:1.3;box(cw,DH+cw,.5,fm,L0-cw/2,(DH+cw)/2,FZ-.25);box(cw,DH+cw,.5,fm,R0+cw/2,(DH+cw)/2,FZ-.25);box(DW+cw*2,cw,.5,fm,DX,DH+cw/2,FZ-.25);
  box(.25,DH,1.2,fm,L0+.12,DH/2,FZ+.5);box(.25,DH,1.2,fm,R0-.12,DH/2,FZ+.5);box(DW,.25,1.2,fm,DX,DH-.12,FZ+.5);
  // 복도: 벽·바닥·천장 + 따뜻한 불
  const hw=M({color:0xd9c9b4,roughness:.95});box(30,.2,24,M({map:wood,roughness:.6}),DX,-.05,FZ+13);box(1,30,24,hw,DX-15,15,FZ+13);box(1,30,24,hw,DX+15,15,FZ+13);box(30,30,1,hw,DX,15,FZ+25);box(30,1,24,hw,DX,30,FZ+13);
  const hl=new T.PointLight(0xffd9a8,.9,40,1.5);hl.position.set(DX,24,FZ+12);sc.add(hl);
  // 문짝: 경첩(L0 쪽)을 축으로 도는 무리
  const piv=new T.Group();piv.position.set(L0+.15,0,FZ+.9);sc.add(piv);let lt=null;
  if(ST.grain)lt=tex(256,512,(g,w,h)=>{const c=new T.Color(ST.leaf);g.fillStyle='#'+c.getHexString();g.fillRect(0,0,w,h);for(let k=0;k<90;k++){g.strokeStyle=`rgba(40,22,10,${.05+rnd()*.1})`;g.lineWidth=1+rnd()*2;g.beginPath();const x=rnd()*w;g.moveTo(x,0);g.bezierCurveTo(x+rnd()*14-7,h*.3,x+rnd()*14-7,h*.7,x+rnd()*10-5,h);g.stroke()}});
  const lm=M(lt?{map:lt,roughness:ST.rough}:{color:ST.leaf,roughness:ST.rough}),LW=DW-.5,LT=.7;
  const leaf=new T.Mesh(new T.BoxGeometry(LW,DH-.3,LT),lm);leaf.position.set(LW/2,(DH-.3)/2,0);piv.add(leaf);
  if(ST.pan){const rows=ST.pan/2,pm=M(lt?{map:lt,roughness:ST.rough}:{color:new T.Color(ST.leaf).multiplyScalar(.97),roughness:ST.rough}),mg=1.1,pw=(LW-mg*3)/2,hs=ST.pan===6?[.22,.44,.22]:[.42,.5].map(x=>x),tot=DH-.3-mg*(rows+1);let y=mg;
   for(let r=0;r<rows;r++){const ph=tot*hs[r]/hs.reduce((a,b)=>a+b);for(let c=0;c<2;c++)for(const sd of [-1,1]){const p0=new T.Mesh(new T.BoxGeometry(pw,ph,.22),pm);p0.position.set(mg+pw/2+c*(pw+mg),y+ph/2,sd*(LT/2+.02));piv.add(p0);
      const ed=new T.Mesh(new T.BoxGeometry(pw-.9,ph-.9,.12),M({color:new T.Color(ST.leaf).multiplyScalar(1.03),roughness:ST.rough}));ed.position.set(p0.position.x,p0.position.y,sd*(LT/2+.16));if(!lt)piv.add(ed)}y+=ph+mg}}
  // 손잡이(경첩 반대쪽, 높이 9.5): 둥근 손잡이 또는 레버, 양면
  const hm=new T.MeshStandardMaterial({color:ST.h,roughness:.25,metalness:.85});for(const sd of [-1,1]){const rose=new T.Mesh(new T.CylinderGeometry(.45,.45,.15,24),hm);rose.rotation.x=Math.PI/2;rose.position.set(LW-1.1,9.5,sd*(LT/2+.08));piv.add(rose);
   if(ST.knob){const k=new T.Mesh(new T.SphereGeometry(.55,24,16),hm);k.scale.set(1,1,.8);k.position.set(LW-1.1,9.5,sd*(LT/2+.75));piv.add(k);const n=new T.Mesh(new T.CylinderGeometry(.18,.18,.6,12),hm);n.rotation.x=Math.PI/2;n.position.set(LW-1.1,9.5,sd*(LT/2+.4));piv.add(n)}
   else{const n=new T.Mesh(new T.CylinderGeometry(.16,.16,.7,12),hm);n.rotation.x=Math.PI/2;n.position.set(LW-1.1,9.5,sd*(LT/2+.45));piv.add(n);const lv=new T.Mesh(new T.BoxGeometry(2.3,.28,.3),hm);lv.position.set(LW-2.1,9.5,sd*(LT/2+.8));piv.add(lv)}}
  for(const hy of [3,DH-4]){const hg=new T.Mesh(new T.CylinderGeometry(.18,.18,1.6,10),hm);hg.position.set(-.05,hy,-LT/2);piv.add(hg)}   // 경첩
  G.door={set:k=>{piv.rotation.y=-k*1.3}}}
 // 창은 없앰(2026-12-13 사용자 "창문 정신없어서 빈 벽으로")
 // 침대(오른쪽, 화면 밖으로 잘려 일부만 보임). 머리판은 뒷벽 쪽
 const BX=19,BZc=-16;const linen=tex(256,256,(g,w,h)=>{g.fillStyle='#f4efe7';g.fillRect(0,0,w,h);for(let k=0;k<300;k++){g.fillStyle=`rgba(150,130,110,${rnd()*.05})`;g.fillRect(rnd()*w,rnd()*h,2,2)}});
 box(22,2.6,30,M({color:0x6e5040,roughness:.7}),BX,1.6,BZc);                 // 받침
 box(21,3.4,29,M({map:linen,roughness:1}),BX,4.6,BZc);                     // 매트리스
 const dg=new T.BoxGeometry(21.6,1.6,19,8,1,8),dp=dg.attributes.position;for(let i=0;i<dp.count;i++){const x=dp.getX(i),z=dp.getZ(i);if(dp.getY(i)>0)dp.setY(i,dp.getY(i)+Math.sin(x*.5)*.25+Math.cos(z*.4)*.25)}dg.computeVertexNormals();
 const duv=new T.Mesh(dg,M({color:0xb9a58c,roughness:1}));duv.position.set(BX,6.9,BZc+5);sc.add(duv);       // 이불(베이지)
 box(21.8,4,1.2,M({color:0xb9a58c,roughness:1}),BX,5,BZc+14.6);
 box(23,15,1.6,M({color:0x8a6a55,roughness:.8}),BX,7.5,BZc-15.4);           // 머리판
 for(const dx of [-5,5]){const pg=new T.SphereGeometry(1,20,12);const pm=new T.Mesh(pg,M({color:0xfbf8f3,roughness:1}));pm.scale.set(4.4,1.4,2.6);pm.position.set(BX+dx,7.4,BZc-12);pm.rotation.x=-.25;sc.add(pm)}
 // 러그
 const rug=new T.Mesh(new T.CircleGeometry(15,48),M({color:0x8f7f6c,roughness:1}));rug.rotation.x=-Math.PI/2;rug.scale.set(1.3,.75,1);rug.position.set(-1,.05,1);sc.add(rug);
 // 빛: 따뜻한 방 불 + 창 쪽 푸른 빛, 그림자 대신 발밑 부드러운 그늘
 sc.children.filter(o=>o.isHemisphereLight||o.isDirectionalLight).forEach(o=>o.intensity*=.42);
 const pl=new T.PointLight(0xffc890,.55,140,1.2);pl.position.set(6,30,10);sc.add(pl);const pf=new T.PointLight(0xffe2c4,.45,120,1.2);pf.position.set(-4,26,-22);sc.add(pf);   // K 얼굴(뒤쪽 보는 쪽) 비추는 빛

 const sh=tex(128,128,(g,w,h)=>{const gr=g.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);gr.addColorStop(0,'rgba(0,0,0,.55)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)});
 for(const P of G.P){const m=new T.Mesh(new T.PlaneGeometry(9,5),new T.MeshBasicMaterial({map:sh,transparent:true,depthWrite:false}));m.rotation.x=-Math.PI/2;m.position.set(P.K.root.position.x,.08,P.K.root.position.z);sc.add(m)}
 sc.fog=new T.Fog(0x2a2024,120,260);document.body.style.background='#1a1416'};
