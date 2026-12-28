const VR=new URLSearchParams(location.search).get('d')||'A';let LI=.8;
const rb=(w,h,d,r)=>{const s=new THREE.Shape(),x=w/2-r,y=d/2-r;s.absarc(x,y,r,0,Math.PI/2);s.absarc(-x,y,r,Math.PI/2,Math.PI);s.absarc(-x,-y,r,Math.PI,Math.PI*1.5);s.absarc(x,-y,r,Math.PI*1.5,Math.PI*2);const b=Math.min(.03,h/4),g=new THREE.ExtrudeGeometry(s,{depth:h-2*b,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:2,curveSegments:4});g.rotateX(-Math.PI/2);g.translate(0,b-h/2,0);return g};
const grp=(x,z,ry,y)=>{const g=new THREE.Group();g.position.set(x,y||0,z);g.rotation.y=ry||0;scene.add(g);return g};
const cy=(r,h,m,x,y,z,p,n)=>add(new THREE.CylinderGeometry(r,r,h,n||12),m,x,y,z,p);
const pipe=(pts,r,m,p)=>add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(q=>new THREE.Vector3(...q))),24,r,7),m,0,0,0,p);
const M={al:I(0xb4b6b6,{roughness:.36,metalness:.55}),dk:I(0x2c3136,{roughness:.5,metalness:.3}),wh:I(0xdfe0dc,{roughness:.45}),or:I(0xc9551f,{roughness:.6}),mat:I(0x8c9196,{roughness:.95,normalMap:tRockN,normalScale:new THREE.Vector2(.35,.35)}),bl:I(0x3f5d78,{roughness:1,normalMap:tRockN,normalScale:new THREE.Vector2(.7,.7)}),soil:I(0x3d2417,{roughness:1,normalMap:tRockN}),rub:I(0x25272a,{roughness:.8}),wat:I(0x9fd0e6,{roughness:.12,metalness:.2,transparent:true,opacity:.62})};
// 잎이 달린 감자
const leaf=(()=>{const P0=[],N=22;for(let i=0;i<N;i++){const a=i*2.4,t=i/N,h=.1+t*.55,L=.34*(1-t*.45),w=.12*(1-t*.3),el=.15+t*.75,c=Math.cos(a),s=Math.sin(a),q=(u,v,dy)=>{const r=.03+u*Math.cos(el),y=h+u*Math.sin(el)*.9-u*u*1.3+dy;return[c*r-s*v,y,s*r+c*v]};
 const A=q(0,0,0),B=q(L*.45,w,.03),C=q(L*.5,0,-.015),E=q(L*.45,-w,.03),F=q(L,0,0);P0.push(...A,...C,...B,...B,...C,...F,...A,...E,...C,...C,...E,...F)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P0,3));g.computeVertexNormals();return g})();
const leafM=mat(0x4d8f3a,{side:THREE.DoubleSide,roughness:.6,amb:.9});
const plant=(x,y,z,s,p)=>{const o=add(leaf,leafM,x,y,z,p);o.scale.setScalar(s);o.rotation.y=x*7+z*3;return o};
// 돔 뼈대
const ribM=VR==='D'?I(0x8f8577,{roughness:.5}):M.al;
for(let i=0;i<10;i++){const a=Math.PI/2+.42+i*(Math.PI*2-.84)/9,p=[];for(let k=0;k<=8;k++){const e=k/8*Math.PI*.47;p.push([Math.cos(a)*7.9*Math.cos(e),7.9*Math.sin(e),Math.sin(a)*7.9*Math.cos(e)])}pipe(p,.055,ribM)}
{const r=add(new THREE.TorusGeometry(7.42,.045,8,60,Math.PI*2),ribM,0,2.7,0);r.rotation.x=Math.PI/2;r.scale.set(1,1,1);const t=add(new THREE.TorusGeometry(.9,.07,8,30),ribM,0,7.75,0);t.rotation.x=Math.PI/2}
// 밭: 금속 화분틀 + 감자
PLOT.forEach(([x,z],k)=>{const g=grp(x,z,0);for(const[a,b,w,d]of[[0,.8,1.7,.06],[0,-.8,1.7,.06],[.82,0,.06,1.6],[-.82,0,.06,1.6]])add(new THREE.BoxGeometry(w,.56,d),M.al,a,.28,b,g);add(new THREE.BoxGeometry(1.58,.06,1.54),M.soil,0,.47,0,g);
 for(let i=0;i<9;i++)plant((i%3-1)*.5+Math.sin(i*5+k)*.06,.46,((i/3|0)-1)*.48+Math.cos(i*3)*.06,(.75+.3*Math.abs(Math.sin(i*2.7+k)))*(VR==='B'?1.35:VR==='C'?.75:1),g);
 pipe([[-.8,.6,-.7],[0,.63,-.72],[.8,.6,-.7]],.018,M.rub,g)});
// 책상과 화면 셋, 의자
{const g=grp(0,-6.35,0);add(rb(2.5,.06,.85,.08),M.wh,0,.86,0,g);for(const x of[-1.1,1.1])add(new THREE.BoxGeometry(.06,.84,.7),M.al,x,.43,0,g);add(new THREE.BoxGeometry(.5,.62,.6),M.dk,.75,.34,0,g);
 for(const[x,a,w,c]of[[0,0,.86,0x5fd0a4],[-.88,.42,.7,0x3e8fae],[.88,-.42,.7,0xd08a45]]){const q=new THREE.Group();q.position.set(x,1.3,a?-.02:-.2);q.rotation.set(-.08,a,0);g.add(q);add(rb(w+.06,.05,.52,.03),M.dk,0,0,0,q).rotation.x=Math.PI/2;
  const cv=document.createElement('canvas');cv.width=256;cv.height=160;const x2=cv.getContext('2d');x2.fillStyle='#06100e';x2.fillRect(0,0,256,160);x2.strokeStyle=x2.fillStyle='#'+c.toString(16).padStart(6,'0');x2.lineWidth=2;
  if(!a){x2.beginPath();for(let i=0;i<240;i+=4)x2.lineTo(8+i,60+Math.sin(i*.07)*22+Math.sin(i*.31)*8);x2.stroke();for(let i=0;i<4;i++){x2.fillRect(10,105+i*13,[180,110,95,140][i],7)}}else if(a>0){for(let i=1;i<5;i++){x2.beginPath();x2.arc(128,80,i*17,0,7);x2.stroke()}x2.fillRect(150,55,6,6);x2.fillRect(98,104,6,6)}else for(let i=0;i<9;i++)x2.fillRect(12,12+i*15,60+((i*53)%150),5);
  const t=new THREE.CanvasTexture(cv);t.encoding=THREE.sRGBEncoding;add(new THREE.PlaneGeometry(w,.46),new THREE.MeshBasicMaterial({map:t,toneMapped:false}),0,0,.032,q);cy(.03,.4,M.al,0,-.26,-.05,q)}
 add(rb(.62,.03,.2,.03),M.dk,0,.91,.2,g);cy(.045,.11,M.or,.5,.95,.22,g);
 const c=grp(.35,-5.15,2.7);add(rb(.52,.09,.5,.12),M.dk,0,.5,0,c);const bk=add(rb(.5,.07,.55,.12),M.dk,0,.86,.25,c);bk.rotation.x=Math.PI/2-.12;cy(.035,.42,M.al,0,.27,0,c);for(let i=0;i<5;i++){const l=add(new THREE.BoxGeometry(.04,.04,.3),M.al,Math.sin(i*1.257)*.14,.07,Math.cos(i*1.257)*.14,c);l.rotation.y=i*1.257}}
// 물 재생기
{const g=grp(4.6,-2.6,-1.05);add(rb(1.5,.12,1.1,.08),M.dk,0,.08,0,g);cy(.4,1.5,M.wat,-.3,.95,0,g,24);cy(.36,.95,I(0x4f9cc4,{roughness:.1}),-.3,.66,0,g,24);for(const y of[.17,1.72])cy(.44,.1,M.al,-.3,y,0,g,24);add(rb(.55,1.35,.7,.06),M.wh,.42,.82,0,g);add(new THREE.PlaneGeometry(.3,.2),glow(0x6cc6ff),.42,1.2,.36,g);
 pipe([[-.3,1.75,0],[-.3,2.1,0],[.2,2.15,-.1],[.42,1.9,0],[.42,1.5,0]],.035,M.al,g);pipe([[-.3,.3,.42],[-.35,.12,.7],[-1.2,.06,.9],[-2,.05,.2]],.03,M.rub,g);for(let i=0;i<3;i++)add(new THREE.TorusGeometry(.06,.015,6,14),M.or,.3+i*.13,.75,.36,g)}
const bunk=(x,z,ry,made)=>{const g=grp(x,z,ry);for(const a of[-1,1])for(const b of[-.42,.42])cy(.03,.5,M.al,a,.25,b,g,8);add(rb(2.1,.07,.95,.06),M.al,0,.42,0,g);
 if(made){add(rb(2,.18,.86,.09),M.mat,0,.54,0,g);add(rb(1.35,.1,.93,.09),M.bl,.32,.65,0,g);add(rb(.42,.14,.62,.07),M.wh,-.72,.7,0,g)}
 else{const r=cy(.15,.8,M.mat,-.8,.6,0,g,16);r.rotation.x=Math.PI/2;for(const q of[-.22,.22]){const t=add(new THREE.TorusGeometry(.155,.014,6,18),M.or,-.8,.6,q,g)}for(let i=0;i<9;i++)add(new THREE.BoxGeometry(.03,.02,.88),M.rub,-.45+i*.17,.465,0,g)}return g};
const spot=(c,i,d,x,y,z)=>{const l=new THREE.PointLight(lin(c),i,d,1.4);l.position.set(x,y,z);scene.add(l);return l};
const bulb=(x,y,z,c,r)=>add(new THREE.SphereGeometry(r||.05,10,8),glow(c),x,y,z);
const crate=(x,y,z,ry,c,w)=>{const g=grp(x,z,ry,y);add(rb(w||.8,.5,.6,.05),I(c,{roughness:.6}),0,.25,0,g);for(const a of[-.22,.22])add(new THREE.BoxGeometry(.07,.52,.63),M.dk,a,.25,0,g);return g};
if(VR==='A'){ // 다섯 사람이 살던 집: 침대 다섯 가운데 하나만 펴져 있다
 LI=.5;lamp.color.copy(lin(0xffc58a));
 bunk(-4.6,-2.6,.35,true);for(const[x,z,r]of[[-6.6,-.6,1.45],[-2.9,-6.3,-.35],[2.9,-6.35,.3],[6.6,-.5,1.7]])bunk(x,z,r,false);
 for(let i=0;i<5;i++){const x=-1.0+i*.5;const g=grp(x,-7.05,0,2.02);cy(.02,.12,M.al,0,0,.05,g).rotation.x=Math.PI/2;if(i===2){add(rb(.42,.72,.22,.1),M.wh,0,-.45,.06,g);for(const s of[-1,1]){const a=cy(.075,.62,M.wh,s*.27,-.48,.06,g);a.rotation.z=s*.12}const h=add(new THREE.SphereGeometry(.17,18,14),I(0x9a6a2a,{roughness:.1,metalness:.7}),0,.08,.1,g);add(new THREE.TorusGeometry(.17,.03,8,20),M.or,0,-.05,.08,g).rotation.x=1.4}}
 for(let i=0;i<5;i++)cy(.05,.11,I([0xc9551f,0x3f7d8c,0xd8b04a,0x6c7a4a,0xb8b8b8][i],{roughness:.4}),-1.02+i*.13,.95,-6.12);
 const p=[];for(let i=0;i<=16;i++){const a=-2.95+i*.172;p.push([Math.cos(a)*6.5,3.35-Math.abs(Math.sin(i*Math.PI/4))*.38,Math.sin(a)*6.5])}pipe(p,.012,M.rub);p.forEach((q,i)=>i%2===0||bulb(q[0],q[1]-.07,q[2],0xffd58a,.09));
 spot(0xffb060,1.7,9,-3.9,2.1,-2.2);
 const ph=(x,y,a)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(.3,.22),I([0xb06a44,0x7f9bb0,0xc9a070,0x5f7a55][a%4],{roughness:.5}));m.position.set(x,y,-6.62);m.rotation.z=(a%3-1)*.08;scene.add(m)};[[-.5,1.78],[-.12,1.85],[.3,1.76],[.62,1.88]].forEach((q,i)=>ph(q[0],q[1],i));
}
if(VR==='B'){ // 온실: 감자가 주인이고 사람은 그 사이에 산다
 LI=.5;lamp.color.copy(lin(0xffd9e6));bunk(-4.6,-2.6,.35,true);
 PLOT.forEach(([x,z])=>{const g=grp(x,z,0,2.05);add(rb(1.5,.07,.5,.05),M.al,0,0,0,g);for(const q of[-.14,.14])add(new THREE.BoxGeometry(1.36,.025,.06),glow(0xff8fd0),0,-.05,q,g);for(const s of[-.6,.6])cy(.008,2.4,M.rub,s,1.2,0,g,5)});
 for(const[x,z,r]of[[-1.9,-6.6,.28],[2.1,-6.55,-.3],[-6.5,-.6,1.35],[6.6,-.6,-1.4]]){const g=grp(x,z,r);for(const s of[-.8,.8])add(new THREE.BoxGeometry(.05,2.3,.5),M.al,s,1.15,0,g);for(let l=0;l<3;l++){add(new THREE.BoxGeometry(1.6,.16,.46),M.wh,0,.35+l*.72,0,g);add(new THREE.BoxGeometry(1.5,.02,.05),glow(0xff9ad6),0,.93+l*.72,0,g);for(let i=0;i<5;i++)plant(-.62+i*.31,.4+l*.72,Math.sin(i*4+l)*.06,.55+.2*Math.abs(Math.sin(i+l*2)),g)}}
 for(let i=0;i<7;i++){const a=-2.6+i*.35,x=Math.cos(a)*5.4,z=Math.sin(a)*5.4;const b=add(new THREE.SphereGeometry(.24,14,12),M.wat,x,3.1,z);b.scale.set(1,1.5,.55);b.rotation.y=-a;cy(.008,1.6,M.rub,x,4.2,z,null,5);pipe([[x,2.75,z],[x*1.02,2.3,z],[x*1.1,2.1,z*1.05]],.012,M.wat)}
 pipe([[-6.6,2.55,1.6],[-5,2.65,3.2],[0,2.8,-.2],[5,2.65,3.2],[6.6,2.55,1.6]],.03,M.al);
 spot(0xff6fc0,1.2,9,-3.4,2,2.4);spot(0xff78c4,1.1,9,2.6,2.1,-4.6);
}
if(VR==='C'){ // 웅크린 방: 은박 단열막을 두르고 작업등 하나로 버틴다
 LI=.22;lamp.color.copy(lin(0xffd0a0));wall.color.copy(lin(0xb58f52));wall.metalness=.7;wall.roughness=.45;wall.normalMap=tRockN;const t2=tRockN.clone();t2.repeat.set(9,4);t2.needsUpdate=true;wall.normalMap=t2;wall.normalScale.set(.75,.75);
 const g=bunk(-2.5,-5.2,.5,true);
 for(const[x,y,z,r,c]of[[-5.9,0,-2.9,.9,0xd9541f],[-5.5,.52,-2.8,.7,0x3279b8],[-5.2,0,-3.8,.8,0x8a8d84],[-5.95,1.04,-2.75,1,0x8a8d84],[2.6,0,-6.3,.1,0xd9541f],[3.4,0,-5.9,-.3,0x8a8d84],[2.9,.52,-6.2,-.1,0xd9541f],[2.75,1.04,-6.25,.2,0x3279b8],[6.4,0,-.4,1.4,0x8a8d84],[6.4,.52,-.4,1.5,0xd9541f],[-6.6,0,-.7,1.5,0x3279b8]])crate(x,y,z,r,c);
 const tarp=add(new THREE.PlaneGeometry(3.6,2.6,18,12),mat(0xc9ccd0,{side:THREE.DoubleSide,metalness:.8,roughness:.3,amb:.5,normalMap:t2}),-2.4,2.35,-5.6),pa=tarp.geometry.attributes.position;for(let i=0;i<pa.count;i++){const x=pa.getX(i),y=pa.getY(i);pa.setZ(i,-.35*Math.cos(x*.85)*Math.cos(y*.9)+.05*Math.sin(x*6+y*4))}tarp.geometry.computeVertexNormals();tarp.rotation.x=-1.15;
 for(const[x,z]of[[-4.1,-4.6],[-.7,-4.6]])cy(.025,2.1,M.al,x,1.05,z);
 const w=grp(1.5,-5.4,-.5);for(let i=0;i<3;i++){const l=cy(.02,1.7,M.dk,Math.sin(i*2.1)*.22,.8,Math.cos(i*2.1)*.22,w,8);l.rotation.set(Math.cos(i*2.1)*-.26,0,Math.sin(i*2.1)*.26)}add(rb(.36,.12,.3,.04),M.or,0,1.68,0,w).rotation.x=Math.PI/2;add(new THREE.PlaneGeometry(.28,.22),glow(0xfff0c8),0,1.68,.075,w);
 spot(0xffcf8a,2.1,11,1.2,1.75,-4.7);
 for(let i=0;i<13;i++){const m=add(new THREE.BoxGeometry(.018,.16,.01),glow(0xf3ead6),-.62+i*.055+Math.floor(i/5)*.05,2.0,-6.98);m.rotation.z=(i%3-1)*.06}
 pipe([[1.5,.05,-5.4],[.6,.04,-4],[-1.4,.04,-3.2],[-3.8,.05,-1.4]],.022,M.or);
}
if(VR==='D'){ // 빛 드는 천막: 얇은 천으로 햇빛이 스미고 큰 창으로 사막이 보인다
 LI=.8;lamp.color.copy(lin(0xffe2c0));bunk(-4.6,-2.6,.35,true);
 wall.color.copy(lin(0xf0d8b8));wall.emissive=lin(0xb8642f);wall.emissiveIntensity=.42;
 const win=(a,wd)=>{const s=[];scene.children.filter(o=>o.isMesh&&o.material===wall).forEach(o=>{});const g=grp(Math.cos(a)*7.3,Math.sin(a)*7.3,-a-Math.PI/2,1.75);
  const cv=document.createElement('canvas');cv.width=512;cv.height=256;const c=cv.getContext('2d'),q=c.createLinearGradient(0,0,0,150);q.addColorStop(0,'#c08c5e');q.addColorStop(1,'#eac79c');c.fillStyle=q;c.fillRect(0,0,512,256);c.fillStyle='#c98f66';c.beginPath();c.moveTo(0,150);[[60,112],[130,108],[165,140],[300,146],[345,98],[430,94],[470,138],[512,142]].forEach(v=>c.lineTo(...v));c.lineTo(512,256);c.lineTo(0,256);c.fill();const f=c.createLinearGradient(0,140,0,256);f.addColorStop(0,'#c4713f');f.addColorStop(1,'#96431d');c.fillStyle=f;c.fillRect(0,146,512,110);for(let i=0;i<26;i++){c.strokeStyle='rgba(90,35,14,'+(.12+i*.008)+')';c.beginPath();for(let x=0;x<=512;x+=16)c.lineTo(x,150+i*i*.17+Math.sin(x*.03+i*1.7)*(1+i*.12));c.stroke()}c.fillStyle='#5e2a16';[[90,190,20],[380,176,12],[300,215,30]].forEach(v=>{c.beginPath();c.ellipse(v[0],v[1],v[2],v[2]*.6,0,0,7);c.fill()});
  const t=new THREE.CanvasTexture(cv);t.encoding=THREE.sRGBEncoding;const m=add(new THREE.PlaneGeometry(wd,1.5),new THREE.MeshBasicMaterial({map:t,toneMapped:false}),0,0,0,g);
  for(const y of[-.78,.78])add(rb(wd+.2,.12,.16,.05),M.al,0,y,.02,g);for(const x of[-wd/2-.04,0,wd/2+.04])add(new THREE.BoxGeometry(x?.12:.05,1.56,.12),M.al,x,0,.03,g)};
 win(-Math.PI/2+.62,2.7);win(-Math.PI/2-.62,2.7);win(Math.PI+.02,2.4);win(-.02,2.4);
 const rug=add(new THREE.CircleGeometry(1.9,40),I(0x9a4a2e,{roughness:1,normalMap:tRockN}),0,.045,-1.4);rug.rotation.x=-Math.PI/2;const r2=add(new THREE.RingGeometry(1.45,1.6,40),I(0xdcc3a0,{roughness:1}),0,.05,-1.4);r2.rotation.x=-Math.PI/2;
 add(rb(1.1,.05,.8,.3),I(0xa8794f,{roughness:.6}),-.5,.42,-1.7);cy(.05,.4,M.al,-.5,.2,-1.7);cy(.05,.12,M.or,-.3,.5,-1.6);add(rb(.3,.03,.22,.02),M.bl,-.75,.46,-1.75).rotation.y=.4;
 for(const[x,z]of[[.7,-.9],[-.9,-.5]])add(new THREE.SphereGeometry(.32,18,12),I(0x4c6a70,{roughness:1,normalMap:tRockN}),x,.2,z).scale.y=.6;
 spot(0xffb878,1.3,9,3.2,2.2,-4.6);spot(0xffb878,1.1,9,-3.2,2.2,-4.6);
}
