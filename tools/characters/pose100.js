// 동작 100장 만들기(2026-12-12 "단체4"): pose_lib.js의 동작마다 한 장, 9명이 고르게 돌아가며 1~3명이 같은 동작을 한다.
// node tools/characters/pose100.js <저장폴더> [씨앗 7] [동작,동작...]   (서버는 저장소 뿌리에서 PORT 8802)
// MakeHuman 자료실 포즈(pose_mh.js, 이름 mh_…)는 MH=1(함께)·MH=only(그것만)일 때나 동작 이름을 직접 줄 때만 쓴다(기본 100장은 그대로).
// 같이 하는 사람은 거울처럼 좌우를 바꾸고(mirror) 서로 조금 마주 보게 돌린다. 요정(pixie)은 요술봉 쥔 오른팔을 쓰지 않게 늘 좌우를 바꾼다.
const P0=require('./pose_lib.js').P,{MH,mirrorMH}=require('./pose_mh.js'),P={...P0,...MH},fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,OUT,SEED='7',ONLY]=process.argv;let rs=+SEED;const R=()=>(rs=(rs*16807)%2147483647)/2147483647,pick=a=>a[Math.floor(R()*a.length)];
const IDS=['kay','jack','pixie','blackred','bess','navis','deepdark','oak','ember'];
const HT={kay:16.7,pixie:15.4,bess:17,jack:18.2,blackred:18.7,navis:17.5,deepdark:17.9,ember:16.9,oak:21.2};   // 키(0.1m)
const STAGE={서기:['street','park','rooftop','cafe','studio'],손짓:['street','park','rooftop','studio','club'],운동:['gym','beach','park','studio'],춤:['club','studio','rooftop','beach'],앉기:['park','cafe','studio','picnic'],먹기:['picnic','cafe','street','park'],마음:['street','park','studio','rooftop']};
const SW=o=>{if(!o)return o;const r={};for(const k in o)r[k==='l'?'r':k==='r'?'l':k]=o[k];return r};
function mirror(p){const q=JSON.parse(JSON.stringify(p));for(const k of ['ik','hand','legs','cl'])if(q[k])q[k]=SW(q[k]);
  for(const k of ['spine','head','hip','pel'])if(q[k])q[k]=[q[k][0],-(q[k][1]||0),-(q[k][2]||0)];if(q.flat==='l'||q.flat==='r')q.flat=q.flat==='l'?'r':'l';
  for(const t of Object.values(q.ik||{}))if(t&&typeof t==='object'){if(t.d)t.d=[-t.d[0],t.d[1],t.d[2]];for(const k of ['w','p','e'])if(t[k])t[k]=[-t[k][0],t[k][1],t[k][2]]}
  if(q.mh)q.mh=mirrorMH(q.mh);
  for(const pr of q.prop||[]){if(pr.b)pr.b=pr.b.endsWith('_r')?'hand_l':'hand_r';if(pr.at)pr.at=[-pr.at[0],pr.at[1],pr.at[2]]}return q}
function person(id,name,x,z,yaw,mir){const d=P[name];let o=JSON.parse(JSON.stringify(d.p));if(id==='pixie')mir=true;if(mir)o=mirror(o);
  if(id==='pixie'){if(o.ik)delete o.ik.r;if(o.hand)delete o.hand.r;o.prop=(o.prop||[]).filter(q=>q.b!=='hand_r')}
  if(o.glove){delete o.glove;const c=pick([0xd92b2b,0x2b5fd9,0x222222,0xf0c020]);o.prop=[{b:'hand_l',k:'glove',s:.8,c},{b:'hand_r',k:'glove',s:.8,c}]}
  if(!d.keephead){const h=o.head||[0,0,0];o.head=[h[0],(h[1]||0)-.45*yaw,h[2]||0]}   // 몸은 돌려도 얼굴은 카메라 쪽으로 반쯤
  return {id,x,z,yaw:Math.round(yaw),t:+(R()*6).toFixed(2),...o}}
const CAMB={stand:[10,8.5,0],wide:[10,8.5,0],sit:[9,7,0],low:[8,5.5,0],lie:[13,3,0]};
function make(i,name,cast){const d=P[name],n=cast.length,base=d.yaw!=null?d.yaw:pick([-30,-22,22,30]),xs=(d.same?{1:[0],2:[-6.5,6.5],3:[-12,0,12]}:{1:[0],2:[-4.8,4.8],3:[-7.8,0,7.8]})[n],people=[],props=[];
  cast.forEach((id,k)=>{const side=n===1?1:(xs[k]<0?1:-1);let yaw=n===1?base:(d.yaw!=null?side*Math.abs(d.yaw):side*(18+R()*12));const mir=n>1&&xs[k]>0&&!d.same;if(d.same)yaw=base;
    if(n===3&&k===1)yaw=d.yaw!=null?d.yaw:pick([-12,12]);people.push(person(id,name,xs[k],n===3&&k===1?-2.5:0,yaw,mir));if(d.seat)props.push({k:'bench',x:xs[k],z:(n===3&&k===1?-2.5:0)-.6,w:7,h:4.8})});
  // 카메라: 인물 키와 사람 수로 거리를 정하고, 발이 사진 아래쪽(땅 조금)에 오게 높이를 맞춘다(2차 지적: 여럿이면 아래 40%가 빈 땅이었음)
  const tall=Math.max(...cast.map(id=>HT[id])),cm=d.cam||'stand',UP=Object.values(d.p.ik||{}).some(g=>['up','tada','pointup','heart','selfie'].includes(g&&g.n||g))?3.5:0,Hs=tall*({stand:1,wide:1,sit:.82,low:.85,lie:.45}[cm])+UP,air=Math.max(0,...people.map(p=>p.air||0)),
    span=(n>1?xs[n-1]-xs[0]:0)+({wide:18,lie:22,low:12}[cm]||10)+(n>1?3:0),tn=Math.tan(17*Math.PI/180),zH=(Hs+air)*1.3/2/tn,zW=span*1.08/2/(tn*.8),z=Math.max(zH,zW),ly=Math.max((Hs+air)/2,z*tn-2.2);
  return {name:`${String(i+1).padStart(3,'0')}_${name}`,ko:d.ko,stage:pick(STAGE[d.cat]),people,props,cam:{y:+(ly+1.8).toFixed(1),z:+z.toFixed(1),ly:+ly.toFixed(1),lz:0,fov:34}}}
const names=ONLY?ONLY.split(','):Object.keys(process.env.MH==='only'?MH:process.env.MH?P:P0).filter(n=>!P[n].skip);   // MH=1 자료실 포즈도 함께, MH=only 자료실 포즈만(pose_mh.js)
// 몇 명이 하나: 1명 60 · 2명 28 · 3명 12. 9명이 고르게 나오게 가장 적게 나온 사람부터
const sizes=[];for(let i=0;i<names.length;i++)sizes.push(i%25<15?1:i%25<22?2:3);
const cnt=Object.fromEntries(IDS.map(i=>[i,0]));
const LONG={bess:1,ember:1};   // 긴 치마·긴 옷: 다리 동작을 하면 옷 때문에 무릎 꿇은 것처럼 보인다(1차 지적). 베스는 앉기도 빼기(치마가 의자를 덮어 서 있는 것처럼 보임)
let recent=[];const scenes=names.map((nm,i)=>{const d=P[nm],ok=IDS.filter(id=>!(LONG[id]&&d.skirt===0)&&!(id==='bess'&&d.seat)&&!(id==='deepdark'&&d.coat===0)),c=[];if(d.solo)sizes[i]=1;
  for(let k=0;k<sizes[i];k++){const pool=ok.filter(id=>!c.includes(id)).sort((a,b)=>(cnt[a]+(recent.includes(a)?8:0))-(cnt[b]+(recent.includes(b)?8:0))||R()-.5);c.push(pool[0]);cnt[pool[0]]++}recent=[...c,...recent].slice(0,5);return make(i,nm,c.map(id=>d.no&&d.no.includes(id)?d.alt:id))});   // no·alt: 그 사람만 바꿈(차례 세기는 그대로 두어 다른 장이 바뀌지 않게)   // recent: 바로 앞 장에 나온 사람은 미룸(2차: 베스가 5장 잇달아 나옴)
fs.mkdirSync(OUT,{recursive:true});const sp=path.join(OUT,'_spec.json');fs.writeFileSync(sp,JSON.stringify(scenes));console.log('인물별 장 수',JSON.stringify(cnt));
if(!process.env.NORUN)execFileSync('node',[path.join(__dirname,'scene_photo.js'),sp,OUT],{stdio:'inherit',env:{...process.env,W:process.env.W||'1080',H:process.env.H||'1350'}});
