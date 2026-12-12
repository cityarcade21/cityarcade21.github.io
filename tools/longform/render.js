// 롱폼 영상 그림 만들기(2026-12-12 롱폼1): node tools/longform/render.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]
// 실제 사이트 맨해튼 브라이언트 파크(B 잔디밭 앞 길)에 케이·세리나·베스를 세우고, 시간표대로 고개·손짓·카메라를 움직여 한 장씩 찍어 ffmpeg로 넘긴다(소리는 따로 합침).
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));
const POSE=JSON.parse(fs.readFileSync(__dirname+'/pose_trio.json','utf8'));
const W=1920,H=1080,fps=+FPS,t0=+T0,t1=T1?+T1:tl.end;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/__kr\.ttf/,r=>r.fulfill({path:FONT,contentType:'font/ttf'}));
await p.route(/cityarcade21\.github\.io\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null}};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.github.io/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
await p.evaluate(async([POSE,tl,W,H])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  sc.traverse(o=>{if(o.isMesh)o.visible=true});if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  const CAM=[244.2,1.55,816.3],POS={k:[243.45,814.2,22],s:[244.05,813.8,0],b:[244.8,814.2,-22]},CH={k:'kay',s:'ember',b:'bess'},C={};
  for(const w of ['k','s','b']){QS.set('char',CH[w]);QS.set('fit',w==='b'?'dress':'cocktail_01');reset();const _r=Math.random;Math.random=()=>0;const M=await kayModel();Math.random=_r;
    const {root,K}=kayInst(M);const [x,z,yo]=POS[w];root.position.set(x,0.0,z);root.rotation.y=Math.atan2(CAM[0]-x,CAM[2]-z)+yo*Math.PI/180;sc.add(root);kayWalk(K,0,0);
    const rc=new T.Raycaster();rc.camera=new T.PerspectiveCamera();rc.set(new T.Vector3(x,60,z),new T.Vector3(0,-1,0));const h=rc.intersectObjects(sc.children,true).filter(q=>q.object.isMesh);if(h.length)root.position.y=h[0].point.y;
    C[w]={root,K,base:null,hy:0,hx:0,g:0,fx:0};
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w].rot=rot;for(const [bn,ax,dg,wd] of POSE[CH[w]])rot(bn,ax,dg,wd);
    C[w].base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    // 입 벌리기(2026-12-12 사용자 "말할 때 입을 다물고 있다"): 몸 메시에서 입술 선(y≈6.98) 아래 앞쪽 점을 아래로, 윗입술은 조금 위로. 입 속은 어두운 덩어리
    const bodyN=M.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg){const A=bg.attributes.position,o0=Float32Array.from(A.array),D=[],ix=bg.index.array,n=A.count;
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
        if(L>0){const hw=.25+.33*cl(SL-y,0,.3),fx=Math.cos(Math.min(1,x/hw)*Math.PI/2),fy=y>6.78?1:cl(y,6.42,6.78),fz=cl(z,.78,.95);const d=fx*fx*fy*fz;if(d>.01)D.push(i,-.115*d,-.02*d)}
        else if(L<0){const fx=Math.cos(Math.min(1,x/.25)*Math.PI/2),d=fx*fx*(1-cl(y,SL,SL+.11));if(d>.01)D.push(i,.03*d,0)}}
      C[w].mouth={A,o0,D};
      let sz=0;for(let i=0;i<n;i++){const x=o0[i*3],y=o0[i*3+1],z=o0[i*3+2];if(Math.abs(x)<.06&&y>6.95&&y<7.02&&z>sz)sz=z}
      const hy=7.2910811,hz=.37775375,mg=new T.Group();K.B.head.add(mg);
      const dark=new T.Mesh(new T.SphereGeometry(1,16,10),new T.MeshBasicMaterial({color:0x2a0808}));dark.scale.set(.2,.14,.12);dark.position.set(0,SL-.07-hy,sz-.26-hz);mg.add(dark);   // 입 속(입술보다 훨씬 뒤)
      const teeth=new T.Mesh(new T.CylinderGeometry(.2,.2,.05,18,1,true,-.62,1.24),new T.MeshBasicMaterial({color:0xddd4c6,side:T.DoubleSide}));teeth.position.set(0,SL+.036-hy,sz-.075-.2-hz);mg.add(teeth);   // 윗니(입술 굽이를 따라 둥글게, 윗입술 뒤에 숨음)
      mg.visible=false;C[w].mg=mg}
  }
  window.__mouth=(c,v)=>{const m=c.mouth;if(!m)return;const a=m.A.array;a.set(m.o0);for(let j=0;j<m.D.length;j+=3){a[m.D[j]*3+1]+=m.D[j+1]*v;a[m.D[j]*3+2]+=m.D[j+2]*v}m.A.needsUpdate=true;c.mg.visible=v>.06};
  // 불꽃(세리나 손바닥)
  const fire=new T.Group(),fm=[];for(let i=0;i<3;i++){const m=new T.Mesh(new T.SphereGeometry(.075-.02*i,14,10),new T.MeshBasicMaterial({color:[0xff2a00,0xff8a10,0xffe680][i],transparent:true,opacity:[.75,.9,1][i],depthWrite:false}));m.position.y=.04+.015*i;m.renderOrder=10+i;fire.add(m);fm.push(m)}
  const fl=new T.PointLight(0xff7a2a,0,3);fire.add(fl);fire.visible=false;sc.add(fire);
  window.requestAnimationFrame=()=>0;   // 게임 반복을 멈춘다(우리가 직접 그림)
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.1,1500);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  const L=tl.L.filter(e=>e.who||e.act),SEC=tl.L.filter(e=>e.sec);
  const NAME={k:['KAY','#3ad6a8'],s:['SERENA','#ff4a4a'],b:['BESS','#ff8ad8'],ks:['KAY·SERENA','#ffd34a']};
  const CAP={9:'무승부…?',10:'억지 주장',16:'팩트 체크',20:'정신 승리',23:'???',33:'전과 있음',41:'비둘기 전용 의자',45:'단칼 거절',48:'이사 (?)',53:'폭탄 발언',54:'동시 반응',60:'왕실 조기 교육',62:'진심',68:'칭찬… 맞죠?',72:'고민 중…',73:'쿨하게 수용'};
  // 화면 고르기: 1.6초 넘는 한 사람 줄은 그 사람 가까이, 나머지는 셋 다
  // 화면(2026-12-12 사용자: 계속 풀샷이면 지루함): W 셋 다, G 말하는 사람 쪽으로 다가간 셋, U 한 사람 상체, F 한 사람 얼굴(U·F는 옆 사람을 숨겨 잘린 얼굴이 안 나오게)
  {const cyc=['U','G','F','U','F','G'],FORCE={12:'U',53:'F',54:'W',59:'U',61:'W',62:'F',63:'W',72:'F',77:'W'};let k=0,sec1=false;
    for(const e of tl.L){if(e.sec){sec1=true;continue}if(!e.who)continue;
      if(FORCE[e.n])e.shot=FORCE[e.n];else if(e.who.length>1||e.sim||e.d<1.3||sec1)e.shot='W';else e.shot=cyc[k++%cyc.length];sec1=false}}
  for(const w of ['k','s','b']){C[w].root.updateMatrixWorld(true);C[w].hp0=new T.Vector3();C[w].K.B.head.getWorldPosition(C[w].hp0);C[w].ry=C[w].root.rotation.y;C[w].px=C[w].root.position.x}
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  let last=-1;
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,t-last);last=t;
    // 지금 줄·말하는 사람
    let cur=null,nxt=null;for(const e of L){if(e.t<=t)cur=e;else{nxt=e;break}}
    const speaking=w=>L.some(e=>e.who&&e.who.includes(w)&&t>=e.t&&t<=e.t+e.d);
    const lastSpk=(()=>{let s=null;for(const e of L){if(e.t>t)break;if(e.who)s=e.who}return s})();
    for(const w of ['k','s','b']){const c=C[w],B=c.K.B;for(const n in c.base)B[n].quaternion.copy(c.base[n]);
      const ph={k:0,s:1.7,b:3.1}[w],sp=speaking(w);
      c.rot('spine_02',[1,0,0],1.2*Math.sin(t*1.75+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개: 말하는 사람은 카메라 쪽, 듣는 사람은 말하는 사람 쪽
      let ty={k:8,s:0,b:-8}[w],tx=0;const who=sp?w:(lastSpk&&!lastSpk.includes(w)?lastSpk[lastSpk.length-1]:null);
      if(!sp&&who){const order='ksb';ty=order.indexOf(who)>order.indexOf(w)?26:-26}
      if(cur&&cur.n===54&&t<cur.t+cur.d+1.2&&w!=='b'){ty=30;tx=-4}
      if(nxt&&nxt.n===72&&w==='s'&&t>nxt.t-1.5){ty=-12;tx=-10}   // 고민: 위를 봄
      if(cur&&cur.n===77&&t>cur.t+.4){ty=w==='b'?40:34}   // 핫도그 쪽
      if(w==='b'&&c.turn>.5){ty=38;tx=0}
      const k=1-Math.exp(-dt*7);c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2));
      c.rot('neck_01',[0,1,0],c.hy*.4,1);c.rot('head',[0,1,0],c.hy*.6,1);c.rot('head',[1,0,0],c.hx+nod,1);
      // 손짓
      const gs=c.g*(14+10*Math.sin(t*3.3+ph));
      if(w==='k')c.rot('lowerarm_l',[1,0,0],-gs,1);if(w==='s'){c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('lowerarm_l',[1,0,0],-gs*.4,1)}if(w==='b')c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*2.1),1);
      // 베스 엉덩이 흔들기(2026-12-12 사용자: 말하다 흔들지 말고 "제대로 보여 준다" 한 뒤 뒤돌아서): 줄 60에서 돌아서고 줄 63에서 다시 돌아옴
      if(w==='b'){const A=L.find(e=>e.n===60&&!e.who),R=L.find(e=>e.n===63&&e.who);if(A&&R){const tn=sm(A.t,A.t+.7,t)*(1-sm(R.t-.1,R.t+.6,t)),hs=sm(A.t+.6,A.t+1.1,t)*(1-sm(R.t-.6,R.t-.15,t));
        c.root.rotation.y=c.ry+Math.PI*tn;const a=14*hs*Math.sin((t-A.t)*15.5);c.root.position.x=c.px+.05*hs*Math.sin((t-A.t)*15.5);
        if(hs>.01){c.rot('pelvis',[0,0,1],a,0);c.rot('spine_01',[0,0,1],-a*.8,0);c.rot('spine_03',[0,0,1],-a*.15,0)}c.turn=tn}}
      // 가위바위보
      const rps=L.find(e=>e.n===8&&!e.who);if(rps&&t>rps.t-.2&&t<rps.t+rps.d+.3){const u=t-rps.t,up=sm(-.2,.2,u)*(1-sm(rps.d,rps.d+.3,u)),sh=u<1.4?Math.abs(Math.sin(u*Math.PI/.45))*22:0;
        const arm=w==='k'?'l':'r';if(w==='b'){c.rot('lowerarm_r',[0,1,0],-30*up,1);c.rot('lowerarm_r',[1,0,0],60*up,1)}c.rot('upperarm_'+arm,[1,0,0],-28*up,1);c.rot('lowerarm_'+arm,[1,0,0],(-35-sh)*up,1)}
      // 불꽃
      const fe=L.find(e=>e.n===12);if(w==='s'&&fe){const a=sm(fe.t-.3,fe.t+.2,t)*(1-sm(fe.t+fe.d+1.6,fe.t+fe.d+2.1,t));c.fx=a;if(a>0){c.rot('upperarm_r',[1,0,0],-25*a,1);c.rot('lowerarm_r',[1,0,0],-70*a,1)}}
    }
    for(const w of ['k','s','b']){let v=0;for(const e of L){if(e.who&&e.who.includes(w)&&t>=e.t&&t<e.t+e.d&&e.env){const i=Math.floor((t-e.t)*30);v=Math.max(v,e.env[Math.min(e.env.length-1,i)]||0)}}C[w].mo=(C[w].mo||0)+(v-(C[w].mo||0))*.6;window.__mouth(C[w],window.__mt?window.__mt.v:Math.min(1,Math.pow(C[w].mo,.65)))}
    for(const w of ['k','s','b'])C[w].root.updateMatrixWorld(true);
    const fs=C.s.fx;fire.visible=fs>.01;if(fire.visible){const hb=C.s.K.B.hand_r,v=new T.Vector3();hb.getWorldPosition(v);fire.position.set(v.x,v.y+.1,v.z);const fl1=1+.18*Math.sin(t*23)+.1*Math.sin(t*37);fire.scale.setScalar(fs*fl1);fm.forEach((m,i)=>{m.scale.set(1-.08*Math.sin(t*19+i),2.1+.45*Math.sin(t*(17+i*6)+i),1-.08*Math.sin(t*23+i));m.rotation.z=.15*Math.sin(t*11+i*2)});fl.intensity=2.2*fs*fl1}
    // 카메라
    const e2=L.filter(e=>e.who&&e.t<=t+.05).pop();let sh=e2?e2.shot:'W',sw=e2?e2.who[0]:'s',st=e2?e2.t:0;
    if(t<3)sh='W';if(cur&&!cur.who){sh='W';if(cur.n===60&&t>cur.t+1.3){sh='H';sw='b';st=cur.t+1.3}}
    if(nxt&&nxt.n===72&&t>nxt.t-1.5){sh='F';sw='s';st=nxt.t-1.5}
    const solo=sh==='F'||sh==='U'||sh==='H';for(const w of ['k','s','b'])C[w].root.visible=!solo||w===sw;if(solo&&sw!=='s')fire.visible=false;
    let cp,lp;const dr=Math.sin(t*.37)*.015,dz=Math.sin(t*.29)*.01,push=1-.035*Math.min(1,(t-st)/4);
    if(sh==='W'){cp=[CAM[0]+dr,CAM[1]+dz,CAM[2]+.15];lp=[244.1,1.3,814.0]}
    else if(solo){const hp=C[sw].hp0,[x,z]=POS[sw],dx=CAM[0]-x,dz2=CAM[2]-z,l=Math.hypot(dx,dz2),P={F:[.95,0,-.09],U:[1.6,-.02,-.33],H:[2.35,-.35,-.62]}[sh],d=P[0]*push;
      cp=[hp.x+dx/l*d+dr*.5,hp.y+P[1]+dz*.5,hp.z+dz2/l*d];lp=[hp.x,hp.y+P[2],hp.z]}
    else{// G: 말하는 사람 쪽으로 다가가되 세 얼굴이 모두 들어올 때까지 물러선다(얼굴이 잘리면 안 됨)
      const [x,z]=POS[sw],gx=244.1,gz=814.0,ax=gx+(x-gx)*.55,az=gz+(z-gz)*.55,dx=CAM[0]-ax,dz2=CAM[2]-az,l=Math.hypot(dx,dz2);
      let dist=1.75;const hv=['k','s','b'].map(w=>C[w].hp0);
      for(let k=0;k<12;k++){cam.position.set(ax+dx/l*dist+dr,1.53+dz,az+dz2/l*dist);cam.lookAt(ax,1.32,az);cam.updateMatrixWorld();
        let ok=true;for(const v of hv)for(const [ox,oy] of [[-.16,.2],[.16,.2],[-.16,-.1],[.16,-.1]]){const q=v.clone().add(new T.Vector3(ox,oy,0)).project(cam);if(q.x<-.94||q.x>.94||q.y>.9)ok=false}
        if(ok)break;dist+=.12}
      cp=cam.position.toArray();lp=[ax,1.32,az]}
    if(window.__faceCam){const w=window.__faceCam,hp=new T.Vector3();C[w].K.B.head.getWorldPosition(hp);const [x,z]=POS[w],dx=CAM[0]-x,dz2=CAM[2]-z,l=Math.hypot(dx,dz2);const an=Math.atan2(dx,dz2)+((window.__mt&&window.__mt.a)||0);cp=[hp.x+Math.sin(an)*.42,hp.y-.03,hp.z+Math.cos(an)*.42];lp=[hp.x,hp.y-.04,hp.z]}   // 시험: 얼굴만 크게(FACE=k|s|b)
    cam.position.set(...cp);cam.lookAt(...lp);r.render(sc,cam);
    g.drawImage(r.domElement,0,0,W,H);
    // 글자
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    if(t<3.6){const a=sm(0,.5,t)*(1-sm(3,3.6,t));g.globalAlpha=a;stroke('세 여자 자기소개',W/2,170,96,'#fff',14);stroke('KAY · SERENA · BESS',W/2,240,44,'#ffd34a',10);g.globalAlpha=1}
    const ss=SEC.filter(s=>s.t<=t).pop();if(ss&&t>3.6){g.font='700 30px KR';g.textAlign='left';g.fillStyle='rgba(0,0,0,.45)';const lab='#'+ss.sec+' '+ss.title;const wd=g.measureText(lab).width;g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    if(window.__faceCam)return cv.toDataURL('image/jpeg',.9);
    // 자막
    let subs=L.filter(e=>e.who&&t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const la=subs[subs.length-1];subs=la.sim?subs.filter(e=>e.sim&&e.n===la.n):[la];const sim=subs.length>1;
      const en=sim?subs.map(e=>e.en).join('  /  '):subs[0].en,ko=sim?subs.map(e=>e.ko).join('  /  '):subs[0].ko;
      if(!sim){const [nm,col]=NAME[subs[0].who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226)}
      stroke(ko,W/2,H-140,58,'#fff200',10);stroke(en,W/2,H-74,38,'#ffffff',8)}
    // 예능 자막
    for(const e of L){const cap=CAP[e.n];if(!cap)continue;const u=t-e.t-(e.n===72?-1.6:e.n===60?1.4:.15);if(u<0||u>2.2)continue;const s=u<.18?.6+.4*u/.18*1.15:u<.3?1.15-(u-.18)/.12*.15:1;
      const heads=['k','s','b'].filter(w=>C[w].root.visible).map(w=>{const v=new T.Vector3();C[w].K.B.head.getWorldPosition(v);v.y+=.08;v.project(cam);return [(v.x+1)/2*W,(1-v.y)/2*H]});
      const cand=[[W/2,150],[W*.22,170],[W*.78,170],[W*.22,520],[W*.78,520],[W/2,560]];let best=cand[0],bd=-1;
      for(const [cx,cy] of cand){let d=1e9;for(const [hx,hy] of heads){const ex=Math.max(0,Math.abs(cx-hx)-260),ey=Math.max(0,Math.abs(cy-hy)-150);d=Math.min(d,Math.hypot(ex,ey))}if(d>bd+1){bd=d;best=[cx,cy]}}
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(1.9,2.2,u);stroke(cap,0,0,84,'#ff5fa8',14);g.restore()}
    if(cur&&cur.n===8&&!cur.who){const u=t-cur.t;if(u>1.3){const lab={k:'보',s:'바위',b:'가위'};for(const w of ['k','s','b']){const hp=new T.Vector3();C[w].K.B.head.getWorldPosition(hp);hp.y-=.42;hp.project(cam);stroke(lab[w],(hp.x+1)/2*W,(1-hp.y)/2*H,70,'#fff',12)}}}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return cv.toDataURL('image/jpeg',.9)};
},[POSE,tl,W,H]);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
if(process.env.FACE)await p.evaluate(w=>window.__faceCam=w,process.env.FACE);
const N=Math.round((t1-t0)*fps),st=Date.now();
if(process.env.MT){const fr=[];for(const w of ['k','s','b'])for(const a of [0,.7])for(const v of [0,.5,1]){await p.evaluate(o=>{window.__faceCam=o.w;window.__mt=o},{w,a,v});const d=await p.evaluate(t=>window.__frame(t),40);fr.push(Buffer.from(d.split(',')[1],'base64'))}fr.forEach((b,i)=>fs.writeFileSync(OUT+'_'+String(i).padStart(2,'0')+'.jpg',b));await b.close();process.exit(0)}
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%150===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
