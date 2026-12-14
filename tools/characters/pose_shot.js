// 동작 모음(pose_lib.js) 한 인물 확인 사진: node tools/characters/pose_shot.js <저장폴더> <인물> [동작,동작...] [무대]
// 동작 이름 mh_… 는 MakeHuman 자료실 포즈(pose_mh.js). 'mh'라고만 쓰면 그 포즈 전부.
// 서버는 저장소 뿌리에서 PORT(기본 8802). 작은 사진(DSF 1)으로 동작마다 한 장. 2026-12-12 "단체4"
const P={...require('./pose_lib.js').P,...require('./pose_mh.js').MH},fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,OUT,ID='kay',ONLY,STAGE='studio']=process.argv;
const CAM={stand:{y:10,z:40,ly:8.5,lz:0,fov:34},wide:{y:10,z:46,ly:8.5,lz:0,fov:34},sit:{y:9,z:38,ly:7,lz:0,fov:34},low:{y:8,z:36,ly:5.5,lz:0,fov:34},lie:{y:13,z:36,ly:3,lz:0,fov:34}};
function person(id,name,x=0,z=0,yaw){const d=P[name],o=JSON.parse(JSON.stringify(d.p));const p={id,x,z,yaw:yaw!=null?yaw:(d.yaw!=null?d.yaw:+(process.env.YAW||0)),...o};
  if(id==='pixie'){if(p.ik)delete p.ik.r;if(p.hand)delete p.hand.r;for(const q of p.prop||[])q.b='hand_l'}
  if(p.glove){delete p.glove;p.prop=[{b:'hand_l',k:'glove',s:.8,c:0xd92b2b},{b:'hand_r',k:'glove',s:.8,c:0xd92b2b}]}
  return p}
function scene(id,name,stage){const d=P[name],p=person(id,name),props=[];if(d.seat)props.push({k:'bench',x:0,z:-.6,w:7,h:4.8});
  return {name:`${name}_${id}`,stage,people:[p],props,cam:CAM[d.cam||'stand']}}
module.exports={person,scene,CAM};
if(require.main===module){const names=ONLY==='mh'?Object.keys(P).filter(n=>n.startsWith('mh_')):ONLY?ONLY.split(','):Object.keys(P);fs.mkdirSync(OUT,{recursive:true});
  const sp=path.join(OUT,'_spec.json');fs.writeFileSync(sp,JSON.stringify(names.map(n=>scene(ID,n,STAGE))));
  execFileSync('node',[path.join(__dirname,'scene_photo.js'),sp,OUT],{stdio:'inherit',env:{...process.env,W:process.env.W||'360',H:process.env.H||'450',DSF:process.env.DSF||'1'}})}
