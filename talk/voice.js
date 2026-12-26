/* 미도리 원래 목소리: Kokoro af_jessica, 속도 0.9 (tools/voice/midori_lines.py와 같은 값, 2026-12-19 사용자 선택 M).
   새 대답을 브라우저 안에서 바로 소리로 만든다. 파일은 이 페이지가 받아서 Worker에 넘기고(제한이 센 곳에서는 Worker가 직접 못 받는다), 만드는 일은 Worker가 한다.
   모델(약 92MB)은 voice/ 폴더에 조각이 있으면 그것을, 없으면 Hugging Face에서 받는다.
   load(진행 0~1) / unlock() 누를 때 / say(글, 빠르기, 시작할 때(입 모양), 기다릴 ms) → 다 말하면 끝남, 너무 늦으면 {slow} 로 실패 / clip(주소, 시작할 때) 녹음 재생 / stop() */
window.Voice=(()=>{
const HF='https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/',CDN='https://cdn.jsdelivr.net/npm/',TV='3.5.1',ALL=92361116;
const WORK=`let tts;
onmessage=async({data:d})=>{try{
 if(d.init){const {js,mjs,wasm,files,HF}=d.init,f0=self.fetch.bind(self),url=(b,type)=>URL.createObjectURL(new Blob([b],{type}));
  self.fetch=async(u,o)=>{u=String(u.url||u);if(!u.startsWith(HF))return f0(u,o);const n=u.slice(HF.length).split('?')[0].split('/').pop(),b=files[n];return b?new Response(b,{status:200,headers:{'content-length':String(b.size)}}):new Response('',{status:404})};
  const M=await import(url(js,'text/javascript'));M.env.wasmPaths={mjs:url(mjs,'text/javascript'),wasm:url(wasm,'application/wasm')};
  tts=await M.KokoroTTS.from_pretrained('onnx-community/Kokoro-82M-v1.0-ONNX',{dtype:'q8',device:'wasm'});
  await tts.generate('Hi.',{voice:'af_jessica',speed:.9});postMessage({ready:1})}
 else{const a=await tts.generate(d.text,{voice:'af_jessica',speed:d.speed}),x=a.audio;postMessage({id:d.id,x,sr:a.sampling_rate},[x.buffer])}
}catch(e){postMessage({id:d.id,err:String(e&&e.message||e)})}}`;
let W,ctx,loading,job=0,wait={},run=0,src=null,tail=Promise.resolve(),cut=null;
const session=t=>{try{if(navigator.audioSession)navigator.audioSession.type=t}catch{}};   // 아이폰: 무음 스위치가 켜져 있어도 들리게
function unlock(){try{ctx=ctx||new (window.AudioContext||window.webkitAudioContext)();if(ctx.state!=='running')ctx.resume().catch(()=>{})}catch(e){console.warn('audio',e)}}
async function files(onp){const local=!!window.TALK_LOCAL_VOICE,v='voice/';let got=0;
 /* 한 번 받은 파일은 이 브라우저에 저장해 다음에는 바로 쓴다 */
 const db=await new Promise(k=>{try{const q=indexedDB.open('midori-voice',1);q.onupgradeneeded=()=>q.result.createObjectStore('f');q.onsuccess=()=>k(q.result);q.onerror=q.onblocked=()=>k(null)}catch{k(null)}});
 const old=u=>new Promise(k=>{if(!db)return k(null);try{const q=db.transaction('f').objectStore('f').get(u);q.onsuccess=()=>k(q.result||null);q.onerror=()=>k(null)}catch{k(null)}});
 const get=async(u,big)=>{const h=await old(u);if(h){if(big){got+=h.size;onp&&onp(Math.min(1,got/ALL))}return h}const b=await down(u,big);try{db&&db.transaction('f','readwrite').objectStore('f').put(b,u)}catch{}return b};
 const down=async(u,big)=>{const r=await fetch(u);if(!r.ok)throw Error(r.status+' '+u.split('/').pop());if(!big||!r.body)return r.blob();const P=[],q=r.body.getReader();for(;;){const {done,value}=await q.read();if(done)break;P.push(value);got+=value.length;onp&&onp(Math.min(1,got/ALL))}return new Blob(P)};
 const O=CDN+'@huggingface/transformers@'+TV+'/dist/ort-wasm-simd-threaded.jsep';
 const N=['config.json','tokenizer.json','tokenizer_config.json','af_jessica.bin'];
 const [js,mjs,wasm,model,...rest]=await Promise.all([get(local?v+'kokoro.web.js':CDN+'kokoro-js@1.2.1/dist/kokoro.web.js'),get(local?v+'ort.mjs':O+'.mjs'),get(local?v+'ort.wasm':O+'.wasm'),
  local?Promise.all([0,1,2,3].map(i=>get(v+'model'+i+'.bin',1))).then(a=>new Blob(a)):get(HF+'onnx/model_quantized.onnx',1),...N.map(n=>get(local?v+n:HF+(n.endsWith('.bin')?'voices/':'')+n))]);
 return {js,mjs,wasm,HF,files:{'model_quantized.onnx':model,...Object.fromEntries(N.map((n,i)=>[n,rest[i]]))}}}
function load(onp){return loading=loading||files(onp).then(init=>new Promise((ok,no)=>{
 W=new Worker(URL.createObjectURL(new Blob([WORK],{type:'text/javascript'})));
 W.onerror=e=>no(Error('worker '+(e.message||'')));
 W.onmessage=({data:d})=>{if(d.ready){V.ready=true;ok()}else if(d.id){const w=wait[d.id];delete wait[d.id];d.err?w.no(Error(d.err)):w.ok(d)}else no(Error(d.err))};
 W.postMessage({init})}))}
const make=(text,speed)=>new Promise((ok,no)=>{const id=++job;wait[id]={ok,no};W.postMessage({id,text,speed})});
const stopped=()=>({code:'stopped'});
async function awake(){unlock();if(ctx&&ctx.state!=='running')await Promise.race([ctx.resume().catch(()=>{}),new Promise(r=>setTimeout(r,800))]);if(!ctx||ctx.state!=='running')throw {code:'no_gesture'};session('playback')}
async function play({x,sr,buf},my,onstart){await awake();
 return new Promise((ok,no)=>{if(my!==run)return no(stopped());
 let b=buf;if(!b){b=ctx.createBuffer(1,x.length,sr);b.copyToChannel(x,0)}const s=src=ctx.createBufferSource();s.buffer=b;s.connect(ctx.destination);
 const at=ctx.currentTime+.03;s.onended=()=>{if(src===s)src=null;my===run?ok():no(stopped())};s.start(at);
 let tr=null;try{tr={...Mouth.track(Mouth.feats(b.getChannelData(0),b.sampleRate,60),60,.8),at,now:()=>ctx.currentTime}}catch(e){console.warn('mouth',e)}onstart&&onstart(tr)})}
/* 문장마다 만들어 이어 말한다: 첫 문장이 되는 대로 시작하고, 말하는 동안 다음 문장을 만든다 */
function say(text,rate,onstart,limit){unlock();const my=run,L=(text.match(/[^.!?]+[.!?]*["')]*\s*/g)||[text]).map(s=>s.trim()).filter(Boolean);
 if(!cut){let no;const p=new Promise((_,r)=>no=r);p.catch(()=>{});cut={p,no}}const c=cut;let last,on=false;
 if(limit)setTimeout(()=>{if(!c.on&&my===run)stop({slow:true})},limit);
 for(const t of L){const m=load().then(()=>my===run?make(t,.9*(rate||1)):Promise.reject(stopped()));m.catch(()=>{});last=tail=tail.catch(()=>{}).then(()=>m).then(d=>play(d,my,tr=>{c.on=true;onstart&&onstart(tr)}));last.catch(()=>{})}
 return last?Promise.race([last,c.p]):Promise.resolve()}
async function clip(u,onstart){unlock();const my=run,b=await (await fetch(u)).arrayBuffer();return play({buf:await ctx.decodeAudioData(b)},my,onstart)}
function stop(why){run++;tail=Promise.resolve();const c=cut;cut=null;c&&c.no(why||stopped());if(src){try{src.stop()}catch{}src=null}}
const V={ready:false,load,unlock,awake,say,clip,stop,mic:()=>session('auto'),get state(){return ctx?ctx.state:'none'}};return V})();
