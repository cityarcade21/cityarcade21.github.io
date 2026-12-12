// 인물 단체사진(2026-12-12): 게임 모델 chars/<id>/를 한 장면에 세워 찍는다. 쓰는 법·주의는 .claude/skills/group-photo/SKILL.md
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/group_photo.js <저장.jpg> [a|b|c|plain|장면.json] [가로 1080] [세로 1350]
// 2배로 찍은 뒤 가로×세로로 줄여 저장한다(인스타 게시물 1080×1350, 정사각 1080 1080)
const {chromium}=require('playwright'),fs=require('fs'),{execFileSync}=require('child_process');const [,,OUT,SC='plain',VW='1080',VH='1350']=process.argv,PORT=process.env.PORT||8802;
// 세 줄 자리(뒤 2·가운데 1·앞 0). 키 큰 인물이 뒤. 인물이 늘면 x 간격 6~8로 한 줄에 3~4명
const POS={blackred:[-6.6,2,10,0],oak:[0,2,0,2],deepdark:[6.6,2,-10,4.1],jack:[-7.8,1,10,1.3],navis:[0,1,0,2.9],ember:[8.2,1,-10,.7],kay:[-6.3,0,8,2.2],pixie:[0,0,0,3.3],bess:[6.9,0,-8,5]};
const IK={plain:{},
 a:{blackred:{l:'up',r:'up'},oak:{r:'wave'},jack:{l:'hip'},navis:{r:'fwd'},ember:{l:'hip',r:'hip'},kay:{l:'wave'},bess:{r:'face'}},
 b:{blackred:{l:'hip',r:'hip'},oak:{l:'up',r:'up'},deepdark:{l:'face',r:'hip'},jack:{r:'wave'},navis:{l:'hip'},ember:{l:'fwd',r:'fwd'},kay:{l:'up',r:'up'},pixie:{l:'up'},bess:{r:'wave'}},
 c:{blackred:{l:'hip',r:'wave'},oak:{l:'hip',r:'hip'},deepdark:{l:'up',r:'hip'},jack:{l:'wave'},navis:{l:'wave',r:'hip'},ember:{l:'hip',r:'face'},kay:{l:'hip',r:'hip'},pixie:{l:'wave'},bess:{l:'hip'}}};
const scene=IK[SC]?{people:Object.keys(POS).map(id=>({id,x:POS[id][0],row:POS[id][1],yaw:POS[id][2],t:POS[id][3],ik:IK[SC][id]}))}:JSON.parse(fs.readFileSync(SC,'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:+VW,height:+VH},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});
 console.log(await p.title(),JSON.stringify(await p.evaluate(()=>window.__info)));   // 인물별 손목 오차(모델 단위 0.1m). 1을 넘으면 손이 목표에 못 닿은 것
 const tmp=OUT+'.2x.png';await p.screenshot({path:tmp});await b.close();
 execFileSync('python3',['-c',`from PIL import Image;import sys;Image.open(sys.argv[1]).convert('RGB').resize((${+VW},${+VH}),Image.LANCZOS).save(sys.argv[2],quality=93)`,tmp,OUT]);fs.unlinkSync(tmp)})();
