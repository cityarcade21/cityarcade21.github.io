/* 미리 녹음한 미도리의 대답(2026-12-27 사용자 "녹음 1,000개"). 인터넷의 AI를 부르지 않고 이 브라우저 안에서 고른다.
   lines/lines.json 상황마다 {id,q:[한국어 말],a:[[영어,자막,소리 묶음,시작,길이]]} · lines/pack*.bin 녹음 묶음 · lines/emb.bin 한국어 말의 뜻(384칸 int8)
   lines/model.bin 뜻을 숫자로 바꾸는 작은 모델(intfloat/multilingual-e5-small, 한국어·영어 낱말만 남김) · lines/vocab.json 그 낱말표
   load(진행 0~1) / answer(말, 다른 인식 후보) → {id,en,ko,at,score} / clip(대답) → 소리 Blob / missed 못 알아들은 말
   만들기: tools/talk_lines/ */
(root=>{
const D=384;
/* 낱말 나누기: XLM-R unigram, 점수 합이 가장 큰 나눔 */
function tokenizer(V){const M=new Map(V.map(([t,s],i)=>[t,[i,s]]));let L=1;for(const [t] of V)L=Math.max(L,t.length);const low=Math.min(...V.map(v=>v[1]))-10;
 return text=>{const ids=[0];for(const w of text.normalize('NFKC').trim().split(/\s+/)){if(!w)continue;const s='▁'+w,n=s.length,B=Array(n+1).fill(-1e9),P=[];B[0]=0;
  for(let i=0;i<n;i++){if(B[i]<-1e8)continue;let one=false;for(let j=i+1;j<=Math.min(n,i+L);j++){const v=M.get(s.slice(i,j));if(!v)continue;if(j===i+1)one=true;if(B[i]+v[1]>B[j]){B[j]=B[i]+v[1];P[j]=[i,v[0]]}}if(!one&&B[i]+low>B[i+1]){B[i+1]=B[i]+low;P[i+1]=[i,3]}}
  const o=[];for(let j=n;j>0;j=P[j][0])o.push(P[j][1]);ids.push(...o.reverse())}
  return [...ids.slice(0,62),2]}}
async function embed(ort,ses,ids){const n=ids.length,T=(f)=>new ort.Tensor('int64',BigInt64Array.from(ids,f),[1,n]);
 const o=(await ses.run({input_ids:T(x=>BigInt(x)),attention_mask:T(()=>1n),token_type_ids:T(()=>0n)})).last_hidden_state.data,v=new Float32Array(D);
 for(let i=0;i<n;i++)for(let k=0;k<D;k++)v[k]+=o[i*D+k];let s=0;for(const x of v)s+=x*x;s=Math.sqrt(s)||1;return v.map(x=>x/s)}
/* 글자 모양: 띄어쓰기를 뺀 한·두·세 글자 조각, 드문 조각일수록 크게(tf-idf) */
const grams=t=>{const s='^'+t.replace(/\s/g,'')+'$',o=new Set;for(let n=1;n<4;n++)for(let i=0;i+n<=s.length;i++)o.add(s.slice(i,i+n));return o};
/* 상황 고르기. 점수 = (뜻 .7 + 글자 .3으로 가장 가까운 말 .6, 가까운 네 개의 평균 .4) + 배운 분류기(head.bin). 2026-12-27 처음 듣는 말 662개로 잰 값으로 정함 */
const OK=.68;
function rank(B,raw,text){const N=B.own.length,C=B.lines.length,v=new Float32Array(D);let n=0;for(let d=0;d<D;d++){v[d]=raw[d]-B.mu[d];n+=v[d]*v[d]}n=Math.sqrt(n)||1;for(let d=0;d<D;d++)v[d]/=n;
 const f=new Float32Array(N);let q=0;for(const g of grams(text)){const p=B.inv.get(g);if(!p)continue;const w=Math.log(N/p.length);q+=w*w;for(const k of p)f[k]+=w*w}q=Math.sqrt(q)||1;
 const near=Array.from({length:C},()=>[]);for(let k=0;k<N;k++){let s=0;for(let d=0,p=k*D;d<D;d++)s+=v[d]*B.emb[p+d];near[B.own[k]].push(s/127*.7+.3*f[k]/q/B.len[k])}
 return B.lines.map((l,i)=>{const a=near[i].sort((x,y)=>y-x).slice(0,4);let h=B.bias[i];for(let d=0,p=i*D;d<D;d++)h+=v[d]*B.head[p+d];return{i,id:l.id,score:.6*a[0]+.4*a.reduce((x,y)=>x+y,0)/a.length+h}}).filter(r=>r.score===r.score).sort((a,b)=>b.score-a.score)}
/* q가 없는 특별 상황(_again)은 lines 맨 뒤에 둔다. head: 평균 384, 상황×384, 상황 */
function base(lines,emb,head){const own=[],inv=new Map,len=[],T=lines.filter(l=>l.q.length);T.forEach((l,i)=>l.q.forEach(q=>{const k=own.length;own.push(i);for(const g of grams(q)){const p=inv.get(g);p?p.push(k):inv.set(g,[k])}}));
 const N=own.length;len.length=0;let k=0;for(const l of T)for(const q of l.q){let s=0;for(const g of grams(q))s+=Math.log(N/inv.get(g).length)**2;len[k++]=Math.sqrt(s)||1}
 const C=T.length;return{all:lines,lines:T,emb,own,inv,len,mu:head.subarray(0,D),head:head.subarray(D,D+C*D),bias:head.subarray(D+C*D)}}
const PRE='query: ';
const core={tokenizer,embed,rank,base,grams,OK,D,PRE};
if(typeof module!=='undefined'){module.exports=core;return}

/* 화면 쪽 */
const DIR='lines/',WORK=`(${async function(){let ort,ses;onmessage=async({data:d})=>{try{
 if(d.init){const u=(b,type)=>URL.createObjectURL(new Blob([b],{type}));ort=await import(u(d.init.js,'text/javascript'));ort.env.wasm.numThreads=1;ort.env.wasm.wasmPaths={mjs:u(d.init.mjs,'text/javascript'),wasm:u(d.init.wasm,'application/wasm')};
  ses=await ort.InferenceSession.create(new Uint8Array(await d.init.model.arrayBuffer()),{executionProviders:['wasm']});await embed(ort,ses,[0,5,2]);postMessage({ready:1})}
 else postMessage({id:d.id,v:await embed(ort,ses,d.ids)})}catch(e){postMessage({id:d.id,err:String(e&&e.message||e)})}}}})();const D=${D};${embed}`;
let B,tok,Wk,loading,job=0;const wait={},packs={},used={},missed=[];let db;
const open=()=>db=db||new Promise(k=>{try{const q=indexedDB.open('midori-lines',1);q.onupgradeneeded=()=>q.result.createObjectStore('f');q.onsuccess=()=>k(q.result);q.onerror=q.onblocked=()=>k(null)}catch{k(null)}});
/* 큰 파일은 브라우저에 저장. 이름 뒤에 판 번호(ver)가 붙어 새로 만들면 다시 받는다 */
let ver='';
async function get(n,on){const d=await open(),key=n+'?'+ver,old=d&&await new Promise(k=>{try{const q=d.transaction('f').objectStore('f').get(key);q.onsuccess=()=>k(q.result);q.onerror=()=>k()}catch{k()}});if(old){on&&on(old.size);return old}
 for(let t=0;;t++){let had=0;try{const r=await fetch(DIR+n+'?'+ver);if(!r.ok)throw Error(r.status+' '+n);const P=[],q=r.body.getReader();for(;;){const {done,value}=await q.read();if(done)break;P.push(value);had+=value.length;on&&on(value.length)}const b=new Blob(P);
   try{if(d){const s=d.transaction('f','readwrite').objectStore('f');s.put(b,key);const c=s.openKeyCursor();c.onsuccess=()=>{const x=c.result;if(!x)return;if(!String(x.key).endsWith('?'+ver))s.delete(x.key);x.continue()}}}catch{}
   return b}catch(e){on&&on(-had);if(t>1)throw e;await new Promise(r=>setTimeout(r,800*(t+1)))}}}
function load(on){return loading=loading||(async()=>{const J=await (await fetch(DIR+'lines.json',{cache:'no-cache'})).json();ver=J.ver;let got=0;const add=n=>{got+=n;on&&on(Math.min(1,got/J.size))};
 const N=['model.bin','ort.wasm','ort.mjs','ort.js','vocab.json','emb.bin','head.bin'],F=Object.fromEntries(await Promise.all(N.map(async n=>[n,await get(n,add)])));
 tok=tokenizer(JSON.parse(await F['vocab.json'].text()));B=base(J.lines,new Int8Array(await F['emb.bin'].arrayBuffer()),new Float32Array(await F['head.bin'].arrayBuffer()));L.count=J.lines.reduce((n,l)=>n+l.a.length,0);
 await new Promise((ok,no)=>{Wk=new Worker(URL.createObjectURL(new Blob([WORK],{type:'text/javascript'})));Wk.onerror=e=>no(Error('worker '+(e.message||'')));
  Wk.onmessage=({data:d})=>{if(d.ready)return ok();if(!d.id)return no(Error(d.err));const w=wait[d.id];delete wait[d.id];d.err?w.no(Error(d.err)):w.ok(d.v)};Wk.postMessage({init:{js:F['ort.js'],mjs:F['ort.mjs'],wasm:F['ort.wasm'],model:F['model.bin']}})});
 L.ready=true;
 (async()=>{for(let i=0;i<J.packs;i++)await pack(i).catch(()=>{});L.all=true})()})().catch(e=>{loading=null;throw e})}
const pack=i=>packs[i]=packs[i]||get('pack'+i+'.bin').catch(e=>{delete packs[i];throw e});
const vec=t=>new Promise((ok,no)=>{const id=++job;wait[id]={ok,no};Wk.postMessage({id,ids:tok(PRE+t)})});
/* 같은 상황에서 가장 오래전에 한 대답을 고른다 */
function pick(l){const u=used[l.id]=used[l.id]||l.a.map(()=>-Math.random());let k=0;u.forEach((x,i)=>{if(x<u[k])k=i});u[k]=++job;const [en,ko,p,o,n]=l.a[k];return{id:l.id,en,ko,at:[p,o,n]}}
const special=id=>pick(B.all.find(l=>l.id===id));
/* 위험한 말은 점수와 상관없이 걱정하는 대답으로 */
const SOS=/죽고\s*싶|자살|살기\s*싫|살고\s*싶지\s*않|죽어\s*버리|죽었으면\s*좋겠|목숨을?\s*끊/;
async function answer(text,alts=[]){let best=null;if(SOS.test(text))return{...special('c_crisis'),score:9};for(const [i,t] of [text,...alts.slice(0,4)].entries()){const r=rank(B,await vec(t),t)[0];if(r){r.score-=i?.05:0;if(!best||r.score>best.score)best=r}}
 if(!best||best.score<OK){missed.push(text);return{...special('_again'),score:best?.score||0,near:best?.id}}
 return{...pick(B.lines[best.i]),score:best.score}}
const L=root.Lines={ready:false,all:false,count:0,load,answer,special,missed,clip:async l=>(await pack(l.at[0])).slice(l.at[1],l.at[1]+l.at[2],'audio/mpeg')};
})(typeof window!=='undefined'?window:globalThis);
