// 수영장 릴스 스토리 I '시청자 투표'(2026-12-14 비키니8, 데드풀 느낌). STORY=i
module.exports=(cam,W12)=>[
 {id:'i01',say:[['i01',.3]],cam:cam(0,14.6,32,0,14.1,16,30),push:.08,people:[['kay','mh_sidelook',0,16,0,{face:.6},[[.4,'think']]]]},
 {id:'i02',say:[['i02',.3]],cam:cam(1,13.8,31,0,12.7,16,28),push:.1,people:[['pixie','mh_peace',0,16,-6,{face:.7}]]},
 {id:'i03',say:[['i03',.3]],cam:cam(-6,14.6,32,0,14.3,16,30),push:.08,people:[['bess','mh_couture',0,16,-12,{face:.6},[[.9,'love']]]]},
 {id:'i04',say:[['i04',.3]],cam:cam(2.5,14.6,29,0,13.6,14,30),push:.08,people:[['ember','mh_shycover',0,14,-12,{face:.7},[[1.4,'mh_cheek']]]]},
 {id:'i05',say:[['i05',.3]],cam:cam(0,12.8,46,0,11.8,17,34),push:.06,people:[
   ['pixie','mh_happy',0,19,0,{face:.6}],['bess','mh_model',-2.5,17,12,{face:.6}],['ember','mh_cheek',2.5,17,-12,{mir:1,face:.6}]]},
 {id:'i06',say:[['i06',.3]],cam:cam(0,14.2,40,0,13.8,16,32),push:.06,people:[['kay','relaxed',0,16,0,{},[[.3,'present']]]]},
 {id:'i07',say:[['i07',.3]],cam:cam(0,14.4,40,0,13.6,16,32),push:.06,people:[['kay','mh_sidelook',0,16,0,{face:.6},[[.3,'wink']]]]},
 {id:'i08',say:[['i08a',.3],['i08b',1.45]],cam:cam(3,4.5,16,0,1.6,-14,46),push:.04,fx:[{k:'splash',t0:.1}],people:[
   ['kay','mh_peace',-4.6,-14,12,W12],['bess','mh_ouh',1.5,-12.6,-4,{...W12,mir:1},[[.3,'angry']]],['pixie','mh_happy',4.7,-14.2,-14,{...W12,mir:1}],['ember','mh_laugh',-1.5,-13.2,4,W12]]}];
