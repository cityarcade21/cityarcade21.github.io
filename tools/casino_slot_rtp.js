// 카지노 슬롯머신(casino/index.html SL_W·SL_PAY·SL_CH2)이 길게 보면 건 돈의 몇 %를 돌려주는지 계산
// 쓰는 법: node tools/casino_slot_rtp.js
const s=require('fs').readFileSync(__dirname+'/../casino/index.html','utf8');
const m=s.match(/SL_W=\[([\d,]+)\],SL_PAY=\[([\d,]+)\],SL_CH2=(\d+)/);const W=m[1].split(',').map(Number),P=m[2].split(',').map(Number),C2=+m[3];
const T=W.reduce((a,b)=>a+b),p=W.map(w=>w/T);let rtp=0,hit=0;
for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let c=0;c<5;c++){const q=p[a]*p[b]*p[c],r=[a,b,c];
 const x=(a===b&&b===c)?P[a]:r.filter(v=>v===3).length===2?C2:0;rtp+=q*x;if(x)hit+=q}
console.log('돌려받는 비율 '+(rtp*100).toFixed(2)+'% · 당첨 확률 '+(hit*100).toFixed(1)+'% · 7 7 7 확률 1/'+Math.round(1/p[0]**3));
