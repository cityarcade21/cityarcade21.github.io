// ---- quality upgrades (applied once)
window.ENH=+(window.ENH??1);
window.enhance=()=>{const {r,sc,g2,T,k,M}=__S;if(window.__enh)return;window.__enh=1;
 r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.NoToneMapping;
 k.castShadow=true;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-1.5,right:1.5,top:2.2,bottom:-0.4,near:0.5,far:20});k.shadow.camera.updateProjectionMatrix();k.shadow.bias=-0.0004;k.shadow.normalBias=0.03;k.target.position.set(0.55,0.8,0);sc.add(k.target);
 __S.floor.receiveShadow=true;__S.pan.forEach(p=>p.material.toneMapped=false);
 const rim=new T.DirectionalLight(0xe8f0ff,0.7);rim.position.set(-2,3.5,-5);rim.target.position.set(0.55,1,0);sc.add(rim,rim.target);__S.rim=rim;
 // contact shadow blob under feet
 const cv=document.createElement('canvas');cv.width=cv.height=128;const c=cv.getContext('2d');const gr=c.createRadialGradient(64,64,4,64,64,64);gr.addColorStop(0,'rgba(0,0,0,0.55)');gr.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=gr;c.fillRect(0,0,128,128);
 const blob=new T.Mesh(new T.PlaneGeometry(0.9,0.55),new T.MeshBasicMaterial({map:new T.CanvasTexture(cv),transparent:true,depthWrite:false}));blob.rotation.x=-Math.PI/2;blob.position.set(0.55,0.004,0.02);sc.add(blob);__S.blob=blob;
 const noiseTex=(n,amp,fine)=>{const cv=document.createElement('canvas');cv.width=cv.height=n;const c=cv.getContext('2d');const id=c.createImageData(n,n);
   for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=(y*n+x)*4;const w=fine?((x%4<2)^(y%4<2)?1:-1)*0.5:0;const v=(Math.random()-0.5)*amp+w*amp;id.data[i]=128+v;id.data[i+1]=128+((Math.random()-0.5)*amp-w*amp);id.data[i+2]=255;id.data[i+3]=255}
   c.putImageData(id,0,0);const t=new T.CanvasTexture(cv);t.wrapS=t.wrapT=T.RepeatWrapping;return t};
 g2.traverse(o=>{if(!o.isSkinnedMesh)return;const m=o.material;o.castShadow=!['hair','lashes','brows','cap','eyes','teeth','tongue'].includes(o.name);o.receiveShadow=o.name!='eyes';
  if(o.name=='body'){m.roughness=0.52;m.emissive=new T.Color(0x120503);m.emissiveMap=m.map;m.envMapIntensity=0.3}
  if(o.name=='tee'){m.emissive.setHex(0x262626);m.roughness=0.95;m.normalMap=noiseTex(256,60,false);m.normalMap.repeat.set(24,24);m.normalScale.set(0.1,0.1)}
  if(o.name=='shorts'){m.roughness=0.82;m.normalMap=noiseTex(256,50,false);m.normalMap.repeat.set(30,30);m.normalScale.set(0.08,0.08)}
  if(o.name.startsWith('armor')||o.name.startsWith('gear')){m.metalness=0.55;m.roughness=0.38;m.emissive=new T.Color(0x08090c)}   // 베가 장갑판(2026-12-11)
  if(o.name=='earrings'){m.metalness=0.4;m.roughness=0.28;m.emissive=new T.Color(0x2a1d05)}
  if(o.name=='cap'){m.roughness=0.85;m.normalMap=noiseTex(256,70,true);m.normalMap.repeat.set(16,16);m.normalScale.set(0.15,0.15)}
  if(o.name=='hair'&&!window.__hairDone){window.__hairDone=1;const img=m.map.image;const cv=document.createElement('canvas');cv.width=img.width;cv.height=img.height;const c=cv.getContext('2d');c.filter='saturate(0.78) brightness(1.04)';c.drawImage(img,0,0);
    const t=new T.CanvasTexture(cv);t.encoding=T.sRGBEncoding;t.anisotropy=8;t.flipY=m.map.flipY;g2.traverse(h=>{if(h.isSkinnedMesh&&h.name=='hair'){h.material.map=t;h.material.roughness=h.userData.rough??0.38;h.material.needsUpdate=true}})}
  m.needsUpdate=true});
 // upper teeth: bring slightly forward/down so they show past the inner-mouth surface
 g2.traverse(o=>{if(o.isSkinnedMesh&&o.name=='teeth'&&!o.geometry.__fix){o.geometry.__fix=1;const p=o.geometry.attributes.position;let ymid=6.94;for(let i=0;i<p.count;i++){if(p.getY(i)>ymid){p.setZ(i,p.getZ(i)+0.045);p.setY(i,p.getY(i)-0.03)}}p.needsUpdate=true}});
};
// ---- hands
window.HANDS={relax:{f:[12,16,20,24],t:8,s:0},fist:{f:[95,100,100,100],t:45,s:0},v:{f:[0,0,90,92],t:45,s:12},thumb:{f:[95,100,100,100],t:-15,s:0,ext:1},point:{f:[0,88,90,92],t:40,s:0},open:{f:[2,3,4,5],t:0,s:6},soft:{f:[25,32,38,44],t:18,s:0}};
window.hand=(s,name)=>{const {BB,qa,T,M}=__S;const H=HANDS[name]||HANDS.relax;const bh=n=>{const b=M.bones.find(x=>x.name===n);return new T.Vector3(...b.head)};const bt=n=>{const b=M.bones.find(x=>x.name===n);return new T.Vector3(...b.tail)};
 const kn=bh('pinky_01_'+s).sub(bh('index_01_'+s)).normalize();const sg=s=='l'?1:-1;
 ['index','middle','ring','pinky'].forEach((f,i)=>{const c=H.f[i];const d=bt(f+'_01_'+s).sub(bh(f+'_01_'+s)).normalize();const nrm=new T.Vector3().crossVectors(d,kn).normalize();
   const spr=H.s*(f=='index'?1:f=='middle'?-0.3:f=='ring'?-0.6:-1);
   BB[f+'_01_'+s].quaternion.copy(qa(nrm,sg*spr)).multiply(qa(kn,sg*c*0.9));BB[f+'_02_'+s].quaternion.copy(qa(kn,sg*c*1.1));BB[f+'_03_'+s].quaternion.copy(qa(kn,sg*c*0.8))});
 const td=bt('thumb_02_'+s).sub(bh('thumb_02_'+s)).normalize();const pal=bh('middle_01_'+s).sub(bh('hand_'+s)).normalize();const tax=new T.Vector3().crossVectors(td,pal).normalize();
 BB['thumb_01_'+s].quaternion.copy(qa(pal,sg*H.t*(window.TA??1)));BB['thumb_02_'+s].quaternion.copy(qa(tax,H.t*(window.TB??0.6)));BB['thumb_03_'+s].quaternion.copy(qa(tax,H.t*(window.TB??0.6)))};
// ---- expression presets
window.FACES={
 neutral:{'mouth-corner-puller':0.12},
 smile:{'mouth-corner-puller':0.65,'mouth-elevation':0.15,'eye-left-slit':0.15,'eye-right-slit':0.15},
 grin:{'mouth-corner-puller':0.9,'mouth-elevation':0.3,'mouth-open':0.28,'mouth-upward-retraction':0.35,'eye-left-slit':0.45,'eye-right-slit':0.45,'eyebrows-left-up':0.2,'eyebrows-right-up':0.2},
 smug:{'mouth-corner-puller':0.35,'eye-left-slit':0.35,'eye-right-slit':0.35,'eyebrows-left-up':0.5,'eyebrows-right-down':0.25},
 wink:{'mouth-corner-puller':0.8,'mouth-elevation':0.2,'eye-left-closure':0.95,'eyebrows-left-down':0.3,'eye-right-slit':0.15},
 surprise:{'eye-left-opened-up':1.0,'eye-right-opened-up':1.0,'eyebrows-left-up':1.1,'eyebrows-right-up':1.1,'eyebrows-left-inner-up':0.4,'eyebrows-right-inner-up':0.4,'mouth-open':0.32,'mouth-pursing':0.25},
 angry:{'eyebrows-left-down':1.6,'eyebrows-right-down':1.6,'eye-left-slit':0.5,'eye-right-slit':0.5,'mouth-depression-retraction':0.8,'nose-left-elevation':0.8,'nose-right-elevation':0.8,'nose-left-dilatation':0.5,'nose-right-dilatation':0.5},
 sad:{'eyebrows-left-inner-up':1.2,'eyebrows-right-inner-up':1.2,'eye-left-slit':0.35,'eye-right-slit':0.35,'mouth-depression':0.75,'mouth-compression':0.3},
 focus:{'eyebrows-left-down':0.45,'eyebrows-right-down':0.45,'eye-left-slit':0.25,'eye-right-slit':0.25,'mouth-compression':0.3},
 cheer:{'mouth-corner-puller':0.9,'mouth-elevation':0.3,'mouth-open':0.5,'mouth-upward-retraction':0.35,'eyebrows-left-up':0.6,'eyebrows-right-up':0.6,'eye-left-slit':0.35,'eye-right-slit':0.35}};
