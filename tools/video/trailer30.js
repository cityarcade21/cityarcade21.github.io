const {chromium}=require('playwright');const fs=require('fs');
const W=+(process.argv[2]||1080),H=+(process.argv[3]||1920),ONLY=process.argv[4]?process.argv[4].split(',').map(Number):null,OUT=process.env.OUT||'r30';
const SHORT=!!process.env.SHORT,NF=SHORT?450:900,b64=f=>fs.readFileSync(f).toString('base64'),F='dep/node_modules/@fontsource/';
(async()=>{
 let src=fs.readFileSync(process.env.SRC||'game/index.html','utf8');
 src=src.replace("function frame(now){","function frame(now){if(window.__manual)return;");
 src=src.split("(typeof lk==='function'?lk():lk)").join("(typeof lk==='function'?lk(typeof m!=='undefined'?m:null):lk)");
 src=src.replace("try{window.claude?.hot?.snapshot","window.__G={player,traffic,police,parked,walker,camera,scene,renderer,keys,update,toggleFoot,spawnPolice,roadAt,placeAtNode,DIRS,HALF,RN,R0,N,marker,get stars(){return stars},set stars(v){stars=v},set boost(v){boost=v}};\ntry{window.claude?.hot?.snapshot");
 const css=`<style>[hidden]{display:none!important}
@font-face{font-family:'GB';font-weight:700;src:url(data:font/woff2;base64,${b64(F+'gowun-batang/files/gowun-batang-korean-700-normal.woff2')})}
@font-face{font-family:'CG';font-style:italic;font-weight:500;src:url(data:font/woff2;base64,${b64(F+'cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2')})}
@font-face{font-family:'CG';font-style:normal;font-weight:600;src:url(data:font/woff2;base64,${b64(F+'cormorant-garamond/files/cormorant-garamond-latin-600-normal.woff2')})}
#hud,#touch,#title,#paused,#busted,#vignette{display:none!important}
#tr{position:fixed;inset:0;pointer-events:none;overflow:hidden;color:#fff;font-family:'CG','GB',serif}
#tr-vig{position:absolute;inset:0;background:radial-gradient(95% 72% at 50% 44%,transparent 48%,rgba(10,3,24,.66) 100%)}
#tr-tint{position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,120,255,.10),rgba(255,79,163,0) 38%,rgba(255,120,90,.18));mix-blend-mode:screen}
#tr-cap{position:absolute;left:8%;right:8%;bottom:24%;opacity:0}
#tr-tag{font:italic 500 ${Math.round(W*.04)}px 'CG',serif;letter-spacing:.22em;color:#ffd9a0;display:flex;align-items:center;gap:${W*.025}px;margin-bottom:${W*.018}px}
#tr-tag:before{content:"";width:${W*.07}px;height:1px;background:#ffd9a0;opacity:.9}
#tr-word{font-size:${Math.round(W*.104)}px;line-height:1.08;font-weight:600;text-shadow:0 2px ${W*.03}px rgba(10,3,24,.85),0 0 ${W*.012}px rgba(10,3,24,.6);word-break:keep-all}
#tr-fade{position:absolute;inset:0;background:#0b0418;opacity:1}
#tr-title{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:${H*.2}px;opacity:0;background:linear-gradient(180deg,rgba(10,3,24,.82),rgba(10,3,24,.4) 36%,transparent 56%)}
#tr-title small{font:600 ${Math.round(W*.036)}px 'CG',serif;letter-spacing:.55em;margin-right:-.55em;color:#ffd9a0}
#tr-title hr{width:${W*.14}px;border:0;border-top:1px solid #ffd9a0;margin:${W*.03}px 0;opacity:.9}
#tr-title b{font-weight:600;font-size:${Math.round(W*.118)}px;line-height:.98;text-align:center;text-transform:uppercase;letter-spacing:.04em;background:linear-gradient(180deg,#fff 20%,#ffe3ef 60%,#ff8fc2 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 ${W*.028}px rgba(255,79,163,.55))}
#tr-title i{font:italic 500 ${Math.round(W*.046)}px 'CG',serif;letter-spacing:.3em;margin-top:${W*.035}px;color:#fff;opacity:0}
#tr-title u{text-decoration:none;font:600 ${Math.round(W*.04)}px 'CG',serif;letter-spacing:.5em;text-indent:.5em;margin-top:${W*.06}px;padding:.5em 1.2em;border:1px solid rgba(255,255,255,.8);opacity:0}
</style>`;
 const overlay=`<div id="tr"><div id="tr-vig"></div><div id="tr-tint"></div><div id="tr-cap"><div id="tr-tag"></div><div id="tr-word"></div></div><div id="tr-title"><small>NEW YORK CITY</small><hr><b>Manhattan<br>Night Drive</b><i>the city never sleeps</i><u>COMING SOON</u></div><div id="tr-fade"></div></div>`;
 const name='game/_r30_'+process.pid+'.html';
 fs.writeFileSync(name,'<!doctype html><html><head><meta charset="utf-8">'+css+'</head><body>'+src+overlay+'</body></html>');
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/cdnjs.*three/,r=>r.fulfill({path:'dep/node_modules/three/build/three.min.js',contentType:'text/javascript'}));
 await p.route(/jsdelivr.*GLTFLoader/,r=>r.fulfill({path:'dep/node_modules/three/examples/js/loaders/GLTFLoader.js',contentType:'text/javascript'}));
 await p.route(/fonts\./,r=>r.abort());
 await p.addInitScript(()=>{let s=20261129;Math.random=()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}});   // 찍을 때마다 같은 결과가 나오게
 await p.goto('http://127.0.0.1:8766/'+name.slice(5));
 await p.waitForFunction(()=>window.__G&&__G.walker.P&&__G.walker.P.mixer&&__G.player.parts.models&&__G.player.parts.models.length===2&&__G.player.parts.models.every(m=>m.mixer),{timeout:90000});
 await p.evaluate(l=>{document.querySelector('#start').click();window.__manual=true;if(l!=='')window.__lid=+l},process.env.LID||'');await p.waitForTimeout(500);
 await p.evaluate(SHORT=>{
  const G=__G,DT=1/30,$=s=>document.querySelector(s),V=THREE.Vector3,P=G.player,Wk=G.walker;
  const K=o=>{for(const k in G.keys)G.keys[k]=false;Object.assign(G.keys,o)};
  const sim=n=>{for(let i=0;i<n;i++)G.update(DT)};
  const clearRoad=X=>{for(const t of G.traffic)if(Math.abs(G.roadAt(t.i)-X)<1&&G.DIRS[t.d].x===0){t.i=(t.i+3)%(G.N+1);t.x=t.lx=G.roadAt(t.i);t.s=5}};
  const car=(x,z,h)=>{P.x=x;P.z=z;P.h=h;P.vx=P.vz=0;P.steer=0};
  const cam=(pos,look,fov)=>{G.camera.position.copy(pos);G.camera.lookAt(look);G.camera.fov=fov;G.camera.updateProjectionMatrix();window.__sky.position.copy(pos)};
  const fwd=h=>new V(Math.sin(h),0,Math.cos(h)),rgt=h=>new V(-Math.cos(h),0,Math.sin(h));
  const at=(o,f,r,y,h)=>new V(o.x,0,o.z).addScaledVector(fwd(h),f).addScaledVector(rgt(h),r).setY(y);
  const rel=(base,f,r,y,h)=>base.clone().addScaledVector(fwd(h),f).addScaledVector(rgt(h),r).add(new V(0,y,0));
  const hero=P.parts.models.find(m=>m.drive),man=P.parts.models.find(m=>!m.drive);
  const headOf=m=>{P.mesh.updateWorldMatrix(true,true);return m.P.B.Head.getWorldPosition(new V())};
  const whead=()=>{Wk.P.root.updateWorldMatrix(true,true);return Wk.P.B.Head.getWorldPosition(new V())};
  const ease=t=>t*t*(3-2*t),cl=(v,a,b)=>Math.max(a,Math.min(b,v));
  let capKey='';
  const cap=(tag,word,k,n)=>{const c=$('#tr-cap');if(capKey!==word){capKey=word;$('#tr-tag').textContent=tag;$('#tr-word').innerHTML=word}
    const a=cl((k-5)/10,0,1),o=cl((n-k-4)/8,0,1),e=1-Math.pow(1-a,3);c.style.opacity=Math.min(e,o);c.style.transform=`translateY(${(1-e)*26}px)`;$('#tr-word').style.letterSpacing=((1-e)*.12)+'em'};
  const SH=SHORT?[0,60,135,195,240,300,360,450]:[0,90,180,270,345,435,510,600,690,765,900],MAP=SHORT?[0,1,2,3,5,6,9]:[0,1,2,3,4,5,6,7,8,9];
  window.__gaze=()=>{const cam=G.camera,cp=cam.position,out={},Q=THREE.Quaternion,deg=v=>+(v*57.3).toFixed(0);
    const one=(tag,PP)=>{const B=PP.B,F=PP.face;if(!F||!B.Head||!B.LEye)return;PP.root.updateWorldMatrix(true,true);
      const hp=B.Head.getWorldPosition(new V()),hq=B.Head.getWorldQuaternion(new Q()),hf=new V(0,0,1).applyQuaternion(hq.clone().multiply(F.h0));
      const ep=B.LEye.getWorldPosition(new V()).add(B.REye.getWorldPosition(new V())).multiplyScalar(.5),toCam=cp.clone().sub(ep).normalize();
      const init=F.h0.clone().invert().multiply(F.rest.LEye.q),ef=new V(0,0,1).applyQuaternion(B.LEye.getWorldQuaternion(new Q()).multiply(init.invert()));
      const s=ep.clone().project(cam);
      const hi=hq.clone().multiply(F.h0).invert(),el=ef.clone().applyQuaternion(hi),cl2=toCam.clone().applyQuaternion(hi);out[tag]={eyeYawPitch:[deg(Math.atan2(el.x,el.z)),deg(Math.asin(el.y))],camYawPitch:[deg(Math.atan2(cl2.x,cl2.z)),deg(Math.asin(cl2.y))],headToCam:deg(hf.angleTo(toCam)),eyeToCam:deg(ef.angleTo(toCam)),eyeVsHead:deg(ef.angleTo(hf)),sx:(s.x+1)/2,sy:(1-s.y)/2,vis:s.z<1&&Math.abs(s.x)<1&&Math.abs(s.y)<1,dist:+ep.distanceTo(cp).toFixed(2),parent:B.LEye.parent.name}};
    one('her',hero.P);one('man',man.P);if(Wk.P.root.visible)one('walk',Wk.P);return out};
  window.__dir=i=>{
    const si=SH.findIndex((v,k)=>i>=v&&i<SH[k+1]),s=MAP[si],k=i-SH[si],n=SH[si+1]-SH[si],t=k/n;
    // 장면 전환: 어둡게 잠겼다가 밝아진다
    let f=Math.max(cl(1-k/7,0,1),cl(1-(n-1-k)/6,0,1));if(s===0)f=Math.max(cl(1-k/24,0,1),cl(1-(n-1-k)/6,0,1));if(s===9)f=Math.max(cl(1-k/7,0,1),cl((k-(n-12))/12,0,1));
    $('#tr-fade').style.opacity=f*f;if(k===0)window.__look=null;
    if(s===0){ // 강 건너에서 다가가는 스카이라인
      if(k===0){G.stars=0;K({});clearRoad(G.roadAt(4));car(G.roadAt(4)+3.5,230,Math.PI);sim(2)}
      G.update(DT);const e=ease(t);
      cam(new V(-30-e*16,13+e*6,488-e*30),new V(-74+e*14,29+e*12,375-e*70),50);cap('New York Harbor, 7:42 pm','The sun goes down.<br>The city wakes up.',k,n);
    }else if(s===1){ // 운전하는 여주인공
      if(k===0){car(G.roadAt(4)+3.5,232,Math.PI);K({KeyW:true});sim(38);if(hero.P.fs){hero.P.fs.next=n*.3/30+.05;hero.P.fs.t=0}}   // 장면 초반엔 눈을 뜨고, 시선을 옮길 때 한 번 깜빡인다
      G.update(DT);const hp=headOf(hero),cp=rel(hp,1.02-t*.14,.36-t*.22,.09,P.h);
      window.__look=m=>m===hero&&k>n*.3&&k<n*.88?rel(headOf(hero),1.02-t*.14,.36-t*.22,.09,P.h):null;
      cam(cp,hp.clone().add(new V(0,.03,0)),34);cap('Her night','Her night<br>begins',k,n);
    }else if(s===2){ // 전광판 거리를 낮게 따라가기
      if(k===0){car(G.roadAt(4)+3.5,176,Math.PI);K({KeyW:true});sim(34)}
      G.update(DT);cam(at(P,10.5-t*5.5,-1.9+t*1.1,.7+t*.35,P.h),new V(P.x,1.25,P.z),74);cap('Broadway','Racing through<br>the neon',k,n);
    }else if(s===3){ // 조수석의 남자
      G.update(DT);const hp=headOf(man),hh=headOf(hero),cp=rel(hp,1.0-t*.1,.34-t*.2,.08,P.h);
      window.__look=m=>m===man&&k>n*.2&&k<n*.8?headOf(hero):null;
      cam(cp,hp.clone().add(new V(0,.02,0)),36);cap('Together','He rides<br>beside her',k,n);
    }else if(s===4){ // 강변 도로, 현수교를 배경으로
      if(k===0){clearRoad(G.RN);car(G.RN+3.5,196,Math.PI);K({KeyW:true});sim(40)}
      G.update(DT);cam(at(P,3.5-t*1.5,-8.2+t*1.4,1.5,P.h),new V(P.x+2,1.5,P.z),64);cap('East River','Chasing the<br>river wind',k,n);
    }else if(s===5){ // 추격
      if(k===0){G.stars=3;for(let q=0;q<3;q++)G.spawnPolice();G.police.forEach((c,q)=>{c.h=P.h;c.x=P.x+(q-1)*3.4;c.z=P.z+12+q*6;c.vx=P.vx*.98;c.vz=P.vz*.98});K({KeyW:true,ShiftLeft:true});G.boost=1;sim(5)}
      G.update(DT);cam(SHORT?at(P,7.5-t*2.5,-1.6+t*.9,1.0+t*.8,P.h):at(P,7-t*2.5,3.6-t*1.2,1.1+t*.7,P.h),at(P,-7,0,1.2,P.h),78);cap('Wanted','Three stars.<br>Lose them.',k,n);
    }else if(s===6){ // 차에서 내려 걸어온다
      if(k===0){G.stars=0;sim(2);G.placeAtNode(P,4,6,3);P.vx=P.vz=0;P.speed=0;K({});G.toggleFoot();if(!Wk.P.root.visible)throw new Error('toggleFoot failed');
        Wk.h=Wk.camYaw=Math.PI;K({KeyW:true});sim(10)}
      G.update(DT);const hp=whead(),e=ease(t),cp=new V(Wk.x-.55+e*.3,.5+e*.85,Wk.z-3.3+e*1.1);
      window.__look=m=>k>n*.3?cp:null;
      cam(cp,new V(hp.x,hp.y-.42+e*.36,hp.z),46);cap('Step out','Step out<br>into the street',k,n);
    }else if(s===7){ // 달리기
      if(k===0){Wk.x=G.roadAt(4)+G.HALF+3.2;Wk.z=112;Wk.h=Wk.camYaw=Math.PI;G.boost=1;K({KeyW:true,ShiftLeft:true});sim(14)}
      G.update(DT);const hp=whead(),e=ease(t);
      cam(new V(Wk.x-3.1+e*1.2,1.15+Wk.y,Wk.z-2.2-e*1.6),new V(hp.x,hp.y-.38,hp.z),50);cap('Run','She never<br>slows down',k,n);
    }else if(s===8){ // 전광판 앞에 선 여주인공을 돌아보며
      if(k===0){K({});Wk.x=G.roadAt(4)+G.HALF+2.6;Wk.z=70;Wk.h=Wk.camYaw=Math.PI*.82;sim(16)}
      G.update(DT);const hp=whead(),a=Math.PI*.82-.9+t*1.25,cp=new V(hp.x+Math.sin(a)*1.75,hp.y+.02,hp.z+Math.cos(a)*1.75);
      window.__look=()=>k>n*.38?cp:new V(Wk.x-14,9,Wk.z-22);cam(cp,new V(hp.x,hp.y-.1,hp.z),40);cap('Never sleeps','The city that<br>never sleeps',k,n);
    }else{ // 멀어지는 차 위로 제목
      if(k===0){K({});Wk.x=P.x+1.8;Wk.z=P.z;G.toggleFoot();clearRoad(G.roadAt(4));car(G.roadAt(4)+3.5,150,Math.PI);G.boost=1;K({KeyW:true});sim(30)}
      G.update(DT);const e=ease(cl(t*1.2,0,1));
      cam(at(P,-7.5-e*5,.2,2.3+e*7.5,P.h),at(P,14,0,3+e*6,P.h),66);
      $('#tr-cap').style.opacity=0;
      const q=n/135,T=$('#tr-title'),a=cl((k-14*q)/(22*q),0,1),o=1-Math.pow(1-a,3),bb=T.querySelector('b');
      T.style.opacity=o;bb.style.transform=`scale(${1.12-.12*o})`;bb.style.letterSpacing=(.04+(1-o)*.1)+'em';
      T.querySelector('i').style.opacity=cl((k-40*q)/(16*q),0,1);T.querySelector('u').style.opacity=cl((k-58*q)/(14*q),0,1);
    }
    G.renderer.render(G.scene,G.camera);
  };
 },SHORT);
 if(process.env.STAT){
   await p.evaluate(()=>{const G=__G,P=G.player,Q=THREE.Quaternion;window.__prev={};
     window.__stat=()=>{const out={};const inv=P.parts.inner.getWorldQuaternion(new Q()).invert();
       const add=(tag,PP,ref)=>{for(const k of ['Head','Neck','Spine','Spine1','Spine2','LUpperArm','RUpperArm','LForearm','RForearm']){const b=PP.B[k];if(!b)continue;
         const q=b.getWorldQuaternion(new Q());if(ref)q.premultiply(ref);const key=tag+k,pv=window.__prev[key];if(pv)out[key]=+(pv.angleTo(q)*57.3).toFixed(1);window.__prev[key]=q}};
       for(const m of P.parts.models)add(m.drive?'her.':'man.',m.P,inv);
       if(G.walker.P&&G.walker.P.root.visible)add('walk.',G.walker.P,new Q().setFromAxisAngle(new THREE.Vector3(0,1,0),-G.walker.h));
       return out}});
   const rows=[];for(let i=0;i<NF;i++){await p.evaluate(i=>__dir(i),i);rows.push(await p.evaluate(()=>__stat()))}
   fs.writeFileSync('trailer/stat_'+process.env.STAT+'.json',JSON.stringify(rows));console.log('errs',errs.slice(0,3));await b.close();fs.unlinkSync(name);return}
 fs.mkdirSync('trailer/'+OUT,{recursive:true});
 for(let i=0;i<NF;i++){
   await p.evaluate(i=>__dir(i),i);
   if(process.env.COVER&&ONLY&&ONLY.includes(i))await p.evaluate(pos=>{const $=s=>document.querySelector(s);$('#tr-cap').style.opacity=0;$('#tr-fade').style.opacity=0;
     const T=$('#tr-title');T.style.opacity=1;T.querySelector('b').style.transform='none';T.querySelector('b').style.letterSpacing='.04em';T.querySelector('i').style.opacity=1;T.querySelector('u').style.opacity=0;
     if(pos==='bottom'){T.style.justifyContent='flex-end';T.style.paddingTop='0';T.style.paddingBottom=(innerHeight*.2)+'px';T.style.background='linear-gradient(0deg,rgba(10,3,24,.88),rgba(10,3,24,.5) 34%,transparent 54%)'}
     else{T.style.justifyContent='flex-start';T.style.paddingBottom='0';T.style.paddingTop=(innerHeight*.17)+'px';T.style.background='linear-gradient(180deg,rgba(10,3,24,.85),rgba(10,3,24,.45) 34%,transparent 54%)'}},process.env.COVER);
   if(process.env.GAZE&&ONLY&&ONLY.includes(i))(global.__gz=global.__gz||{})[i]=await p.evaluate(()=>__gaze());
   if(!ONLY||ONLY.includes(i))await p.screenshot({path:`trailer/${OUT}/f${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:93});
 }
 if(process.env.GAZE)fs.writeFileSync('trailer/gaze_'+process.env.GAZE+'.json',JSON.stringify(global.__gz||{}));
 console.log('errs',errs.slice(0,5));await b.close();fs.unlinkSync(name);
})();
