// 릴스 장면 찍기(공용). 사용: 저장소 맨 위에서 python3 -m http.server 8802 --bind 127.0.0.1 을 띄우고
//   node tools/reels/capture.js <도시> [장면이름]
// 도시 설정: tools/reels/cities/<도시>.js (장면 목록). 출력: rv/<도시>/<장면>/0000.jpg ... (30fps, 1080x1920)
// 게임 시계(performance.now·requestAnimationFrame)를 직접 넘겨서, 느린 컴퓨터에서도 매 장면이 정확히 1/30초씩 진행된다.
// 장면 함수(setup·each)는 브라우저 안에서 돈다. 내 차는 __me()로 얻는다(엔진의 window.__player, 없으면 도시 extras의 CITY_X.me).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const CITY=process.argv[2],ONLY=process.argv[3];
if(!CITY){console.log('사용: node tools/reels/capture.js <도시> [장면]');process.exit(1)}
const CFG=require(path.join(__dirname,'cities',CITY+'.js'));
const HOST=process.env.REEL_BASE||'http://127.0.0.1:8802/';   // 장면마다 city를 따로 줄 수 있다(여러 도시 릴스)
const FPS=30;
const OUT=path.join(process.env.REEL_OUT||'rv',CITY);
const INIT=`(()=>{const rn=performance.now.bind(performance),rr=window.requestAnimationFrame.bind(window);let man=false,vn=0,q=[];
 performance.now=()=>man?vn:rn();window.requestAnimationFrame=cb=>{if(!man)return rr(cb);q.push(cb);return q.length};
 window.__manualOn=()=>{vn=rn();man=true};window.__step=ms=>{window.__camPatch&&window.__camPatch();vn+=ms;const a=q;q=[];for(const f of a)try{f(vn)}catch(e){console.error(e)}};
 // 카메라 효과(찍을 때만): 그리기 직전에 게임 카메라를 옮기고, 그린 뒤 되돌림(게임 동작은 그대로)
 // __camFx={k:거리 배율(1보다 작으면 다가감), dy:높이 더함(m), yaw:대상 둘레로 돌기(도, 180이면 앞에서), fov:시야각, ly:바라보는 높이(m)}
 window.__camFx=null;window.__camPatch=()=>{const T=window.THREE,RR=window.__R;if(!T||!RR||RR.__reelPatched)return;RR.__reelPatched=1;const R=RR.render;   // three r128은 render가 렌더러마다 따로 있음(엔진의 시험용 window.__R)
  RR.render=function(sc,cam){const F=window.__camFx;if(!F||!cam||!cam.isPerspectiveCamera)return R.call(this,sc,cam);
   const p0=cam.position.clone(),q0=cam.quaternion.clone(),f0=cam.fov,d=new T.Vector3();cam.getWorldDirection(d);
   const t=d.y<-0.02?(1.0-p0.y)/d.y:30;let tg=p0.clone().add(d.multiplyScalar(t));   // 원래 카메라가 보던 땅 위 지점(걷는 사람)
   if(F.me&&window.__me&&__me())tg=new T.Vector3(__me().x,1.0,__me().z);
   if(F.rlon!=null){const [x,z]=__ll(F.rlon,F.rlat),A=(F.ra||0)*Math.PI/180;cam.position.set(x+F.rR*Math.cos(A),F.rH,z-F.rR*Math.sin(A));cam.lookAt(x,F.rY||0,z);if(F.fov){cam.fov=F.fov;cam.updateProjectionMatrix()}
    const r=R.call(this,sc,cam);cam.position.copy(p0);cam.quaternion.copy(q0);if(F.fov){cam.fov=f0;cam.updateProjectionMatrix()}return r}   // 드론: rlon·rlat 건물 둘레 반지름 rR, 높이 rH, 바라보는 높이 rY, 각도 ra(도, 동쪽 0·북쪽 90, [처음,끝])   // me:1 이면 내 차를 가운데로(달리는 장면 옆·앞에서 볼 때)
   const v=p0.clone().sub(tg),a=(F.yaw||0)*Math.PI/180,c=Math.cos(a),s=Math.sin(a);v.set(v.x*c-v.z*s,v.y,v.x*s+v.z*c).multiplyScalar(F.k||1);v.y+=F.dy||0;
   cam.position.copy(tg).add(v);cam.lookAt(tg.x,tg.y+(F.ly||0),tg.z);if(F.fov){cam.fov=F.fov;cam.updateProjectionMatrix()}
   const r=R.call(this,sc,cam);cam.position.copy(p0);cam.quaternion.copy(q0);if(F.fov){cam.fov=f0;cam.updateProjectionMatrix()}return r}};
 window.__me=()=>window.__player||(window.CITY_X&&window.CITY_X.me)||null;
 // 경위도 → 게임 좌표(엔진 LL과 같은 식), 내 차에서 그 자리를 보는 방향
 window.__ll=(lon,lat)=>{const M=window.CITY_MAP,G=(window.CITY&&CITY.geo)||{lon:M.origin[0],lat:M.origin[1],rot:M.rot||0,off:[0,0]};
  const kx=111320*Math.cos(G.lat*Math.PI/180),ky=110574,t=-(G.rot||0)*Math.PI/180,c=Math.cos(t),sn=Math.sin(t),o=G.off||[0,0];
  const x=(lon-G.lon)*kx,z=-(lat-G.lat)*ky;return [x*c-z*sn+o[0],x*sn+z*c+o[1]]};
 window.__aim=(lon,lat)=>{const P=__me(),[x,z]=__ll(lon,lat);return Math.atan2(x-P.x,z-P.z)};
 // drive:{v:속도 m/s, aim:[경도,위도] 또는 h:방향, snap:true(길 방향에 맞춤), turn:프레임마다 돌 각도} 를 장면 설정에 주면 setup·each 없이 곧게 달린다
 window.__drive=(d,i)=>{const P=__me();if(i===0||window.__dh==null){let h=d.aim?__aim(d.aim[0],d.aim[1])+(d.off||0):(d.h!=null?d.h:P.h);
   if(d.snap){if(window.__h00==null)window.__h00=P.h;const r=window.__h00;h=Math.cos(h-r)>=0?r:r+Math.PI}   // snap: 목표 쪽으로 난 길 방향 그대로(길 모서리에 걸리지 않게)
   window.__dh=h}
  let v=d.v;if(d.until!=null&&i>=d.until){v=d.v*Math.max(0,1-(i-d.until)/(d.stop||15));if(i>d.until+(d.stop||15))return}   // until: 이 프레임부터 stop 프레임 동안 서서히 멈춤
  const h=window.__dh+(d.turn||0)*i;P.h=h;P.vx=Math.sin(h)*v;P.vz=Math.cos(h)*v};
 // orbit:{c:[경도,위도], r:반지름 m, v:속도 m/s, a0:시작 각도(도, 동쪽 0·북쪽 90), dir:1 반시계, yaw:머리 돌림(도)} 원을 따라 돌기(위치를 직접 정함)
 window.__orbit=(o,i,dt)=>{const P=__me(),[cx,cz]=__ll(o.c[0],o.c[1]),w=(o.dir||1)*o.v/o.r,a=(o.a0||0)*Math.PI/180+w*dt*i;
  P.x=cx+o.r*Math.cos(a);P.z=cz-o.r*Math.sin(a);const vx=-o.r*Math.sin(a)*w,vz=-o.r*Math.cos(a)*w;const h=Math.atan2(vx,vz)+(o.yaw||0)*Math.PI/180;P.h=h;P.vx=Math.sin(h)*o.v;P.vz=Math.cos(h)*o.v}})();`;   // yaw: 차 머리를 원 안쪽으로(드리프트처럼, 카메라가 가운데를 봄)
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const s of CFG.scenes){if(ONLY&&ONLY!==s.name)continue;const dir=path.join(OUT,s.name);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
  const ctx=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});await ctx.addInitScript(INIT);
  // titleCam:[경도,위도] 첫 화면 카메라가 도는 가운데를 찍을 때만 바꿈(게임 파일은 그대로. 도시 설정 window.CITY가 들어올 때 값만 덮음)
  if(s.titleCam)await ctx.addInitScript(tc=>{let c;Object.defineProperty(window,'CITY',{configurable:true,get(){return c},set(v){if(v&&typeof v==='object')v.titleCam=tc;c=v}})},s.titleCam);
  const p=await ctx.newPage();p.on('pageerror',e=>console.log('ERR',s.name,e.message));await p.route(/open-meteo|fonts\./,r=>r.abort());
  await p.goto(HOST+'?city='+(s.city||CFG.city||CITY)+'&'+s.q);await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(2500);
  let css='#toast,#touch{display:none!important}'+(s.hud?'':'#hud{display:none!important}');
  if(s.title){css+='#title,#splash,#loading{opacity:0!important}'}
  else{await p.evaluate(()=>document.getElementById('start').click());
    const ok=await p.waitForFunction(()=>window.__me(),null,{timeout:30000}).then(()=>true,()=>false);
    if(!ok){if(s.setup||s.each||s.drive){console.log('FAIL',s.name,'내 차(__me)를 못 찾음: 엔진에 window.__player가 없고 도시 extras에도 CITY_X.me가 없다. 이 장면은 키 입력(keys)만 쓰게 바꾸거나 엔진에 한 줄이 필요');await ctx.close();continue}
      console.log('note',s.name,'__me 없음(키 입력만 씀)')}
    await p.waitForTimeout(2500)}
  await p.addStyleTag({content:css});
  // 위에서 내려오는 목적지 빛기둥은 홍보 화면에서 숨김
  await p.evaluate(()=>{window.__hideBeam=()=>window.__scene&&window.__scene.traverse(o=>{const m=o.material;if(o.isMesh&&m&&m.blending===2&&o.geometry&&o.geometry.type==='CylinderGeometry')o.visible=false});__hideBeam()});
  // place:{x,z,h} 게임 좌표 또는 {at:[경도,위도], h} 또는 {ring:[경도,위도,반지름,각도]}(건물을 바라보게) 로 내 차를 바로 놓기(?at=은 가장 가까운 길 가운데로 붙어서 다른 길이 될 때가 있음)
  if(s.place)await p.evaluate(o=>{const P=__me();let x=o.x,z=o.z;if(o.at)[x,z]=__ll(o.at[0],o.at[1]);if(o.ring){const [cx,cz]=__ll(o.ring[0],o.ring[1]),A=o.ring[3]*Math.PI/180;x=cx+o.ring[2]*Math.cos(A);z=cz-o.ring[2]*Math.sin(A);o.h=Math.atan2(cx-x,cz-z)}P.x=x;P.z=z;if(o.h!=null)P.h=o.h;P.vx=P.vz=0},s.place);
  if(s.setup)await p.evaluate(s.setup);
  await p.evaluate(()=>window.__manualOn());
  if(s.cam){const F={};for(const [k,v] of Object.entries(s.cam))F[k]=Array.isArray(v)?v[0]:v;await p.evaluate(f=>{window.__camFx=f},F)}
  for(const k of s.keys||[])await p.keyboard.down(k);
  for(let i=0;i<(s.warm||20);i++){if(s.drive)await p.evaluate(d=>__drive(d,0),s.drive);if(s.orbit)await p.evaluate(o=>__orbit(o,0,0),s.orbit);await p.evaluate(ms=>__step(ms),1000/FPS)}   // 몇 장면 미리 돌리기
  const N=Math.round(s.sec*FPS);s.__p0=await p.evaluate(()=>{const P=__me();return P?[P.x,P.z]:null});   // 움직인 거리 확인(차가 걸려 멈추면 작게 나옴)
  const ev={};for(const e of s.events||[])(ev[e.i]=ev[e.i]||[]).push(e);   // events:[{i:프레임, down:'KeyF'} 또는 {i, up:'KeyF'}] 정해진 순간에 키
  const seg=[];let last=s.__p0;
  for(let i=0;i<N;i++){for(const e of ev[i]||[]){if(e.down)await p.keyboard.down(e.down);if(e.up)await p.keyboard.up(e.up)}
    if(s.cam){const u=N>1?i/(N-1):0,e=u*u*(3-2*u),F={};for(const [k,v] of Object.entries(s.cam))F[k]=Array.isArray(v)?v[0]+(v[1]-v[0])*e:v;await p.evaluate(f=>{window.__camFx=f},F)}   // cam: 카메라 효과, [처음,끝]이면 장면 동안 바뀜(줌인·줌아웃·돌기)
    if(s.hideDust)await p.evaluate(()=>window.__scene.traverse(o=>{const m=o.material,im=m&&m.map&&m.map.image;if(o.isMesh&&im&&im.width===64&&im.height===128)o.visible=false}));   // hideDust: 밸리 먼지 회오리 숨김(64x128 그림을 쓰는 판)
    if(s.face&&i===s.face.i)await p.evaluate(f=>{const P=__me();P.h=__aim(f.aim[0],f.aim[1])},s.face);   // face:{i, aim:[경도,위도]} 내리기 전에 차를 그쪽으로(내린 사람은 차 방향을 봄)
    if(s.drive)await p.evaluate(([d,i])=>__drive(d,i),[s.drive,i]);if(s.orbit)await p.evaluate(([o,i,dt])=>__orbit(o,i,dt),[s.orbit,i,(s.speed||1)/FPS]);
    if(i%FPS===FPS-1){const q=await p.evaluate(()=>{const A=window.__act&&window.__act();const P=A||__me();return P?[P.x,P.z]:null});if(q&&last){seg.push(Math.hypot(q[0]-last[0],q[1]-last[1]).toFixed(0));last=q}}if(s.each)await p.evaluate(s.each,i);await p.evaluate(()=>__hideBeam());await p.evaluate(ms=>__step(ms),(s.speed||1)*1000/FPS);
    await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
  const mv=await p.evaluate(()=>{const P=__me();return P?[P.x,P.z]:null});
  console.log(s.name,N,'frames',mv&&s.__p0?'moved '+Math.hypot(mv[0]-s.__p0[0],mv[1]-s.__p0[1]).toFixed(1)+'m, 1초마다 '+seg.join('/')+'m':'');await ctx.close()}
await b.close()})();
