// 수영장 릴스 스토리 I '시청자 투표'(2026-12-14 비키니8, 데드풀 느낌). STORY=i
module.exports=(cam,W12)=>[
 {id:'i01',say:[['i01',.3]],cam:cam(0,14.6,32,0,14.1,16,30),push:.08,people:[['kay','mh_sidelook',0,16,0,{face:.6},[[.4,'think']]]]},
 {id:'i02',say:[['i02',.3]],cam:cam(1,13.8,31,0,12.7,16,28),push:.1,people:[['pixie','mh_peace',0,16,-6,{face:.7}]]},
 {id:'i03',say:[['i03',.3]],cam:cam(-6,14.6,32,0,14.3,16,30),push:.08,people:[['bess','mh_couture',0,16,-12,{face:.6},[[.9,'love']]]]},
 {id:'i04',say:[['i04',.3]],cam:cam(2.5,14.6,29,0,13.6,14,30),push:.08,people:[['ember','mh_shycover',0,14,-12,{face:.7},[[1.4,'mh_cheek']]]]},
 {id:'i05',say:[['i05',.3]],cam:cam(0,12.8,46,0,11.8,17,34),push:.06,people:[
   ['pixie','mh_happy',0,19,0,{face:.6}],['bess','mh_model',-2.5,17,12,{face:.6}],['ember','mh_cheek',2.5,17,-12,{mir:1,face:.6}]]},
 {id:'i06',say:[['i06',.3]],cam:cam(0,14.4,34,0,14.1,16,28),push:.1,people:[['kay','mh_hero',0,16,0,{face:.6},[[.3,'present']]]]},
 // 결말 B '결과는 2편에서'(2026-12-14 비키니9 사용자 선택): 검은 화면 글자 → 픽시 "야!!" → 베스가 케이를 물에 밀어 첨벙
 {id:'i07',say:[['i07',1.35]],cam:cam(1,13.8,31,0,12.7,16,28),push:.1,fx:[{k:'card',t0:0,t1:1.2,en:'RESULTS IN PART 2',ko:'결과는 2편에서'}],people:[['pixie','mh_ouh',0,16,-6,{face:.7},[[1.3,'angry']]]]},
 {id:'i08',say:[['i08',1.2]],cam:cam(0,7,-30,0,4,6,44),push:.05,fx:[{k:'splash',t0:.05,x:0,z:1}],people:[
   ['bess','mh_push',-3,11,180,{face:.6}],['pixie','mh_laugh',5.5,12,195,{face:.6}],['ember','mh_shycover',-9.5,12.5,165,{face:.6}],
   ['kay','mh_peace',0,1,180,{...W12,face:.6},[[.4,'wink']]]]}];
