/* 도시 설정: 릴 대학가(빌뇌브다스크, 릴3 퐁 드 부아 ~ 릴1 시테 시앙티피크) 시험판. 2026-12-09 시작, docs/cities/lille.md
   지도는 tools/city/build_osm_city.py(--cut으로 남서쪽 골프장 모서리를 뺌). 실제 상호는 쓰지 않는다. 지명(Pont de Bois, Triolo 등)은 실제 이름
   맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고). 게임에 보이는 글자는 모두 영어 */
window.CITY={
  id:'lille',
  name:'Lille Campus',
  label:'LILLE',
  area:'Villeneuve-d\'Ascq',
  tz:'Europe/Paris',
  clock:'LILLE',
  lat:50.61800,lon:3.13600,
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'lille-best',resumeKey:'lille-resume',
  goal:20000,
  blurb:'Real streets of the Lille university towns, live Lille time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['CAMPUS','LIBRARY','CAFE','KEBAB','FRITES','BOULANGERIE','METRO','EXAMS'],
  places:['Pont de Bois campus','Cité Scientifique','the Triolo flats','the town hall','the student halls','the metro station','the shopping mall','the stadium'],
  style:{},
  start:{lon:3.1277,lat:50.6256,street:'Rue Baudouin IX'},
  titleCam:[3.1290,50.6260],
  landmarks:[
    {n:'PONT DE BOIS CAMPUS',lon:3.1265,lat:50.6285,big:1,mm:'Pont de Bois'},
    {n:'CITÉ SCIENTIFIQUE',lon:3.1415,lat:50.6095,big:1,mm:'Cité Scientifique'},
    {n:'TRIOLO',lon:3.1395,lat:50.6185,mm:'Triolo'},
    {n:'HÔTEL DE VILLE',lon:3.1309,lat:50.6191,mm:'Hôtel de Ville'},
    {n:'STADIUM',lon:3.1305,lat:50.6120,big:1,mm:'Stadium'}
  ]
};
