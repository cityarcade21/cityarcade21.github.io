/* 미도리의 귀(2026-12-29 사용자 "실제 페이지에 넣을 준비"): 기기 안에서 도는 음성 인식. 물음표를 붙여 줘 "피곤해?"와 "피곤해"를 가린다. 소리는 밖으로 나가지 않는다.
   실제 인식은 ear/ 폴더의 워커가 한다(TinyASR, 그 폴더만 GPL-3.0). 여기는 모델 받기·마이크·브라우저 SpeechRecognition과 같은 모양의 껍데기(Ear.Rec)
   Ear.load() 모델 받기(38MB, 처음 한 번. 지문 sha256 확인) / Ear.ok 써도 되는지 / Ear.quick 말이 끝나면 바로 대답으로 / Ear.tone() 1 물음표, -1 없음 / Ear.shut() 마이크 놓기
   받는 동안, 실패했을 때, 기기가 못 따라갈 때(부담 110% 넘게 두 번)는 ok가 false라 index.html이 브라우저 인식을 쓴다 */
(()=>{
const AT=new URL('ear/',document.currentScript.src).href,MODEL='https://huggingface.co/TelegramMessenger/TinyASR/resolve/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/models/ko.tzf.gz',SUM='90628502ceb88b0d06f7d47a0d01f2a2c5be7ff5df940050c8a58837396a24f0';
const log=(...a)=>window.Voice?.log('귀',...a);
const db=()=>new Promise(k=>{try{const q=indexedDB.open('midori-ear',1);q.onupgradeneeded=()=>q.result.createObjectStore('f');q.onsuccess=()=>k(q.result);q.onerror=q.onblocked=()=>k(null)}catch{k(null)}});
const gunzip=b=>new Response(b.stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
const bytes=async f=>{const r=await fetch(AT+f);if(!r.ok)throw Error(r.status+' '+f);return r.arrayBuffer()};
async function model(){const d=await db(),old=d&&await new Promise(k=>{try{const q=d.transaction('f').objectStore('f').get(SUM);q.onsuccess=()=>k(q.result);q.onerror=()=>k()}catch{k()}});if(old)return old;
 const r=await fetch(MODEL);if(!r.ok)throw Error('모델 '+r.status);const b=await r.blob(),h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',await b.arrayBuffer()))].map(v=>v.toString(16).padStart(2,'0')).join('');if(h!==SUM)throw Error('받은 모델이 다름');
 try{d&&d.transaction('f','readwrite').objectStore('f').put(b,SUM)}catch{}return b}
let W,cur=null,seq=0,last='',heardAt=-1e9,slow=0,loading;
/* 아이폰은 아직 시험하지 않아 브라우저 인식 그대로. 데이터 아끼기를 켠 기기도 받지 않는다 */
const can=!/iPhone|iPad/i.test(navigator.userAgent)&&!(/Mac/.test(navigator.platform)&&navigator.maxTouchPoints>1)&&!navigator.connection?.saveData&&!!(window.DecompressionStream&&window.AudioWorkletNode&&window.crypto?.subtle&&navigator.mediaDevices?.getUserMedia);
function off(why){E.ok=false;E.failed=true;log('끔',why);shut();W?.terminate();W=null}
function load(){if(!can)return Promise.resolve(false);return loading=loading||(async()=>{const t=performance.now(),[m,v,fast,js]=await Promise.all([model().then(gunzip),bytes('vad.gz').then(b=>gunzip(new Blob([b]))),bytes('ear-relaxed.wasm'),bytes('worker.js')]);const wasm=WebAssembly.validate(fast)?fast:await bytes('ear.wasm');
 await new Promise((ok,no)=>{W=new Worker(URL.createObjectURL(new Blob([js],{type:'text/javascript'})));W.onerror=e=>{no(Error(e.message||'worker'));if(E.ok){const c=cur;off(e.message);c?.fail('aborted')}};
  W.onmessage=({data:d})=>{if(d.ready)return ok();if(d.err&&!E.ok)return no(Error(d.err));if(cur&&d.id===cur.id)cur.got(d)};W.postMessage({init:{wasm,model:m,vad:v}},[m,v])});
 E.ok=true;log('준비됨',((performance.now()-t)/1000).toFixed(1)+'초');return true})().catch(e=>{E.failed=true;log('준비 못 함',e.message);W?.terminate();W=null;return false})}
/* 마이크: 한 번 열면 두고 듣는 동안에만 넘긴다. echoCancellation을 켜면 안드로이드가 통화 소리로 바뀌어 미도리 목소리가 작아지므로 끈다 */
let cx,st,opening,turn=0;
const PROC=`registerProcessor('ear',class extends AudioWorkletProcessor{constructor(){super();this.r=sampleRate/16000;this.a=0;this.n=0;this.t=0;this.o=[]}process(i){const c=i[0][0];if(c)for(const v of c){this.a+=v;this.n++;this.t++;if(this.t>=this.r){this.t-=this.r;this.o.push(this.a/this.n);this.a=this.n=0;if(this.o.length===1600){const f=Float32Array.from(this.o);this.o=[];this.port.postMessage(f,[f.buffer])}}}return true}})`;
function mic(){cx=cx||new AudioContext;cx.resume().catch(()=>{});if(opening)return opening;const my=++turn;return opening=(async()=>{const s=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:true,autoGainControl:true}});
 if(my!==turn||!cur){s.getTracks().forEach(t=>t.stop());if(my===turn)opening=null;return}   // 여는 사이에 멈췄으면 놓는다
 st=s;st.getTracks()[0].onended=()=>{if(st===s)shut()};
 if(!cx.ear){await cx.audioWorklet.addModule(URL.createObjectURL(new Blob([PROC],{type:'text/javascript'})));cx.ear=new AudioWorkletNode(cx,'ear');const g=cx.createGain();g.gain.value=0;cx.ear.connect(g).connect(cx.destination);cx.ear.port.onmessage=({data})=>cur?.feed(data)}
 cx.src=cx.createMediaStreamSource(s);cx.src.connect(cx.ear)})().catch(e=>{if(my===turn)opening=null;throw e})}
function shut(){turn++;cx?.src?.disconnect();if(cx)cx.src=null;st?.getTracks().forEach(t=>t.stop());st=opening=null}
document.addEventListener('visibilitychange',()=>{if(document.hidden)shut()});
class Rec{
 start(){if(this.on)throw Error('already');this.on=true;
  /* 방금 한 문장을 다 들었으면 바로 끝낸다: index.html hearSpeech는 이어 듣기가 빈손이면 기다리지 않고 대답으로 넘어간다 */
  if(E.quick&&performance.now()-heardAt<80){heardAt=-1e9;setTimeout(()=>{if(this.on){this.on=false;this.onend?.()}},0);return}
  this.id=++seq;cur=this;this.n=0;if(performance.now()-heardAt>3000)last='';
  mic().then(async()=>{if(!this.on)return;if(cx.state!=='running'){await Promise.race([cx.resume(),new Promise(r=>setTimeout(r,400))]);if(cx.state!=='running')return this.fail('not-allowed')}if(!this.on||!W)return;W.postMessage({start:this.id});this.go=true}).catch(e=>{log('마이크',e.name);this.fail(e.name==='NotFoundError'?'audio-capture':'not-allowed')})}
 feed(pcm){if(!this.go)return;
  /* 1분 동안 말이 없으면 한 번 끝냈다 다시 듣는다: 오래 조용하면 쉬는 일은 index.html이 정한다 */
  if(!this.heard&&++this.n>600){this.abort();this.onend?.();return}
  W?.postMessage({pcm,id:this.id},[pcm.buffer])}
 fail(error){if(!this.on)return;this.on=false;if(cur===this)cur=null;this.onerror?.({error});this.onend?.()}
 say(t,isFinal){const r=[{transcript:t,confidence:1}];r.isFinal=isFinal;this.onresult?.({resultIndex:0,results:[r]})}
 got(d){if(!this.on)return;if(d.err){off(d.err);return this.fail('aborted')}
  if('part'in d){if(!this.heard){this.heard=true;this.onspeechstart?.()}last=d.part;this.load=d.load;this.say(d.part,false);return}
  if('final'in d){last=d.final;this.load=d.load;this.weigh();this.on=false;cur=null;if(d.final){heardAt=performance.now();this.say(d.final,true)}this.onend?.()}}
 /* 기기가 못 따라가면 다음 듣기부터 브라우저 인식으로 */
 weigh(){if(!this.load)return;log('들음','부담 '+Math.round(this.load*100)+'%');slow=this.load>1.1?slow+1:0;this.load=0;if(slow>1&&(window.SpeechRecognition||window.webkitSpeechRecognition))setTimeout(()=>off('느림'))}
 stop(){this.abort()}
 abort(){if(!this.on)return;this.on=false;if(cur===this)cur=null;this.weigh();W?.postMessage({drop:1})}}
const E=window.Ear={ok:false,can,quick:true,load,shut,Rec,tone:()=>last?/\?\s*$/.test(last)?1:-1:0};
})();
