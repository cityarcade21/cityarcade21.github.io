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
 const noise=()=>{const s=(A||ac).createBufferSource();s.buffer=nb;s.loop=true;s.loopStart=Math.random();return s};
 let alive=false,timers=[],nodes=[];
 const later=(f,ms)=>{timers.push(setTimeout(()=>{if(alive)f()},ms))};

 // ---------- music ----------
 // 음악은 실시간으로 음마다 발진기를 만들지 않고, 마디마다 OfflineAudioContext로 미리 만들어 버퍼 하나로 튼다(2026-12-24 페이블37: 20곡으로 늘린 뒤 휴대폰에서
 // "지지직거리다 꺼짐" — 마디마다 음이 2~3배로 늘어 휴대폰 오디오 스레드가 버거움). A·MG = 지금 음을 만드는 곳(미리 만드는 동안만 오프라인 쪽으로 바뀜)
 let A=ac,MG=musicG;
 // lounge: soft electric piano chords, walking bass, brush on 2 and 4, a sparse melody
 const PROG=[[50,53,57,60,64],[43,47,53,57,62],[48,52,55,59,62],[45,48,52,55,59],[50,53,57,60,64],[43,47,53,57,62],[52,55,59,62,65],[45,49,52,55,58]];
 function ep(t,n,v,dur){// electric-piano-ish tone
  const o=A.createOscillator(),o2=A.createOscillator(),g=A.createGain(),g2=A.createGain();
  o.type='sine';o.frequency.value=mf(n);o2.type='sine';o2.frequency.value=mf(n)*2.001;g2.gain.value=.18;
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.setTargetAtTime(v*.35,t+.05,.35);g.gain.setTargetAtTime(0,t+dur,.25);
  o.connect(g);o2.connect(g2);g2.connect(g);g.connect(MG);o.start(t);o2.start(t);o.stop(t+dur+1.5);o2.stop(t+dur+1.5)}
 function bass(t,n,dur){const o=A.createOscillator(),f=A.createBiquadFilter(),g=A.createGain();o.type='triangle';o.frequency.value=mf(n);
  f.type='lowpass';f.frequency.value=420;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.15,t+.02);g.gain.setTargetAtTime(0,t+dur*.8,.12);
  o.connect(f);f.connect(g);g.connect(MG);o.start(t);o.stop(t+dur+.8)}
 function brush(t,v){const s=noise(),f=A.createBiquadFilter(),g=A.createGain();f.type='bandpass';f.frequency.value=5500;f.Q.value=.6;
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.03);g.gain.setTargetAtTime(0,t+.05,.09);s.connect(f);f.connect(g);g.connect(MG);s.start(t,rnd(0,1.5));s.stop(t+.6)}
 function pad(t,n,dur,v){// ambient: soft detuned saw pad through a slow filter
  const f=A.createBiquadFilter(),g=A.createGain();f.type='lowpass';f.frequency.setValueAtTime(500,t);f.frequency.linearRampToValueAtTime(900,t+dur/2);f.frequency.linearRampToValueAtTime(500,t+dur);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+dur*.35);g.gain.linearRampToValueAtTime(0,t+dur+1.5);f.connect(g);g.connect(MG);
  for(const d of[-6,6]){const o=A.createOscillator();o.type='sawtooth';o.frequency.value=mf(n);o.detune.value=d;o.connect(f);o.start(t);o.stop(t+dur+2)}}
 // ---------- 20 tracks, changing at random (2026-12-23 카지노14 사용자 "배경음악 20개 만들고 계속 랜덤으로 바뀌게") ----------
 // A track = chord progression + key + tempo + feel + lead sound. Each plays 14-24 bars, then another one is picked at random.
 const Q={m9:[0,3,7,10,14],M9:[0,4,7,11,14],d9:[0,4,7,10,14],h7:[0,3,6,10,13],b9:[0,4,7,10,13],s6:[0,4,7,9,14]};
 const PR={
  a:[[2,'m9'],[7,'d9'],[0,'M9'],[9,'m9']],                       // ii V I vi
  b:[[0,'M9'],[9,'m9'],[2,'m9'],[7,'d9']],                       // I vi ii V
  c:[[0,'m9'],[5,'m9'],[10,'d9'],[3,'M9']],                      // i iv bVII bIII
  d:[[2,'h7'],[7,'b9'],[0,'m9'],[0,'m9']],                       // minor ii V i
  e:[[0,'M9'],[2,'d9'],[2,'m9'],[7,'d9']],                       // bossa I II7 ii V
  f:[[0,'d9'],[0,'d9'],[0,'d9'],[0,'d9'],[5,'d9'],[5,'d9'],[0,'d9'],[0,'d9'],[7,'d9'],[5,'d9'],[0,'d9'],[7,'d9']], // blues
  g:[[5,'M9'],[4,'m9'],[2,'m9'],[0,'s6']],                       // IV iii ii I
  h:[[0,'m9'],[8,'M9'],[3,'M9'],[10,'d9']]};                     // i bVI bIII bVII
 const TRACKS=[
  ['Velvet Lounge','a',0,70,'swing','ep'],['Late Table','b',5,66,'swing','vibe'],['Blue Chip Blues','f',7,76,'swing','organ'],['Midnight Dealer','d',2,62,'swing','ep'],
  ['Rio Roulette','e',0,84,'bossa','pluck'],['Copacabana Chips','b',3,88,'bossa','vibe'],['Sand And Dice','g',10,80,'bossa','ep'],['Night Ferry','c',9,82,'bossa','pluck'],
  ['Slow Hand','a',8,56,'ballad','ep'],['Last Call','g',5,54,'ballad','vibe'],['Empty Glass','h',4,58,'ballad','pluck'],['Rain On Neon','d',11,52,'ballad','ep'],
  ['High Roller','c',2,96,'groove','organ'],['Double Down','h',7,100,'groove','ep'],['Lucky Seven','f',0,92,'groove','pluck'],['Neon Strut','b',10,94,'groove','vibe'],
  ['Smoke Room','c',5,60,'pads','ep'],['After Hours','h',0,58,'pads','vibe'],['Penthouse','g',3,64,'pads','ep'],['Golden Hour','e',7,62,'pads','pluck']];
 function tone(t,n,v,dur,kind){
  if(kind==='ep'||!kind){ep(t,n,v,dur);return}
  const o=A.createOscillator(),g=A.createGain(),end=t+dur+1.6;o.frequency.value=mf(n);
  if(kind==='vibe'){o.type='sine';const o2=A.createOscillator(),g2=A.createGain(),tr=A.createOscillator(),tg=A.createGain();o2.type='sine';o2.frequency.value=mf(n)*4;g2.gain.setValueAtTime(.12,t);g2.gain.setTargetAtTime(0,t,.12);
   tr.frequency.value=5.5;tg.gain.value=.25;const tm=A.createGain();tr.connect(tg);tg.connect(tm.gain);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.008);g.gain.setTargetAtTime(0,t+.02,Math.max(.5,dur*.7));
   o.connect(g);o2.connect(g2);g2.connect(g);g.connect(tm);tm.connect(MG);o.start(t);o2.start(t);tr.start(t);o.stop(end+1.5);o2.stop(end+1.5);tr.stop(end+1.5);return}
  if(kind==='pluck'){o.type='triangle';const f=A.createBiquadFilter();f.type='lowpass';f.frequency.setValueAtTime(3200,t);f.frequency.setTargetAtTime(700,t,.12);
   g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v*1.3,t+.006);g.gain.setTargetAtTime(0,t+.01,Math.min(.45,dur*.5+.1));o.connect(f);f.connect(g);g.connect(MG);o.start(t);o.stop(end);return}
  // organ: three soft drawbars
  o.type='sine';const o2=A.createOscillator(),o3=A.createOscillator(),g2=A.createGain(),g3=A.createGain();o2.type='sine';o3.type='sine';o2.frequency.value=mf(n)*2;o3.frequency.value=mf(n)*3;g2.gain.value=.4;g3.gain.value=.2;
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v*.6,t+.03);g.gain.setTargetAtTime(0,t+dur*.9,.08);o.connect(g);o2.connect(g2);o3.connect(g3);g2.connect(g);g3.connect(g);g.connect(MG);
  o.start(t);o2.start(t);o3.start(t);o.stop(end);o2.stop(end);o3.stop(end)}
 function kick(t,v){const o=A.createOscillator(),g=A.createGain();o.type='sine';o.frequency.setValueAtTime(110,t);o.frequency.exponentialRampToValueAtTime(45,t+.12);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.005);g.gain.setTargetAtTime(0,t+.04,.07);o.connect(g);g.connect(MG);o.start(t);o.stop(t+.5)}
 let bar=0,trk=null,left=0;
 function nextTrack(){let n;do{n=TRACKS[Math.random()*TRACKS.length|0]}while(n===trk&&TRACKS.length>1);trk=n;left=14+(Math.random()*11|0);bar=0}
 function chordOf(i){const P=PR[trk[1]],c=P[i%P.length],r=43+((c[0]+trk[2]+5)%12+12)%12;return Q[c[1]].map(x=>r+x)}// root kept in G2..F#3
 function melody(t0,ch,beat,p,lead){if(Math.random()<p){const sc=ch.map(n=>n+24);let tt=t0+beat*pick([0,.5,1,2]);for(let k=0;k<pick([1,2,3]);k++){tone(tt,pick(sc),.06,beat*.8,lead);tt+=beat*pick([.5,1,1.5])}}}
 // 한 마디의 음을 t0부터 A에 적고 마디 길이(초)를 돌려줌
 function barNotes(t0){
  if(opt.style==='ambient'){const ch=PROG[bar%PROG.length],dur=8;ch.slice(0,4).forEach((n,i)=>pad(t0,n+12,dur,.05));
   for(let k=0;k<2;k++)if(Math.random()<.7)ep(t0+rnd(1,6),pick(ch)+24,.07,1.5);
   bar++;return dur}
  if(!trk||left<=0)nextTrack();left--;
  const ch=chordOf(bar),beat=60/trk[3],dur=beat*4,feel=trk[4],lead=trk[5],root=ch[0]-12;
  if(feel==='swing'){// chords on 1 and the "and" of 2, walking bass, brush on 2 and 4
   ch.slice(1).forEach(n=>tone(t0+rnd(0,.02),n+12,.055,beat*1.6,lead==='organ'?'organ':'ep'));
   if(Math.random()<.6)ch.slice(1,4).forEach(n=>tone(t0+beat*1.5+rnd(0,.02),n+12,.04,beat*.9,lead==='organ'?'organ':'ep'));
   [root,root+pick([3,4]),root+7,root+pick([9,10,11])].forEach((n,i)=>bass(t0+i*beat,n,beat*.95));
   brush(t0+beat,.03);brush(t0+beat*3,.03);melody(t0,ch,beat,.75,lead)}
  else if(feel==='bossa'){// syncopated chords, root-fifth bass, soft shaker
   for(const b of[0,1.5,3])ch.slice(1,5).forEach(n=>tone(t0+beat*b+rnd(0,.015),n+12,.042,beat*.8,'ep'));
   bass(t0,root,beat*1.4);bass(t0+beat*1.5,root+7,beat*.45);bass(t0+beat*2,root,beat*1.4);bass(t0+beat*3.5,root+7,beat*.45);
   for(let k=0;k<8;k++)brush(t0+beat*k*.5,k%2?.012:.02);melody(t0,ch,beat,.8,lead)}
  else if(feel==='ballad'){// slow broken chords, long bass, no drums
   const ar=[ch[1],ch[2],ch[3],ch[4],ch[3],ch[2],ch[1],ch[2]];ar.forEach((n,i)=>tone(t0+beat*i*.5,n+12,.045,beat*1.2,'ep'));
   bass(t0,root,beat*3.6);melody(t0,ch,beat,.6,lead)}
  else if(feel==='groove'){// kick on 1 and 3, off-beat stabs, moving bass
   kick(t0,.13);kick(t0+beat*2,.13);if(Math.random()<.4)kick(t0+beat*3.5,.08);for(let k=0;k<8;k++)brush(t0+beat*k*.5,k%2?.022:.01);
   for(const b of[.5,2.5])ch.slice(1,4).forEach(n=>tone(t0+beat*b,n+12,.04,beat*.4,lead==='organ'?'organ':'ep'));
   bass(t0,root,beat*.7);bass(t0+beat*1.5,root+12,beat*.4);bass(t0+beat*2,root+7,beat*.7);bass(t0+beat*3.5,root+pick([10,12]),beat*.4);melody(t0,ch,beat,.7,lead)}
  else{// pads: warm sustained chord, soft bass, slow melody
   ch.slice(1,5).forEach(n=>pad(t0,n+12,dur,.035));bass(t0,root,beat*3.5);if(bar%2)brush(t0+beat*2,.012);melody(t0,ch,beat,.85,lead)}
  bar++;return dur}
 const OC=window.OfflineAudioContext||window.webkitOfflineAudioContext,SR=32000,TAIL=4;let nextT=0;
 function musicBar(){try{musicBar1()}catch(e){A=ac;MG=musicG;console.warn('music',e);later(musicBar,2000)}}   // 한 마디에서 오류가 나도 음악이 끊기지 않게 다음 마디를 꼭 잇는다(2026-12-24)
 function musicBar1(){
  if(ac.state!=='running'){later(musicBar,500);return}   // 화면이 꺼져 소리가 멈춘 동안에는 음을 쌓아 두지 않는다
  if(!OC||opt.live){const dur=barNotes(ac.currentTime+.08);later(musicBar,dur*1000-80);return}   // 미리 만들기를 못 쓰는 브라우저: 예전처럼 실시간
  const beat=opt.style==='ambient'?2:60/((!trk||left<=0)?(nextTrack(),trk):trk)[3],oc=new OC(1,Math.ceil((beat*4+TAIL)*SR),SR);let dur;
  A=oc;MG=oc.destination;try{dur=barNotes(.02)}finally{A=ac;MG=musicG}
  if(nextT<ac.currentTime+.1)nextT=ac.currentTime+.35;const at=nextT;nextT+=dur;
  const done=buf=>{if(!alive)return;const d=buf.getChannelData(0),n=d.length,F=Math.min(n,SR*.1|0);for(let i=0;i<n;i+=97)if(!isFinite(d[i]))return;   // 깨진 값이 리버브로 들어가면 소리가 영영 죽으므로 그 마디는 건너뜀
   for(let i=0;i<F;i++)d[n-1-i]*=i/F;const s=ac.createBufferSource();s.buffer=buf;s.connect(musicG);let st=at;if(st<ac.currentTime+.03){st=ac.currentTime+.05;nextT+=st-at}   // 늦게 만들어졌으면 그만큼 뒤로 밀어 이음
   s.start(st)};
  if(oc.startRendering.length===0){const p=oc.startRendering();if(p&&p.then)p.then(done,e=>console.warn('music',e));else oc.oncomplete=e=>done(e.renderedBuffer)}else oc.startRendering(done);
  later(musicBar,Math.max(30,(at-ac.currentTime)*1000))}   // 이 마디가 시작될 때 다음 마디를 만들기 시작(한 마디 앞서 만듦)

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
  track(){return trk?trk[0]:''},tracks:TRACKS.length,next(){left=0},play(i){trk=TRACKS[i%TRACKS.length];left=999;bar=0},/* 시험용: i번 곡만 */
  start(){if(alive)return;alive=true;bar=0;trk=null;left=0;musicBar();room();for(let i=0;i<opt.voices;i++)later(voice,i*rnd(80,500))},
  stop(){alive=false;timers.forEach(clearTimeout);timers=[];nodes.forEach(n=>{try{n.stop()}catch(e){}});nodes=[];out.gain.setTargetAtTime(0,ac.currentTime,.1)},
  set(k,v){if(k==='music')musicG.gain.setTargetAtTime(v,ac.currentTime,.2);if(k==='crowd')crowdG.gain.setTargetAtTime(v,ac.currentTime,.2);if(k==='all')out.gain.setTargetAtTime(v,ac.currentTime,.2)}
 }}
window.CasinoSound=CasinoSound;
})();
