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
let W,el=null,okEl=false,loading,job=0,wait={},run=0,tail=Promise.resolve(),slow=false,heardRun=-1,opening=false;
/* 소리 기록: 폰에서 무슨 일이 있었는지 설정에서 보고 복사한다. 말한 내용은 남기지 않는다 */
const T0=performance.now(),LOG=[],log=(...a)=>{LOG.push(((performance.now()-T0)/1000).toFixed(1)+' '+a.join(' '));if(LOG.length>120)LOG.shift()};
const session=t=>{try{if(navigator.audioSession)navigator.audioSession.type=t}catch{}};   // 아이폰: 무음 스위치가 켜져 있어도 들리게
function wav(x,sr){const b=new DataView(new ArrayBuffer(44+x.length*2)),w=(o,s)=>[...s].forEach((c,i)=>b.setUint8(o+i,c.charCodeAt(0)));w(0,'RIFF');b.setUint32(4,36+x.length*2,true);w(8,'WAVEfmt ');b.setUint32(16,16,true);b.setUint16(20,1,true);b.setUint16(22,1,true);b.setUint32(24,sr,true);b.setUint32(28,sr*2,true);b.setUint16(32,2,true);b.setUint16(34,16,true);w(36,'data');b.setUint32(40,x.length*2,true);for(let i=0;i<x.length;i++)b.setInt16(44+i*2,Math.max(-1,Math.min(1,x[i]))*32767,true);return new Blob([b],{type:'audio/wav'})}
/* 소리는 audio 요소 하나로 낸다: 마이크를 쓴 뒤 끊기면 알 수 있고 다시 틀 수 있다. 처음 누를 때 빈 소리로 열어 둔다 */
function unlock(){if(okEl||opening)return;el=el||new Audio();if(el.dataset.busy)return;el.src=URL.createObjectURL(wav(new Float32Array(1200),24000));opening=true;el.play().then(()=>{log('소리 열림');okEl=true}).catch(e=>log('소리 못 엶',e.name)).finally(()=>opening=false)}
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
const make=(text,speed)=>new Promise((ok,no)=>{const id=++job,a=performance.now();wait[id]={ok:d=>{log('만듦',((performance.now()-a)/1000).toFixed(1)+'초, 소리',(d.x.length/d.sr).toFixed(1)+'초');ok(d)},no};W.postMessage({id,text,speed})});
const stopped=()=>({code:'stopped'});
async function play({x,sr,blob,rate},my,onstart){session('playback');el=el||new Audio();
 return new Promise((ok,no)=>{if(my!==run)return no(stopped());
 const u=URL.createObjectURL(blob||wav(x,sr));let done=false,tries=0,last=-1,still=0,tr=null;el.dataset.busy=1;el.src=u;el.volume=1;el.muted=false;el.defaultPlaybackRate=el.playbackRate=rate||1;
 const end=(f,v)=>{if(done)return;done=true;clearInterval(t);el.onended=el.onpause=el.onerror=null;delete el.dataset.busy;URL.revokeObjectURL(u);f(v)};
 const go=()=>el.play().then(()=>{okEl=true}).catch(e=>{if(my!==run)return end(no,stopped());log('재생 실패',e.name);if(e.name==='NotAllowedError')end(no,{code:'no_gesture'});else if(++tries>3)end(no,Error('play '+e.name));else setTimeout(go,300)});
 el.onended=()=>{log('재생 끝');my===run?end(ok):end(no,stopped())};el.onerror=()=>end(no,Error('audio error'));
 el.onpause=()=>{if(done||el.ended)return;if(my!==run)return end(no,stopped());log('소리가 끊겨 다시 틂');if(++tries>3)end(no,Error('paused'));else setTimeout(go,250)};
 const t=setInterval(()=>{if(my!==run)return end(no,stopped());if(el.currentTime===last){if(++still>12){still=0;log('소리가 멈춰 있음');if(++tries>3)end(no,Error('stuck'));else go()}}else still=0;last=el.currentTime},250);
 if(x)try{tr={...Mouth.track(Mouth.feats(x,sr,60),60,.8),at:0,now:()=>el.currentTime}}catch(e){console.warn('mouth',e)}
 el.onplaying=()=>{el.onplaying=null;heardRun=my;onstart&&onstart(tr)};go()})}
/* 문장마다 만들어 이어 말한다. 차례가 된 뒤 limit(첫 문장)·4초(다음 문장) 안에 소리가 없으면 그 문장부터 alt(휴대폰 목소리)로 */
function say(text,rate,onstart,limit,alt){const my=run,a0=performance.now(),L=(text.match(/[^.!?]+[.!?]*["')]*\s*/g)||[text]).map(s=>s.trim()).filter(Boolean);let last;
 for(const t of L){const m=slow&&alt?Promise.reject(Error('slow')):load().then(()=>my===run?make(t,.9*(rate||1)):Promise.reject(stopped()));m.catch(()=>{});
  last=tail=tail.catch(()=>{}).then(async()=>{if(my!==run)throw stopped();let d;
   try{if(slow&&alt)throw Error('slow');d=await (alt?Promise.race([m,new Promise((_,r)=>setTimeout(()=>r(Error('slow')),heardRun===my?4000:Math.max(4000,limit-(performance.now()-a0))))]):m);if(my!==run)throw stopped();await play(d,my,onstart)}
   catch(e){if(e?.code||!alt)throw e;if(my!==run)throw stopped();if(!slow)log('휴대폰 목소리로 바꿈:',e.message);if(e.message==='slow')slow=true;await alt(t)}});last.catch(()=>{})}
 return last||Promise.resolve()}
/* 녹음 재생: 주소나 Blob. 입 모양은 소리를 풀어서 맞춘다. 미도리의 대답은 Opus(ogg)라 못 트는 브라우저(iOS 18.4 이전 등)에서는 opus/ogg-opus-decoder.min.js(MIT)로 풀어 튼다. 그때만 받는다 */
let dec;const opus=()=>dec=dec||new Promise((ok,no)=>{const s=document.createElement('script');s.src='opus/ogg-opus-decoder.min.js';s.onload=()=>ok(window['ogg-opus-decoder'].OggOpusDecoder);s.onerror=()=>{dec=null;no(Error('opus'))};document.head.append(s)});
async function unopus(b){const D=await opus(),d=new D();await d.ready;try{const r=await d.decodeFile(new Uint8Array(await b.arrayBuffer()));return{x:r.channelData[0],sr:r.sampleRate}}finally{d.free()}}
async function clip(u,onstart,rate){const my=run,b=typeof u==='string'?new Blob([await (await fetch(u)).blob()],{type:'audio/mpeg'}):u,ogg=b.type==='audio/ogg';let x,sr=24000;const can=!ogg||!!new Audio().canPlayType('audio/ogg; codecs=opus');
 if(can)try{const C=window.OfflineAudioContext||window.webkitOfflineAudioContext;x=(await new C(1,1,sr).decodeAudioData(await b.arrayBuffer())).getChannelData(0)}catch(e){log('입 모양 못 맞춤',e.name)}
 if(my!==run)throw stopped();
 if(ogg&&!x){const d=await unopus(b);log('Opus 따로 풂');if(my!==run)throw stopped();return play({...d,rate},my,onstart)}
 return play({blob:b,x,sr,rate},my,onstart)}
function stop(){run++;tail=Promise.resolve();if(el?.dataset.busy)el.pause()}
const V={ready:false,load,unlock,say,clip,stop,log,LOG,mic:()=>session('auto'),get slow(){return slow},get state(){return okEl?'열림':'안 열림'}};return V})();
