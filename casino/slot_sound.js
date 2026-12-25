// LUCKY 7 슬롯 소리(소리 파일 없이 브라우저가 만듦): 버튼(베팅 3개·SPIN·LEAVE)·릴 돌아가는 소리·당첨(배수마다 다름).
// 소리마다 한 번만 버퍼로 만들어 두고 다시 틀기 때문에 휴대폰에서도 가벼움. SlotSound.make(이름,SR) -> Float32Array, SlotSound.play(ac,이름)
(function(){
const PI2=Math.PI*2,VOL=.5;
// 릴: index slotSpin의 움직임과 같은 값(칸 수·걸리는 시간·cubic-bezier). 그쪽을 바꾸면 여기도 바꿀 것
const REELS=[[17,900],[24,1350],[31,1800]],BZ=[.18,.7,.3,1.04];
const bz=(a,b,t)=>3*a*t*(1-t)*(1-t)+3*b*t*t*(1-t)+t*t*t;
function crossings(n,ms){const out=[];let k=1;for(let i=1;i<=2000&&k<=n;i++){const t=i/2000;while(k<=n&&bz(BZ[1],BZ[3],t)*n>=k-.5){out.push(bz(BZ[0],BZ[2],t)*ms/1000);k++}}return out}// 그림이 가운데 줄을 지나는 때(초)
function kit(sec,SR){const d=new Float32Array(Math.ceil(sec*SR));let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/1073741823.5-1};
 const add=(t,dur,f)=>{const a=Math.round(t*SR),n=Math.min(d.length-a,Math.round(dur*SR));for(let i=0;i<n;i++)d[a+i]+=f(i/SR)*Math.min(1,i/(SR*.0015))*Math.min(1,(n-i)/(SR*.004))};
 return{d,rnd,add,
  tone:(t,f,v,dec,dur)=>add(t,dur||dec*6,x=>v*Math.exp(-x/dec)*Math.sin(PI2*f*x)),
  bell:(t,f,v,dec)=>add(t,dec*5,x=>v*(Math.exp(-x/dec)*Math.sin(PI2*f*x)+.45*Math.exp(-x/dec*2)*Math.sin(PI2*f*2.01*x)+.25*Math.exp(-x/dec*4)*Math.sin(PI2*f*3.98*x))),
  drop:(t,a,b,v,dec)=>{let ph=0;add(t,dec*6,x=>{ph+=PI2*(b+(a-b)*Math.exp(-x/.025))/SR;return v*Math.exp(-x/dec)*Math.sin(ph)})},
  noise:(t,v,dec,hp)=>{let lp=0;add(t,dec*6,x=>{const w=rnd();lp+=(w-lp)*hp;return v*Math.exp(-x/dec)*(w-lp)})}}}
const coin=(k,t,v)=>{const f=2300+(k.rnd()+1)*700;k.bell(t,f,v,.05);k.bell(t+.03,f*1.34,v*.7,.06)};
const M={
 bet0:k=>{k.noise(0,.25,.004,.4);k.bell(0,1320,.28,.045)},// $5·$25·$100: 클수록 높고 칩이 많이 부딪힘
 bet1:k=>{k.noise(0,.25,.004,.4);k.bell(0,1568,.28,.045);k.bell(.055,1976,.24,.05)},
 bet2:k=>{k.noise(0,.25,.004,.4);k.bell(0,1760,.28,.045);k.bell(.05,2217,.24,.05);k.bell(.1,2794,.24,.07)},
 leave:k=>{k.noise(0,.2,.005,.3);k.tone(0,620,.3,.04);k.tone(.07,415,.3,.06)},
 lever:k=>{k.noise(0,.5,.006,.25);k.drop(0,260,85,.75,.06);k.noise(.075,.35,.008,.3);k.drop(.075,420,180,.35,.035)},// SPIN: 묵직한 철컥
 spin:k=>{REELS.forEach(([n,ms],r)=>{const T=ms/1000,ph=[1,1.13,1.27][r];
   crossings(n,ms).forEach(t=>{const slow=t/T;k.noise(t,.1+.12*slow,.004,.35);k.tone(t,(900+250*slow)*ph,.07+.09*slow,.009)});// 딸깍딸깍, 느려질수록 또렷
   let p=0;k.add(0,T,x=>{const u=1-x/T;p+=PI2*(70+95*u)*ph/k.SR;return .05*u*(Math.sin(p)+.5*Math.sin(2*p)+.3*Math.sin(3*p))});// 모터 웅
   k.drop(T-.03,300,95,.55,.05);k.noise(T-.03,.3,.007,.25);k.bell(T-.02,[784,988,1175][r],.1,.06)})},// 멈출 때 척
 win2:k=>{[784,1047,1319].forEach((f,i)=>k.bell(i*.09,f,.26,.16));for(let i=0;i<4;i++)coin(k,.3+i*.08,.1)},
 win5:k=>{[659,784,1047,1319].forEach((f,i)=>k.bell(i*.09,f,.26,.18));for(let i=0;i<10;i++)coin(k,.4+i*.07,.1)},
 win10:k=>{[523,659,784,1047,1319,1568].forEach((f,i)=>k.bell(i*.085,f,.25,.2));[1047,1319,1568].forEach(f=>k.bell(.6,f,.17,.4));for(let i=0;i<18;i++)coin(k,.6+i*.07,.09)},
 win20:k=>{[523,659,784,1047,784,1047,1319,1568].forEach((f,i)=>{k.bell(i*.09,f,.24,.2);k.tone(i*.09,f/2,.1,.12)});[1047,1319,1568,2093].forEach(f=>k.bell(.8,f,.15,.5));for(let i=0;i<30;i++)coin(k,.75+i*.06,.085)},
 win50:k=>{for(let i=0;i<26;i++)k.bell(i*.075,i%2?1760:1397,.13,.09);// 777: 잭팟 벨 + 팡파르 + 쏟아지는 동전
  [[0,523],[.16,523],[.32,523],[.48,784],[.8,659],[.96,784],[1.12,1047],[1.6,1047],[1.6,1319],[1.6,1568],[1.6,523]].forEach(([t,f])=>{k.bell(t,f,.2,t>1.5?.6:.24);k.tone(t,f/2,.12,.2)});for(let i=0;i<52;i++)coin(k,.9+i*.055+(k.rnd()+1)*.01,.075)}};
const LEN={bet0:.35,bet1:.4,bet2:.55,leave:.45,lever:.5,spin:2.15,win2:1.2,win5:1.6,win10:2.6,win20:3.4,win50:4.6};
function make(name,SR){const k=kit(LEN[name],SR);k.SR=SR;M[name](k);const d=k.d;for(let i=0;i<d.length;i++)d[i]=Math.tanh(d[i]*1.1)*Math.min(1,(d.length-i)/(SR*.05));return d}
const buf={};let live=[],bus=null,busAC=null;
function get(ac,n){if(!buf[n]){const d=make(n,32000),b=ac.createBuffer(1,d.length,32000);b.getChannelData(0).set(d);buf[n]=b}return buf[n]}
window.SlotSound={make,names:Object.keys(M),
 prep(ac){if(!ac)return;let i=0;const f=()=>{if(i<this.names.length){try{get(ac,this.names[i++])}catch(e){return}setTimeout(f,20)}};f()},// 슬롯에 앉을 때 미리 만들어 첫 소리가 늦지 않게
 play(ac,n){if(!ac||!M[n])return;try{if(busAC!==ac){bus=ac.createGain();bus.gain.value=VOL;bus.connect(ac.destination);busAC=ac}
  const s=ac.createBufferSource();s.buffer=get(ac,n);s.connect(bus);s.start();live.push(s);s.onended=()=>{live=live.filter(x=>x!==s)}}catch(e){}},
 win(ac,x){this.play(ac,'win'+(x>=50?50:x>=20?20:x>=10?10:x>=5?5:2))},
 stop(){live.forEach(s=>{try{s.stop()}catch(e){}});live=[]}};
})();
