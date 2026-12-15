// 수영장 릴스 스토리 I-A '집계 담당 픽시'(2026-12-14 비키니9, 사용자 "1" + "단독샷만 나와서 재미없음 → 근접·인물 눈 시점·전신·두 명·후방 섞어 34초"). STORY=ia
// 눈 시점 컷은 보는 사람을 빼고 그 눈높이에 카메라를 둠. 뒤돌린 몸(yaw 180)은 face:0
module.exports=(cam,W12)=>[
 // 1 전신 넓게(넷)
 {id:'a01',react:[['pixie','nod','e-.4'],['bess','tilt','e-.2',.8],['ember','shrug','e+.0']],say:[['a01',.3]],cam:cam(0,9,64,0,8,17,32),push:.07,people:[
   ['kay','present',-1.7,16,0,{}],['pixie','peace',-5,18,10,{}],['bess','love',1.8,19,-8,{}],['ember','relaxed',5.2,17,-15,{mir:1}]]},
 // 2 픽시 근접
 {id:'a02',say:[['a02',.25]],cam:cam(1,13.8,31,0,12.7,16,28),push:.1,people:[['pixie','peace',0,16,-6,{face:.7}]]},
 // 3 두 명: 베스가 픽시 앞으로 끼어듦
 {id:'a03',react:[['pixie','shrug','e-.3']],say:[['a03',.3]],cam:cam(0,11.5,52,0,10,16,30),push:.08,people:[
   ['bess','vogue',-2.8,16,20,{face:.5}],['pixie','angry',3.5,16.5,-8,{face:.3,up:-10,spine:[-6,0,0],chin:0}]]},
 // 4 후방: 세리나 등 너머로 다투는 둘
 {id:'a04',say:[['a04',.3]],cam:cam(6,15,-8,-1,12,20,36),push:.06,people:[
   ['ember','folded',3,9.2,0,{face:0}],['bess','angry',-3,22,180,{face:0,up:-10,spine:[-6,0,0],chin:0}],['pixie','point',1.5,23,180,{face:0}]]},
 // 5 픽시 눈 시점: 세리나가 몰래 속삭임
 {id:'a05',pov:1,say:[['a05',.25]],cam:cam(0,13,33,0,13.8,18,34),push:.1,people:[['ember','wink',0,18,0,{face:.6}]]},
 // 6 전신: 픽시 깡충
 {id:'a06',say:[['a06',.25]],cam:cam(-4,8,52,0,8.5,16,30),push:.06,people:[['pixie','excited',0,16,-8,{}]]},
 // 7 두 명: 케이와 베스
 {id:'a07',react:[['kay','nod','e-.5']],say:[['a07',.3]],cam:cam(3,12.5,46,0,11,16,30),push:.06,people:[
   ['kay','relaxed',2.5,16,-25,{face:.4},[[1.8,'thumbs']]],['bess','bothhips',-2.5,16,25,{face:.4}]]},
 // 8 픽시 근접(아래에서): 손 들고 자원
 {id:'a08',say:[['a08',.3]],cam:cam(1,11.5,32,0,12.5,16,28),push:.08,people:[['pixie','pointup',0,16,-6,{face:.6}]]},
 // 9 픽시 눈 시점: 폰 화면(집계 중) 너머로 의심하는 셋
 {id:'a09',react:[['bess','shrug',.7],['kay','tilt','e-.4']],pov:1,say:[['a09',.3]],cam:cam(0,13,-14,0,10,22,40),push:.04,fx:[{k:'phone',t0:0,t1:2,top:385,scale:.7,rot:-4,sub:'집계 중…',rows:[['Pixie','#ff6fb5',0,12000],['Bess','#e8c14a',0,0],['Serena','#e03040',0,0],['Kay','#9aa4b8',0,0]]}],people:[
   ['bess','folded',-5.5,22,180,{face:0}],['kay','think',0,23,180,{face:0}],['ember','listen',5.5,22,180,{face:0}]]},
 // 10 베스 어깨 너머 시점: 등 돌린 픽시 머리 옆으로 폰 화면, 픽시 표만 계속 오름
 {id:'a10',react:[['ember','tilt',.5]],say:[['a10',.25]],cam:cam(-1,16.5,-8,1,11,18,40),push:.08,fx:[{k:'phone',t0:0,t1:1.6,top:230,scale:.8,rot:6,dx:45,sub:'집계 중…',rows:[['Pixie','#ff6fb5',12000,29998],['Bess','#e8c14a',0,0],['Serena','#e03040',0,0],['Kay','#9aa4b8',0,0]]}],people:[
   ['pixie','think',2.2,9.5,0,{face:0}],['bess','folded',-2,24,180,{face:0}],['ember','listen',4.5,23,180,{face:0}]]},
 // 11 두 명: 픽시가 케이에게 결과를 넘김(폰은 안 보임)
 {id:'a11',react:[['pixie','nod',.35]],say:[['a11',.3]],cam:cam(0,11.5,50,0,10.5,16,30),push:.06,people:[
   ['kay','listen',-2.4,16,25,{face:.3}],['pixie','present',2.4,16,-25,{face:.3}]]},
 // 12 케이 눈 시점: 결과 화면(배경은 흐린 수영장)
 {id:'a12',say:[['a12',.3]],cam:cam(0,14,30,0,9,10,40),push:.03,fx:[{k:'phone',t0:0,t1:.01,top:120,scale:1.25,sub:'최종 결과',foot:'집계: 픽시',rows:[['Pixie','#ff6fb5',30000,30000],['Bess','#e8c14a',0,0],['Serena','#e03040',0,0],['Kay','#9aa4b8',0,0]]}],people:[]},
 // 13 픽시 근접: 윙크
 {id:'a13',say:[['a13',.25]],cam:cam(0,13.8,33,1,12.7,16,28),push:.1,people:[['pixie','wink',0,16,6,{face:.7}]]},
 // 14 픽시 눈 시점(아래에서 올려봄): 노려보는 셋
 {id:'a14',react:[['kay','nod',.3],['ember','nod',.5,.8]],pov:1,say:[['a14',.3]],cam:cam(0,11,40,0,14,17,44),push:.06,people:[
   ['bess','angry',-3.6,18,12,{face:.6}],['kay','folded',0,17,0,{face:.6}],['ember','bothhips',3.6,18,-12,{face:.6}]]},
 // 15 옆에서 전신: 물가로 몰리는 픽시(lookAt: 셋 모두 픽시를 봄, 2026-12-15 비키니11)
 {id:'a15',lookAt:'pixie',react:[['bess','nod',.3],['kay','nod',.5,.8],['pixie','shrug',.2,.7]],say:[['a15',.3]],cam:cam(44,9,15,0,8,14.5,32),push:.06,people:[
   ['pixie','scared',0,10.5,0,{face:0}],['bess','angry',-1.5,17,180,{face:0}],['ember','point',2,18,180,{face:0}],['kay','folded',-3.5,19,180,{face:0}]]},
 // 16 미는 순간(대사 없음): 베스·세리나가 픽시를 밀고, 픽시는 뒤로 넘어감
 {id:'a16',dur:1.6,ease:.6,say:[],shot:1.15,cam:cam(30,10,6,0,7.5,10,38),push:.1,people:[
   ['pixie','scared',0,8.6,0,{face:0},[[.7,'surprise',{face:0,spine:[-35,0,0]}]]],
   ['bess','angry',-1.2,11.6,180,{face:0},[[.1,'carry',{face:0,noprop:1,spine:[14,0,0],ik:{l:'fwd',r:'fwd'}}]]],
   ['ember','angry',1.4,11.8,180,{face:0},[[.15,'carry',{face:0,noprop:1,spine:[14,0,0],ik:{l:'fwd',r:'fwd'}}]]]]},
 // 17 후방: 물가 셋의 등 너머로 물속 픽시 + 물보라
 {id:'a17',react:[['ember','shrug','e-.2'],['kay','tilt','e+.0']],say:[['a17',.6]],cam:cam(0,26,40,0,-3,-4,40),push:.06,fx:[{k:'splash',t0:0,x:2.5,z:-4}],people:[
   ['bess','bothhips',-8,13,180,{face:0}],['ember','folded',8,13.5,180,{face:0}],['kay','relaxed',-3.5,14,180,{face:0}],
   ['pixie','peace',2.5,-4,0,{...W12,face:.4}]]},
 // 18 케이가 시청자에게(뒤에 물속 픽시)
 {id:'a18',say:[['a18',.3]],cam:cam(0,13.6,40,0,12,14,32),push:.08,people:[
   ['kay','point',0,14,0,{face:.6}],['pixie','cheer',-5,-10,10,{...W12}]]}].map(C=>(C.say.length&&(C.tail=.45,C.say=C.say.map(([c,at])=>[c,Math.min(at,.25)])),C));   // 34초에 맞춤(2026-12-15 비키니11 사용자 "너무 급하고 빠름 → 34초": 앞 .25·뒤 .45)
