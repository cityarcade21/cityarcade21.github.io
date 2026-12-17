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
  // 모습(2026-12-09 승인 시안 docs/mockups/lille_look.html ③ 섞기): 벽은 extras.js wallMat. 뉴욕 물탱크·지하철 입구 끔, 프랑스 대학가 가게 이름
  style:{pedPal:[1.4,1.3,1.1,.6],
    tanks:false,subway:false,skyline:false,neonCount:25,
    neon:['CAFÉ','KEBAB','FRITES','TABAC','BAR','PIZZA','OUVERT','PMU'],
    shops:{
      names:['BOULANGERIE','PHARMACIE','TABAC PRESSE','FRITERIE','KEBAB','LAVERIE','LIBRAIRIE','CAFÉ','BRASSERIE','SUPÉRETTE','COPIES','PIZZERIA','CREPERIE','FLEURISTE','BAR','OPTIQUE',
             'BOUCHERIE','PRIMEUR','POISSONNERIE','CORDONNERIE','COIFFEUR','BANQUE','PATISSERIE','CHOCOLATIER','BIERES','TELEPHONIE','PRESSING','AUTO-ECOLE','SANDWICHS','CYCLES','CHARCUTERIE','PAPETERIE'],   // 기본 목록(32개)을 다 덮게
      bands:['#1d5fb4','#c9302c','#2f8f4e','#f2c230','#14326b','#7b2fbf','#e8573d','#3a3d42'],
      fonts:['bold 26px Arial,sans-serif','bold 25px Georgia,serif','900 24px "Arial Black",Arial,sans-serif']
    }
  },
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
