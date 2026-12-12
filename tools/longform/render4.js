// 롱폼 4화 "아홉 명 자기소개"(2026-12-12) 그림 만들기: node tools/longform/render4.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]
// 1~3화 인물 아홉 명(케이·세리나·베스·잭·오크·픽시·블랙레이·네이비스·딥다크)을 브라이언트 파크 B 잔디밭 앞 길에 한 줄(살짝 굽은 줄)로 세우고, 케이가 한 명씩 소개한다.
// render2.js(입 찾기·낮밤 기다림)를 바탕으로 아홉 명에 맞춤. 화면: W 아홉 다, G 말하는 사람과 양옆, U 상체, F 얼굴(G·U·F에서 얼굴이 잘리는 사람은 숨김)
// 시험: STILLS=초,초(그 시각 장면 jpg), MT=1(입 시험), DBG=1
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));
const rd=f=>JSON.parse(fs.readFileSync(__dirname+'/'+f,'utf8')),POSE={...rd('pose_trio.json'),...rd('pose_trio2.json'),...rd('pose_c.json')};
const W=1920,H=1080,fps=+FPS,t0=+T0,t1=T1?+T1:tl.end;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/__kr\.ttf/,r=>r.fulfill({path:FONT,contentType:'font/ttf'}));
await p.route(/cityarcade21\.github\.io\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null},ENV,applyEnv,sunAt,localHour};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.github.io/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
await p.waitForFunction(()=>window.__TA&&window.__TA.ENV.hs!==undefined,null,{timeout:90000}).catch(()=>console.log('낮밤 적용 안 됨'));await p.waitForTimeout(2500);   // 낮 15시 하늘이 적용될 때까지 기다림
await p.evaluate(async([POSE,tl,W,H])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  sc.traverse(o=>{if(o.isMesh)o.visible=true});if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  const WS=['o','j','s','b','k','p','n','r','d'],IX={};WS.forEach((w,i)=>IX[w]=i);   // 왼쪽부터. 케이가 가운데
  const CH={k:'kay',s:'ember',b:'bess',j:'jack',o:'oak',p:'pixie',r:'blackred',n:'navis',d:'deepdark'},FIT={k:'cocktail_01',s:'cocktail_01',b:'dress',j:'suit_01'};
  const GX=244.1,GZ=814.0,VP=[244.1,820.5],POS={},C={},TOP={o:.52,r:.3};
  WS.forEach((w,i)=>{const u=i-4;POS[w]=[GX+u*.6,GZ+.045*u*u]});
  for(const w of WS){QS.set('char',CH[w]);if(FIT[w])QS.set('fit',FIT[w]);else QS.delete('fit');reset();const _r=Math.random;Math.random=()=>0;const M=await kayModel();Math.random=_r;
    const {root,K}=kayInst(M);const [x,z]=POS[w];root.position.set(x,0.0,z);root.rotation.y=Math.atan2(VP[0]-x,VP[1]-z);sc.add(root);kayWalk(K,0,0);
    const rc=new T.Raycaster();rc.camera=new T.PerspectiveCamera();rc.set(new T.Vector3(x,60,z),new T.Vector3(0,-1,0));const h=rc.intersectObjects(sc.children,true).filter(q=>q.object.isMesh&&!Object.values(C).some(c=>{let f=false;c.root.traverse(o=>{if(o===q.object)f=true});return f}));if(h.length)root.position.y=h[0].point.y;
    C[w]={root,K,base:null,hy:0,hx:0,g:0,y0:0,hh:0};
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w].rot=rot;for(const [bn,ax,dg,wd] of (POSE[CH[w]]||[]))rot(bn,ax,dg,wd);
    root.updateMatrixWorld(true);C[w].y0=root.position.y;{const v=new T.Vector3();K.B.head.getWorldPosition(v);C[w].hh=v.y-root.position.y}
    C[w].base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    // 입 벌리기(2026-12-12 사용자 "말할 때 입을 다물고 있다"): 몸 메시에서 입술 선(y≈6.98) 아래 앞쪽 점을 아래로, 윗입술은 조금 위로. 입 속은 어두운 덩어리
    const bodyN=M.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg&&w!=='r'){   // 블랙레이는 가면이라 입을 열지 않음
const A=bg.attributes.position,r0=Float32Array.from(A.array),D=[],ix=bg.index.array,n=A.count;
      // 2화: 인물마다 머리 크기·입술 높이가 달라, 입술 선(얼굴 가운데 앞쪽에서 같은 높이 점이 가장 많이 겹친 곳)을 찾아 케이 기준 좌표(o0)로 바꿔 같은 계산을 쓴다
      const hb=M.bones.find(q=>q.name==='head').head,cnt={};for(let i=0;i<n;i++){const x=r0[i*3],y=r0[i*3+1],z=r0[i*3+2];if(Math.abs(x)<.05&&z>hb[2]+.6&&y>hb[1]-.5&&y<hb[1]-.12){const k=Math.round(y*200);cnt[k]=(cnt[k]||0)+1}}
      const mk=+Object.keys(cnt).sort((a,b)=>cnt[b]-cnt[a])[0],SLr=mk/200;let zs=0;for(let i=0;i<n;i++)if(Math.abs(r0[i*3])<.05&&Math.abs(r0[i*3+1]-SLr)<.006&&r0[i*3+2]>zs)zs=r0[i*3+2];
      const S=(zs-hb[2])/.93,o0=new Float32Array(r0.length);for(let i=0;i<n;i++){o0[i*3]=r0[i*3]/S;o0[i*3+1]=6.98+(r0[i*3+1]-SLr)/S;o0[i*3+2]=.37775375+(r0[i*3+2]-hb[2])/S}
      C[w].ms=S;
      // 같은 자리 점 묶기 + 이웃 → 입술 선(y 6.96~7.0) 점이 윗입술인지 아랫입술인지 이웃 높이로 가른다
      const key=i=>Math.round(o0[i*3]*500)+','+Math.round(o0[i*3+1]*500)+','+Math.round(o0[i*3+2]*500),grp={},gid=new Int32Array(n);let gn=0;
      for(let i=0;i<n;i++){const k=key(i);if(!(k in grp))grp[k]=gn++;gid[i]=grp[k]}
      const nb=Array.from({length:gn},()=>new Set()),gy=new Float32Array(gn);for(let i=0;i<n;i++)gy[gid[i]]=o0[i*3+1];
      for(let t=0;t<ix.length;t+=3){const a=gid[ix[t]],b=gid[ix[t+1]],c=gid[ix[t+2]];nb[a].add(b).add(c);nb[b].add(a).add(c);nb[c].add(a).add(b)}
      const SL=6.98,low=new Int8Array(gn);   // 1 아래(턱 쪽), -1 위, 0 모름
      for(let g=0;g<gn;g++){const y=gy[g];if(y<SL-.014)low[g]=1;else if(y>SL+.014)low[g]=-1}
      for(let pass=0;pass<4;pass++)for(let g=0;g<gn;g++){if(low[g])continue;let s=0;for(const q of nb[g])s+=low[q];if(s>0)low[g]=1;else if(s<0)low[g]=-1}
      const cl=(x,a,b)=>Math.min(1,Math.max(0,(x-a)/(b-a)));
      for(let i=0;i<n;i++){const x=Math.abs(o0[i*3]),y=o0[i*3+1],z=o0[i*3+2];if(z<.78||x>.6||y<6.4||y>7.12)continue;const L=low[gid[i]];
        if(L>0){const hw=.25+.33*cl(SL-y,0,.3),fx=Math.cos(Math.min(1,x/hw)*Math.PI/2),fy=y>6.78?1:cl(y,6.42,6.78),fz=cl(z,.78,.95);const d=fx*fx*fy*fz;if(d>.01)D.push(i,-.115*d*S,-.02*d*S)}
        else if(L<0){const fx=Math.cos(Math.min(1,x/.25)*Math.PI/2),d=fx*fx*(1-cl(y,SL,SL+.11));if(d>.01)D.push(i,.03*d*S,0)}}
      C[w].mouth={A,o0:r0,D};
      let sz=0;for(let i=0;i<n;i++){const x=o0[i*3],y=o0[i*3+1],z=o0[i*3+2];if(Math.abs(x)<.06&&y>6.95&&y<7.02&&z>sz)sz=z}
      const hy=7.2910811,hz=.37775375,mg=new T.Group();K.B.head.add(mg);
      const dark=new T.Mesh(new T.SphereGeometry(1,16,10),new T.MeshBasicMaterial({color:0x2a0808}));dark.scale.set(.2,.14,.12);dark.position.set(0,SL-.07-hy,sz-.26-hz);mg.add(dark);   // 입 속(입술보다 훨씬 뒤)
      const teeth=new T.Mesh(new T.CylinderGeometry(.2,.2,.05,18,1,true,-.62,1.24),new T.MeshBasicMaterial({color:0xddd4c6,side:T.DoubleSide}));teeth.position.set(0,SL+.036-hy,sz-.075-.2-hz);mg.add(teeth);   // 윗니(입술 굽이를 따라 둥글게, 윗입술 뒤에 숨음)
      mg.scale.setScalar(S);mg.visible=false;C[w].mg=mg;
      if(w==='j')teeth.visible=false;   // 잭: 윗니는 그리지 않음(가운데만 튀어나와 보임)
      if(w==='o'){D.length=0;dark.visible=teeth.visible=false;   // 오크: 얼굴이 그림(웃는 입 선)이라 살을 움직이지 않고, 입 선 자리에 어두운 입을 소리만큼 벌려 그린다
        const om=new T.Mesh(new T.CircleGeometry(1,20),new T.MeshBasicMaterial({color:0x1c0d05}));om.position.set(0,0,sz+.012-hz);mg.add(om);C[w].om=om;C[w].omTop=SL+.1-hy}}
  }
  window.__mouth=(c,v)=>{const m=c.mouth;if(!m)return;const a=m.A.array;a.set(m.o0);for(let j=0;j<m.D.length;j+=3){a[m.D[j]*3+1]+=m.D[j+1]*v;a[m.D[j]*3+2]+=m.D[j+2]*v}m.A.needsUpdate=true;c.mg.visible=v>.06;if(c.om){const ry=.012+.075*v;c.om.scale.set(.1+.03*v,ry,1);c.om.position.y=c.omTop-ry}};
  try{window.__TA.applyEnv(5)}catch(e){}
  window.requestAnimationFrame=()=>0;   // 게임 반복을 멈춘다(우리가 직접 그림)
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.1,1500);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  const L=tl.L.filter(e=>e.who||e.act),SEC=tl.L.filter(e=>e.sec);
  const NAME={k:['KAY','#3ad6a8'],s:['SERENA','#ff4a4a'],b:['BESS','#ff8ad8'],j:['JACK','#5aa9ff'],o:['OAK','#9ad65a'],p:['PIXIE','#bfeaff'],r:['BLACKRAY','#ff7a3a'],n:['NAVIS','#38e8ff'],d:['DEEPDARK','#b98aff']};
  const SIMT={1:['(다 같이) 안녕!!','(All) Hello!!'],89:['(다 같이) 핫도그!!','(All) Hot dogs!!']};
  const CAP={4:'셀프 임명',5:'0표',9:'다람쥐 출현',14:'시끄러운 무승부',19:'핫도그 경보',20:'진짜 개 아님',27:'호수 사건',28:'작은 호수',31:'녹스 마음대로',34:'참을성 0',35:'…천천히',38:'도토리 위험',42:'귀걸이 실종',46:'다이아몬드',48:'카메라 독점',51:'철벽',54:'무례 맞음',58:'정밀 계산',59:'진심 신남',62:'팩트 폭격',67:'즉시 취소',69:'손 하나',76:'충격 고백',78:'확인됨',80:'나만 몰랐음',82:'멘붕',87:'단호',89:'핫도그!'};
  const E=n=>L.find(e=>e.n===n&&e.who),e9=E(9),e19=E(19),e48=E(48),e81=E(81),e88=E(88),A82=L.find(e=>e.n===82&&!e.who);
  const HOP=[1,9,41,45,76,88,89];   // 픽시가 신나서 통통 뛰는 줄
  // 화면 고르기: 같이 말하는 줄·소개 첫 줄은 W, 짧은 줄은 G, 나머지는 U·G·F를 번갈아
  {const cyc=['U','G','F','U','F','G'],FORCE={2:'G',7:'W',62:'F',77:'F',81:'F',83:'W',88:'G'};let k=0,sec1=false;
    for(const e of tl.L){if(e.sec){sec1=true;continue}if(!e.who)continue;
      if(FORCE[e.n])e.shot=FORCE[e.n];else if(e.sim||sec1)e.shot='W';else if(e.d<1.1)e.shot='G';else e.shot=cyc[k++%cyc.length];sec1=false}}
  for(const w of WS){C[w].root.updateMatrixWorld(true);C[w].hp0=new T.Vector3();C[w].K.B.head.getWorldPosition(C[w].hp0)}
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  const wp=(w,bn)=>{const v=new T.Vector3();C[w].K.B[bn].getWorldPosition(v);return v};
  const box=(w,q)=>{const v=C[w].hp0,tp=TOP[w]||.24;let ok=true;for(const [ox,oy] of [[-.17,tp],[.17,tp],[-.17,-.12],[.17,-.12]]){const s=v.clone().add(new T.Vector3(ox,oy,0)).project(cam);if(s.x<-q||s.x>q||s.y>.93||s.y<-.9||s.z>1)ok=false}return ok};
  // 카메라 자리 미리 계산(W: 아홉 다, G: 말하는 사람+양옆이 다 들어올 때까지 물러섬)
  const FITC={};const fit=(ws,ax,az,d0,ly)=>{const dx=VP[0]-ax,dz=VP[1]-az,l=Math.hypot(dx,dz);let dist=d0;for(let k=0;k<40;k++){cam.position.set(ax+dx/l*dist,ly+.12,az+dz/l*dist);cam.lookAt(ax,ly,az);cam.updateMatrixWorld();if(ws.every(w=>box(w,.93)))break;dist+=.12}return [cam.position.toArray(),[ax,ly,az]]};
  FITC.W=fit(WS,GX,GZ+.25,3.2,1.42);
  for(const w of WS){const i=IX[w],nb=WS.slice(Math.max(0,i-1),i+2),[x,z]=POS[w],ax=x*.8+GX*.2;FITC['G'+w]=fit(nb,ax,z,1.6,1.46)}
  let last=-1;
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,Math.max(0,t-last));last=t;
    let cur=null;for(const e of L){if(e.t<=t)cur=e;else break}
    const speaking=w=>L.some(e=>e.who===w&&t>=e.t&&t<=e.t+e.d);
    const lastSpk=(()=>{let s=null;for(const e of L){if(e.t>t)break;if(e.who&&!e.sim)s=e.who}return s})();
    try{kayWalk(C.p.K,dt,0)}catch(e){}   // 픽시 요정 가루 움직임
    const HY={};for(const w of WS)HY[w]=C[w].y0+C[w].hh;
    const allRight=e88&&t>e88.t+.3, allSim=L.some(e=>e.sim&&t>=e.t&&t<=e.t+e.d);
    for(const w of WS){const c=C[w],i=IX[w];for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);
      const ph=i*1.37,sp=speaking(w);
      c.rot('spine_02',[1,0,0],(w==='o'?.8:1.2)*Math.sin(t*(w==='o'?1.2:1.75)+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개: 말하는 사람은 카메라 쪽, 듣는 사람은 말하는 사람 쪽(멀수록 많이 돌리고, 키 차이만큼 올려다보거나 내려다봄)
      let ty=(4-i)*2.5,tx=0;const who=sp?w:(lastSpk&&lastSpk!==w?lastSpk:null);
      if(!sp&&who&&!allSim){const di=IX[who]-i;ty=Math.sign(di)*Math.min(42,16+5*Math.abs(di));tx=Math.max(-14,Math.min(14,-(HY[who]-HY[w])*32))}
      if(e9&&w==='p'&&t>e9.t-.3&&t<e9.t+e9.d+.3){ty=40;tx=4}   // 다람쥐 쪽
      if(e19&&(w==='r'||w==='b')&&t>e19.t-.2&&t<e19.t+e19.d+1.2){ty=42;tx=0}   // 핫도그 수레 쪽
      if(e81&&w==='k'&&t>e81.t&&A82&&t<A82.t+A82.d+.3){ty=0;tx=14}   // 고개 숙임
      if(allRight){ty=44;tx=0}
      const k=1-Math.exp(-dt*(w==='o'?4.5:7));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp||(allSim&&L.some(e=>e.sim&&e.who===w&&t>=e.t&&t<=e.t+e.d))?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(w==='o'?(1.8*Math.sin(t*3.2+ph)):(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2)));
      c.rot('neck_01',[0,1,0],c.hy*.4,1);c.rot('head',[0,1,0],c.hy*.6,1);c.rot('head',[1,0,0],c.hx+nod,1);
      // 손짓(1~3화와 같음)
      const gs=c.g*(14+10*Math.sin(t*3.3+ph));
      if(w==='k')c.rot('lowerarm_l',[1,0,0],-gs,1);
      if(w==='s'){c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('lowerarm_l',[1,0,0],-gs*.4,1)}
      if(w==='b')c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.8),1);
      if(w==='j'){const g2=c.g*(9+6*Math.sin(t*2.6+ph));c.rot('lowerarm_l',[1,0,0],-g2,1)}
      if(w==='o'){const g2=c.g*(12+8*Math.sin(t*1.6+ph));c.rot('lowerarm_r',[1,0,0],-g2,1);c.rot('lowerarm_l',[1,0,0],-g2*.7,1)}
      if(w==='p'){const g2=c.g*(18+12*Math.sin(t*4.1+ph));c.rot('lowerarm_r',[1,0,0],-g2,1);c.rot('spine_03',[0,1,0],c.g*5*Math.sin(t*2.6),1)}
      if(w==='r'){c.rot('lowerarm_l',[1,0,0],-gs*1.5,1);c.rot('upperarm_l',[1,0,0],-c.g*(10+8*Math.sin(t*2.3)),1);c.rot('spine_03',[0,1,0],c.g*4*Math.sin(t*2.6),1)}
      if(w==='d'){c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.6),1);c.rot('lowerarm_l',[1,0,0],-gs*.35,1)}
      if(w==='n')c.rot('head',[0,0,1],c.g*2*Math.sin(t*1.1),0);
      // 블랙레이: 카메라에 손 흔들기(줄 48)
      if(w==='r'&&e48){const a=sm(e48.t+.1,e48.t+.5,t)*(1-sm(e48.t+e48.d-.4,e48.t+e48.d+.1,t));if(a>0){c.rot('upperarm_l',[1,0,0],-72*a,1);c.rot('lowerarm_l',[1,0,0],-40*a,1);c.rot('lowerarm_l',[0,0,1],24*a*Math.sin(t*9),1)}}
      // 픽시 통통 뛰기
      if(w==='p'){const on=L.some(e=>e.who==='p'&&HOP.includes(e.n)&&t>=e.t-.05&&t<=e.t+e.d+.15);c.hs=(c.hs||0)+((on?1:0)-(c.hs||0))*(1-Math.exp(-dt*8));c.root.position.y=c.y0+.04*c.hs*Math.abs(Math.sin(t*8.5))}
    }
    for(const w of WS){let v=0;for(const e of L){if(e.who===w&&t>=e.t&&t<e.t+e.d&&e.env){const i=Math.floor((t-e.t)*30);v=Math.max(v,e.env[Math.min(e.env.length-1,i)]||0)}}C[w].mo=(C[w].mo||0)+(v-(C[w].mo||0))*.6;window.__mouth(C[w],window.__mt?window.__mt.v:Math.min(1,Math.pow(C[w].mo,.65)))}
    for(const w of WS)C[w].root.updateMatrixWorld(true);
    // 카메라
    const e2=L.filter(e=>e.who&&e.t<=t+.05).pop();let sh=e2?e2.shot:'W',sw=e2?e2.who:'k',st=e2?e2.t:0;
    if(t<3.2)sh='W';if(cur&&!cur.who){sh='F';sw='k'}
    const dr=Math.sin(t*.37)*.015,dz=Math.sin(t*.29)*.01,push=1-.035*Math.min(1,(t-st)/4);let cp,lp;
    if(sh==='U'||sh==='F'){const hp=C[sw].hp0,[x,z]=POS[sw],dx=VP[0]-x,dz2=VP[1]-z,l=Math.hypot(dx,dz2),ms=.55+.45*(C[sw].ms||1),up=sw==='o'?.07:0,P={F:[.95,0,-.09],U:[1.6,-.02,-.33]}[sh],d=P[0]*push*ms;
      cp=[hp.x+dx/l*d+dr*.5,hp.y+P[1]+up+dz*.5,hp.z+dz2/l*d];lp=[hp.x,hp.y+P[2]*ms+up,hp.z]}
    else{const [c0,l0]=sh==='W'?FITC.W:FITC['G'+sw],pk=sh==='W'?1:push;cp=[l0[0]+(c0[0]-l0[0])*pk+dr,c0[1]+dz,l0[2]+(c0[2]-l0[2])*pk];lp=l0}
    if(window.__faceCam){const w=window.__faceCam,hp=wp(w,'head');const [x,z]=POS[w],dx=VP[0]-x,dz2=VP[1]-z;const an=Math.atan2(dx,dz2)+((window.__mt&&window.__mt.a)||0),s=C[w].ms||1;cp=[hp.x+Math.sin(an)*.42*s,hp.y+.01*s,hp.z+Math.cos(an)*.42*s];lp=[hp.x,hp.y,hp.z]}
    cam.position.set(...cp);cam.lookAt(...lp);cam.updateMatrixWorld();
    // 보이는 사람: U·F는 말하는 사람만, G는 얼굴이 화면 안에 다 들어오는 사람만(잘린 얼굴 안 나오게)
    for(const w of WS)C[w].root.visible=window.__faceCam?w===window.__faceCam:(sh==='U'||sh==='F')?w===sw:sh==='G'?(w===sw||box(w,.97)):true;
    if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
    r.render(sc,cam);g.drawImage(r.domElement,0,0,W,H);
    // 글자
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    if(t<3.8){const a=sm(0,.5,t)*(1-sm(3.2,3.8,t));g.globalAlpha=a;stroke('아홉 명 자기소개',W/2,170,96,'#fff',14);stroke('KAY · SERENA · BESS · JACK · OAK · PIXIE · BLACKRAY · NAVIS · DEEPDARK',W/2,236,36,'#ffd34a',9);g.globalAlpha=1}
    const ss=SEC.filter(s=>s.t<=t).pop();if(ss&&t>3.8){g.font='700 30px KR';g.textAlign='left';g.fillStyle='rgba(0,0,0,.45)';const lab='#'+ss.sec+' '+ss.title;const wd=g.measureText(lab).width;g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    if(window.__faceCam)return cv.toDataURL('image/jpeg',.9);
    // 자막: 한 번에 한 줄, 아홉이 같이 말하는 줄은 한 줄로 묶음
    const subs=L.filter(e=>e.who&&t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const la=subs[subs.length-1];
      if(la.sim&&SIMT[la.n]){stroke(SIMT[la.n][0],W/2,H-140,58,'#fff200',10);stroke(SIMT[la.n][1],W/2,H-74,38,'#ffffff',8)}
      else{const [nm,col]=NAME[la.who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226);
        stroke(la.ko,W/2,H-140,58,'#fff200',10);stroke(la.en,W/2,H-74,38,'#ffffff',8)}}
    // 예능 자막(얼굴을 피해 놓음)
    for(const e of L){const cap=CAP[e.n];if(!cap)continue;if(e.sim&&L.find(q=>q.n===e.n)!==e)continue;const u=t-e.t-(e.who?.15:.2);if(u<0||u>2.2)continue;const s=u<.18?.6+.4*u/.18*1.15:u<.3?1.15-(u-.18)/.12*.15:1;
      const heads=WS.filter(w=>C[w].root.visible).map(w=>{const v=wp(w,'head');v.y+=.08;v.project(cam);return [(v.x+1)/2*W,(1-v.y)/2*H]});
      const cand=[[W/2,150],[W*.22,170],[W*.78,170],[W*.22,520],[W*.78,520],[W/2,560]];let best=cand[0],bd=-1;
      for(const [cx,cy] of cand){let d=1e9;for(const [hx,hy] of heads){const ex=Math.max(0,Math.abs(cx-hx)-260),ey=Math.max(0,Math.abs(cy-hy)-150);d=Math.min(d,Math.hypot(ex,ey))}if(d>bd+1){bd=d;best=[cx,cy]}}
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(1.9,2.2,u);stroke(cap,0,0,84,'#ff5fa8',14);g.restore()}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return cv.toDataURL('image/jpeg',.9)};
  window.__dbg={hh:Object.fromEntries(WS.map(w=>[w,[+C[w].hh.toFixed(2),C[w].ms?+C[w].ms.toFixed(2):null,C[w].mouth?C[w].mouth.D.length/3:0]])),W:FITC.W};
},[POSE,tl,W,H]);
if(process.env.DBG){console.log(JSON.stringify(await p.evaluate(()=>window.__dbg)),errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.STILLS){for(const t of process.env.STILLS.split(',').map(Number)){let d;for(let u=t-1.2;u<=t+1e-6;u+=.1)d=await p.evaluate(t=>window.__frame(t),u);fs.writeFileSync(OUT+'_'+t.toFixed(1)+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.MT){const fr=[];for(const w of ['k','s','b','j','o','p','n','d'])for(const v of [0,1]){await p.evaluate(o=>{window.__faceCam=o.w;window.__mt=o},{w,a:0,v});const d=await p.evaluate(t=>window.__frame(t),40);fr.push(Buffer.from(d.split(',')[1],'base64'))}fr.forEach((b,i)=>fs.writeFileSync(OUT+'_'+String(i).padStart(2,'0')+'.jpg',b));await b.close();process.exit(0)}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
const N=Math.round((t1-t0)*fps),st=Date.now();
for(let u=Math.max(0,t0-1.5);u<t0;u+=1/fps)await p.evaluate(t=>window.__frame(t),u);   // 조각 이음매에서 고개·입이 튀지 않게 미리 돌림
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%150===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
