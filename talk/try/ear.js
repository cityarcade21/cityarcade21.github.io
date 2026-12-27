/* 미도리의 귀 시험판: 휴대폰 안에서 도는 음성 인식 TinyASR(GPL-3.0-or-later, https://github.com/dkaraush/tinyasr, 전문은 LICENSE)로 브라우저의 SpeechRecognition을 대신한다. 이 파일도 GPL-3.0-or-later.
   ear.wasm·ear-relaxed.wasm(빠른 것, 되면 이것)·vad.gz는 https://dkaraush.github.io/tinyasr/ 에서 2026-12-27에 받은 그대로. 한국어 모델은 Hugging Face의 정해진 판에서 받아 지문(sha256)을 확인하고 브라우저에 저장
   좋은 점: 물음표를 붙여 줘 lines.js가 묻는 말을 안다. 물음표가 없으면 Tone.read()가 -1(묻는 말 아님) */
(()=>{
const AT=new URL('.',document.currentScript.src).href,MODEL='https://huggingface.co/TelegramMessenger/TinyASR/resolve/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/models/ko.tzf.gz',SUM='90628502ceb88b0d06f7d47a0d01f2a2c5be7ff5df940050c8a58837396a24f0',SIZE=37771646;
const chip=document.createElement('p');chip.style.cssText='position:fixed;z-index:5;left:50%;top:calc(64px + env(safe-area-inset-top));transform:translateX(-50%);margin:0;max-width:92vw;padding:5px 12px;border-radius:14px;background:#1d080dcc;color:#ffeee6;font-size:13px;line-height:1.5;text-align:center;pointer-events:none';
const tell=t=>{chip.textContent='듣기 시험판 · '+t;if(!chip.isConnected&&document.body)document.body.append(chip)};
const WORK=`let x,M,S=0,L,busy=0,heard=0;const now=()=>performance.now()/1000,mem=()=>new Uint8Array(x.memory.buffer),str=p=>{if(!p)return'';const m=mem();let e=p;while(m[e])e++;return new TextDecoder().decode(m.slice(p,e))},put=b=>{const p=x.tinyasr_alloc(b.length);mem().set(b,p);return[p,b.length]};
const text=w=>w.map((z,i)=>(i&&!z.join?' ':'')+z.text).join('').replace(/\\s+/g,' ').trim();let done=[],id=0,open='',eou=0,quiet=0;
function take(E){let ch=0;for(const e of E){if(e.type==='commit'){done.push(...e.words);open='';ch=1}else if(e.type==='replace'){done=e.words;open='';ch=1}else if(e.type==='partial'){open=text([...e.open,...e.tail]);ch=1}else if(e.type==='eou')eou=e.p>.5?2:1}return ch}
const all=()=>{const a=text(done);return(a+(a&&open?' ':'')+open).trim()};
function end(){const t=now();take(JSON.parse(str(x.tinyasr_session_finish(S))||'[]'));const s=all();x.tinyasr_session_free(S);S=0;postMessage({id,final:s.replace(/\\s*(\\.\\.\\.|…)$/,''),ms:(now()-t)*1000,load:busy/Math.max(.1,heard)})}
onmessage=({data:d})=>{try{if(d.init){x=new WebAssembly.Instance(new WebAssembly.Module(d.init.wasm),{env:{now}}).exports;const a=put(new Uint8Array(d.init.model)),v=put(new Uint8Array(d.init.vad)),e=x.tinyasr_alloc(512);M=x.tinyasr_load(a[0],a[1],v[0],v[1],e,512);x.tinyasr_dealloc(a[0],a[1]);x.tinyasr_dealloc(v[0],v[1]);if(!M)throw Error(str(e));L=put(new TextEncoder().encode('ko\\0'));postMessage({ready:1});return}
 if(d.start){if(S)x.tinyasr_session_free(S);const e=x.tinyasr_alloc(512);mem()[e]=0;S=x.tinyasr_session_new(M,L[0],x.tinyasr_clock(),1,0,e,512);const why=S?'':str(e);x.tinyasr_dealloc(e,512);if(!S)throw Error(why);id=d.start;done=[];open='';eou=quiet=busy=heard=0;return}
 if(d.drop){if(S){x.tinyasr_session_free(S);S=0}return}
 if(d.pcm&&S&&d.id===id){const t=now(),p=x.tinyasr_alloc(d.pcm.length*4);new Float32Array(x.memory.buffer,p,d.pcm.length).set(d.pcm);const E=JSON.parse(str(x.tinyasr_session_push(S,p,d.pcm.length))||'[]');x.tinyasr_dealloc(p,d.pcm.length*4);busy+=now()-t;heard+=d.pcm.length/16000;
  const was=all();eou=0;const ch=take(E),s=all();if(ch&&s!==was){quiet=0;postMessage({id,part:s,load:busy/Math.max(.1,heard)})}else if(s)quiet+=d.pcm.length/16000;
  /* 문장이 확정되거나(말 끝나고 1~1.6초) 말이 끝났다고 보면(eou) 바로, 아니면 1.6초 조용할 때 마무리 */
  if(s&&(eou===2||done.length&&!open||quiet>1.6))end()}
 }catch(e){postMessage({id,err:String(e&&e.message||e)})}}`;
const db=()=>new Promise(k=>{try{const q=indexedDB.open('midori-ear',1);q.onupgradeneeded=()=>q.result.createObjectStore('f');q.onsuccess=()=>k(q.result);q.onerror=q.onblocked=()=>k(null)}catch{k(null)}});
const gunzip=b=>new Response(b.stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
const bytes=async u=>{const r=await fetch(u);if(!r.ok)throw Error(r.status+' '+u.split('/').pop());return r.arrayBuffer()};
async function model(){const d=await db(),old=d&&await new Promise(k=>{const q=d.transaction('f').objectStore('f').get(SUM);q.onsuccess=()=>k(q.result);q.onerror=()=>k()});if(old)return old;
 const r=await fetch(MODEL);if(!r.ok)throw Error('모델 '+r.status);const P=[],q=r.body.getReader();let n=0;for(;;){const {done,value}=await q.read();if(done)break;P.push(value);n+=value.length;tell('귀를 받는 중 '+Math.min(99,n/SIZE*100|0)+'% (38MB, 처음 한 번)')}
 const b=new Blob(P),h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',await b.arrayBuffer()))].map(v=>v.toString(16).padStart(2,'0')).join('');if(h!==SUM)throw Error('받은 모델이 달라요');
 try{d&&d.transaction('f','readwrite').objectStore('f').put(b,SUM)}catch{}return b}
/* 부담: 소리 1초를 알아듣는 데 걸린 시간. 100%를 넘으면 이 휴대폰이 못 따라간다 */
const show=(t,d)=>tell('“'+(t||'…')+'” · 부담 '+Math.round(d.load*100)+'%');
let W,cur=null,seq=0,isReady=false,last='',heardAt=-1e9;
const ready=(async()=>{tell('귀를 준비하는 중');const [m,v,fast]=await Promise.all([model().then(gunzip),bytes(AT+'vad.gz').then(b=>gunzip(new Blob([b]))),bytes(AT+'ear-relaxed.wasm')]);const wasm=WebAssembly.validate(fast)?fast:await bytes(AT+'ear.wasm');
 await new Promise((ok,no)=>{W=new Worker(URL.createObjectURL(new Blob([WORK],{type:'text/javascript'})));W.onerror=e=>no(Error(e.message||'worker'));W.onmessage=({data:d})=>{if(d.ready)return ok();if(d.err&&!isReady)return no(Error(d.err));cur&&d.id===cur.id&&cur.got(d)};W.postMessage({init:{wasm,model:m,vad:v}},[m,v])});
 isReady=true;tell('준비됐어요. 말해 보세요')})();ready.catch(e=>{console.warn('ear',e);tell('귀를 준비하지 못했어요: '+e.message)});
/* 마이크: 한 번 열면 계속 두고, 듣는 동안에만 넘긴다. echoCancellation을 켜면 안드로이드가 통화 소리로 바뀌어 미도리 목소리가 작아지므로 끈다 */
let cx,st,opening;
const PROC=`registerProcessor('ear',class extends AudioWorkletProcessor{constructor(){super();this.r=sampleRate/16000;this.a=0;this.n=0;this.t=0;this.o=[]}process(i){const c=i[0][0];if(c)for(const v of c){this.a+=v;this.n++;this.t++;if(this.t>=this.r){this.t-=this.r;this.o.push(this.a/this.n);this.a=this.n=0;if(this.o.length===1600){const f=Float32Array.from(this.o);this.o=[];this.port.postMessage(f,[f.buffer])}}}return true}})`;
function mic(){cx=cx||new AudioContext;cx.resume().catch(()=>{});return opening=opening||(async()=>{st=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:true,autoGainControl:true}});
 if(!cx.ear){await cx.audioWorklet.addModule(URL.createObjectURL(new Blob([PROC],{type:'text/javascript'})));cx.ear=new AudioWorkletNode(cx,'ear');const g=cx.createGain();g.gain.value=0;cx.ear.connect(g).connect(cx.destination);cx.ear.port.onmessage=({data})=>{if(cur&&isReady)cur.feed(data)}}
 cx.src=cx.createMediaStreamSource(st);cx.src.connect(cx.ear)})().catch(e=>{opening=null;throw e})}
const shut=()=>{cx?.src?.disconnect();st?.getTracks().forEach(t=>t.stop());st=opening=null};document.addEventListener('visibilitychange',()=>{if(document.hidden)shut()});
class Ear{constructor(){this.on=false;this.started=false}
 start(){if(this.on)throw Error('already');this.on=true;
  /* 방금 한 문장을 다 들었으면 바로 끝낸다: 페이지(hearSpeech)는 이어 듣기가 빈손이면 기다리지 않고 대답으로 넘어간다 */
  if(performance.now()-heardAt<80){heardAt=-1e9;setTimeout(()=>{if(this.on){this.on=false;this.onend?.()}},0);return}
  this.id=++seq;cur=this;mic().then(async()=>{await ready;if(!this.on)return;if(cx.state!=='running'){await Promise.race([cx.resume(),new Promise(r=>setTimeout(r,400))]);if(cx.state!=='running')return this.fail('not-allowed')}if(!this.on)return;W.postMessage({start:this.id});this.go=true},e=>this.fail(e.name==='NotFoundError'?'audio-capture':'not-allowed')).catch(()=>this.fail('service-not-allowed'))}
 feed(pcm){if(this.go)W.postMessage({pcm,id:this.id},[pcm.buffer])}
 fail(error){if(!this.on)return;this.on=false;if(cur===this)cur=null;this.onerror?.({error});this.onend?.()}
 say(t,isFinal){const r=[{transcript:t,confidence:1}];r.isFinal=isFinal;this.onresult?.({resultIndex:0,results:[r]})}
 got(d){if(!this.on)return;if(d.err){console.warn('ear',d.err);tell('듣다가 오류: '+d.err);return this.fail('aborted')}
  if('part'in d){if(!this.started){this.started=true;this.onspeechstart?.()}last=d.part;show(d.part,d);this.say(d.part,false);return}
  if('final'in d){last=d.final;show(d.final,d);this.on=false;cur=null;if(d.final){heardAt=performance.now();this.say(d.final,true)}this.onend?.()}}
 stop(){this.abort()}
 abort(){if(!this.on)return;this.on=false;if(cur===this)cur=null;W?.postMessage({drop:1})}}
window.SpeechRecognition=window.webkitSpeechRecognition=Ear;
window.Tone={on(){},off(){},clear(){last=''},read:()=>last?/\?\s*$/.test(last)?1:-1:0};
})();
