// 말할 때 입 모양(2026-12-13 단셀3 "말할때입모양패치"): 목소리 → 프레임마다 벌림·오므림(공용 mouth.js의 feats·track)
// node talkshape.js <소리.f32> <표본율> <fps> → JSON {open:[], round:[]}
const fs=require('fs'),path=require('path');global.window={};
eval(fs.readFileSync(path.join(__dirname,'../../mouth.js'),'utf8'));
const [f,sr,fps]=process.argv.slice(2);const b=fs.readFileSync(f);const x=new Float32Array(b.buffer,b.byteOffset,b.length/4);
const t=window.Mouth.track(window.Mouth.feats(x,+sr,+fps),+fps,.8);
console.log(JSON.stringify({open:Array.from(t.open).map(v=>+v.toFixed(3)),round:Array.from(t.round).map(v=>+v.toFixed(3))}));
