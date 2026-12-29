// 시안용 사실감 효과. S0 = {sc,r,cam,k,pk,rim,lamp,fl,wl,glow}
window.RX=function(o){const T=THREE,S=K.__s,{sc,r,cam}=S;
 const old=S.old||(S.old={k:S.k.intensity,h:S.hemi.intensity,pk:S.pk.intensity,rim:S.rim.intensity,lamp:S.lamp.intensity});
 // 1 빛: 그림자
 r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
 const k=S.k;k.castShadow=true;k.position.set(...o.key.p);k.color.set(o.key.c);k.intensity=o.key.i;k.target.position.set(.55,1,-.4);sc.add(k.target);
 Object.assign(k.shadow.camera,{left:-1.7,right:1.7,top:1.7,bottom:-1.7,near:1,far:14});k.shadow.camera.updateProjectionMatrix();k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0006;k.shadow.normalBias=.012;k.shadow.radius=4;
 S.hemi.intensity=o.hemi[2];S.hemi.color.set(o.hemi[0]);S.hemi.groundColor.set(o.hemi[1]);
 S.pk.color.set(o.pk[0]);S.pk.intensity=o.pk[1];S.pk.position.set(-.9,1.9,.6);
 S.rim.color.set(o.rim[0]);S.rim.intensity=o.rim[1];S.rim.position.set(...(o.rim[2]||[-2,3.5,-5]));
 S.lamp.color.set(o.lamp[0]);S.lamp.intensity=o.lamp[1];S.lamp.position.set(1.35,1.25,-1.55);
 // 비치는 환경
 const es=new T.Scene();es.background=new T.Color(o.env[0]);const pn=(c,i,w,h,x,y,z)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)};
 for(const e of o.env[1])pn(...e);const pg=new T.PMREMGenerator(r);sc.environment=pg.fromScene(es,.03).texture;
 g2t();function g2t(){K.g.traverse(m=>{if(!m.isMesh)return;m.castShadow=!(m.material.transparent&&!m.material.alphaTest)&&!/lash|brow|eye|teeth/.test(m.userData.part||'');m.receiveShadow=!/eye|lash|teeth/.test(m.userData.part||'');
  const mt=m.material,p=m.userData.part||'';mt.envMapIntensity=/body|lash|brow|teeth/.test(p)?o.envI*.35:/hair/.test(p)?o.envI*.4:o.envI;if(!/body|hair|eye|lash|brow|teeth|ear|mole|nail|armfill|tongue|tee|knit|turtle|suit|officer/.test(p)&&!mt.transparent){mt.roughness=o.satin||.38;mt.envMapIntensity=o.envI*1.3}mt.needsUpdate=true})}
 // 4 비 오는 밤 창: 도시 불빛 + 빗방울 유리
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
 const WX=.52,WY=1.62,WW=1.5,WHH=1.5,wn=new T.Mesh(new T.PlaneGeometry(WW,WHH),rain);wn.position.set(WX,WY,-2.17);sc.add(wn);
 const LN=c=>new T.Color(c).convertSRGBToLinear(),std=(c,ro,me)=>new T.MeshStandardMaterial({color:LN(c),roughness:ro,metalness:me||0,envMapIntensity:.4}),bx=(w,h,d,X,Y,Z,m)=>{const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.set(X,Y,Z);b.receiveShadow=true;sc.add(b);return b};
 const fm=std(o.frame,.45,.2);for(const q of [-.5,0,.5])bx(q?.05:.028,WHH+.05,.07,WX+q*WW,WY,-2.15,fm);for(const q of [-.5,.18,.5])bx(WW+.05,q==.18?.028:.05,.07,WX,WY+q*WHH,-2.15,fm);bx(WW+.2,.04,.16,WX,WY-WHH/2-.03,-2.1,fm);
 S.wl.material.color.copy(LN(o.wall));S.wl.material.envMapIntensity=.25;S.wl.receiveShadow=true;S.glow.visible=false;
 bx(6,.14,.03,.55,.07,-2.18,fm);bx(6,.025,.025,.55,.78,-2.18,fm);
 // 커튼(물결 주름)
 for(const sg of [-1,1]){const w=o.cur[1],G=new T.PlaneGeometry(w,2.45,60,1),P=G.attributes.position;for(let i=0;i<P.count;i++){const X=P.getX(i);P.setZ(i,Math.sin((X/w+.5)*Math.PI*2*(w/.085))*.028+Math.sin(X*23.)*.01)}G.computeVertexNormals();
  const c=new T.Mesh(G,new T.MeshStandardMaterial({color:LN(o.cur[0]),roughness:.7,side:2,envMapIntensity:.4,transparent:!!o.cur[2],opacity:o.cur[2]||1}));c.position.set(WX+sg*(WW/2-.02+(o.cur[3]||0)),1.28,-2.04);c.receiveShadow=true;sc.add(c)}
 // 스탠드
 if(o.stand){const X=1.12,Z=-1.75;bx(.02,1.12,.02,X,.56,Z,std(0xb08a45,.3,.8));const sh=new T.Mesh(new T.CylinderGeometry(.1,.17,.24,32,1,true),new T.MeshBasicMaterial({color:o.stand,side:2}));sh.position.set(X,1.22,Z);sc.add(sh);S.lamp.position.set(X,1.25,Z+.28);
  hal(o.lamp[0],X,1.22,Z+.02,1.5,.5)}
 function hal(c,X,Y,Z,s,a){const q=document.createElement('canvas');q.width=q.height=128;const y=q.getContext('2d'),G=y.createRadialGradient(64,64,0,64,64,64);G.addColorStop(0,'rgba(255,255,255,1)');G.addColorStop(.3,'rgba(255,255,255,.35)');G.addColorStop(1,'rgba(255,255,255,0)');y.fillStyle=G;y.fillRect(0,0,128,128);const m=new T.Mesh(new T.PlaneGeometry(s,s),new T.MeshBasicMaterial({map:new T.CanvasTexture(q),color:c,transparent:true,opacity:a,blending:T.AdditiveBlending,depthWrite:false}));m.position.set(X,Y,Z);sc.add(m)}
 // 안개 속 빛줄기
 if(o.beam){for(let i=0;i<3;i++){const q=new T.Mesh(new T.PlaneGeometry(.55,3.2),new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:2,uniforms:{c:{value:new T.Color(o.beam[0])},a:{value:o.beam[1]}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform vec3 c;uniform float a;void main(){float e=smoothstep(0.,.45,u.x)*smoothstep(1.,.55,u.x);gl_FragColor=vec4(c,a*e*smoothstep(0.,.9,u.y));}'}));q.position.set(.05+i*.5,1.05,-1.5+i*.12);q.rotation.z=-.42;sc.add(q)}}
 // 3 바닥 반사
 const W=390,H=844,rt=new T.WebGLRenderTarget(W,H,{encoding:T.LinearEncoding}),fm2=S.fl.material=new T.MeshStandardMaterial({color:LN(o.floor[0]),roughness:o.floor[1],envMapIntensity:.3});S.fl.receiveShadow=true;
 fm2.onBeforeCompile=s=>{s.uniforms.rt={value:rt.texture};s.uniforms.rs={value:new T.Vector2(r.domElement.width,r.domElement.height)};s.uniforms.ra={value:o.floor[2]};s.vertexShader='varying vec3 vW;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xyz;');
  s.fragmentShader='uniform sampler2D rt;uniform vec2 rs;uniform float ra;varying vec3 vW;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   ${o.plank?'float px=vW.x/.16,pi_=floor(px),pz=vW.z/1.1+fract(sin(pi_*12.9)*437.);float sh_=.78+.44*fract(sin(dot(vec2(pi_,floor(pz)),vec2(12.98,78.2)))*43758.5);diffuseColor.rgb*=sh_*(.95+.05*sin(vW.x*260.+sin(vW.z*2.+pi_)*1.2))*smoothstep(0.,.03,min(fract(px),1.-fract(px)))*smoothstep(0.,.006,min(fract(pz),1.-fract(pz)));':'vec2 q_=vec2(vW.x,vW.z)/.6;vec2 e_=min(fract(q_),1.-fract(q_));diffuseColor.rgb*=.75+.25*smoothstep(0.,.012,min(e_.x,e_.y));'}`)
   .replace('#include <tonemapping_fragment>',`vec2 su=gl_FragCoord.xy/rs;vec3 rf=vec3(0.);float bl=${(o.floor[3]||.006).toFixed(4)};for(int i=-3;i<=3;i++)for(int j=-2;j<=2;j++)rf+=texture2D(rt,su+vec2(float(j)*.6,float(i))*bl).rgb;rf/=35.;gl_FragColor.rgb+=rf*ra;\n#include <tonemapping_fragment>`)};
 const rd=S.rd||(S.rd=r.render.bind(r)),lift=new T.Matrix4().makeScale(1,-1,1),keep=new T.Matrix4();let busy=false;const t0=performance.now();
 r.render=(a,b)=>{if(a!==sc||busy)return rd(a,b);busy=true;rain.uniforms.t.value=o.time||(performance.now()-t0)/1000;
  rd(sc,cam);r.shadowMap.autoUpdate=false;S.fl.visible=false;keep.copy(k.shadow.matrix);k.shadow.matrix.multiply(lift);sc.scale.y=-1;r.setRenderTarget(rt);rd(sc,cam);r.setRenderTarget(null);sc.scale.y=1;S.fl.visible=true;k.shadow.matrix.copy(keep);
  sc.updateMatrixWorld(true);r.shadowMap.autoUpdate=true;rd(sc,cam);busy=false};
};
// 2 옷감: 몸 회전보다 늦게 따라오는 비틀림 + 퍼짐(허리 아래 높이에 따라 커짐)
window.SWAY=function(){const U=window.__SW={tw:{value:0},fl:{value:0},dx:{value:0},dz:{value:0},y0:{value:0},y1:{value:1},cx:{value:0},cz:{value:0},ph:{value:0}};
 let y0=0;const B=K.BB||{},v=new THREE.Vector3();if(B.pelvis){B.pelvis.getWorldPosition(v);K.g.worldToLocal(v)}U.y0.value=v.y+.06/K.g.scale.y;U.y1.value=.36/K.g.scale.y;U.cx.value=v.x;U.cz.value=v.z;
 K.g.traverse(m=>{if(!m.isMesh||/body|hair|eye|lash|brow|teeth|ear|mole|nail|armfill|tongue/.test(m.userData.part||'')||m.material.__sw)return;m.geometry.computeBoundingBox();if(m.geometry.boundingBox.max.y<U.y0.value-.3/K.g.scale.y)return;const mt=m.material;mt.__sw=1;const ob=mt.onBeforeCompile;mt.onBeforeCompile=(s,r)=>{ob&&ob.call(mt,s,r);Object.assign(s.uniforms,{sTw:U.tw,sFl:U.fl,sDx:U.dx,sDz:U.dz,sY0:U.y0,sY1:U.y1,sCx:U.cx,sCz:U.cz,sPh:U.ph});
  s.vertexShader='uniform float sTw,sFl,sDx,sDz,sY0,sY1,sCx,sCz,sPh;\n'+s.vertexShader.replace('#include <skinning_vertex>',`#include <skinning_vertex>
  {float h=clamp((sY0-transformed.y)/sY1,0.,1.6);float w=h*h;vec2 c=vec2(sCx,sCz),q=transformed.xz-c;float an=atan(q.y,q.x);float fd=1.+sFl*w*(1.+.35*sin(an*7.+sPh));float a=sTw*w,cs=cos(a),sn=sin(a);q=mat2(cs,sn,-sn,cs)*q*fd;transformed.xz=q+c+vec2(sDx,sDz)*w;transformed.y+=sFl*w*.35*sY1*.5;}`)};mt.customProgramCacheKey=()=>'sw';mt.needsUpdate=true})};
