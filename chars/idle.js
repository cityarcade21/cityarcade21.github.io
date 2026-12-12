/* 캐릭터 고르기 카드의 대기 동작(2026-12-08, 어려운 일 9): 카드 안에 게임 모델을 직접 그려 숨쉬기·무게 옮기기를 하다가 4~9초마다 스트레칭을 한다.
   2026-12-08 사용자 선택: 두 사람 모두 목 풀기·허리 돌리기 중 하나를 랜덤으로(WHO의 acts, 시안 docs/mockups/char_idle_stretch.mp4에 5가지가 있다).
   CharIdle(상자, 'jack'|'kay') → 상자 안 img 위에 canvas를 얹는다(모델을 다 받으면 img를 숨김). 못 받거나 WebGL이 없으면 사진 그대로.
   lib/three.min.js가 먼저 있어야 한다. 시험: window.__idle={t:초, act:'reach'|'neck'|'roll'|'side'|'twist', u:0~1}을 두면 그 순간에 멈춘다 */
(function(){
const T=THREE,D=Math.PI/180,X=new T.Vector3(1,0,0),Y=new T.Vector3(0,1,0),Z=new T.Vector3(0,0,1),_q=new T.Quaternion();
const qa=(ax,deg)=>new T.Quaternion().setFromAxisAngle(ax,deg*D),sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
// 사람마다: 모델 파일, 서 있는 자세(팔 내림·팔꿈치·다리 벌림·어깨 내림·손가락 굽힘), 화면에 담을 곳(머리 위~허벅지: 그림과 같은 비율)
const WHO={jack:{acts:['neck','twist'],tw:22,tuck:0,tf:0,file:'jack_game.json',arm:-21,fwd:-3,el:8,leg:5.5,clav:-7,hang:0,fz:-18,fin:34,asp:309/583,cut:.50},
           seonbi:{acts:['neck','twist'],tw:22,tuck:0,tf:0,file:'seonbi_game.json',arm:-21,fwd:-3,el:8,leg:5.5,clav:-7,hang:0,fz:-18,fin:34,asp:309/583,cut:.50},   // 선비(2026-12-12): 잭 몸 + 선비 옷을 합친 카드용 모델(tools/characters/seonbi_card.js)
           kay:{acts:['neck','twist'],tw:20,tuck:9,tf:0,file:'hero_game.json',arm:-31,fwd:0,el:10,leg:0,clav:0,hang:0,fz:0,fin:16,asp:284/531,cut:.47},
           blackred:{acts:['neck','twist'],tw:22,tuck:0,tf:0,file:'blackred_game.json',arm:-21,fwd:-3,el:8,leg:5.5,clav:-7,hang:0,fz:-18,fin:34,asp:309/583,cut:.50},
           pixie:{acts:['neck','twist'],tw:20,tuck:9,tf:0,file:'pixie_game.json',arm:-31,fwd:0,el:10,leg:0,clav:0,hang:0,fz:0,fin:16,asp:284/531,cut:.47,wings:1,nk:14,sb:6,wand:{r:-24,f:-30,e:118,t:-20}},
           navis:{acts:['neck','twist'],tw:20,tuck:9,tf:0,file:'navis_game.json',arm:-31,fwd:0,el:10,leg:0,clav:0,hang:0,fz:0,fin:16,asp:284/531,cut:.47},   // 네이비스(2026-12-11): 케이 값 복사   // 블랙레드(2026-12-10): 잭 값 복사. 요정(2026-12-11): 케이 값 복사
           deepdark:{acts:['neck','twist'],tw:20,tuck:9,tf:0,file:'deepdark_game.json',arm:-31,fwd:0,el:10,leg:0,clav:0,hang:0,fz:0,fin:30,fins:[12,42,34,18],pl:{r:30,f:-15,e:115,t:80},pr:{r:-5,f:35,e:135,t:-60},asp:284/531,cut:.47},   // 딥다크 손(2026-12-11 딥다크8 사용자 선택 B 우아한 손): fins=[검지,중지,약지,새끼] 굽힘. pl·pr 팔별 값 = 자세 C 왼손 허리·오른손 얼굴 옆 마법 손짓(2026-12-12 딥다크9 사용자 선택 B), 없으면 fin+3*i
           ember:{acts:['neck','twist'],tw:20,tuck:0,tf:0,file:'ember_game.json',arm:-21,fwd:-3,el:8,leg:5.5,clav:-7,hang:0,fz:-18,fin:34,asp:309/583,cut:.50}};   // 세리나(2026-12-11, 파일 이름 ember): 시안 촬영과 같은 서 있기(잭 값)   // 딥다크(2026-12-11 마녀5): 케이 값 복사
const ACTS=['reach','neck','roll','side','twist'],DUR={reach:5.2,neck:5.5,roll:4.2,side:7,twist:5.5};
const cache={};
function load(id){const W=WHO[id],dir='chars/'+id+'/';
  return cache[id]||(cache[id]=fetch(dir+W.file).then(r=>r.json()).then(M=>new Promise((res,rej)=>{const L=new T.TextureLoader(),MC={};let pend=1;const done=()=>{if(--pend===0)res(M)};M.G=[];
    for(const m of M.meshes){if(id==='kay'&&m.name==='earrings'&&!m.tex)continue;const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);
      if(m.n)g.setAttribute('normal',new T.Float32BufferAttribute(m.n,3));else g.computeVertexNormals();
      // 어깨 보정(잭, tools/characters/jack_shoulder.py): 팔을 내리면 어깨 솔기에 지는 단을 메우는 이동량. 게임(index.html kayShoulder)과 같다
      if(m.mph){const rel='morphTargetsRelative' in g;if(rel)g.morphTargetsRelative=true;g.morphAttributes.position=m.mph.map(h=>{const a=rel?new Float32Array(m.pos.length*3):Float32Array.from(m.pos.flat());h.i.forEach((v,k)=>{for(let c=0;c<3;c++)a[v*3+c]+=h.d[k*3+c]});const at=new T.Float32BufferAttribute(a,3);at.name='sh_'+h.s;return at})}
      g.setAttribute('skinIndex',new T.Uint16BufferAttribute(m.skinIndex,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(m.skinWeight,4));
      const hair=m.name==='hair',ds=!!m.alpha||!!m.double||['shorts','tee','suit'].includes(m.name),key=m.tex+(ds?'|2':'')+(m.col?'|c':'');if(m.col){const c=[];for(const v of m.col)c.push(v,v,v);g.setAttribute('color',new T.Float32BufferAttribute(c,3))}let mat=MC[key];
      if(!mat){pend++;const t=L.load(dir+m.tex,done,undefined,rej);t.encoding=T.sRGBEncoding;t.anisotropy=4;
        mat=MC[key]=new T.MeshLambertMaterial({map:t,skinning:true,side:ds?T.DoubleSide:T.FrontSide,transparent:!!m.alpha&&!hair,alphaTest:hair?.55:m.alpha?.35:0,depthWrite:!m.alpha||hair,emissive:0x262626,emissiveMap:t,morphTargets:!!m.mph,vertexColors:!!m.col})}
      M.G.push({g,mat,order:m.order||0})}
    done()})))}
function build(M,W){const root=new T.Group(),B={},BD={},bones=[];
  for(const bd of M.bones){const bn=new T.Bone();BD[bd.name]=bd;const ph=bd.parent?BD[bd.parent].head:[0,0,0];bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);(bd.parent?B[bd.parent]:root).add(bn);B[bd.name]=bn;bones.push(bn)}
  root.updateMatrixWorld(true);const sk=new T.Skeleton(bones),dir=n=>{const b=BD[n];return new T.Vector3(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2])};
  const sm2=[];
  for(const o of M.G){const me=new T.SkinnedMesh(o.g,o.mat);me.frustumCulled=false;me.renderOrder=o.order;root.add(me);me.updateMatrixWorld(true);me.bind(sk,me.matrixWorld);if(o.g.morphAttributes.position){sm2.push(me);if(!me.morphTargetInfluences)me.updateMorphTargets()}}
  const K={root,B,BD,sm:sm2,U:{},E:{},FA:{},fk:{},pel:B.pelvis.position.clone(),LEG:dir('thigh_l').length()+dir('calf_l').length()};
  for(const s of ['l','r']){K.U[s]=dir('upperarm_'+s).normalize();K.FA[s]=dir('lowerarm_'+s).normalize();K.E[s]=K.U[s].clone().cross(Z).normalize();
    const h=n=>new T.Vector3().fromArray(BD[n].head);K.fk[s]=h('pinky_01_'+s).sub(h('index_01_'+s)).normalize()}
  let top=-1e9;for(const m of M.meshes)if(m.name!=='swords')for(const p of m.pos)if(p[1]>top)top=p[1];K.top=top;   /* 등의 칼은 머리보다 높아 틀 높이에서 뺌(블랙레드) */K.hipY=BD.thigh_l.head[1];K.kneeY=BD.calf_l.head[1];
  // 요정(2026-12-11 요정13 사용자 선택): 날개 4장과 요술봉(별 봉). 게임(index.html kayInst)과 같은 모양
  if(W.wings&&B.spine_03){const wm=new T.MeshBasicMaterial({color:0xdff6ff,transparent:true,opacity:.34,side:T.DoubleSide,depthWrite:false}),em=new T.LineBasicMaterial({color:0xffffff,transparent:true,opacity:.75}),u=.95,wg=new T.Group();
    for(const sg of[1,-1])for(const [len,wid,ang,dy] of [[4.6,1.5,.55,.3],[3.4,1.1,-.35,-.7]]){const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(len*.3,wid,len*.85,wid*1.1,len,wid*.2);sh.bezierCurveTo(len*.9,-wid*.5,len*.4,-wid*.5,0,0);
      const w=new T.Group();w.add(new T.Mesh(new T.ShapeGeometry(sh,10),wm),new T.LineLoop(new T.BufferGeometry().setFromPoints(sh.getPoints(14).map(q=>new T.Vector3(q.x,q.y,0))),em));w.children.forEach(o=>{o.frustumCulled=false;o.renderOrder=9});
      w.scale.set(sg*u,u,u);w.rotation.z=sg*ang;w.rotation.y=sg*.5;w.position.set(sg*.3*u,dy*u,-1.1*u);wg.add(w)}
    B.spine_03.add(wg)}
  if(W.wand&&B.hand_r){const h=n=>new T.Vector3().fromArray(BD[n].head),hd=dir('hand_r').normalize(),fk=K.fk.r,palm=hd.clone().applyAxisAngle(fk,-Math.PI/2);K.hd=hd;
        const Lw=2.3,lm=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e}),wd=new T.Group(),sf=new T.Mesh(new T.CylinderGeometry(.04,.05,Lw+.45,8),lm(0xe9edf5,0x666b77)),sh=new T.Shape();sf.position.y=(Lw-.45)/2;
        for(let i=0;i<10;i++){const r=i%2?.2:.46,a=i*Math.PI/5+Math.PI/2;sh[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}
        const st=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.1,bevelEnabled:true,bevelThickness:.04,bevelSize:.04,bevelSegments:1}),lm(0xffe9a0,0x9a7a2c));st.position.set(0,Lw+.36,-.05);
        const gc=document.createElement('canvas');gc.width=gc.height=64;const gx=gc.getContext('2d'),gg=gx.createRadialGradient(32,32,0,32,32,32);gg.addColorStop(0,'rgba(255,255,255,1)');gg.addColorStop(.25,'rgba(255,255,255,.55)');gg.addColorStop(1,'rgba(255,255,255,0)');gx.fillStyle=gg;gx.fillRect(0,0,64,64);
        const gl=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(gc),color:0xffe7a0,transparent:true,opacity:.4,blending:T.AdditiveBlending,depthWrite:false}));gl.scale.set(1.6,1.6,1);gl.position.y=Lw+.36;gl.renderOrder=10;
        wd.add(sf,st,gl);wd.children.forEach(o=>{o.frustumCulled=false});
    wd.position.copy(h('middle_01_r').add(palm.multiplyScalar(.2)).add(hd.clone().multiplyScalar(.02)).sub(h('hand_r')));wd.quaternion.setFromUnitVectors(Y,fk.clone().negate());wd.scale.setScalar(1.2);B.hand_r.add(wd)}
  return K}
// 한 순간의 자세. t: 흐른 시간(초), a: 지금 하는 스트레칭 이름(없으면 null), u: 그 진행(0~1)
function pose(K,W,t,a,u,ph){const B=K.B,e=a?sm(u/.22)*sm((1-u)/.22):0;
  const s=Math.sin((t+ph)*6.2832/6.5)*(1-.7*e),br=.5-.5*Math.cos((t+ph)*6.2832/3.8);            // 무게 옮기기, 숨
  let dx=.16*s,roll=1.2*s,sp=[-1.1*br,1.0*s,-1.6*s],hd=[.6*br,-.8*s,.9*s],cl={l:[.9*br,0],r:[.9*br,0]},fin=W.fin;
  const A={l:W.pl?{...W.pl}:{r:W.arm,f:W.fwd,e:W.el,t:0},r:W.pr?{...W.pr}:W.wand?{r:W.wand.r,f:W.wand.f,e:W.wand.e,t:W.wand.t}:{r:W.arm,f:W.fwd,e:W.el,t:0}};let hang=W.hang;   // wand: 요술봉을 쥔 오른팔은 들어 올린 자세
  if(a==='reach'){const k=sm((u-.08)/.3)*sm((1-u)/.3),st=1+.04*Math.sin(u*40)*k;                    // 기지개: 두 팔을 위로 쭉
    for(const n of ['l','r']){A[n].r+=(118-W.arm)*k*st;A[n].f+=10*k+55*Math.sin(Math.PI*k);A[n].e+=(78-W.el)*k;cl[n][0]+=12*k}
    sp[0]-=7*k;hd[0]-=11*k;fin=W.fin*(1-k)+4*k;hang*=1-k}
  else if(a==='neck'){const k=Math.sin(u*6.2832)*e;hd[2]+=24*k;hd[1]+=4*k;sp[2]-=2*k;cl.l[0]-=3*Math.max(0,k);cl.r[0]-=3*Math.max(0,-k)}   // 목 풀기: 좌우로 기울임
  else if(a==='roll'){const g=u*12.566;for(const n of ['l','r']){cl[n][0]+=9*Math.sin(g)*e+4*e;cl[n][1]+=10*Math.cos(g)*e}sp[0]-=2*Math.sin(g)*e;hd[0]+=2*Math.sin(g)*e}   // 어깨 돌리기 두 번
  else if(a==='side'){const k0=Math.sin(u*6.2832),k=Math.sign(k0)*sm(Math.abs(k0)*1.6)*e,up=k>0?'l':'r',m=Math.abs(k);                  // 옆구리 늘리기: 한 팔 위로, 몸은 반대쪽으로
    A[up].r+=(128-W.arm)*m;A[up].f+=8*m+50*Math.sin(Math.PI*m);A[up].e+=(72-W.el)*m;cl[up][0]+=12*m;sp[2]-=11*k;hd[2]-=6*k;dx+=.1*k;roll+=1.5*k;if(up==='l')hang=[1-m,1];else hang=[1,1-m]}
  else if(a==='twist'){const k=Math.sin(u*6.2832)*e;sp[1]+=W.tw*k;hd[1]+=9*k;for(const n of ['l','r']){A[n].r-=W.tuck*e;A[n].f-=(n==='l'?1:-1)*W.tf*k}}   // 허리 돌리기
  for(const n in B)B[n].quaternion.identity();
  const ab=Math.atan2(-dx,K.LEG)/D;B.pelvis.position.set(K.pel.x+dx,K.pel.y,K.pel.z);B.pelvis.quaternion.copy(qa(Z,roll));const pinv=B.pelvis.quaternion.clone().invert();
  for(const [n,sg] of [['l',1],['r',-1]]){B['thigh_'+n].quaternion.copy(pinv).multiply(qa(Z,ab-sg*W.leg));B['foot_'+n].quaternion.copy(qa(Z,-ab+sg*W.leg));
    B['clavicle_'+n].quaternion.copy(qa(Z,sg*(W.clav+cl[n][0]))).multiply(qa(Y,sg*(cl[n][1]+(W.sb||0))));   // sb: 어깨를 뒤로 젖힘(요정 6도, 게임 KA.pixie.sb와 같은 값)
    const a2=A[n],shw=Math.min(1.15,Math.max(0,-(a2.r+W.clav+cl[n][0])/28));for(const me of K.sm)me.morphTargetInfluences[n==='l'?0:1]=shw;   // 팔을 내린 만큼 어깨 보정을 섞는다(서 있는 자세 1, 팔을 들면 0)
    B['upperarm_'+n].quaternion.copy(qa(Y,-sg*a2.f)).multiply(qa(Z,sg*a2.r)).multiply(qa(K.U[n],sg*a2.t));B['lowerarm_'+n].quaternion.copy(qa(Z,sg*W.fz*(Array.isArray(hang)?hang[n==='l'?0:1]:1))).multiply(qa(K.E[n],a2.e-39));   // fz: 아래팔을 안쪽으로 접음(게임 KA.jack.fz와 같은 값, 팔꿈치가 벌어져 보이지 않게)
    ['index','middle','ring','pinky'].forEach((f,i)=>{for(const [j,k] of [['01',.9],['02',1.1],['03',.8]])B[f+'_'+j+'_'+n].quaternion.setFromAxisAngle(K.fk[n],sg*((W.wand&&n==='r'?78:W.fins?W.fins[i]*fin/W.fin:fin+3*i))*k*D)})}
  if(K.hd)for(const j of ['01','02','03'])B['thumb_'+j+'_r'].quaternion.setFromAxisAngle(K.hd,-22*D).multiply(qa(K.fk.r,-14));
  for(const n of ['spine_01','spine_02','spine_03'])B[n].quaternion.copy(qa(Y,sp[1]/3)).multiply(qa(Z,sp[2]/3)).multiply(qa(X,sp[0]/3));
  const nk=W.nk||0;   // nk: 목을 뒤로 세우는 각도(요정 14도, 게임 KA.pixie.nk와 같은 값)
  B.neck_01.quaternion.copy(qa(Y,hd[1]*.4)).multiply(qa(Z,hd[2]*.4)).multiply(qa(X,hd[0]*.4-nk));B.head.quaternion.copy(qa(Y,hd[1]*.6)).multiply(qa(Z,hd[2]*.6)).multiply(qa(X,hd[0]*.6+nk));
  if(W.hang){K.root.updateMatrixWorld(true);   // 아래팔이 똑바로 아래로 늘어지게(잭의 확정 자세). 팔을 쓰는 동작에서는 그만큼 푼다
    [['l',0],['r',1]].forEach(([n,i])=>{const w=Array.isArray(hang)?hang[i]:hang;if(w<=0)return;const lo=B['lowerarm_'+n],hp=B['hand_'+n].getWorldPosition(new T.Vector3()),f=hp.sub(lo.getWorldPosition(new T.Vector3())).normalize();
      const q=new T.Quaternion().setFromUnitVectors(f,new T.Vector3(0,-1,0)),bw=lo.getWorldQuaternion(new T.Quaternion()),pw=lo.parent.getWorldQuaternion(new T.Quaternion()).invert(),tg=pw.multiply(q.multiply(bw));lo.quaternion.slerp(tg,w)})}
}
/* 고른 카드만 3D(2026-12-11 사용자 선택, 시안 docs/mockups/char_grid.jpg): 인물이 늘어도 3D 화면이 하나뿐이게 CharIdleStop으로 앞 카드를 끄고 사진으로 돌린다 */
window.CharIdleStop=function(box){const H=box._ci;if(!H)return;box._ci=null;H.on=false;if(H.cv)H.cv.remove();if(H.r){H.r.dispose();try{H.r.forceContextLoss()}catch(e){}}const img=box.querySelector('img');if(img)img.style.visibility=''};
window.CharIdle=function(box,id){const W=WHO[id],img=box.querySelector('img');if(!W||!window.WebGLRenderingContext||box._ci)return;const H=box._ci={on:true};
  load(id).then(M=>{if(!H.on)return;const K=build(M,W),cv=document.createElement('canvas');let r;try{r=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true})}catch(e){return}H.r=r;H.cv=cv;
    r.outputEncoding=T.sRGBEncoding;r.setClearColor(0,0);const sc=new T.Scene();sc.add(K.root);sc.add(new T.HemisphereLight(0xffffff,0x8d8a9c,.78));const dl=new T.DirectionalLight(0xfff3e6,.5);dl.position.set(-4,7,10);sc.add(dl);
    // 그림과 같은 틀: 위는 머리 꼭대기, 아래는 허벅지. 가로는 팔을 드는 동작이 잘리지 않게 그림보다 넓게(상자 밖으로 넘쳐 그린다)
    const WIDE=1.9,TALL=1.3,y1=K.top+.25,y0=K.hipY-(K.hipY-K.kneeY)*W.cut,h=y1-y0,cam=new T.PerspectiveCamera(13,1,1,400),dist=h/2/Math.tan(6.5*D);
    const cy=(y0+y1)/2+h*(TALL-1)/2;cam.position.set(0,cy,dist);cam.lookAt(0,cy,0);cam.fov=2*Math.atan(Math.tan(6.5*D)*TALL)/D;
    cv.style.cssText='position:absolute;bottom:0;left:50%;height:'+TALL*100+'%;transform:translateX(-50%);pointer-events:none';box.style.position='relative';
    const fit=()=>{const H=box.clientHeight;if(!H)return false;const dpr=Math.min(2,window.devicePixelRatio||1),w=Math.min(box.clientWidth||1e9,H*W.asp*WIDE);r.setPixelRatio(dpr);r.setSize(w,H*TALL,false);cv.style.width=w+'px';cam.aspect=w/(H*TALL);
      const k=Math.min(1,w/(H*W.asp*1.06));cam.zoom=k;cam.position.y=cy+(h*TALL/k-h*TALL)/2;cam.updateProjectionMatrix();return true};   // 카드가 좁으면(작은 휴대폰) 몸이 좌우로 잘리지 않게 줄이고 아래를 맞춘다. 1.06: 동작 중 몸이 사진 폭보다 넓어지는 최대치(잰 값 1.04)
    const ph=id==='kay'?1.9:0;let t0=0,last=0,act=null,at=0,next=2.5+Math.random()*3+(id==='kay'?3.5:0),prev='',shown=false,size=0;
    const tick=ms=>{if(!H.on)return;requestAnimationFrame(tick);if(!box.isConnected||!box.offsetParent)return;if(ms-last<30)return;const dt=Math.min(.1,(ms-last)/1000);last=ms;
      if(size!==box.clientHeight){if(!fit())return;size=box.clientHeight}
      let t=t0+=dt,a=act,u=0;const F=window.__idle;
      if(F){t=F.t||0;a=F.act||null;u=F.u||0}
      else if(act){u=(t-at)/DUR[act];if(u>=1){act=a=null;u=0;next=t+4+Math.random()*5}}
      else if(t>next){const L=W.acts||ACTS;do{act=L[Math.random()*L.length|0]}while(L.length>1&&act===prev);prev=act;at=t;a=act;u=0}
      pose(K,W,t,a,u,ph);r.render(sc,cam);if(!shown){shown=true;box.appendChild(cv);if(img)img.style.visibility='hidden'}};
    requestAnimationFrame(tick)}).catch(()=>{})};
})();
