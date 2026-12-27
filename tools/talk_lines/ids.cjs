// finetune.py가 읽을 낱말 번호 만들기: node tools/talk_lines/ids.cjs <작업 폴더>
const fs=require('fs'),W=require('path').resolve(process.argv[2])+'/',R=__dirname+'/../../',C=require(R+'talk/lines.js'),tok=C.tokenizer(JSON.parse(fs.readFileSync(W+'vocab.json','utf8'))),rd=f=>fs.readFileSync(f,'utf8').split('\n').filter(l=>l.trim()).map(l=>JSON.parse(l));
const T=[...'ABCDEFGHI'].flatMap(f=>rd(R+'tools/talk_lines/'+f+'.jsonl')).filter(l=>l.q.length);
fs.writeFileSync(W+'ids.json',JSON.stringify({ids:T.map(l=>l.id),train:T.flatMap((l,i)=>l.q.map(q=>[i,tok(C.PRE+q)])),test:rd(R+'tools/talk_lines/test.jsonl').map(t=>[t.id?[].concat(t.id).map(x=>T.findIndex(l=>l.id===x)):[],tok(C.PRE+t.t)])}))
