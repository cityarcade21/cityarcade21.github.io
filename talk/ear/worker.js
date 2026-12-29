/* 미도리의 귀: 음성 인식 TinyASR를 돌리는 워커. 이 폴더(talk/ear/)만 GPL-3.0-or-later이고 전문은 LICENSE, 출처는 README.md.
   페이지(../ear.js)와는 메시지로만 주고받는다: 받음 {init}·{start:번호}·{pcm,id}·{drop} / 보냄 {ready}·{id,part,load}·{id,final,load,ms}·{id,err}. load는 소리 1초를 알아듣는 데 걸린 초 */
let x,M,S=0,L,busy=0,heard=0;const now=()=>performance.now()/1000,mem=()=>new Uint8Array(x.memory.buffer),str=p=>{if(!p)return'';const m=mem();let e=p;while(m[e])e++;return new TextDecoder().decode(m.slice(p,e))},put=b=>{const p=x.tinyasr_alloc(b.length);mem().set(b,p);return[p,b.length]};
const text=w=>w.map((z,i)=>(i&&!z.join?' ':'')+z.text).join('').replace(/\s+/g,' ').trim();let done=[],id=0,open='',eou=0,quiet=0;
function take(E){let ch=0;for(const e of E){if(e.type==='commit'){done.push(...e.words);open='';ch=1}else if(e.type==='replace'){done=e.words;open='';ch=1}else if(e.type==='partial'){open=text([...e.open,...e.tail]);ch=1}else if(e.type==='eou')eou=e.p>.5?2:1}return ch}
const all=()=>{const a=text(done);return(a+(a&&open?' ':'')+open).trim()};
function end(){const t=now();take(JSON.parse(str(x.tinyasr_session_finish(S))||'[]'));const s=all();x.tinyasr_session_free(S);S=0;postMessage({id,final:s.replace(/\s*(\.\.\.|…)$/,''),ms:(now()-t)*1000,load:busy/Math.max(.1,heard)})}
onmessage=({data:d})=>{try{if(d.init){x=new WebAssembly.Instance(new WebAssembly.Module(d.init.wasm),{env:{now}}).exports;const a=put(new Uint8Array(d.init.model)),v=put(new Uint8Array(d.init.vad)),e=x.tinyasr_alloc(512);M=x.tinyasr_load(a[0],a[1],v[0],v[1],e,512);x.tinyasr_dealloc(a[0],a[1]);x.tinyasr_dealloc(v[0],v[1]);if(!M)throw Error(str(e));L=put(new TextEncoder().encode('ko\0'));postMessage({ready:1});return}
 if(d.start){if(S)x.tinyasr_session_free(S);const e=x.tinyasr_alloc(512);mem()[e]=0;S=x.tinyasr_session_new(M,L[0],x.tinyasr_clock(),1,0,e,512);const why=S?'':str(e);x.tinyasr_dealloc(e,512);if(!S)throw Error(why);id=d.start;done=[];open='';eou=quiet=busy=heard=0;return}
 if(d.drop){if(S){x.tinyasr_session_free(S);S=0}return}
 if(d.pcm&&S&&d.id===id){const t=now(),p=x.tinyasr_alloc(d.pcm.length*4);new Float32Array(x.memory.buffer,p,d.pcm.length).set(d.pcm);const E=JSON.parse(str(x.tinyasr_session_push(S,p,d.pcm.length))||'[]');x.tinyasr_dealloc(p,d.pcm.length*4);busy+=now()-t;heard+=d.pcm.length/16000;
  const was=all();eou=0;const ch=take(E),s=all();if(ch&&s!==was){quiet=0;postMessage({id,part:s,load:busy/Math.max(.1,heard)})}else if(s)quiet+=d.pcm.length/16000;
  /* 문장이 확정되거나(말 끝나고 1~1.6초) 말이 끝났다고 보면(eou) 바로, 아니면 1.6초 조용할 때 마무리 */
  if(s&&(eou===2||done.length&&!open||quiet>1.6))end()}
 }catch(e){postMessage({id,err:String(e&&e.message||e)})}}
