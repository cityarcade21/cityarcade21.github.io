// 인물 단체사진(2026-12-12): 게임 모델 chars/<id>/를 한 장면에 세워 찍는다. 쓰는 법·주의는 .claude/skills/group-photo/SKILL.md
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/group_photo.js <저장.jpg> [v1~v5|a|b|c|plain|장면.json] [가로 1080] [세로 1350]
// 2배로 찍은 뒤 가로×세로로 줄여 저장한다(인스타 게시물 1080×1350, 정사각 1080 1080)
const {chromium}=require('playwright'),fs=require('fs'),{execFileSync}=require('child_process');const [,,OUT,SC='plain',VW='1080',VH='1350']=process.argv,PORT=process.env.PORT||8802;
// 세 줄 자리(뒤 2·가운데 1·앞 0). 키 큰 인물이 뒤. 인물이 늘면 x 간격 6~8로 한 줄에 3~4명
const POS={blackred:[-6.6,2,10,0],oak:[0,2,0,2],deepdark:[6.6,2,-10,4.1],jack:[-7.8,1,10,1.3],navis:[0,1,0,2.9],ember:[8.2,1,-10,.7],kay:[-6.3,0,8,2.2],pixie:[0,0,0,3.3],bess:[6.9,0,-8,5]};
const IK={plain:{},
 a:{blackred:{l:'up',r:'up'},oak:{r:'wave'},jack:{l:'hip'},navis:{r:'fwd'},ember:{l:'hip',r:'hip'},kay:{l:'wave'},bess:{r:'face'}},
 b:{blackred:{l:'hip',r:'hip'},oak:{l:'up',r:'up'},deepdark:{l:'face',r:'hip'},jack:{r:'wave'},navis:{l:'hip'},ember:{l:'fwd',r:'fwd'},kay:{l:'up',r:'up'},pixie:{l:'up'},bess:{r:'wave'}},
 c:{blackred:{l:'hip',r:'wave'},oak:{l:'hip',r:'hip'},deepdark:{l:'up',r:'hip'},jack:{l:'wave'},navis:{l:'wave',r:'hip'},ember:{l:'hip',r:'face'},kay:{l:'hip',r:'hip'},pixie:{l:'wave'},bess:{l:'hip'}}};
/* 다양한 포즈 5종 v1~v5(2026-12-12 사용자 요청 "너무 팔만 올린 거 말고 다양하게"): 자리 배치 3가지(뒤→앞 줄) + 사람마다 포즈.
   몸은 가운데를 향해 조금 돌려 세우고 머리만 카메라로 돌린다(자동). 바깥쪽 팔을 쓰면 옆 사람과 덜 겹친다(화면 왼쪽 사람은 r, 오른쪽 사람은 l).
   잭 몸 계열(jack·blackred·ember·oak)에는 chest·behind·present 양팔을 쓰지 않는다(팔꿈치가 벌어지거나 T자가 됨). 오크는 팔이 길어 shrug·wave가 옆 사람 얼굴을 가린다.
   앞줄 사람의 up은 뒷사람 얼굴을 가린다. 베스는 치마가 넓어 clasp가 안 닿는다 */
const HEADREL=['face','chin','salute','head','heart'];   // 머리 기준 목표: 머리를 돌리면 손이 얼굴을 가리므로 이 포즈의 사람은 몸·머리를 돌리지 않는다
const LAY={A:[['blackred','oak','deepdark'],['jack','navis','ember'],['kay','pixie','bess']],B:[['deepdark','oak','blackred'],['ember','jack','navis'],['bess','pixie','kay']],C:[['deepdark','oak','jack'],['navis','blackred','ember'],['pixie','bess','kay']]};
const V={
 v1:{lay:'A',ik:{blackred:{r:'hip'},oak:{l:'clasp',r:'clasp'},jack:{l:'hip',r:'chin'},navis:{l:'behind',r:'behind'},ember:{l:'hip'},kay:{r:'hip'},bess:{l:'skirt',r:'skirt'}}},
 v2:{lay:'B',ik:{deepdark:{r:'wave'},oak:{l:'hip',r:'hip'},blackred:{l:'salute'},ember:{l:'hip',r:'present'},jack:{l:'clasp',r:'clasp'},navis:{l:'fwd'},bess:{r:'wave'},pixie:{l:'chest'},kay:{l:'hip',r:'chin'}}},
 v3:{lay:'C',ik:{deepdark:{l:'hip',r:'head'},oak:{l:'heart',r:'heart'},jack:{l:'hip',r:'hip'},navis:{l:'shrug',r:'shrug'},blackred:{l:'clasp',r:'clasp'},ember:{l:'fwd',r:'fwd'},pixie:{l:'face'},bess:{r:'chin'},kay:{l:'head',r:'hip'}}},
 v4:{lay:'A',ik:{blackred:{l:'hip',r:'chin'},oak:{r:'salute'},jack:{r:'wave'},navis:{l:'hip',r:'hip'},ember:{l:'hip',r:'face'},kay:{l:'clasp',r:'clasp'},pixie:{l:'face'},bess:{l:'skirt',r:'chest'}}},
 v5:{lay:'B',ik:{oak:{l:'tada',r:'tada'},blackred:{l:'shrug',r:'shrug'},ember:{l:'clasp',r:'clasp'},jack:{r:'salute'},navis:{l:'hip',r:'chest'},bess:{r:'face'},pixie:{l:'tada'},kay:{l:'wave',r:'hip'}}}};
function vscene(v){const L=LAY[v.lay],people=[];L.forEach((ids,k)=>{const row=2-k,xs=row===2?[-6.6,0,6.6]:row===1?[-7.9,0,7.9]:ids[1]==='bess'?[-7.3,0,7.3]:[-6.6,0,6.9];
  ids.forEach((id,i)=>{const x=xs[i],n=people.length,hr=Object.values(v.ik[id]||{}).some(g=>HEADREL.includes(g)),yaw=hr?0:Math.round(-x*2.2),tilt=hr?0:[5,-4,0,-6,3,6,-5,0,4][n];people.push({id,x,row,yaw,t:n*.9,ik:v.ik[id],head:[0,-yaw*.75,tilt],spine:[0,0,-tilt/2]})})});return {people}}
const scene=V[SC]?vscene(V[SC]):IK[SC]?{people:Object.keys(POS).map(id=>({id,x:POS[id][0],row:POS[id][1],yaw:POS[id][2],t:POS[id][3],ik:IK[SC][id]}))}:JSON.parse(fs.readFileSync(SC,'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:+VW,height:+VH},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});
 console.log(await p.title(),JSON.stringify(await p.evaluate(()=>window.__info)));   // 인물별 손목 오차(모델 단위 0.1m). 1을 넘으면 손이 목표에 못 닿은 것
 const tmp=OUT+'.2x.png';await p.screenshot({path:tmp});await b.close();
 execFileSync('python3',['-c',`from PIL import Image;import sys;Image.open(sys.argv[1]).convert('RGB').resize((${+VW},${+VH}),Image.LANCZOS).save(sys.argv[2],quality=93)`,tmp,OUT]);fs.unlinkSync(tmp)})();
