// 두 사람을 한 화면에 (2026-12-05, 사용자: 케이가 유키를 치는 영상). run.py에 DUO=폴더/모델.json,x,z,yaw 를 주면 둘째 인물을 불러온다.
// 둘째 인물의 자리·방향은 불러올 때 한 번만 정한다(묶은 뒤 g2를 옮기면 피부가 어긋난다). 자세는 장마다 duo(F,face)로: fight()를 둘째 인물에게 적용한다.
window.loadDuo=async(url,x,z,yaw,key)=>{key=key||'B';window.__BS=window.__BS||{};if(window.__BS[key])return;const A=__S,T=A.T,sc=A.sc;const dir=url.includes('/')?url.slice(0,url.lastIndexOf('/')+1):'';
  const M=await (await fetch('/mh/'+url)).json();const g2=new T.Group();g2.scale.setScalar(0.1);g2.position.set(x,0,z);g2.rotation.y=yaw*Math.PI/180;{let mn=1e9;for(const m of M.meshes)for(const p of m.pos)mn=Math.min(mn,p[1]);g2.position.y=-mn*0.1+0.01}sc.add(g2);
  const bones=[],BB={};for(const bd of M.bones){const bn=new T.Bone();bn.name=bd.name;const ph=bd.parent?M.bones.find(q=>q.name===bd.parent).head:[0,0,0];
    bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);if(bd.parent)BB[bd.parent].add(bn);else g2.add(bn);BB[bd.name]=bn;bones.push(bn)}
  g2.updateWorldMatrix(true,true);const skel=new T.Skeleton(bones);const morphMeshes=[];const L=new T.TextureLoader();let pend=0;
  await new Promise(res=>{for(const m of M.meshes){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);if(m.n)g.setAttribute('normal',new T.Float32BufferAttribute(m.n,3));else g.computeVertexNormals();
   const mk=m.morph?Object.keys(m.morph):[];if(mk.length){g.morphAttributes.position=mk.map(k=>{const a=new Float32Array(m.pos.length*3);const M2=m.morph[k];M2.i.forEach((vi,j)=>{a[vi*3]=M2.d[j*3];a[vi*3+1]=M2.d[j*3+1];a[vi*3+2]=M2.d[j*3+2]});return new T.Float32BufferAttribute(a,3)});g.morphTargetsRelative=true}
   g.setAttribute('skinIndex',new T.Uint16BufferAttribute(m.skinIndex,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(m.skinWeight,4));
   pend++;const t=L.load('/mh/'+dir+m.tex,()=>{if(--pend==0)res()});t.encoding=T.sRGBEncoding;t.anisotropy=8;
   const mat=new T.MeshStandardMaterial({map:t,skinning:true,morphTargets:mk.length>0,roughness:m.name=='eyes'?0.2:0.75,side:(m.alpha||m.double||['teeth','tongue','shorts','tee','cap'].includes(m.name))?T.DoubleSide:T.FrontSide,transparent:m.alpha,alphaTest:m.alpha?0.35:0,depthWrite:!m.alpha||m.name=='hair'});
   if(m.name=='tee'){mat.emissive=new T.Color(0x262626);mat.emissiveMap=t;mat.roughness=0.95}
   if(m.name=='body'){mat.roughness=0.52;mat.emissive=new T.Color(0x120503);mat.emissiveMap=t}
   if(m.nrm){pend++;mat.normalMap=L.load('/mh/'+dir+m.nrm,()=>{if(--pend==0)res()});mat.normalScale.set(0.8,0.8)}
   const add=(mt,ord)=>{const me=new T.SkinnedMesh(g,mt);me.name=m.name;me.frustumCulled=false;me.renderOrder=ord;me.castShadow=!['hair','lashes','brows','eyes','teeth','tongue'].includes(m.name);me.receiveShadow=m.name!='eyes';g2.add(me);me.updateMatrixWorld(true);me.bind(skel,me.matrixWorld);if(mk.length){me.morphTargetInfluences=mk.map(()=>0);morphMeshes.push([me,mk])}};
   if(m.name=='hair'){mat.roughness=0.62;mat.transparent=false;mat.alphaTest=0.55;mat.depthWrite=true;mat.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\n if(!gl_FrontFacing) gl_FragColor.rgb*=0.45;')};const soft=mat.clone();soft.onBeforeCompile=mat.onBeforeCompile;soft.transparent=true;soft.alphaTest=0.04;soft.depthWrite=false;add(soft,5)}
   add(mat,m.order)}});
  window.__BS[key]={g2,BB,M,morphMeshes,pel0:BB.pelvis.position.clone()};if(key=='B')window.__B=window.__BS[key]};
if(window.HANDS2)HANDS2.fist={f:[[86,96,40],[88,98,42],[90,98,44],[90,98,44]],sp:0,t:[46,30,34]};   // 말아 쥔 주먹(엄지를 손가락 위로)
window.duo=(F,face,key)=>{key=key||'B';const A=window.__S,B=(window.__BS||{})[key];if(!B)return;const HN=(typeof window.DUO_HAND=='object'&&window.DUO_HAND)?window.DUO_HAND[key]:window.DUO_HAND;window.__S=Object.assign({},A,{g2:B.g2,BB:B.BB,M:B.M,morphMeshes:B.morphMeshes});
  try{for(const n in B.BB)B.BB[n].quaternion.identity();B.BB.pelvis.position.copy(B.pel0);face=face||{};for(const [me,mk] of B.morphMeshes)me.morphTargetInfluences=mk.map(k=>face[k]||0);
    B.g2.updateWorldMatrix(true,true);fight(F,{fov:24});if(window.DUO_HAND!==0){for(const s of ['l','r'])for(const f of ['index','middle','ring','pinky','thumb'])for(const j of ['01','02','03'])B.BB[f+'_'+j+'_'+s].quaternion.identity();(window.hand2||hand)('l',HN||'soft');(window.hand2||hand)('r',HN||'soft');B.g2.updateWorldMatrix(true,true)}if(window.springStep&&window.DUO_DT){const k=window.__spr;window.__sprs=window.__sprs||{};window.__spr=window.__sprs[key]||{};springStep(window.DUO_DT);window.__sprs[key]=window.__spr;window.__spr=k}}finally{window.__S=A}};
// 확인용: 케이 두 주먹(가운뎃손가락 뿌리)과 유키 머리·가슴 뼈의 실제 위치를 기록(펀치가 닿는지 재기)
window.duolog=(tag)=>{const A=__S,B=__B,T=A.T;const W=(S,n)=>{const v=new T.Vector3();S.BB[n].getWorldPosition(v);return [+v.x.toFixed(3),+v.y.toFixed(3),+v.z.toFixed(3)]};
  const L=(n,a)=>{const v=new T.Vector3(a[0],a[1],a[2]);B.BB[n].localToWorld(v);return [+v.x.toFixed(3),+v.y.toFixed(3),+v.z.toFixed(3)]};
  console.log('LOGD '+JSON.stringify({tag,yf:L('head',window.DUO_FACE||[0,0.6,0.85]),yb:L('spine_01',window.DUO_BELLY||[0,0.3,0.95]),kl:W(A,'middle_01_l'),kr:W(A,'middle_01_r'),yh:W(B,'head'),yc:W(B,'spine_02'),yp:W(B,'pelvis'),kh:W(A,'head'),yl:W(B,'middle_01_l')}))};
