// 비키니 20장(2026-12-13 비키니5, 사용자: "바닷가·수영장, 다양한 포즈·행동·각도·줌인, 단체·몇 명·단독·근접·캐릭터 눈으로 본 화면까지 20장")
// 여자 5명(케이·베스·픽시·딥다크·세리나. 네이비스는 성별 없음이라 뺌). 모델은 swim_build.py로 먼저 만든다(tools/characters/_swim/).
// node tools/characters/bikini20.js <저장폴더> [이름,..]   (서버는 저장소 뿌리에서 PORT 8802) → scene_photo.js로 찍음
const {MH,mirrorMH}=require('./pose_mh.js'),P={...require('./pose_lib.js').P,...MH},fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,OUT,ONLY]=process.argv;
const SW=o=>{if(!o)return o;const r={};for(const k in o)r[k==='l'?'r':k==='r'?'l':k]=o[k];return r};
function mirror(p){const q=JSON.parse(JSON.stringify(p));for(const k of ['ik','hand','legs','cl'])if(q[k])q[k]=SW(q[k]);
  for(const k of ['spine','head','hip','pel'])if(q[k])q[k]=[q[k][0],-(q[k][1]||0),-(q[k][2]||0)];if(q.flat==='l'||q.flat==='r')q.flat=q.flat==='l'?'r':'l';
  for(const t of Object.values(q.ik||{}))if(t&&typeof t==='object'){if(t.d)t.d=[-t.d[0],t.d[1],t.d[2]];for(const k of ['w','p','e'])if(t[k])t[k]=[-t[k][0],t[k][1],t[k][2]]}
  if(q.mh)q.mh=mirrorMH(q.mh);
  for(const pr of q.prop||[]){if(pr.b)pr.b=pr.b.endsWith('_r')?'hand_l':'hand_r';if(pr.at)pr.at=[-pr.at[0],pr.at[1],pr.at[2]]}return q}
let tt=0;
// id, 동작, x, z, 몸 돌림, {mir 좌우 바꿈, y 높이(물속 -12), face 얼굴을 카메라 쪽으로 돌리는 비율(기본 .45)}
function pp(id,name,x,z,yaw,o={}){let q=JSON.parse(JSON.stringify(P[name].p));let mir=o.mir;if(id==='pixie')mir=!mir;if(mir)q=mirror(q);
  if(id==='pixie'){if(q.ik)delete q.ik.r;if(q.hand)delete q.hand.r;q.prop=(q.prop||[]).filter(r=>r.b!=='hand_r')}
  if(o.noprop){delete q.prop;q.hand={l:'open',r:'open'}}   // 소품 빼고 손 펴기(2026-12-14 비키니8: 상자 없는 carry = 두 손을 앞으로, 선크림 바르기)
  if(o.ik)q.ik={...(q.ik||{}),...o.ik};   // 팔 목표 바꾸기(예: 밀기 fwd)
  if(o.spine)q.spine=[0,1,2].map(i=>((q.spine||[])[i]||0)+(o.spine[i]||0));   // 상체 더 숙이기 등(2026-12-14 비키니9)
  const h=q.head||[0,0,0];q.head=[h[0]+(o.up||0),(h[1]||0)-(o.face==null?.45:o.face)*yaw+(o.turn||0),h[2]||0];
  return {id,x,z,yaw,t:+((tt+=1.7)%6).toFixed(2),...q,...(o.y!=null?{y:o.y}:{})}}
const cam=(x,y,z,lx,ly,lz,fov)=>({x,y,z,lx,ly,lz,fov});
const S=[
 // ── 바닷가 ──
 {name:'01_beach_group5_wave',stage:'beach',people:[pp('deepdark','hiphand',-13,-3,20),pp('bess','wave',-6.5,1,12),pp('kay','bigwave',0,3,0),pp('pixie','wave',6.5,1,-12,{mir:1}),pp('ember','peace',13,-3,-20,{mir:1})],cam:cam(0,10,66,0,8.5,0,34)},
 {name:'02_beach_trio_cheer',stage:'beach',people:[pp('kay','cheer',-7,0,15),pp('pixie','excited',0,2,0),pp('ember','cheer',7,0,-15,{mir:1})],cam:cam(0,5,54,0,9,0,32)},
 {name:'03_beach_kay_stretch_low',stage:'beach',people:[pp('kay','stretchup',0,0,-15)],cam:cam(6,2.5,34,0,11,0,40)},
 {name:'04_beach_bess_kiss_close',stage:'beach',people:[pp('bess','kiss',0,0,-20,{face:.6})],cam:cam(3,15.2,17,0,14.6,0,34)},
 {name:'05_beach_duo_walk_side',stage:'beach',people:[pp('deepdark','walk',-6,-4,70,{face:.3}),pp('ember','walk',4,3,70,{face:.3})],cam:cam(26,9,52,0,8.5,0,30)},
 {name:'06_beach_pov_kay',stage:'beach',people:[pp('pixie','bigwave',-3.5,0,18,{face:0}),pp('bess','wave',4,-3,-15,{mir:1,face:0})],cam:cam(0,15.6,22,0,13.5,0,58)},   // 케이 눈으로 본 장면(케이 눈높이 약 1.56m)
 {name:'07_beach_pixie_crouch',stage:'beach',people:[pp('pixie','crouchpeace',0,0,-10)],cam:cam(2,6,30,0,6,0,34)},
 {name:'08_beach_deepdark_sunbathe_top',stage:'beach',people:[pp('deepdark','lieback',0,0,75)],cam:cam(0,40,22,0,1,0,34)},
 {name:'09_beach_jump4',stage:'beach',people:[pp('kay','starjump',-10,0,10),pp('bess','hop',-3.3,1,5),pp('ember','excited',3.3,1,-5,{mir:1}),pp('pixie','starjump',10,0,-10,{mir:1})],cam:cam(0,6,72,0,11,0,30)},
 {name:'10_beach_ember_wink_close',stage:'beach',people:[pp('ember','wink',0,0,15,{face:.7})],cam:cam(-2,15,15,0,14.5,0,36)},
 // ── 수영장 ──
 {name:'11_pool_group5_deck',stage:'pool',people:[pp('pixie','peace',-13,16,20),pp('kay','hiphand',-6.5,18,10),pp('bess','love',0,19,0),pp('deepdark','vogue',6.5,18,-10,{mir:1}),pp('ember','relaxed',13,16,-20,{mir:1})],cam:cam(0,11,84,0,9,15,32)},
 {name:'12_pool_water_trio_cheer',stage:'pool',people:[pp('kay','cheer',-7,-14,15,{y:-12}),pp('bess','bigwave',0,-18,0,{y:-12}),pp('ember','cheer',7,-14,-15,{mir:1,y:-12})],cam:cam(0,6,15,0,2,-16,54)},
 {name:'13_pool_bess_lounge',stage:'pool',seat:1,people:[pp('bess','chairlean',0,18,-25)],props:[{k:'bench',x:0,z:17.4,w:8,h:4.8}],cam:cam(-8,9,48,0,7,18,32)},
 {name:'14_pool_deepdark_vogue_close',stage:'pool',people:[pp('deepdark','vogue',0,14,-15,{face:.6})],cam:cam(4,14.5,34,0,13,14,32)},
 {name:'15_pool_pov_ember',stage:'pool',people:[pp('kay','bigwave',-2,-12,10,{y:-12,face:0}),pp('pixie','surprise',5,-17,-12,{y:-12,face:0})],cam:cam(0,16,14,0,2,-12,56)},   // 세리나 눈으로 본 장면(물가에 서서 물속을 내려다봄)
 {name:'16_pool_duo_selfie',stage:'pool',people:[pp('kay','wink',-2.8,16,15,{mir:1}),pp('pixie','peace',2.8,16,-15)],cam:cam(0,13,40,0,12.5,16,30)},
 {name:'17_pool_kay_lookfar_side',stage:'pool',people:[pp('kay','lookfar',0,11,-60,{face:.15})],cam:cam(-22,10,32,0,9.5,11,32)},
 {name:'18_pool_top_circle5',stage:'pool',people:['kay','bess','pixie','deepdark','ember'].map((id,i)=>{const a=i*72*Math.PI/180;return pp(id,['wave','cheer','peace','headhands','heart'][i],5*Math.sin(a),-16+5*Math.cos(a),Math.round(180+i*72),{y:-12,face:0,up:-25})}),cam:cam(0,55,8,0,-8,-16,32)},
 {name:'19_pool_pixie_surprise_close',stage:'pool',people:[pp('pixie','surprise',0,16,-10,{face:.6})],cam:cam(1,13.5,31,0,13,16,30)},
 {name:'20_pool_dance3_low',stage:'pool',people:[pp('ember','disco',-7,16,15),pp('kay','sway',0,18,0),pp('bess','dab',7,16,-15,{mir:1})],cam:cam(0,3,62,0,11,16,32)}];
for(const s of S)s.swim=1;
module.exports={S,pp,cam,P};if(require.main!==module)return;
const L=ONLY?S.filter(s=>ONLY.split(',').some(n=>s.name.startsWith(n))):S;
fs.mkdirSync(OUT,{recursive:true});const sp=path.join(OUT,'_spec.json');fs.writeFileSync(sp,JSON.stringify(L));
if(!process.env.NORUN)execFileSync('node',[path.join(__dirname,'scene_photo.js'),sp,OUT],{stdio:'inherit',env:{...process.env,W:process.env.W||'1080',H:process.env.H||'1350'}});
