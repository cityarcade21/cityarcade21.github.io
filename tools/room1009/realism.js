// Room1009 사실감(2026-12-30 룸1009호21, 사용자 결정: 방 분위기 4가지를 방문마다 무작위, 옷자락 출렁임 '보통')
// 그림자·옷 윤기·바닥 반사·비 오는 밤 창·안개 빛줄기·옷자락 출렁임. index.html loadKay가 r9Real({sc,r,cam,...},K)로 부른다
// 기본은 옛날 배경 + 출렁임만. 화려한 방 고정: ?look=A(스탠드)·B(네온)·C(달빛)·D(벨벳)·1(무작위), 전부 끄기: ?look=0. 시험 주소(?dbg)는 늘 옛날 배경. ?dbg면 K.rx로 값 보기. 시안: docs/mockups/room1009_real/
(()=>{const DBG=/[?&]dbg/.test(location.search);
const LOOKS={"A":{"key":{"p":[2.6,3.6,4.2],"c":16769213,"i":0.95},
"hemi":[16771798,3810328,0.34],"pk":[16752736,0.25],"rim":[16756848,0.3,[2.5,2.6,-4]],"lamp":[16758117,1.7],"stand":16768160,"env":[1708556,[[16767392,5,3,3,4,3,3],[6980784,2.2,3,4,-5,2,-2],[16777215,3,2,1,0,5,2]]],"envI":0.7,"sky":["#0b1020","#1a2036","#3a3348"],"bld":["#121726","#0d111d","#080b14"],"win":["#ffd58a","#ffc06a","#fff0c8"],"bok":["#ffb04a","#ff8a3a","#ffd890"],"frame":4861210,"wall":7031352,"cur":[8014384,0.34],"floor":[5911840,0.68,0.38,0.006],"plank":1},
"B":{"key":{"p":[-3,3.2,3.8],"c":16766702,"i":0.7},
"hemi":[13615359,2756672,0.36],"pk":[16723866,1.5],"rim":[3328255,1.7,[2.8,2.4,-3.4]],"lamp":[3127551,1.5],"env":[788504,[[16726688,6,2,4,-4,1,2],[3195135,6,2,4,4,1,1],[16777215,2.5,2,1,0,5,3]]],"envI":0.85,"satin":0.3,"sky":["#140a2c","#2c1250","#5a1e6a"],"bld":["#1a1036","#120a28","#0a0618"],"win":["#ff6ac0","#62d8ff","#ffe28a","#c08aff"],"bok":["#ff2f9a","#28c0ff","#b050ff","#ffb03a"],"frame":1446430,"wall":3023936,"cur":[2366010,0.26,0,0.06],"floor":[1380892,0.2,0.8,0.003],"seed":11},
"C":{"key":{"p":[-2.4,4.2,3.4],"c":16117237,"i":0.72},
"hemi":[12900095,1712180,0.36],"pk":[8956159,0.4],"rim":[11061503,1.7,[-1.6,3.4,-4]],"lamp":[8956671,0.7],"env":[791072,[[12375295,5,3,4,-4,3,-1],[16769728,1.8,2,2,4,1,3],[16777215,3,2,1,0,5,2]]],"envI":0.7,"sky":["#16233e","#2c4468","#6a86a8"],"bld":["#22344e","#182740","#0e1a2c"],"win":["#ffe8b8","#cfe2ff"],"bok":["#cfe0ff","#8fb4ff","#ffe0a8"],"frame":14212324,"wall":6056576,"cur":[15002872,0.5,0.72,-0.02],"beam":[10273023,0.2],"floor":[4739167,0.36,0.5,0.004],"seed":23,"winI":1.05},
"D":{"key":{"p":[2.2,3.2,4.4],"c":16765606,"i":0.85},
"hemi":[16767160,3147792,0.3],"pk":[16726602,0.55],"rim":[16760928,1.5,[2.2,3,-4]],"lamp":[16751178,1.7],"stand":16760952,"env":[1574408,[[16762992,6,2,3,4,2,2],[16724032,3,2,4,-4,1,1],[16777215,3,2,1,0,5,2]]],"envI":0.9,"satin":0.32,"sky":["#0a0710","#1e1018","#4a2420"],"bld":["#160e14","#0e080c","#070406"],"win":["#ffcf70","#ffb040"],"bok":["#ffb838","#ffdc80","#ff7a30"],"frame":10517048,"wall":4854816,"cur":[9048096,0.42],"floor":[1838604,0.18,0.7,0.003],"seed":37}};
function look(S,K,o){const T=THREE,{sc,r,cam}=S,V0=K.env.length;const old=[S.hemi,S.k,S.pk,S.rim,S.lamp].map(l=>[l,l.intensity,l.color.clone(),l.position.clone(),l.groundColor&&l.groundColor.clone()]);
 // 1 빛: 그림자
 r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
 const k=S.k;k.castShadow=true;k.position.set(...o.key.p);k.color.set(o.key.c);k.intensity=o.key.i;k.target.position.set(.55,1,-.4);sc.add(k.target);
 Object.assign(k.shadow.camera,{left:-1.7,right:1.7,top:1.7,bottom:-1.7,near:1,far:14});k.shadow.camera.updateProjectionMatrix();k.shadow.mapSize.set(1024,1024);k.shadow.bias=-.0006;k.shadow.normalBias=.012;k.shadow.radius=4;
 S.hemi.intensity=o.hemi[2];S.hemi.color.set(o.hemi[0]);S.hemi.groundColor.set(o.hemi[1]);
 S.pk.color.set(o.pk[0]);S.pk.intensity=o.pk[1];S.pk.position.set(-.9,1.9,.6);
 S.rim.color.set(o.rim[0]);S.rim.intensity=o.rim[1];S.rim.position.set(...(o.rim[2]||[-2,3.5,-5]));
 S.lamp.color.set(o.lamp[0]);S.lamp.intensity=o.lamp[1];S.lamp.position.set(1.35,1.25,-1.55);
 // 비치는 환경
 const es=new T.Scene();es.background=new T.Color(o.env[0]);const pn=(c,i,w,h,x,y,z)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)};
 for(const e of o.env[1])pn(...e);const pg=new T.PMREMGenerator(r);sc.environment=pg.fromScene(es,.03).texture;
 // 옷을 갈아입으면 새 재질에도 그림자·윤기를 붙인다(frame에서 조각 수·재질이 바뀐 것을 보고 부름)
 const SKINP=/^(body|head|lashes|brows|teeth|tongue|armfill)/,NOSH=/^(eyes|lashes|brows|teeth|tongue)$/,SATIN=/^(slip|robe|pajama|cocktail)$/;
 const fit=()=>{K.g.traverse(m=>{if(!m.isMesh||m.__rx===m.material)return;m.__rx=m.material;const p=m.userData.part||'',mt=m.material;m.castShadow=!NOSH.test(p)&&!(mt.transparent&&!mt.alphaTest)&&!(p=='hair'&&mt.transparent);m.receiveShadow=!NOSH.test(p);
  mt.envMapIntensity=SKINP.test(p)?o.envI*.35:p=='hair'?o.envI*.4:o.envI;if(SATIN.test(p)){mt.roughness=o.satin||.38;mt.envMapIntensity=o.envI*1.3}mt.needsUpdate=true})};
 // 4 비 오는 밤 창: 도시 불빛 + 빗방울 유리
 const add=m=>{sc.add(m);K.env.push(m)};   // K.env: 방 안 장면에서 숨기는 목록
 const cv=document.createElement('canvas');cv.width=768;cv.height=768;const x=cv.getContext('2d');let sd=o.seed||3;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;
 const g=x.createLinearGradient(0,0,0,768);g.addColorStop(0,o.sky[0]);g.addColorStop(.62,o.sky[1]);g.addColorStop(1,o.sky[2]);x.fillStyle=g;x.fillRect(0,0,768,768);
 for(let l=0;l<3;l++)for(let i=0;i<13;i++){const w=46+R()*60,h=(150+R()*330)*(1-l*.18)+(2-l)*70,X=i*62-30+R()*30,Y=768-h;x.fillStyle=o.bld[l];x.fillRect(X,Y,w,h);if(R()<.3)x.fillRect(X+w/2-2,Y-40,4,40);
   for(let a=X+6;a<X+w-8;a+=11)for(let b=Y+10;b<760;b+=15)if(R()<.46){x.fillStyle=o.win[R()*o.win.length|0];x.globalAlpha=.35+R()*.65;x.fillRect(a,b,6,8);x.globalAlpha=1}}
 x.globalCompositeOperation='lighter';for(let i=0;i<54;i++){const X=R()*768,Y=330+R()*420,q=9+R()*26,c=o.bok[R()*o.bok.length|0],G=x.createRadialGradient(X,Y,0,X,Y,q);G.addColorStop(0,c);G.addColorStop(.75,c);G.addColorStop(1,'transparent');x.globalAlpha=.2+R()*.4;x.fillStyle=G;x.beginPath();x.arc(X,Y,q,0,7);x.fill()}
 x.globalAlpha=1;const ct=new T.CanvasTexture(cv);ct.encoding=T.LinearEncoding;ct.minFilter=T.LinearFilter;ct.generateMipmaps=false;
 const rain=new T.ShaderMaterial({uniforms:{m:{value:ct},t:{value:0},b:{value:o.winI||1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec2 u;uniform sampler2D m;uniform float t,b;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
 vec3 drop(vec2 uv,float n,float sp){vec2 g=vec2(n,n*.38);vec2 id0=floor(uv*g);float c=h(vec2(id0.x,1.7));uv.y+=t*sp*(.5+c)+c;vec2 q=uv*g,id=floor(q),f=fract(q)-.5;float r=h(id);if(r<.45)return vec3(0.);
  float x=(h(id+3.)-.5)*.6;vec2 d=(f-vec2(x,(r-.5)*.5))*vec2(1.,1./.38);float a=smoothstep(.2,.05,length(d));float tr=smoothstep(.09,.02,abs(f.x-x))*smoothstep(-.1,.45,f.y-(r-.5)*.5)*.5;return vec3(d*a,a+tr*.6);}
 void main(){vec3 a=drop(u,13.,.10),c=drop(u*1.13+.3,27.,.05),e=vec3(0.);vec2 s=floor(u*95.);float q=h(s);if(q>.72){vec2 f=fract(u*95.)-.5;float z=smoothstep(.34,.12,length(f));e=vec3(f*z,z*.6);}
  vec2 of=a.xy*.32+c.xy*.2+e.xy*.12;vec3 k=vec3(0.);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)k+=texture2D(m,u-of+vec2(float(i),float(j))*.005*(1.-a.z)).rgb;k/=9.;
  float w=a.z+c.z+e.z;k*=1.35+.45*min(w,1.);k+=vec3(.05,.06,.08)*w*max(0.,.5-length(of)*3.);gl_FragColor=vec4(k*b,1.);}`});
 const WX=.52,WY=1.62,WW=1.5,WHH=1.5,wn=new T.Mesh(new T.PlaneGeometry(WW,WHH),rain);wn.position.set(WX,WY,-2.17);add(wn);
 const LN=c=>new T.Color(c).convertSRGBToLinear(),std=(c,ro,me)=>new T.MeshStandardMaterial({color:LN(c),roughness:ro,metalness:me||0,envMapIntensity:.4}),bx=(w,h,d,X,Y,Z,m)=>{const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.set(X,Y,Z);b.receiveShadow=true;add(b);return b};
 const fm=std(o.frame,.45,.2);for(const q of [-.5,0,.5])bx(q?.05:.028,WHH+.05,.07,WX+q*WW,WY,-2.15,fm);for(const q of [-.5,.18,.5])bx(WW+.05,q==.18?.028:.05,.07,WX,WY+q*WHH,-2.15,fm);bx(WW+.2,.04,.16,WX,WY-WHH/2-.03,-2.1,fm);
 S.wl.material.color.copy(LN(o.wall));S.wl.material.envMapIntensity=.25;S.wl.receiveShadow=true;sc.remove(S.glow);K.env.splice(K.env.indexOf(S.glow),1);
 bx(6,.14,.03,.55,.07,-2.18,fm);bx(6,.025,.025,.55,.78,-2.18,fm);
 // 커튼(물결 주름)
 for(const sg of [-1,1]){const w=o.cur[1],G=new T.PlaneGeometry(w,2.45,60,1),P=G.attributes.position;for(let i=0;i<P.count;i++){const X=P.getX(i);P.setZ(i,Math.sin((X/w+.5)*Math.PI*2*(w/.085))*.028+Math.sin(X*23.)*.01)}G.computeVertexNormals();
  const c=new T.Mesh(G,new T.MeshStandardMaterial({color:LN(o.cur[0]),roughness:.7,side:2,envMapIntensity:.4,transparent:!!o.cur[2],opacity:o.cur[2]||1}));c.position.set(WX+sg*(WW/2-.02+(o.cur[3]||0)),1.28,-2.04);c.receiveShadow=true;add(c)}
 // 스탠드
 if(o.stand){const X=1.12,Z=-1.75;bx(.02,1.12,.02,X,.56,Z,std(0xb08a45,.3,.8));const sh=new T.Mesh(new T.CylinderGeometry(.1,.17,.24,32,1,true),new T.MeshBasicMaterial({color:o.stand,side:2}));sh.position.set(X,1.22,Z);add(sh);S.lamp.position.set(X,1.25,Z+.28);
  hal(o.lamp[0],X,1.22,Z+.02,1.5,.5)}
 function hal(c,X,Y,Z,s,a){const q=document.createElement('canvas');q.width=q.height=128;const y=q.getContext('2d'),G=y.createRadialGradient(64,64,0,64,64,64);G.addColorStop(0,'rgba(255,255,255,1)');G.addColorStop(.3,'rgba(255,255,255,.35)');G.addColorStop(1,'rgba(255,255,255,0)');y.fillStyle=G;y.fillRect(0,0,128,128);const m=new T.Mesh(new T.PlaneGeometry(s,s),new T.MeshBasicMaterial({map:new T.CanvasTexture(q),color:c,transparent:true,opacity:a,blending:T.AdditiveBlending,depthWrite:false}));m.position.set(X,Y,Z);add(m)}
 // 안개 속 빛줄기
 if(o.beam){for(let i=0;i<3;i++){const q=new T.Mesh(new T.PlaneGeometry(.55,3.2),new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:2,uniforms:{c:{value:new T.Color(o.beam[0])},a:{value:o.beam[1]}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform vec3 c;uniform float a;void main(){float e=smoothstep(0.,.45,u.x)*smoothstep(1.,.55,u.x);gl_FragColor=vec4(c,a*e*smoothstep(0.,.9,u.y));}'}));q.position.set(.05+i*.5,1.05,-1.5+i*.12);q.rotation.z=-.42;add(q)}}
 // 3 바닥 반사: 같은 장면을 위아래로 뒤집어 작은 그림에 한 번 더 그리고 바닥에 흐리게 겹친다(한 장 늦음)
 const ra={value:o.floor[2]};
 const W=390,H=844,rt=new T.WebGLRenderTarget(W,H,{encoding:T.LinearEncoding}),fm2=S.fl.material=new T.MeshStandardMaterial({color:LN(o.floor[0]),roughness:o.floor[1],envMapIntensity:.3});S.fl.receiveShadow=true;
 fm2.onBeforeCompile=s=>{s.uniforms.rt={value:rt.texture};s.uniforms.rs={value:new T.Vector2(r.domElement.width,r.domElement.height)};s.uniforms.ra=ra;s.vertexShader='varying vec3 vW;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xyz;');
  s.fragmentShader='uniform sampler2D rt;uniform vec2 rs;uniform float ra;varying vec3 vW;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   ${o.plank?'float px=vW.x/.16,pi_=floor(px),pz=vW.z/1.1+fract(sin(pi_*12.9)*437.);float sh_=.78+.44*fract(sin(dot(vec2(pi_,floor(pz)),vec2(12.98,78.2)))*43758.5);diffuseColor.rgb*=sh_*(.95+.05*sin(vW.x*260.+sin(vW.z*2.+pi_)*1.2))*smoothstep(0.,.03,min(fract(px),1.-fract(px)))*smoothstep(0.,.006,min(fract(pz),1.-fract(pz)));':'vec2 q_=vec2(vW.x,vW.z)/.6;vec2 e_=min(fract(q_),1.-fract(q_));diffuseColor.rgb*=.75+.25*smoothstep(0.,.012,min(e_.x,e_.y));'}`)
   .replace('#include <tonemapping_fragment>',`vec2 su=gl_FragCoord.xy/rs;vec3 rf=vec3(0.);float bl=${(o.floor[3]||.006).toFixed(4)};for(int i=-2;i<=2;i++)for(int j=-1;j<=1;j++)rf+=texture2D(rt,su+vec2(float(j)*.6,float(i)*1.5)*bl).rgb;rf/=15.;gl_FragColor.rgb+=rf*ra;\n#include <tonemapping_fragment>`)};
 const rd=r.render.bind(r),lift=new T.Matrix4().makeScale(1,-1,1),keep=new T.Matrix4(),t0=performance.now();let n=0,cnt=-1,mc=0,wm=null,inR=false,slow=0,lt=0,lv=0;
 const room=v=>{inR=v;for(const [l,i,c,p,g] of old){const s=l.__n||(l.__n=[l.intensity,l.color.clone(),l.position.clone(),l.groundColor&&l.groundColor.clone()]),q=v?[i,c,p,g]:s;l.intensity=q[0];l.color.copy(q[1]);l.position.copy(q[2]);if(g)l.groundColor.copy(q[3])}};   // 방 안(그림 배경) 장면은 예전 빛 그대로
 const mirror=()=>{r.shadowMap.autoUpdate=false;S.fl.visible=false;keep.copy(k.shadow.matrix);k.shadow.matrix.multiply(lift);sc.scale.y=-1;r.setRenderTarget(rt);try{rd(sc,cam)}finally{r.setRenderTarget(null);sc.scale.y=1;S.fl.visible=true;k.shadow.matrix.copy(keep);r.shadowMap.autoUpdate=true;sc.updateMatrixWorld(true)}};
 const floorSeen=()=>{const e=Math.atan2(cam.position.y-K.cam.ly,cam.position.z)+cam.fov*Math.PI/360;return e>0&&cam.position.y/Math.tan(e)<cam.position.z+1.4};
 r.render=(a,b)=>{if(a!==sc||b!==cam)return rd(a,b);n++;const now=performance.now(),dt=now-lt;lt=now;
  // 느린 휴대폰: 1초쯤 이어서 느리면(초당 28장 밑) 반사를 두 장에 한 번 → 끄기, 그림자 다시 그리기를 두 장에 한 번. 시험 도구(?dbg)는 그대로
  if(!DBG&&dt<400){slow=dt>36?slow+1:Math.max(0,slow-2);if(slow>28&&lv<3){lv++;slow=0;if(lv==2)ra.value=0}}
  let ms=0;for(const m of K.wornM||[])if(!m.material.__sw)ms++;if(K.g.children.length!==cnt||K.wornM!==wm||ms!==mc){cnt=K.g.children.length;wm=K.wornM;fit();sway.fit();mc=0;for(const m of K.wornM||[])if(!m.material.__sw)mc++}   /* 옷을 갈아입거나 동작이 재질을 바꿔 끼우면 다시 붙임 */
  const v=!S.fl.visible;if(v!==inR)room(v);sway.step(now/1000);rain.uniforms.t.value=((now-t0)/1000)%600;
  r.shadowMap.autoUpdate=lv<3||n%2==0;rd(sc,cam);if(!inR&&ra.value&&(lv<1||n%2)&&floorSeen())mirror()};
 fit();const sway=SW(K);K.rx={o,sway,lv:()=>lv};
}

// 옷자락: 몸이 돌면 늦게 따라오며(비틀림) 퍼진다. 사용자가 고른 세기 '보통'(비틀림 .34, 퍼짐 .27이 도는 순간 최대). 허리 아래 치마 조각만
const SKIRT={slip:1,robe:1,cocktail:1,longtee:1,gown:1,piping:1,pixie:.7,bbdr:.7,skirt:.5,hoodie:.5},MAXT=.34,MAXF=.27;
function SW(K){const T=THREE,U={};for(const k of['sTw','sFl','sDx','sDz','sY0','sY1','sCx','sCz'])U[k]={value:0};U.sY1.value=1;
 const pel=K.BB&&K.BB.pelvis,v=new T.Vector3(),q=new T.Quaternion(),f=new T.Vector3();let st=null,on=false,hem=0,gain=1,L=0;
 const loc=()=>{pel.getWorldPosition(v);K.g.worldToLocal(v);return v};
 const inj=(s,k)=>{Object.assign(s.uniforms,U);s.vertexShader='uniform float sTw,sFl,sDx,sDz,sY0,sY1,sCx,sCz;\n'+s.vertexShader.replace('#include <skinning_vertex>',`#include <skinning_vertex>
 {float h=clamp((sY0-transformed.y)/sY1,0.,1.15),w=h*h;vec2 c=vec2(sCx,sCz),q=transformed.xz-c;float an=atan(q.y,q.x),a=sTw*w,cs=cos(a),sn=sin(a);q=mat2(cs,sn,-sn,cs)*q*(1.+sFl*w*(1.+.35*sin(an*7.)));transformed.xz=q+c+vec2(sDx,sDz)*w;transformed.y+=sFl*w*.14*sY1;}`)};
 const o={U,fit(){if(!pel)return;on=false;gain=0;hem=1e9;const A=[];K.g.traverse(m=>{const g=m.isMesh&&SKIRT[m.userData.part];if(!g)return;A.push(m);gain=Math.max(gain,g);m.geometry.computeBoundingBox();hem=Math.min(hem,m.geometry.boundingBox.min.y)});if(!A.length)return;on=true;
   for(const m of A){const mt=m.material;if(mt.__sw)continue;mt.__sw=1;const ob=mt.onBeforeCompile,ok=ob&&ob.toString().length>20?ob.toString():'';mt.onBeforeCompile=(s,r)=>{if(ok)ob.call(mt,s,r);inj(s)};mt.customProgramCacheKey=()=>'r9sway'+ok;mt.needsUpdate=true;
    const d=m.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,skinning:true,side:T.DoubleSide});if(mt.alphaTest){d.map=mt.map;d.alphaTest=mt.alphaTest}d.onBeforeCompile=inj;d.customProgramCacheKey=()=>'r9swayD'}},
  step(t){if(!on)return;const s=K.g.scale.y;loc();const ty=v.y+.1/s;U.sY0.value=ty;U.sY1.value=Math.max(.12/s,ty-hem);U.sCx.value=v.x;U.sCz.value=v.z;
   pel.getWorldQuaternion(q);f.set(0,0,1).applyQuaternion(q);const y=Math.atan2(f.x,f.z);pel.getWorldPosition(v);
   const dt=st?t-st.t:0;if(!st||dt>.25||dt<=0){if(!st||dt>.25)st={t,y,a:0,av:0,fl:0,x:v.x,z:v.z,dx:0,dz:0,vx:0,vz:0,om:0}}
   else{let dy=y-st.y;dy-=Math.round(dy/6.28318)*6.28318;if(Math.abs(dy)>1.2)dy=0;let mx=v.x-st.x,mz=v.z-st.z;if(Math.hypot(mx,mz)>.2)mx=mz=0;
    // a: 자락이 몸보다 뒤처진 각도. 용수철로 돌아오며 조금 지나쳤다가 멎음
    st.a-=dy;st.dx-=mx;st.dz-=mz;const N=Math.max(1,Math.ceil(dt*120)),h=dt/N;for(let i=0;i<N;i++){st.av+=(-70*st.a-7*st.av)*h;st.a+=st.av*h;st.vx+=(-90*st.dx-9*st.vx)*h;st.dx+=st.vx*h;st.vz+=(-90*st.dz-9*st.vz)*h;st.dz+=st.vz*h}
    st.om+=(Math.abs(dy)/dt-st.om)*Math.min(1,dt*7);const tf=MAXF*Math.tanh(st.om*.42+Math.abs(st.av)*.1);st.fl+=(tf-st.fl)*Math.min(1,dt*6);st.t=t;st.y=y;st.x=v.x;st.z=v.z}
   const lim=(x,m)=>m*Math.tanh(x/m);U.sTw.value=-lim(st.a,MAXT)*gain;U.sFl.value=st.fl*gain;
   // 옆으로 밀림: 세계 → 인물 자리 방향
   const ry=K.g.rotation.y,c=Math.cos(ry),n=Math.sin(ry),X=lim(st.dx,.022),Z=lim(st.dz,.022);U.sDx.value=(X*c-Z*n)/s*gain;U.sDz.value=(X*n+Z*c)/s*gain;o.st=st}};
 return o}

// 옛날 배경(민무늬 벽)이 기본이고 화려한 방은 가끔만(2027-01-01 사용자: "배경 때문에 주인공이 안 보인다, 옛날 배경으로 원복, 가끔 나오는 건 좋다"). 확률 FANCY. 옷자락 출렁임은 늘 켬
const FANCY=.1;
function plain(S,K){const r=S.r,sc=S.sc,cam=S.cam,rd=r.render.bind(r),sway=SW(K);let cnt=-1,mc=0,wm=null;
 r.render=(a,b)=>{if(a===sc&&b===cam){let ms=0;for(const m of K.wornM||[])if(!m.material.__sw)ms++;if(K.g.children.length!==cnt||K.wornM!==wm||ms!==mc){cnt=K.g.children.length;wm=K.wornM;sway.fit();mc=0;for(const m of K.wornM||[])if(!m.material.__sw)mc++}sway.step(performance.now()/1000)}return rd(a,b)};
 K.rx={sway,lv:()=>0}}
window.r9Real=(S,K)=>{const q=(location.search.match(/[?&]look=([A-D01])/)||[])[1];if(q=='0')return;let id=q=='1'?'':q;   // ?look=1: 화려한 방 무작위로 고정(시험용)
 if(!id&&(q=='1'||(!DBG&&Math.random()<FANCY))){let last='';try{last=localStorage.getItem('r9_look')||''}catch(e){}const a=Object.keys(LOOKS).filter(x=>x!==last);id=a[Math.random()*a.length|0];try{localStorage.setItem('r9_look',id)}catch(e){}}   // 바로 앞에 나온 화려한 방과 같은 것은 안 나옴
 if(id){look(S,K,LOOKS[id]);K.rx.id=id}else{plain(S,K);K.rx.id='old'}};
})();
