// 미도리 몸 다듬기 시험판(chars/midori/mbody.js)을 파일에 적용해 저장 — 치수 확인용.
// 쓰는 법: node tools/mbody_file.js <값 11~13·31~33> <저장.json> [모델.json]  →  python3 tools/body_size.py --file <저장.json>
const fs=require('fs'),path=require('path');
globalThis.MBODY_Q=+process.argv[2];
const MB=require('../chars/midori/mbody.js'),src=process.argv[4]||path.join(__dirname,'../chars/midori/midori_game.json');
const d=JSON.parse(fs.readFileSync(src,'utf8')),b=d.meshes[0],p0=b.pos.map(p=>p.slice());
MB.apply(d);let mx=0,sum=0,n=0;b.pos.forEach((p,i)=>{const e=Math.hypot(p[0]-p0[i][0],p[1]-p0[i][1],p[2]-p0[i][2]);if(e>mx)mx=e;if(e>1e-4){sum+=e;n++}});
fs.writeFileSync(process.argv[3],JSON.stringify(d));
console.log('mbody',process.argv[2],MB.mode,MB.p,'가장 많이 움직인 점',(mx*100).toFixed(2)+'mm','움직인 점',n,'평균',(sum/(n||1)*100).toFixed(2)+'mm');
