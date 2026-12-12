// 팔 IK(2026-12-11 마녀7): 손(손바닥)을 머리 기준 목표 자리에 놓도록 setPose 팔 값(raise·fwd·elbow·twist)을 거꾸로 찾는다.
// run.py가 EXTRA=armik.js 로 읽는다. 장면 o.post 에서 armIK(P,{l:'back',r:'back'}) 처럼 부른다(P는 그 장면 자세, 찾은 값으로 P.arms를 고치고 setPose 다시).
// 목표: 'back' 뒤통수 깍지 / 'top' 정수리 위 / 'neck' 목 뒤 / 'wide' 귀 옆 뒤(팔꿈치 넓게) / [x,y,z] 머리 중심 기준(머리 반지름 단위, x=인물 왼쪽, z=앞)
// 비용 = 손바닥과 목표 거리 + 팔(위팔·팔뚝)이 머리 공을 뚫거나 얼굴 앞을 지나면 벌점. 좌표 하강(걸음 24→2도).
window.armIK=(P,want,opt)=>{const {T,g2,BB,M}=__S;opt=opt||{};const SP=()=>{setPose(P);if(opt.after)opt.after()};   // opt.after: setPose가 지운 yoga 다리·몸통을 되살리는 함수
  const L=n=>{const b=BB[n];b.updateWorldMatrix(true,false);return g2.worldToLocal(b.getWorldPosition(new T.Vector3()))};
  SP();const H=L('head'),bd=M.meshes.find(m=>m.name==='body'),bp=bd.pos.flat?bd.pos.flat():bd.pos;let top=-1e9,zf=-1e9,zb=1e9;
  for(let i=0;i<bp.length;i+=3){const y=bp[i+1];if(y>top)top=y}
  const hy0=M.bones.find(b=>b.name==='head').head[1];
  for(let i=0;i<bp.length;i+=3){const y=bp[i+1];if(y>hy0+(top-hy0)*0.3&&Math.abs(bp[i])<(top-hy0)*0.6){zf=Math.max(zf,bp[i+2]);zb=Math.min(zb,bp[i+2])}}
  const hb0=M.bones.find(b=>b.name==='head').head,hh=top-hb0[1],R=Math.max(hh*0.5,(zf-zb)*0.5),C=H.clone().add(new T.Vector3(0,hh*0.5,(zf+zb)/2-hb0[2]));   // 서 있는 몸에서 잰 머리 공을 지금 머리 뼈 자리로 옮김(앉으면 머리가 내려감)   // 머리 공: 몸 점에서 잰 머리 높이·앞뒤 폭
  const PRE={back:[[0.85,0,-1.0],[0.15,0.1,-1.2]],top:[[0.8,0.9,-0.1],[0.15,1.2,0]],neck:[[0.9,-0.7,-0.8],[0.2,-0.6,-1.05]],wide:[[1.0,-0.1,-0.5],[0.9,0.5,-0.8]]};   // [손목, 손바닥(가운뎃손가락 뿌리)]
  const tgt=(s,w)=>{if(w&&w.abs)return w.abs.map(q=>new T.Vector3(...q));const v=typeof w==='string'?PRE[w]:w,sg=s==='l'?1:-1;return v.map(q=>C.clone().add(new T.Vector3(sg*q[0]*R,q[1]*R,q[2]*R)))};
  const KEYS=['raise','fwd','elbow','twist','wrist','fore'],LIM={raise:[0,175],fwd:[-60,80],elbow:[20,160],twist:[-90,120],wrist:[-80,80],fore:[-90,90]};
  const seg=(a,b,k)=>a.clone().lerp(b,k);
  const cost=s=>{SP();const sh=L('upperarm_'+s),el=L('lowerarm_'+s),wr=L('hand_'+s),pm=L('middle_01_'+s);let c=wr.distanceTo(TG[s][0])**2+pm.distanceTo(TG[s][1])**2,pen=0;
    for(const [a,b] of [[sh,el],[el,wr],[wr,pm]])for(const k of [0.25,0.5,0.75,1]){const p=seg(a,b,k),d=p.distanceTo(C);if(d<R*1.08)pen+=(R*1.08-d)**2*40;
      if(p.z>C.z+R*0.2&&Math.abs(p.x)<R*0.9&&p.y>C.y-R*1.6)pen+=(p.z-C.z-R*0.2+0.05)*20}   // 얼굴 앞을 지나지 않게
    return c+pen};
  const TG={};P.arms=P.arms||{};
  for(const s of ['l','r']){if(!want[s])continue;TG[s]=tgt(s,want[s]);const a=P.arms[s]=Object.assign({raise:150,fwd:10,elbow:120,twist:0,wrist:0,fore:0},opt.start||{},P.arms[s]&&opt.keep?P.arms[s]:{});
    let best=cost(s);const g0=Object.assign({},a);   // 거친 격자에서 출발점 고르기(앞에서 멈추는 국소 최소 피하기)
    for(const r of [90,130,170])for(const f of [-50,-15,20,55])for(const e of [70,110,150])for(const t of [-80,-30,20,70,115]){Object.assign(a,{raise:r,fwd:f,elbow:e,twist:t,wrist:0,fore:0});const c=cost(s);if(c<best){best=c;Object.assign(g0,a)}}
    Object.assign(a,g0);best=cost(s);
    for(const st of [24,12,6,3,1.5])for(let it=0;it<12;it++){let moved=false;
      for(const k of KEYS)for(const dir of [1,-1]){const o=a[k];a[k]=Math.min(LIM[k][1],Math.max(LIM[k][0],o+dir*st));const c=cost(s);if(c<best-1e-6){best=c;moved=true}else a[k]=o}
      if(!moved)break}
    a.err=+Math.sqrt(best).toFixed(3)}
  if(opt.debug){for(const [v,c] of [[C,0x00ff00],...Object.values(TG).flatMap(t=>[[t[0],0xff0000],[t[1],0x0000ff]])]){const m=new T.Mesh(new T.SphereGeometry(opt.debug,12,8),new T.MeshBasicMaterial({color:c,depthTest:false}));m.position.copy(v);m.renderOrder=99;g2.add(m)}}
  if(opt.debug){SP();for(const s of ['l','r'])for(const n of ['hand_','middle_01_','lowerarm_']){const m=new T.Mesh(new T.SphereGeometry(opt.debug*0.7,8,6),new T.MeshBasicMaterial({color:0xffff00,depthTest:false}));m.position.copy(L(n+s));m.renderOrder=99;g2.add(m)}}
  SP();return P};
