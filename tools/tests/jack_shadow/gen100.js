// 잭 쉐도우 복싱 100장 목록 만들기(2026-12-14 잭복싱2): node tools/tests/jack_shadow/gen100.js → moves100.json
// 정면에서 팔이 가려지는 훅·바디 훅·어퍼컷은 준비·거두기를 다른 각도에서(2026-12-14 사용자 선택 2)
// 주먹 12가지 × (준비·맞는 순간·거두기 + 다른 각도 2) 60장, 피하기 18장, 발놀림 10장, 가드 6장, 섞기 6장
const fs=require('fs');
const PU=(n,s,y)=>({n,s,y});   // s: c.s 값, y: [주 각도, 다른 각도 1, 다른 각도 2]
const P=[
 PU('jab',{side:'l',r:[[.1,.12,1],[0,.1,1]],tw:-20,lean:4,p:[0,-1,0]},[2.0,2.8,1.2]),
 PU('straight',{r:[[-.02,.12,1],[.05,.1,1]],tw:55,lean:15,p:[0,-1,0]},[2.0,2.8,1.2]),
 PU('hook',{r:[[-.65,.12,.75],[.78,.12,.62]],tw:60,lean:6,p:[0,-1,0]},[2.75,2.0,-2.8]),
 PU('uppercut',{r:[[.1,-.5,.85],[.15,.85,.5]],tw:40,lean:4,up:.015,p:[0,-.3,-1]},[1.8,2.6,1.0]),
 PU('lhook',{side:'l',r:[[.65,.12,.75],[-.78,.12,.62]],tw:-25,lean:4,piv:30,p:[0,-1,0]},[-2.8,2.9,-2.2]),
 PU('lupper',{side:'l',r:[[-.1,-.5,.85],[-.15,.85,.5]],tw:-10,lean:4,up:.015,piv:15,p:[0,-.3,-1]},[-2.2,-2.8,2.9]),
 PU('body',{r:[[-.02,-.08,1],[.05,-.08,1]],tw:55,lean:14,dip:9,p:[0,-1,0]},[2.0,2.8,1.2]),
 PU('bjab',{side:'l',r:[[.1,-.1,1],[0,-.1,1]],tw:-20,lean:10,dip:10,p:[0,-1,0]},[2.0,2.8,1.2]),
 PU('rbhook',{r:[[-.8,-.3,.5],[.92,0,.4]],tw:50,lean:10,dip:12,p:[.7,.7,0]},[2.3,2.0,1.3]),
 PU('lbhook',{side:'l',r:[[.8,-.3,.5],[-.92,0,.4]],tw:-25,lean:8,dip:12,piv:30,p:[-.7,.7,0]},[-2.3,2.9,-2.2]),
 PU('overhand',{r:[[-.35,.45,.8],[.35,-.25,.9]],tw:60,lean:18,dip:6,p:[0,-1,0]},[1.8,2.6,1.1]),
 PU('jabstep',{side:'l',r:[[.1,.12,1],[0,.1,1]],tw:-20,lean:8,p:[0,-1,0]},[1.6,2.4,1.0])];
const STEP={jabstep:{ff:[.05,.32]}},M=[];
for(const m of P){const st=STEP[m.n];const add=(t,u,yaw)=>M.push(Object.assign({n:m.n+'_'+t,c:{s:m.s},u,yaw},st?{st}:{}));
 const arc=/hook|upper/.test(m.n);const ry=/^(hook|rbhook|uppercut)$/.test(m.n)?m.y[1]:m.y[0];add('ready',arc?.345:.325,ry);add('hit',.45,m.y[0]);add('back',arc?.6:.64,ry);add('hitB',.45,m.y[1]);add('hitC',.45,m.y[2])}
const WV=(n,w,u,yaw)=>M.push({n,c:{s:{weave:w,tw:0}},u,yaw});
[.3,.38,.48,.58,.68].forEach((u,i)=>WV('weave_'+i,{dip:28,roll:25,ln:10,u:1},u,2.9));
const DK={dip:32,roll:0,ln:14,u:0};WV('duck_down',DK,.33,2.0);WV('duck_low',DK,.46,2.0);WV('duck_up',DK,.62,2.0);WV('duck_lowB',DK,.46,1.2);
const SR={dip:16,roll:-30,ln:6,u:0},SL={dip:16,roll:30,ln:6,u:0};
WV('slipR_go',SR,.33,2.6);WV('slipR',SR,.46,2.6);WV('slipR_B',SR,.46,-3.1);WV('slipL_go',SL,.33,2.6);WV('slipL',SL,.46,2.6);WV('slipL_B',SL,.46,-3.1);
const PB={dip:6,roll:0,ln:-24,u:0};WV('pull',PB,.46,1.4);WV('pull_B',PB,.46,2.3);WV('pull_go',PB,.33,1.4);
const G={r:[[-.02,.12,1],[.05,.1,1]],tw:0};
const FT=[['stepF',{ff:[.05,.38]}],['stepB',{fr:[-.12,-.42]}],['stepL',{ff:[.2,.17],fr:[.03,-.2]}],['stepR',{ff:[-.08,.17],fr:[-.27,-.2]}],['pivot',{ff:[.05,.17],fr:[-.2,-.1],fy:[-30,-80],bl:40}]];
for(const [n,st] of FT)for(const [i,yaw] of [2.0,1.0].entries())M.push({n:n+'_'+'AB'[i],c:{s:G},u:.2,st,yaw});
[2.0,2.9,1.2,0,-2.2,3.14].forEach((yaw,i)=>M.push({n:'guard_'+i,c:{s:G},u:.2,yaw}));
const S=Object.fromEntries(P.map(m=>[m.n,m.s]));
M.push({n:'onetwo_A',c:{s:S.straight},u:.45,st:{ff:[.05,.27]},yaw:2.0},{n:'onetwo_B',c:{s:S.straight},u:.45,st:{ff:[.05,.27]},yaw:1.2},
 {n:'lhook_step',c:{s:S.lhook},u:.45,st:{ff:[.12,.2]},yaw:-2.8},{n:'upper_deep',c:{s:Object.assign({},S.uppercut,{dip:10})},u:.45,yaw:1.8},
 {n:'overhand_low',c:{s:Object.assign({},S.overhand,{dip:16,lean:22})},u:.45,yaw:2.6},{n:'jab_half',c:{s:S.jab},u:.38,yaw:2.0});
fs.writeFileSync(__dirname+'/moves100.json',JSON.stringify({moves:M,G:{pr:[.85,0,-.5],pl:[-.85,0,-.5]},P:{}}));console.log(M.length);
