/* 미도리 원래 목소리: Kokoro af_jessica, 속도 0.9 (tools/voice/midori_lines.py와 같은 값, 2026-12-19 사용자 선택 M).
   새 대답을 브라우저 안에서 바로 소리로 만든다. 일은 Worker가 해서 얼굴이 멈추지 않는다.
   모델(약 92MB)은 voice/ 폴더에 조각이 있으면 그것을, 없으면 Hugging Face에서 받는다.
   Voice.load(진행 0~1) → Promise / Voice.unlock() 누를 때 / Voice.say(글, 빠르기, 시작할 때(입 모양)) → 다 말하면 끝나는 Promise / Voice.stop() */
window.Voice=(()=>{
const HF='https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/',CDN='https://cdn.jsdelivr.net/npm/',PARTS=4;
const WORK=`let tts;
onmessage=async({data:d})=>{try{
 if(d.init){const {base,local,HF,CDN,PARTS}=d.init,f0=self.fetch.bind(self),get=async u=>{const r=await f0(u);if(!r.ok)throw Error(r.status+' '+u);return r};
  const blob=async(u,type)=>URL.createObjectURL(new Blob([await (await get(u)).arrayBuffer()],{type}));
  const J='text/javascript',K=local?base+'voice/':CDN+'kokoro-js@1.2.1/dist/',O=local?base+'voice/':CDN+'@huggingface/transformers@'+d.init.TV+'/dist/';
  self.fetch=async(u,o)=>{u=String(u.url||u);if(!u.startsWith(HF))return f0(u,o);const n=u.slice(HF.length).split('?')[0];
   if(n.endsWith('.onnx')){const L=local?[...Array(PARTS).keys()].map(i=>base+'voice/model'+i+'.bin'):[u],P=[];let got=0;const all=92361116;
    for(const x of L){const r=(await get(x)).body.getReader();for(;;){const {done,value}=await r.read();if(done)break;P.push(value);got+=value.length;postMessage({p:Math.min(1,got/all)})}}
    return new Response(new Blob(P),{status:200,headers:{'content-length':String(got)}})}
   return f0(local?base+'voice/'+n.split('/').pop():u,o)};
  const [js,mjs,wasm]=await Promise.all([blob(K+'kokoro.web.js',J),blob(O+(local?'ort.mjs':'ort-wasm-simd-threaded.jsep.mjs'),J),blob(O+(local?'ort.wasm':'ort-wasm-simd-threaded.jsep.wasm'),'application/wasm')]);
  const M=await import(js);M.env.wasmPaths={mjs,wasm};tts=await M.KokoroTTS.from_pretrained('onnx-community/Kokoro-82M-v1.0-ONNX',{dtype:'q8',device:'wasm'});
  await tts.generate('Hi.',{voice:'af_jessica',speed:.9});postMessage({ready:1})}
 else{const a=await tts.generate(d.text,{voice:'af_jessica',speed:d.speed}),x=a.audio;postMessage({id:d.id,x,sr:a.sampling_rate},[x.buffer])}
}catch(e){postMessage({id:d.id,err:String(e&&e.message||e)})}}`;
let W,ctx,loading,job=0,wait={},run=0,src=null,tail=Promise.resolve();
function unlock(){ctx=ctx||new (window.AudioContext||window.webkitAudioContext)();if(ctx.state!=='running')ctx.resume().catch(()=>{})}
function load(onp){if(loading)return loading;return loading=new Promise((ok,no)=>{
 W=new Worker(URL.createObjectURL(new Blob([WORK],{type:'text/javascript'})),{type:'module'});
 W.onerror=e=>no(Error(e.message||'worker'));
 W.onmessage=({data:d})=>{if('p' in d)onp&&onp(d.p);else if(d.ready){Voice.ready=true;ok()}else if(d.id){const w=wait[d.id];delete wait[d.id];d.err?w.no(Error(d.err)):w.ok(d)}else no(Error(d.err))};
 W.postMessage({init:{base:new URL('.',document.baseURI).href,local:!!window.TALK_LOCAL_VOICE,HF,CDN,PARTS,TV:'3.5.1'}})})}
const make=(text,speed)=>new Promise((ok,no)=>{const id=++job;wait[id]={ok,no};W.postMessage({id,text,speed})});
const stopped=()=>({code:'stopped'});
async function play({x,sr},my,onstart){if(ctx.state!=='running')await Promise.race([ctx.resume().catch(()=>{}),new Promise(r=>setTimeout(r,800))]);if(ctx.state!=='running')throw {code:'no_gesture'};
 return new Promise((ok,no)=>{if(my!==run)return no(stopped());
 const b=ctx.createBuffer(1,x.length,sr);b.copyToChannel(x,0);const s=src=ctx.createBufferSource();s.buffer=b;s.connect(ctx.destination);
 const at=ctx.currentTime+.03;s.onended=()=>{if(src===s)src=null;my===run?ok():no(stopped())};s.start(at);
 let tr=null;try{tr={...Mouth.track(Mouth.feats(x,sr,60),60,.8),at,now:()=>ctx.currentTime}}catch(e){console.warn('mouth',e)}onstart&&onstart(tr)})}
/* 문장마다 만들어 이어 말한다: 첫 문장이 되는 대로 시작하고, 말하는 동안 다음 문장을 만든다 */
function say(text,rate,onstart){unlock();const my=run,L=text.match(/[^.!?]+[.!?]*["')]*\s*/g)||[text];let last;
 for(const t of L.map(s=>s.trim()).filter(Boolean)){const m=load().then(()=>my===run?make(t,.9*(rate||1)):Promise.reject(stopped()));m.catch(()=>{});last=tail=tail.catch(()=>{}).then(()=>m).then(d=>play(d,my,onstart))}
 return last||Promise.resolve()}
function stop(){run++;tail=Promise.resolve();if(src){try{src.stop()}catch{}src=null}}
return {ready:false,load,unlock,say,stop}})();
