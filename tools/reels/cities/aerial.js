// 하늘에서 본 도시(첫 화면 카메라가 천천히 돎) 여러 도시. title:true = 시작 화면 그대로, 글자·버튼 숨김
const S=[['manhattan','hour=18.5'],['paris','hour=18.5'],['seoul','hour=19'],['vik','hour=12.5'],['lofoten','hour=12'],['patagonia','hour=18.5'],['valley','hour=17']];
const SEC={seoul:11};   // 서울은 처음 몇 초 높은 건물이 가려서 길게 찍고 뒤쪽을 씀
module.exports={scenes:S.map(([c,h])=>({name:c,city:c,q:h+'&wx=clear',title:true,sec:SEC[c]||6,warm:60}))};
