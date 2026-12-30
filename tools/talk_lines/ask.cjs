// 묻는 말 시험: 끝을 올려 물은 말("피곤해?")을 미도리에게 묻는 말로 받는지. W=<작업 폴더> node tools/talk_lines/ask.cjs (acc.cjs test 뒤에. emb.bin·head.bin·mult.onnx를 쓴다)
const fs=require('fs'),R=require('path').resolve(__dirname,'../..')+'/',C=require(R+'talk/lines.js'),W=require('path').resolve(process.env.W),rd=f=>fs.readFileSync(f,'utf8').split('\n').filter(l=>l.trim()).map(l=>JSON.parse(l));
const T=[...'ABCDEFGHI'].flatMap(f=>rd(R+'tools/talk_lines/'+f+'.jsonl')).filter(l=>l.id!=='_bored').sort((a,b)=>!a.q.length-!b.q.length);
/* 기대: q 미도리에게 묻는 말로 답(원래 묻는 상황인 a_sleepy·a_meal·h_you_sulking은 짝이 없어도 됨) / s 내 얘기로 답(짝을 쓰면 틀림) / b 모를 때 둘 다 되는 대답 */
const X=`q|너 피곤해|0|c_tired
q|미도리 안 졸려|0|c_sleepy
q|너는 배 안 고파|0|a_meal
q|피곤하지 않아|0|a_sleepy
q|너 울었어|0|c_cried
q|너 요즘 외로워|0|c_lonely
q|혹시 화났어|1|h_you_sulking
q|넌 운동했어|0|c_exercised
q|지금 집에 있어|1|c_athome
q|너 스트레스 받아|0|c_stress
q|너 지금 행복해|0|c_happy
q|무서워|1|c_scared
q|추워|1|d_cold
q|안 추워|1|d_cold
q|퇴근했어|1|c_offwork
q|출근했어?|0|c_gowork
q|울었어 물음표|0|c_cried
q|너도 심심해|0|a_bored_me
q|웃겨|1|a_funny
q|보고 싶었어|1|a_missed_you
q|미도리 다이어트 해|0|c_diet
q|너 시험 있어|0|c_exam
q|너 머리 잘랐어|0|e_haircut_done
q|너 살쪘어|0|c_gained
q|질투 나|1|c_jealous
q|사랑해|1|h_love_you
q|서운했어|1|h_let_down
q|잠이 안 와요?|0|c_insomnia
q|신나|1|c_excited
q|쇼핑했어|1|c_shopping
s|나 피곤해|0|c_tired
s|아 너무 피곤하다|0|c_tired
s|나 배고파|0|c_hungry
s|배고파|-1|c_hungry
s|나 울었어|0|c_cried
s|울었어|0|c_cried
s|배고프다|1|c_hungry
s|졸리네|1|c_sleepy
s|추워 죽겠어|1|d_cold
s|계속 눈물이 나요|0|c_cried
s|우울해|0|c_depressed
s|외로워|0|c_lonely
s|나 차였어|0|c_rejected
s|머리 아파|0|c_headache
s|나 오늘 시험 있어|0|c_exam
s|사랑해|0|h_love_you
s|퇴근했어|-1|c_offwork
s|드디어 퇴근했어|0|c_offwork
s|추워 죽겠어|0|d_cold
s|나 너무 무서워|0|c_scared
s|헤어졌어|0|c_breakup
s|화나|0|c_angry
s|안 웃겨|0|a_not_funny
s|나 질투 나|0|c_jealous
b|피곤해|0|c_tired
b|배고파|0|c_hungry
b|졸려|0|c_sleepy
b|심심해|0|a_bored_me
b|추워|0|d_cold
b|퇴근했어|0|c_offwork
b|운동했어|0|c_exercised
b|행복해|0|c_happy`.split('\n').map(l=>l.split('|'));
(async()=>{const ort=await import(W+'/n/package/dist/ort.wasm.min.mjs');ort.env.wasm.numThreads=1;const ses=await ort.InferenceSession.create(new Uint8Array(fs.readFileSync(W+'/mult.onnx'))),tok=C.tokenizer(JSON.parse(fs.readFileSync(W+'/vocab.json','utf8'))),b=fs.readFileSync(W+'/emb.bin'),h=fs.readFileSync(W+'/head.bin'),B=C.base(T,new Int8Array(b.buffer,b.byteOffset,b.length),new Float32Array(h.buffer.slice(h.byteOffset,h.byteOffset+h.length)));
const rk=async t=>C.rank(B,await C.embed(ort,ses,tok(C.PRE+t)),t)[0];let ok=0;
for(const [k,t,tone,id] of X){const ask=C.asking(t,+tone),p=C.plain(t);let r=await rk(p);if(ask==='yes'&&!C.pair(T,r.id,ask)){const x=C.bare(p);if(x!==p){const y=await rk(x);if(y.sure>=C.OK&&y.score>r.score&&C.pair(T,y.id,ask))r=y}}
 const got=C.pair(T,r.id,ask),good=k==='s'?r.id===id&&!got:r.id===id&&(!!got||/^(a_sleepy|a_meal|h_you_sulking)$/.test(id));if(good)ok++;else console.log('다름',k,t,tone,'→',ask,r.id,r.score.toFixed(2),got?.id||'짝 없음','| 기대',id)}console.log('맞음',ok+'/'+X.length)})();
