/* 말끝이 올라갔는지(2026-12-27 사용자 "문장의 끝을 올려서 질문하는데 그걸 인식 못해서"). 음성 인식은 글자만 주고 물음표를 안 붙이므로 마이크 소리의 높낮이를 따로 잰다.
   컴퓨터에서만 쓴다: 휴대폰은 음성 인식과 녹음이 마이크를 같이 못 써서, 켜면 인식이 멈춘다. 휴대폰에서는 0(모름)이 되고 lines.js asking이 말 모양으로 가린다
   Tone.on() 듣기 시작 / off() 마이크 놓기 / read() → 1 올라감, -1 내려감, 0 모름 */
(root=>{
/* 한 토막(약 45ms)의 목소리 높이(Hz). 목소리가 아니면 0 */
function pitch(x,sr){let e=0,m=0;for(const v of x)m+=v;m/=x.length;const y=Float32Array.from(x,v=>v-m);for(const v of y)e+=v*v;if(Math.sqrt(e/y.length)<.008)return 0;
 const lo=Math.floor(sr/450),hi=Math.ceil(sr/75),n=y.length-hi,C=new Float32Array(hi+2);if(n<hi*.6)return 0;let top=0;
 for(let k=lo-1;k<=hi;k++){let a=0,b=0,c=0;for(let i=0;i<n;i++){a+=y[i]*y[i+k];b+=y[i]*y[i];c+=y[i+k]*y[i+k]}C[k]=a/Math.sqrt(b*c||1);if(k>=lo&&C[k]>top)top=C[k]}
 if(top<.6)return 0;for(let k=lo;k<hi;k++)if(C[k]>top*.9&&C[k]>=C[k-1]&&C[k]>=C[k+1])return sr/k;return 0}
const med=a=>{const b=[...a].sort((x,y)=>x-y);return b[b.length>>1]};
/* F: [{t 밀리초, f Hz}]. 끝 0.1초가 그 앞 0.45초의 낮은 곳보다 반음 3개 넘게 높으면 올림 */
function judge(F){F=F.filter(p=>p.f);if(F.length<10)return 0;const te=F.at(-1).t;F=F.filter(p=>p.t>te-1300).map(p=>({t:p.t,s:12*Math.log2(p.f/100)}));const m=med(F.map(p=>p.s));F=F.filter(p=>Math.abs(p.s-m)<11);if(F.length<10)return 0;
 const end=F.filter(p=>p.t>te-100).map(p=>p.s),near=F.filter(p=>p.t<=te-100&&p.t>te-450).map(p=>p.s).sort((a,b)=>a-b),body=F.filter(p=>p.t<=te-200).map(p=>p.s);if(end.length<2||near.length<4||body.length<4)return 0;
 const e=med(end),low=near[near.length>>2],b=med(body);return e-low>=3&&e>b-.5?1:e<b-1&&e-low<1?-1:0}
if(typeof module!=='undefined'){module.exports={pitch,judge};return}
let st=null,cx,an,tick,F=[],want=false,no=false;
async function on(){if(no||!navigator.mediaDevices?.getUserMedia)return;want=true;F=[];if(st){cx.resume().catch(()=>{});return}
 try{const s=st=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}});if(!want){off();return}
  cx=cx||new AudioContext;cx.resume().catch(()=>{});an=cx.createAnalyser();an.fftSize=32768;an.src=cx.createMediaStreamSource(s);an.src.connect(an);
  /* 화면이 잠깐 멈춰도 놓치지 않게, 지난번 뒤로 온 소리(많으면 약 0.6초)를 25ms씩 나눠 잰다. 셋씩 묶어 가볍게 */
  const x=new Float32Array(32768),R=cx.sampleRate,k=Math.max(1,Math.round(R/16000)),y=new Float32Array(Math.round(R/k*.055)),hop=Math.round(R*.025),len=y.length*k;let done=cx.currentTime;
  clearInterval(tick);tick=setInterval(()=>{if(cx.state!=='running')return;const now=cx.currentTime;if(now-done<.025)return;an.getFloatTimeDomainData(x);let n=Math.min(Math.floor((now-done)*R/hop),Math.floor((x.length-len)/hop));done=now;
   while(n-->0){const o=x.length-len-n*hop;for(let i=0;i<y.length;i++){let a=0;for(let j=0;j<k;j++)a+=x[o+i*k+j];y[i]=a/k}const f=pitch(y,R/k);if(f)F.push({t:(now-n*hop/R)*1000,f})}
   if(F.length>400)F.splice(0,200)},50)}catch{no=true;st=null}}
function off(){want=false;clearInterval(tick);an?.src?.disconnect();st?.getTracks().forEach(t=>t.stop());st=null;F=[]}
root.Tone={on,off,read:()=>judge(F),clear:()=>{F=[]}};
})(typeof window!=='undefined'?window:globalThis);
