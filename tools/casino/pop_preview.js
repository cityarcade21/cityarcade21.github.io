const {chromium}=require('playwright');const fs=require('fs');
const DPR=+process.argv[2]||1;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:DPR});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8811/casino/');await p.waitForTimeout(3000);await p.click('#ttlGo');await p.waitForTimeout(9000);
await p.evaluate(()=>{
 window.U={uRim:{value:0},uRimC:{value:new THREE.Color(1,.72,.55)},uSat:{value:1},uGain:{value:1},uGam:{value:1}};
 window.BLOBS=[];
 const cv=document.createElement('canvas');cv.width=cv.height=128;const x=cv.getContext('2d');const gr=x.createRadialGradient(64,64,4,64,64,64);gr.addColorStop(0,'rgba(0,0,0,.75)');gr.addColorStop(.6,'rgba(0,0,0,.35)');gr.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=gr;x.fillRect(0,0,128,128);
 const bt=new THREE.CanvasTexture(cv);
 FIGS.forEach(g=>{if(!g.model)return;g.model.traverse(n=>{if(!n.isMesh)return;const m=n.material;m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);
   s.fragmentShader='uniform float uRim,uSat,uGain,uGam;uniform vec3 uRimC;\n'+s.fragmentShader.replace('#include <tonemapping_fragment>',
   `{vec3 c=gl_FragColor.rgb;float l=dot(c,vec3(.3,.59,.11));c=max(mix(vec3(l),c,uSat),0.);c=pow(c,vec3(uGam))*uGain;
     vec3 nn=normalize(normal);float f=pow(1.-clamp(dot(nn,normalize(vViewPosition)),0.,1.),4.0);f*=.6+.4*nn.y;c+=uRimC*f*uRim;gl_FragColor.rgb=c;}
    #include <tonemapping_fragment>`)};m.needsUpdate=true});
  const bl=new THREE.Mesh(new THREE.PlaneGeometry(1.1,1.1),new THREE.MeshBasicMaterial({map:bt,transparent:true,depthWrite:false}));bl.rotation.x=-Math.PI/2;bl.position.y=.02;bl.visible=false;g.add(bl);BLOBS.push(bl)});
 window.SHOT=(pos,look,v)=>{U.uRim.value=v.rim||0;U.uSat.value=v.sat||1;U.uGain.value=v.gain||1;U.uGam.value=v.gam||1;BLOBS.forEach(b=>b.visible=!!v.blob);
  if(typeof kay!=='undefined')kay.visible=false;
  cam.position.set(...pos);cam.lookAt(...look);cam.updateMatrixWorld();R.render(scene,cam);return R.domElement.toDataURL('image/jpeg',.93)};
});
await p.waitForTimeout(500);
const V={1:{},2:{rim:1.7},3:{sat:1.15,gain:1.32,gam:.9},4:{rim:1.5,sat:1.15,gain:1.28,gam:.9,blob:1}};
const VIEWS={d:[[0,1.45,-3.9],[0,1.3,-6.6]],l:[[-1.5,1.6,1.6],[-1.5,1.0,-3.3]],v:[[-17.2,1.5,-.5],[-21.4,1.15,-.5]]};
for(const k in V)for(const w in VIEWS){const d=await p.evaluate(([a,b,v])=>SHOT(a,b,v),[VIEWS[w][0],VIEWS[w][1],V[k]]);fs.writeFileSync(`${w}${k}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
await b.close()})();
