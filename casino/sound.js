// City Arcade Casino: background sound made in the browser (no audio files).
// Soft lounge music + a distant crowd murmur (many unintelligible voices) + a quiet room hiss.
// CasinoSound(ctx, dest, {style:'lounge'|'ambient', music, crowd}) -> {start(), stop(), set(name, vol)}
(function(){
function CasinoSound(ac,dest,opt){
 opt=Object.assign({style:'lounge',music:.5,crowd:.5,voices:9,pause:[.8,4],phrase:[1,4.5],firstWait:0,card:.1},opt||{});
 const rnd=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0];
 const mf=n=>440*Math.pow(2,(n-69)/12);
 const out=ac.createGain();out.gain.value=1;out.connect(dest);
 // shared room reverb
 const rev=ac.createConvolver();{const len=ac.sampleRate*2.6,b=ac.createBuffer(2,len,ac.sampleRate);
  for(let c=0;c<2;c++){const d=b.getChannelData(c);for(let i=0;i<len;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/len,2.6)}rev.buffer=b}
 rev.connect(out);
 const musicG=ac.createGain();musicG.gain.value=opt.music;musicG.connect(out);
 const musicRev=ac.createGain();musicRev.gain.value=.35;musicG.connect(musicRev);musicRev.connect(rev);
 const crowdG=ac.createGain();crowdG.gain.value=opt.crowd;
 const crowdLP=ac.createBiquadFilter();crowdLP.type='lowpass';crowdLP.frequency.value=1700;crowdG.connect(crowdLP);
 crowdLP.connect(out);const crowdRev=ac.createGain();crowdRev.gain.value=.8;crowdLP.connect(crowdRev);crowdRev.connect(rev);
 // noise buffer (shared)
 const nb=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate);{const d=nb.getChannelData(0);let p=0;for(let i=0;i<d.length;i++){const w=Math.random()*2-1;p=.97*p+.03*w;d[i]=w*.5+p*3}}
 const noise=()=>{const s=ac.createBufferSource();s.buffer=nb;s.loop=true;s.loopStart=Math.random();return s};
 let alive=false,timers=[],nodes=[];
 const later=(f,ms)=>{timers.push(setTimeout(()=>{if(alive)f()},ms))};

 // ---------- music ----------
 // lounge: soft electric piano chords, walking bass, brush on 2 and 4, a sparse melody
 const PROG=[[50,53,57,60,64],[43,47,53,57,62],[48,52,55,59,62],[45,48,52,55,59],[50,53,57,60,64],[43,47,53,57,62],[52,55,59,62,65],[45,49,52,55,58]];
 function ep(t,n,v,dur){// electric-piano-ish tone
  const o=ac.createOscillator(),o2=ac.createOscillator(),g=ac.createGain(),g2=ac.createGain();
  o.type='sine';o.frequency.value=mf(n);o2.type='sine';o2.frequency.value=mf(n)*2.001;g2.gain.value=.18;
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.setTargetAtTime(v*.35,t+.05,.35);g.gain.setTargetAtTime(0,t+dur,.25);
  o.connect(g);o2.connect(g2);g2.connect(g);g.connect(musicG);o.start(t);o2.start(t);o.stop(t+dur+1.5);o2.stop(t+dur+1.5)}
 function bass(t,n,dur){const o=ac.createOscillator(),f=ac.createBiquadFilter(),g=ac.createGain();o.type='triangle';o.frequency.value=mf(n);
  f.type='lowpass';f.frequency.value=420;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.15,t+.02);g.gain.setTargetAtTime(0,t+dur*.8,.12);
  o.connect(f);f.connect(g);g.connect(musicG);o.start(t);o.stop(t+dur+.8)}
 function brush(t,v){const s=noise(),f=ac.createBiquadFilter(),g=ac.createGain();f.type='bandpass';f.frequency.value=5500;f.Q.value=.6;
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.03);g.gain.setTargetAtTime(0,t+.05,.09);s.connect(f);f.connect(g);g.connect(musicG);s.start(t,rnd(0,1.5));s.stop(t+.6)}
 function pad(t,n,dur,v){// ambient: soft detuned saw pad through a slow filter
  const f=ac.createBiquadFilter(),g=ac.createGain();f.type='lowpass';f.frequency.setValueAtTime(500,t);f.frequency.linearRampToValueAtTime(900,t+dur/2);f.frequency.linearRampToValueAtTime(500,t+dur);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+dur*.35);g.gain.linearRampToValueAtTime(0,t+dur+1.5);f.connect(g);g.connect(musicG);
  for(const d of[-6,6]){const o=ac.createOscillator();o.type='sawtooth';o.frequency.value=mf(n);o.detune.value=d;o.connect(f);o.start(t);o.stop(t+dur+2)}}
 let bar=0;
 function musicBar(){
  const t0=ac.currentTime+.08,ch=PROG[bar%PROG.length];
  if(opt.style==='ambient'){const dur=8;ch.slice(0,4).forEach((n,i)=>pad(t0,n+12,dur,.05));
   for(let k=0;k<2;k++)if(Math.random()<.7)ep(t0+rnd(1,6),pick(ch)+24,.07,1.5);
   bar++;later(musicBar,dur*1000-80);return}
  const beat=60/70,dur=beat*4;
  // chords: beat 1, sometimes the "and" of 2
  ch.slice(1).forEach(n=>ep(t0+rnd(0,.02),n+12,.055,beat*1.6));
  if(Math.random()<.6)ch.slice(1,4).forEach(n=>ep(t0+beat*1.5+rnd(0,.02),n+12,.04,beat*.9));
  // walking bass
  const root=ch[0]-12,walk=[root,root+pick([3,4]),root+7,root+pick([9,10,11])];
  walk.forEach((n,i)=>bass(t0+i*beat,n,beat*.95));
  brush(t0+beat,.03);brush(t0+beat*3,.03);
  // sparse melody
  if(Math.random()<.75){const sc=ch.map(n=>n+24);let tt=t0+beat*pick([0,.5,1,2]);for(let k=0;k<pick([1,2,3]);k++){ep(tt,pick(sc),.06,beat*.8);tt+=beat*pick([.5,1,1.5])}}
  bar++;later(musicBar,dur*1000-80)}

 // ---------- crowd murmur ----------
 // each voice: buzz + breath -> two formant filters that jump between vowels each syllable; talks in phrases, then pauses
 const VOW=[[730,1090],[530,1840],[270,2290],[570,840],[300,870],[660,1720],[440,1020],[490,1350]];
 function voice(){
  const male=Math.random()<.5,base=male?rnd(95,140):rnd(175,240);
  const o=ac.createOscillator();o.type='sawtooth';o.frequency.value=base;
  const br=noise(),bg=ac.createGain();bg.gain.value=.25;br.connect(bg);
  const mix=ac.createGain();mix.gain.value=.5;o.connect(mix);bg.connect(mix);
  const f1=ac.createBiquadFilter(),f2=ac.createBiquadFilter();f1.type=f2.type='bandpass';f1.Q.value=6;f2.Q.value=9;
  const g2=ac.createGain();g2.gain.value=.55;
  const amp=ac.createGain();amp.gain.value=0;
  const pan=ac.createStereoPanner?ac.createStereoPanner():null;
  mix.connect(f1);mix.connect(f2);f1.connect(amp);f2.connect(g2);g2.connect(amp);
  const lvl=rnd(.35,1);if(pan){pan.pan.value=rnd(-.8,.8);amp.connect(pan);pan.connect(crowdG)}else amp.connect(crowdG);
  o.start();br.start(0,rnd(0,1.5));nodes.push(o,br);
  let phraseEnd=0;
  const syl=function(){const t=ac.currentTime+.03;
   if(t>phraseEnd){ // pause, then a new phrase
    if(phraseEnd){amp.gain.setTargetAtTime(0,t,.05);phraseEnd=t+rnd(opt.pause[0],opt.pause[1]);later(()=>{phraseEnd=ac.currentTime+rnd(opt.phrase[0],opt.phrase[1]);syl()},(phraseEnd-t)*1000);return}
    phraseEnd=t+rnd(opt.phrase[0],opt.phrase[1])}
   const d=rnd(.09,.24),v=pick(VOW),s=male?1:1.15;
   f1.frequency.setTargetAtTime(v[0]*s,t,.02);f2.frequency.setTargetAtTime(v[1]*s,t,.02);
   o.frequency.setTargetAtTime(base*rnd(.88,1.18),t,.06);
   const a=lvl*rnd(.5,1);amp.gain.setTargetAtTime(a,t,.02);amp.gain.setTargetAtTime(a*.15,t+d*.65,.03);
   later(syl,d*1000)};
  // optionally start quiet: the first phrase comes after a random wait
  if(opt.firstWait)later(syl,rnd(0,opt.firstWait)*1000);else syl()}
 function room(){// soft room hiss under everything
  const s=noise(),f=ac.createBiquadFilter(),g=ac.createGain();f.type='lowpass';f.frequency.value=900;g.gain.value=.05;s.connect(f);f.connect(g);g.connect(crowdG);s.start();nodes.push(s)}

 return{
  // card dealt: soft felt slide (2026-12-09 user choice: candidate 1 docs/mockups/casino_sound/card1_slide.mp3, "quieter, barely audible")
  card(v){if(!alive)return;const t=ac.currentTime+.01,s=noise(),f=ac.createBiquadFilter(),g=ac.createGain();f.type='bandpass';f.Q.value=.7;f.frequency.setValueAtTime(1800,t);f.frequency.exponentialRampToValueAtTime(3200,t+.16);
   g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v==null?opt.card:v,t+.05);g.gain.exponentialRampToValueAtTime(.0005,t+.16);s.connect(f);f.connect(g);g.connect(out);s.start(t);s.stop(t+.2)},
  start(){if(alive)return;alive=true;bar=0;musicBar();room();for(let i=0;i<opt.voices;i++)later(voice,i*rnd(80,500))},
  stop(){alive=false;timers.forEach(clearTimeout);timers=[];nodes.forEach(n=>{try{n.stop()}catch(e){}});nodes=[];out.gain.setTargetAtTime(0,ac.currentTime,.1)},
  set(k,v){if(k==='music')musicG.gain.setTargetAtTime(v,ac.currentTime,.2);if(k==='crowd')crowdG.gain.setTargetAtTime(v,ac.currentTime,.2);if(k==='all')out.gain.setTargetAtTime(v,ac.currentTime,.2)}
 }}
window.CasinoSound=CasinoSound;
})();
