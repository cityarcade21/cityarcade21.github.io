/* 녹음 대답 묶기: node tools/princess_lines/build.cjs <작업 폴더>
   작업 폴더에 ogg/(rec.py가 만든 녹음), vocab.json(prune.py), mult.onnx(finetune.py의 ft1_q.onnx. 안 가르친 것은 talk/lines/model.bin과 다르다), scikit-learn이 든 v/, n/package(npm onnxruntime-web 1.22.0)이 있어야 한다. 결과는 talk/lines/ */
const fs=require('fs'),path=require('path'),crypto=require('crypto'),W=path.resolve(process.argv[2]),R=path.resolve(__dirname,'../..'),O=R+'/princess/lines/',C=require(R+'/princess/lines.js');
(async()=>{const ort=await import(W+'/n/package/dist/ort.wasm.min.mjs');ort.env.wasm.numThreads=1;
const T=['A','B','C','D','E','F','G','H','I'].filter(f=>fs.existsSync(__dirname+'/'+f+'.jsonl')).flatMap(f=>fs.readFileSync(__dirname+'/'+f+'.jsonl','utf8').split('\n').filter(l=>l.trim()).map(l=>JSON.parse(l))).filter(l=>l.id!=='_bored').sort((a,b)=>!a.q.length-!b.q.length);
const ses=await ort.InferenceSession.create(new Uint8Array(fs.readFileSync(W+'/mult.onnx'))),tok=C.tokenizer(JSON.parse(fs.readFileSync(W+'/vocab.json','utf8')));
/* 말이 그대로면 지난번 숫자를 다시 쓴다 */
const Q=T.flatMap(l=>l.q),key=crypto.createHash('md5').update(Q.join('\n')).digest('hex');
if(!fs.existsSync(W+'/emb.key')||fs.readFileSync(W+'/emb.key','utf8')!==key){const E=[];for(const q of Q)E.push(await C.embed(ort,ses,tok(C.PRE+q)));fs.writeFileSync(W+'/emb.f32',Buffer.concat(E.map(v=>Buffer.from(v.buffer))));fs.writeFileSync(W+'/emb.key',key)}
fs.writeFileSync(W+'/own.json',JSON.stringify(T.flatMap((l,i)=>l.q.map(()=>i))));
require('child_process').execFileSync(W+'/v/bin/python',[__dirname+'/head.py',W],{stdio:'inherit'});
fs.rmSync(O,{recursive:true,force:true});fs.mkdirSync(O,{recursive:true});for(const f of['emb.bin','head.bin'])fs.copyFileSync(W+'/'+f,O+f);
let packs=0,buf=[],at=0,miss=0;const put=()=>{if(buf.length)fs.writeFileSync(O+'pack'+packs+++'.bin',Buffer.concat(buf));buf=[];at=0};
/* 모든 상황의 첫 대답, 그다음 둘째 대답… 순서로 담는다: 앞 묶음 몇 개만 받아도 어느 상황이든 바로 답한다(lines.js pick) */
for(let r=0;r<Math.max(...T.map(l=>l.a.length));r++)for(const l of T){if(r>=l.a.length)continue;const [en,ko]=l.a[r],f=W+'/ogg/'+crypto.createHash('md5').update(en).digest('hex').slice(0,12)+'.ogg';if(!fs.existsSync(f)){miss++;l.a[r]=null;continue}const b=fs.readFileSync(f);if(at+b.length>3e6)put();buf.push(b);l.a[r]=[en,ko,packs,at,b.length];at+=b.length}for(const l of T)l.a=l.a.filter(Boolean);put();
for(const [a,b] of [['mult.onnx','model.bin'],['vocab.json','vocab.json'],['n/package/dist/ort.wasm.min.mjs','ort.js'],['n/package/dist/ort-wasm-simd-threaded.mjs','ort.mjs'],['n/package/dist/ort-wasm-simd-threaded.wasm','ort.wasm']])fs.copyFileSync(W+'/'+a,O+b);
const h=crypto.createHash('md5');for(const f of fs.readdirSync(O).sort())h.update(fs.readFileSync(O+f));h.update(JSON.stringify(T));
const size=['model.bin','ort.wasm','ort.mjs','ort.js','vocab.json','emb.bin','head.bin'].reduce((n,f)=>n+fs.statSync(O+f).size,0);
fs.writeFileSync(O+'lines.json',JSON.stringify({ver:h.digest('hex').slice(0,8),packs,size,lines:T}));
console.log('상황',T.length,'말',Q.length,'대답',T.reduce((n,l)=>n+l.a.length,0),'빠진 녹음',miss,'묶음',packs,'전체 MB',(fs.readdirSync(O).reduce((n,f)=>n+fs.statSync(O+f).size,0)/1e6).toFixed(1))})();
