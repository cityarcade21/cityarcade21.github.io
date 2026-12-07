// Pickpockets and creeps in the lobby (2026-12-07 user choice 3·1·1 + "random, very rare", mockup docs/mockups/casino_thief.png).
// Kay: a pickpocket bumps her (10% of chips, max $100) -> CATCH! within CR.catchT s gets it back + $30; a creep follows her
// (no touching) -> BACK OFF -> security takes him, a guest tips $20-40. Other guests (rarer): red ! over them, Kay runs over -> STOP HIM / HELP -> tip.
// Only ticks while Kay walks the lobby (called from stepLobby), so it pauses at tables, the bar and the VIP room.
// Voices: tools/voice/casino_crime.py makes casino/voice/<v>/<slug>.mp3 from the CRL lines below.
(function(){
const CR={catchT:1.6,kay:[360,720],guest:[600,1200],steal:.1,stealMax:100,bonus:30,thief:'Male_Adult_13',creep:'Male_Adult_06',guard:'Police_Male_06'};
const CRL={kayHey:["Hey! My chips!"],thief:["Oops, sorry."],creep:["You come here often, sweetheart?","Smile more, gorgeous.","Where are you going? Stay a while.","Nice dress. Want company?"],
 creepGo:["Fine. Whatever.","Your loss."],guard:["Got him. Nice reflexes, Kay.","I'll take it from here.","Out you go, pal."],
 praise:["Good for you, Kay.","Way to go, Kay!"],robbed:["My wallet! Stop him!"],harassed:["Leave me alone!"],thanks:["Thank you, Kay!"],gone:["He got away..."]};
const CRV={creep:'am_echo',guard:'am_onyx',thief:'am_puck'};
const SKIN_M=[[0,0,128,108],[384,0,512,108]];// male Rocketbox body texture: face/hands area (same as vip.js)
const rnd=(a,b)=>a+Math.random()*(b-a),one=a=>a[Math.random()*a.length|0];
let kayT=rnd(...CR.kay),gT=rnd(...CR.guest),F=null,E=null;
// ---- UI ----
const st=document.createElement('style');st.textContent=`
#crBtn{position:fixed;left:50%;bottom:21%;transform:translateX(-50%);z-index:7;display:none;white-space:nowrap;padding:14px 32px;border-radius:18px;font:24px Bungee;color:#2a1400;background:#ffd24a;box-shadow:0 0 24px #ffd24aaa;border:3px solid #fff;cursor:pointer}
#crBtn.red{background:#ff4a6a;color:#fff;box-shadow:0 0 24px #ff4a6aaa}
#crBar{position:fixed;left:50%;bottom:calc(21% - 16px);transform:translateX(-50%);width:240px;height:8px;border-radius:4px;background:#fff3;z-index:7;display:none}#crBar i{display:block;height:100%;background:#fff;border-radius:4px}
#crNote{position:fixed;left:14px;right:14px;top:84px;z-index:7;display:none;background:#000c;border:2px solid #ff4a6a;border-radius:14px;padding:10px 12px;font:700 14px Inter;color:#fff;line-height:1.4;pointer-events:none;text-align:center}
#crPop{position:fixed;left:50%;top:22%;transform:translateX(-50%);font:30px Bungee;color:#ff5a6a;text-shadow:0 0 12px #ff5a6a;z-index:6;pointer-events:none;opacity:0;transition:opacity .4s,top 1s}`;
document.head.appendChild(st);
const btn=document.createElement('button');btn.id='crBtn';const bar=document.createElement('div');bar.id='crBar';bar.innerHTML='<i></i>';
const note=document.createElement('div');note.id='crNote';const pop=document.createElement('div');pop.id='crPop';
document.body.append(btn,bar,note,pop);
let popT=0;function minus(n){pop.textContent='−'+fmt(n);pop.style.transition='none';pop.style.top='22%';pop.style.opacity=1;void pop.offsetWidth;pop.style.transition='';popT=1.6}
const mark=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');g.shadowColor='#ff3040';g.shadowBlur=18;g.fillStyle='#ff3a4a';g.beginPath();g.arc(64,64,44,0,7);g.fill();g.shadowBlur=0;g.fillStyle='#fff';g.font='900 64px Inter, Arial';g.textAlign='center';g.textBaseline='middle';g.fillText('!',64,68);
 const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:t,transparent:true,depthTest:false,fog:false}));sp.scale.set(.6,.6,1);sp.renderOrder=9;sp.visible=false;scene.add(sp);return sp})();
function show(txt,red,timer){btn.textContent=txt;btn.className=red?'red':'';btn.style.display='block';bar.style.display=timer?'block':'none'}
function hideUI(){btn.style.display='none';bar.style.display='none';note.style.display='none';mark.visible=false}
function say(fig,t,v,time){bubG={fig,name:''};bubTime=time||2.8;bubCool=Math.max(bubCool,5);$('npcBub').textContent=t;$('npcBub').style.display='block';if(v&&Math.random()<.6)hVoice(v,t)}
// ---- figures (loaded once, the first time an event is due) ----
function figs(){if(F)return F;F={thief:figure(CR.thief,'m'),creep:figure(CR.creep,'m'),guard:figure(CR.guard,'m')};
 for(const k in F){const f=F[k];f.visible=false;if(k!=='guard')f.ready.then(()=>vipTint(f.model,SKIN_M))}
 {const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:texText('SECURITY','#29d6ff','40px Bungee',512,80,8),transparent:true,depthTest:false,fog:false}));sp.scale.set(1.2,.19,1);sp.position.y=2.05;sp.renderOrder=8;F.guard.add(sp)}
 return F}
// hat / sunglasses so they don't look like the lobby guests (2026-12-07 user choice 3). Placed once in the idle pose, then parented to the head bone.
const GEAR={beanie:{y:.133,z:.0,r:.114,tilt:-.32},shades:{y:.103,z:.118}};
function gear(f,kind){if(f.gear||!f.model)return;const h=f.model.getObjectByName('Bip01_Head');if(!h)return;f.updateMatrixWorld(true);
 const p=new THREE.Vector3();h.getWorldPosition(p);const g=new THREE.Group(),G=GEAR[kind],blk=new THREE.MeshLambertMaterial({color:0x0a0a0d});
 if(kind==='beanie'){const m=new THREE.Mesh(new THREE.SphereGeometry(G.r,16,10,0,Math.PI*2,0,Math.PI*.55),blk);m.scale.set(1,.95,1.08);g.add(m);
  const rim=new THREE.Mesh(new THREE.CylinderGeometry(G.r*1.01,G.r*1.03,.04,16,1,true),new THREE.MeshLambertMaterial({color:0x16161a,side:THREE.DoubleSide}));rim.position.y=-.005;rim.scale.z=1.08;g.add(rim)}
 else{const gl=new THREE.MeshLambertMaterial({color:0x050507});for(const x of[-.036,.036]){const l=new THREE.Mesh(new THREE.BoxGeometry(.056,.032,.01),gl);l.position.x=x;g.add(l)}
  const br=new THREE.Mesh(new THREE.BoxGeometry(.15,.008,.008),gl);br.position.y=.012;g.add(br);for(const x of[-.073,.073]){const a=new THREE.Mesh(new THREE.BoxGeometry(.006,.006,.11),gl);a.position.set(x,.01,-.055);g.add(a)}}
 const fw=new THREE.Vector3(Math.sin(f.rotation.y),0,Math.cos(f.rotation.y));g.position.copy(p).addScaledVector(fw,G.z);g.position.y+=G.y;g.rotation.set(G.tilt||0,f.rotation.y,0,'YXZ');scene.add(g);h.attach(g);f.gear=g}
const ready=f=>!!f.model;
function walk(f,tx,tz,sp,dt){const dx=tx-f.position.x,dz=tz-f.position.z,d=Math.hypot(dx,dz);if(d<.15){f.play('idle',1);return true}
 const s=Math.min(d,sp*dt);let nx=f.position.x+dx/d*s,nz=f.position.z+dz/d*s;
 for(const t of tables){if(t.vip)continue;const ex=nx-t.x,ez=nz-t.z,e=Math.hypot(ex,ez),r=tBack(t,ex,ez)?1.1:4.2;if(e<r){let ux=ex/e,uz=ez/e,tx2=-uz,tz2=ux;if(tx2*dx+tz2*dz<0){tx2=-tx2;tz2=-tz2}nx=t.x+ux*r+tx2*s;nz=t.z+uz*r+tz2*s}}// slide around the table
 nx=Math.max(X0+.6,Math.min(X1-.6,nx));nz=Math.max(Z0+3.5,Math.min(Z1-.6,nz));
 f.position.x=nx;f.position.z=nz;f.rotation.y=Math.atan2(dx,dz);f.play('walk',sp>3?1.8:1.1);return false}
const dist=(a,b)=>Math.hypot(a.position.x-b.position.x,a.position.z-b.position.z);
const inLobby=()=>kay.position.x>X0+.3&&kay.position.x<X1-.3;
const EXIT=[[0,6.2],[-8.5,6],[8.5,6]];
function spawnFar(f,from){let best=null,bd=0;for(const w of WP){const d=Math.hypot(w[0]-from.position.x,w[1]-from.position.z);if(d>6&&d<14&&(!best||Math.random()<.5)){best=w;bd=d}}
 if(!best)best=WP[Math.random()*WP.length|0];f.position.set(best[0],0,best[1]);f.visible=true}
// ---- events ----
function start(kind,victim){const f=figs()[kind==='pick'?'thief':'creep'];if(!ready(f)||!ready(F.guard))return false;
 E={kind,victim,f,st:'come',t:0,amt:0};spawnFar(f,victim==='kay'?kay:victim.fig);f.play('idle',1);f.mixer.update(0);gear(f,kind==='pick'?'beanie':'shades');if(victim!=='kay')victim.errHold=1;return true}
function end(){if(E){if(E.victim!=='kay')E.victim.errHold=0;E.f.visible=false;F.guard.visible=false}E=null;hideUI()}
function leave(fig,dt,sp){const x=EXIT.reduce((a,b)=>Math.hypot(b[0]-fig.position.x,b[1]-fig.position.z)<Math.hypot(a[0]-fig.position.x,a[1]-fig.position.z)?b:a);return walk(fig,x[0],x[1],sp,dt)}
function caught(){if(!E)return;const g=F.guard,f=E.f;g.position.set(f.position.x+(kay.position.x>f.position.x?1:-1)*1.1,0,f.position.z+.5);/* on Kay's side so he stays on screen */g.visible=true;g.rotation.y=Math.atan2(f.position.x-g.position.x,f.position.z-g.position.z);
 f.play('idle',1);hideUI();E.st='caught';E.t=0;
 if(E.victim==='kay'){if(E.kind==='pick'){const n=E.amt+CR.bonus;S.chips+=n;save();showChips();erPop(n);say(g,CRL.guard[0],CRV.guard)}
  else{say(g,one(CRL.guard.slice(1)),CRV.guard);const near=roam.filter(x=>x.fig.visible&&dist(x.fig,kay)<9).sort((a,b)=>dist(a.fig,kay)-dist(b.fig,kay))[0];
   E.after=near?()=>{const tip=(4+Math.random()*5|0)*5;S.chips+=tip;save();showChips();erPop(tip);say(near.fig,one(CRL.praise),near.v)}:null}}
 else{const v=E.victim,tip=(4+Math.random()*7|0)*5;say(g,one(CRL.guard.slice(1)),CRV.guard);E.after=()=>{S.chips+=tip;save();showChips();erPop(tip);say(v.fig,CRL.thanks[0],v.v)}}}
btn.onclick=e=>{e.stopPropagation();if(E&&(E.st==='run'||E.st==='follow'||E.st==='help'))caught()};
addEventListener('keydown',e=>{if(btn.style.display==='block'&&(e.code==='Space'||e.code==='KeyC'))caught()});
function step(dt){
 if(popT>0&&(popT-=dt)<=1){pop.style.opacity=0;pop.style.top='17%'}
 if(!E){if(!inLobby())return;kayT-=dt;gT-=dt;
  if(kayT<20||gT<20)figs();// load the three men a little before they are needed
  if(kayT<=0){if(typeof ER!=='undefined'&&ER)kayT=20;else{kayT=start(S.chips>=20&&Math.random()<.5?'pick':'creep','kay')?rnd(...CR.kay):10}}
  else if(gT<=0){const c=roam.filter(g=>g.fig.visible&&!g.errHold&&g.mode!=='slot');gT=c.length&&start(Math.random()<.5?'pick':'creep',c[Math.random()*c.length|0])?rnd(...CR.guest):15}
  return}
 const f=E.f,V=E.victim==='kay'?kay:E.victim.fig;E.t+=dt;
 if(E.victim!=='kay'&&!E.victim.fig.visible){end();return}
 if(E.st==='come'){const bx=V.position.x-Math.sin(V.rotation.y)*.8,bz=V.position.z-Math.cos(V.rotation.y)*.8;// from behind
  const tx=E.kind==='pick'?V.position.x:bx,tz=E.kind==='pick'?V.position.z:bz;
  if(E.t>25){E.st='gone';E.t=0;return}
  if(dist(f,V)<(E.kind==='pick'?.75:1.2)||walk(f,tx,tz,E.kind==='pick'?2.4:1.6,dt)){
   if(E.victim==='kay'){if(E.kind==='pick'){E.amt=Math.max(5,Math.min(CR.stealMax,Math.round(S.chips*CR.steal/5)*5));S.chips-=E.amt;save();showChips();minus(E.amt);say(kay,CRL.kayHey[0],'af_bella',2);E.st='run';E.t=0;show('CATCH!',false,true)}
    else{E.st='follow';E.t=0;E.line=0;show('BACK OFF',true,true)}}
   else{E.st='help';E.t=0;say(V,E.kind==='pick'?CRL.robbed[0]:CRL.harassed[0],E.victim.v,3);
    note.textContent=E.kind==='pick'?`⚠ ${E.victim.name} is being robbed! Run over and stop him.`:`⚠ Someone is bothering ${E.victim.name}! Run over and help.`;note.style.display='block'}}
  return}
 if(E.st==='run'){const k=1-E.t/CR.catchT;bar.firstChild.style.width=Math.max(0,k*100)+'%';if(!E.to)E.to=WP.reduce((a,b)=>Math.hypot(b[0]-kay.position.x,b[1]-kay.position.z)>Math.hypot(a[0]-kay.position.x,a[1]-kay.position.z)&&b[1]<kay.position.z?b:a,WP[2]);walk(f,E.to[0],E.to[1],4.2,dt);
  if(k<=0){hideUI();say(kay,CRL.gone[0],null,2.2);E.st='gone';E.t=0}return}
 if(E.st==='follow'){const k=1-E.t/12;bar.firstChild.style.width=Math.max(0,k*100)+'%';
  const bx=kay.position.x-Math.sin(kay.rotation.y)*1.0,bz=kay.position.z-Math.cos(kay.rotation.y)*1.0;if(dist(f,kay)>1.1)walk(f,bx,bz,2.6,dt);else{f.play('idle',1);f.rotation.y=Math.atan2(kay.position.x-f.position.x,kay.position.z-f.position.z)}
  if(E.t>E.line*4){say(f,CRL.creep[E.line%CRL.creep.length],CRV.creep,3);E.line++}
  if(k<=0){hideUI();say(f,one(CRL.creepGo),CRV.creep,2.2);E.st='gone';E.t=0}return}
 if(E.st==='help'){if(E.t>14){hideUI();E.st='gone';E.t=0;return}
  mark.visible=true;mark.position.set(V.position.x,(E.victim.seat!=null?1.75:2.35)+.12*Math.sin(performance.now()/250),V.position.z);
  f.play('idle',1);f.rotation.y=Math.atan2(V.position.x-f.position.x,V.position.z-f.position.z);
  if(dist(kay,f)<3.2){if(btn.style.display!=='block')show(E.kind==='pick'?'STOP HIM':'HELP',E.kind!=='pick',false)}else{btn.style.display='none'}
  return}
 if(E.st==='caught'){const g=F.guard;if(E.t>2.2){if(E.after){E.after();E.after=null}const a=leave(f,dt,1.6);leave(g,dt,1.6);if(a||E.t>12)end()}return}
 if(E.st==='gone'){hideUI();if(leave(f,dt,E.kind==='pick'?4.2:1.8)||E.t>12)end()}}
// pause/clean up when Kay sits down or enters the VIP room mid-event
(function watch(){requestAnimationFrame(watch);if(E&&(tableOpen||vipMode)){end()}else if(!E&&btn.style.display==='block')hideUI()})();
window.stepCrime=step;window.__crime={CR,start:(k,v)=>{if(E)end();figs();return F.guard.ready.then(()=>Promise.all([F.thief.ready,F.creep.ready])).then(()=>start(k,v==='guest'?roam.find(g=>g.fig.visible&&!g.errHold):'kay'))},get E(){return E},get F(){return F},GEAR,gear};
})();
