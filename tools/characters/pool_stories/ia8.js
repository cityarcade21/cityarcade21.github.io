// 수영장 릴스 스토리 I-A '집계 담당 픽시' 8장면 판(2026-12-15 비키니11, 사용자 "씬이 너무 많고 계속 바뀌어서 정신없음 → B안 8장면, 34초 유지"). STORY=ia8
// 대사·목소리는 ia와 같음(ia8_lines.json = ia_lines.json 복사). 한 장면에서 여러 줄을 이어 말함: say 시각 null = 앞 대사 끝 + gap
// 시각 'a03+.4' = a03 대사 시작 0.4초 뒤, 'a03e-.2' = a03 대사 끝 0.2초 전
const G=.5,T=.7;   // 대사 사이 간격·장면 끝 여유(34초에 맞춤)
module.exports=(cam,W12)=>[
 // 1 넷 전신: 케이가 투표를 열고, 픽시·베스가 차례로 나섬
 {id:'s1',gap:G,tail:T,say:[['a01'],['a02'],['a03']],cam:cam(0,9,64,0,8,17,32),push:.08,
  react:[['ember','shrug','a02e+.1'],['kay','tilt','a03e-.3',.8],['pixie','shrug','a03e+.05',.7]],people:[
   ['kay','present',-1.7,16,0,{}],['pixie','peace',-5,18,10,{},[['a02-.1','excited'],['a03+.3','angry',{up:-10,spine:[-6,0,0]}]]],
   ['bess','love',1.8,19,-8,{},[['a03-.1','vogue']]],['ember','relaxed',5.2,17,-15,{mir:1}]]},
 // 2 세리나 근접: "난 안 나가" … "근데 나 뽑아 줘"(윙크)
 {id:'s2',gap:.6,tail:T,say:[['a04'],['a05']],cam:cam(0,13,33,0,13.8,18,34),push:.1,people:[
   ['ember','folded',0,18,0,{face:.6},[['a05-.15','wink']]]]},
 // 3 셋 전신: 픽시 깡충 → 베스가 케이에게 → 픽시가 손 들고 자원
 {id:'s3',gap:G,tail:T,say:[['a06'],['a07'],['a08']],cam:cam(-.6,11,60,-.6,10,16,35),push:.05,
  react:[['kay','nod','a07e-.6'],['bess','tilt','a08+.5']],people:[
   ['bess','bothhips',0,16,0,{face:.4}],['pixie','excited',-4.8,17,15,{},[['a07-.1','relaxed'],['a08-.1','pointup']]],
   ['kay','relaxed',4.6,16,-20,{face:.4},[['a07e-.3','thumbs']]]]},
 // 4 픽시 눈 시점: 폰(집계 중) 너머로 의심하는 셋, 픽시 표만 오름
 {id:'s4',pov:1,gap:G,tail:T,say:[['a09'],['a10']],cam:cam(0,13,-14,0,10,22,40),push:.04,
  fx:[{k:'phone',t0:0,t1:'a10e',top:385,scale:.7,rot:-4,sub:'집계 중…',rows:[['Pixie','#ff6fb5',0,29998],['Bess','#e8c14a',0,0],['Serena','#e03040',0,0],['Kay','#9aa4b8',0,0]]}],
  react:[['bess','shrug','a09+.6'],['kay','tilt','a10+.2']],people:[
   ['bess','folded',-5.5,22,180,{face:0}],['kay','think',0,23,180,{face:0}],['ember','listen',5.5,22,180,{face:0}]]},
 // 5 케이와 픽시: 결과 발표 → 결과 화면이 잠깐 뜸 → 픽시 윙크
 {id:'s5',gap:G,tail:T,say:[['a11'],['a12'],['a13']],cam:cam(0,11.5,50,0,10.5,16,30),push:.06,
  fx:[{k:'phone',t0:0,t1:.01,vis:['a12-.1','a12e+.3'],top:150,scale:.9,sub:'최종 결과',foot:'집계: 픽시',rows:[['Pixie','#ff6fb5',30000,30000],['Bess','#e8c14a',0,0],['Serena','#e03040',0,0],['Kay','#9aa4b8',0,0]]}],
  react:[['pixie','nod','a11+.35']],people:[
   ['kay','listen',-2.9,16,25,{face:.3},[['a12-.1','surprise']]],['pixie','present',3.3,16,-8,{face:.3},[['a13-.1','wink']]]]},
 // 6 픽시 눈 시점(올려봄): 노려보는 셋 "조작이네" "물에 넣어"
 {id:'s6',pov:1,gap:G,tail:T,say:[['a14'],['a15']],cam:cam(0,11,40,0,14,17,44),push:.06,
  react:[['kay','nod','a14e-.1'],['ember','nod','a14e+.15',.8],['bess','nod','a15e-.1']],people:[
   ['bess','angry',-3.6,18,12,{face:.6}],['kay','folded',0,17,0,{face:.6}],['ember','bothhips',3.6,18,-12,{face:.6},[['a15-.1','point']]]]},
 // 7 미는 순간(대사 없음)
 {id:'s7',dur:1.6,ease:.6,say:[],shot:1.15,cam:cam(30,10,6,0,7.5,10,38),push:.1,people:[
   ['pixie','scared',0,8.6,0,{face:0},[[.7,'surprise',{face:0,spine:[-35,0,0]}]]],
   ['bess','angry',-1.2,11.6,180,{face:0},[[.1,'carry',{face:0,noprop:1,spine:[14,0,0],ik:{l:'fwd',r:'fwd'}}]]],
   ['ember','angry',1.4,11.8,180,{face:0},[[.15,'carry',{face:0,noprop:1,spine:[14,0,0],ik:{l:'fwd',r:'fwd'}}]]]]},
 // 8 물가: 물속 픽시 "그래도 1등!" → 케이가 시청자에게
 {id:'s8',gap:G,tail:T,say:[['a17'],['a18']],cam:cam(0,17,46,-1,8,2,40),push:.06,fx:[{k:'splash',t0:0,x:-3,z:-6}],
  react:[['ember','shrug','a17e+.05'],['bess','tilt','a17e+.2',.8]],people:[
   ['kay','relaxed',3.2,16,-12,{face:.6},[['a18-.1','point']]],['pixie','cheer',-3,-6,10,{...W12}],
   ['bess','bothhips',-9,5,165,{face:0}],['ember','folded',1.2,5.5,195,{face:0}]]}];
