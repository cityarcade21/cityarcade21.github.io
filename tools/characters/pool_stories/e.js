// 수영장 릴스 스토리 E '대본 바꿔치기'(2026-12-14 비키니8, 데드풀 느낌: 카메라에 대고 말함). STORY=e node tools/characters/pool_reel.js …
// 사람: [id, 처음 자세, x, z, 몸 돌림, pp 옵션, [[시각, 자세], ...]]. dur 없으면 대사 길이 + .6초.
module.exports=(cam,W12)=>[
 {id:'e01',say:[['e01',.3]],cam:cam(1.5,14.6,28,0,13.8,14,30),push:.08,people:[['ember','mh_curious',0,14,-8,{face:.8},[[1.2,'mh_sidelook']]]]},
 {id:'e02',say:[['e02',.3]],cam:cam(-2,14.6,29,0,13.8,14,30),push:.08,people:[['ember','mh_sidelook',0,14,8,{face:.8},[[.9,'mh_shycover']]]]},
 {id:'e03',say:[['e03',.3]],cam:cam(0,7,12,0,2.4,-12,44),push:.05,people:[['kay','relaxed',0,-12,0,W12,[[.3,'lookfar']]]]},
 {id:'e04',say:[['e04',.3]],cam:cam(-6,14.6,32,0,14.3,16,30),push:.08,people:[['bess','mh_ouh',0,16,-12,{face:.6},[[1,'mh_hero']]]]},
 {id:'e05',say:[['e05',.3]],cam:cam(1,13.8,31,0,12.7,16,28),push:.1,people:[['pixie','mh_omg',0,16,-10,{face:.6},[[.9,'angry']]]]},
 {id:'e06',say:[['e06',.3]],cam:cam(0,13,46,0,12,16,30),push:.05,people:[['bess','mh_model',-2.6,16,15,{mir:1,face:.6},[[.3,'thumbs']]],['pixie','mh_hero',2.6,16,-15,{face:.6}]]},
 {id:'e07',say:[['e07',.3]],cam:cam(2.5,14.6,29,0,13.6,14,30),push:.08,people:[['ember','mh_embarrassed',0,14,-15,{face:.6},[[1.1,'sad']]]]},
 {id:'e08',say:[['e08',.3]],cam:cam(3,4.5,16,0,1.6,-14,46),push:.04,fx:[{k:'splash',t0:.1}],people:[
   ['kay','mh_sidelook',-4.6,-14,12,W12,[[.3,'mh_peace']]],['bess','mh_model',1.5,-12.6,-4,{...W12,mir:1}],['pixie','mh_happy',4.7,-14.2,-14,{...W12,mir:1}],['ember','mh_shycover',-1.5,-13.2,4,W12,[[1.6,'mh_laugh']]]]}];
