// 페이지가 쓰는 파일 그대로 시험
// node tools/talk_lines/eval.cjs <작업 폴더> [test2.jsonl]
const fs=require('fs'),W=require('path').resolve(process.argv[2]),R=__dirname+'/../../talk/',C=require(R+'lines.js'),O=R+'lines/';(async()=>{const o=await import(W+'/n/package/dist/ort.wasm.min.mjs');o.env.wasm.numThreads=1;const ses=await o.InferenceSession.create(new Uint8Array(fs.readFileSync(O+'model.bin'))),tok=C.tokenizer(JSON.parse(fs.readFileSync(O+'vocab.json','utf8'))),J=JSON.parse(fs.readFileSync(O+'lines.json')),b=fs.readFileSync(O+'emb.bin'),h=fs.readFileSync(O+'head.bin');
const B=C.base(J.lines,new Int8Array(b.buffer,b.byteOffset,b.length),new Float32Array(h.buffer.slice(h.byteOffset,h.byteOffset+h.length)));
const te=fs.readFileSync(__dirname+'/'+(process.argv[3]||'test.jsonl'),'utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l));let ms=0;
const R2=[];for(const t of te){const v=await C.embed(o,ses,tok(C.PRE+t.t)),a=performance.now(),r=C.rank(B,v,t.t);ms+=performance.now()-a;R2.push({t,r,k:t.id&&[].concat(t.id).includes(r[0].id)})}
const inn=R2.filter(x=>x.t.id),out=R2.filter(x=>!x.t.id);console.log('1등',(inn.filter(x=>x.k).length/inn.length*100).toFixed(1),'고르는 시간',(ms/te.length).toFixed(1)+'ms');
const os=out.map(x=>x.r[0].sure).sort((a,b)=>b-a);if(os.length)for(const f of[.05,.1,.15,.2,.3]){const T=os[Math.floor(f*os.length)];console.log('범위밖 답',f,'문턱',T.toFixed(3),'맞음',(inn.filter(x=>x.k&&x.r[0].sure>T).length/inn.length*100).toFixed(0),'틀림',(inn.filter(x=>!x.k&&x.r[0].sure>T).length/inn.length*100).toFixed(0))}
fs.writeFileSync(W+'/wrong.txt',inn.filter(x=>!x.k).map(x=>x.t.id+' | '+x.t.t+' → '+x.r.slice(0,2).map(y=>y.id+' '+y.score.toFixed(2)).join(', ')).join('\n'))})()
