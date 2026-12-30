/* 베스 소리 내기: 녹음을 틀고 입 모양을 뽑는다. talk/voice.js에서 녹음 재생만 가져왔다.
   unlock() 누를 때 / clip(주소나 Blob, 시작할 때(입 모양), 빠르기) → 다 말하면 끝남 / stop() / log·LOG 소리 기록 */
window.Voice=(()=>{
let el=null,okEl=false,run=0,opening=false;
/* 소리 기록: 폰에서 무슨 일이 있었는지 설정에서 보고 복사한다. 말한 내용은 남기지 않는다 */
const T0=performance.now(),LOG=[],log=(...a)=>{LOG.push(((performance.now()-T0)/1000).toFixed(1)+' '+a.join(' '));if(LOG.length>120)LOG.shift()};
const session=t=>{try{if(navigator.audioSession)navigator.audioSession.type=t}catch{}};   // 아이폰: 무음 스위치가 켜져 있어도 들리게
function wav(x,sr){const b=new DataView(new ArrayBuffer(44+x.length*2)),w=(o,s)=>[...s].forEach((c,i)=>b.setUint8(o+i,c.charCodeAt(0)));w(0,'RIFF');b.setUint32(4,36+x.length*2,true);w(8,'WAVEfmt ');b.setUint32(16,16,true);b.setUint16(20,1,true);b.setUint16(22,1,true);b.setUint32(24,sr,true);b.setUint32(28,sr*2,true);b.setUint16(32,2,true);b.setUint16(34,16,true);w(36,'data');b.setUint32(40,x.length*2,true);for(let i=0;i<x.length;i++)b.setInt16(44+i*2,Math.max(-1,Math.min(1,x[i]))*32767,true);return new Blob([b],{type:'audio/wav'})}
/* 소리는 audio 요소 하나로 낸다: 마이크를 쓴 뒤 끊기면 알 수 있고 다시 틀 수 있다. 처음 누를 때 빈 소리로 열어 둔다 */
function unlock(){if(okEl||opening)return;el=el||new Audio();if(el.dataset.busy)return;el.src=URL.createObjectURL(wav(new Float32Array(1200),24000));opening=true;el.play().then(()=>{log('소리 열림');okEl=true}).catch(e=>log('소리 못 엶',e.name)).finally(()=>opening=false)}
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
 el.onplaying=()=>{el.onplaying=null;onstart&&onstart(tr)};go()})}
/* 녹음 재생: 주소나 Blob. 입 모양은 소리를 풀어서 맞춘다. 베스의 대답은 Opus(ogg)라 못 트는 브라우저(iOS 18.4 이전 등)에서는 opus/ogg-opus-decoder.min.js(MIT)로 풀어 튼다. 그때만 받는다 */
let dec;const opus=()=>dec=dec||new Promise((ok,no)=>{const s=document.createElement('script');s.src='../talk/opus/ogg-opus-decoder.min.js';s.onload=()=>ok(window['ogg-opus-decoder'].OggOpusDecoder);s.onerror=()=>{dec=null;no(Error('opus'))};document.head.append(s)});
async function unopus(b){const D=await opus(),d=new D();await d.ready;try{const r=await d.decodeFile(new Uint8Array(await b.arrayBuffer()));return{x:r.channelData[0],sr:r.sampleRate}}finally{d.free()}}
async function clip(u,onstart,rate){const my=run,b=typeof u==='string'?new Blob([await (await fetch(u)).blob()],{type:'audio/mpeg'}):u,ogg=b.type==='audio/ogg';let x,sr=24000;const can=!ogg||!!new Audio().canPlayType('audio/ogg; codecs=opus');
 if(can)try{const C=window.OfflineAudioContext||window.webkitOfflineAudioContext;x=(await new C(1,1,sr).decodeAudioData(await b.arrayBuffer())).getChannelData(0)}catch(e){log('입 모양 못 맞춤',e.name)}
 if(my!==run)throw stopped();
 if(ogg&&!x){const d=await unopus(b);log('Opus 따로 풂');if(my!==run)throw stopped();return play({...d,rate},my,onstart)}
 return play({blob:b,x,sr,rate},my,onstart)}
function stop(){run++;tail=Promise.resolve();if(el?.dataset.busy)el.pause()}
const V={unlock,clip,stop,log,LOG,mic:()=>session('auto'),get state(){return okEl?'열림':'안 열림'}};return V})();
