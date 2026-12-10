/* 도시 설정: Geneva (tools/city/build_osm_city.py가 만든 시작판). 맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고)
   지도는 같은 폴더의 map.js. 게임에 보이는 글자는 모두 영어. index.html CITY-LOAD 목록에 한 줄 넣으면 ?city=geneva로 열린다 */
window.CITY={
  id:'geneva',
  name:'Geneva',
  label:'GENEVA',
  area:'Geneva',
  tz:'Europe/Zurich',
  clock:'GENEVA',
  lat:46.20660,lon:6.14970,
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'geneva-best',resumeKey:'geneva-resume',
  goal:20000,
  blurb:'Lakeside quays, the Jet d\'Eau and the old town of Geneva.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['GENEVA','CHOCOLAT','HORLOGERIE','FONDUE','CAFE','BATEAUX','FROMAGE','LAC'],
  places:['the Jet d\'Eau','the Mont-Blanc Bridge','Cornavin Station','the old town','the Flower Clock','the English Garden','the Bastions Park','the lake quay'],
  style:{pedPal:[1.4,1.3,1.1,.6],centerLine:0xeeeeea,pathColor:0xbdb6aa,street:'blue',neonCount:3,tanks:false,beam:[1.6,34],titleCase:true,open:'OUVERT',   // 스위스: 흰 중앙선, 프랑스어 가게
    shops:{names:['CHOCOLATIER','HORLOGERIE','BOULANGERIE','CAFÉ','BRASSERIE','PHARMACIE','FROMAGERIE','PÂTISSERIE','LIBRAIRIE','FLEURISTE','BIJOUTERIE','CONFISERIE',
        'HÔTEL','RESTAURANT','COIFFEUR','OPTICIEN','ÉPICERIE','BOUTIQUE','GALERIE','TABAC','BANQUE','SALON DE THÉ','FONDUE','CAVE À VINS','PAPETERIE','CHAUSSURES'],
      bands:['#7a1f24','#1d3d2c','#1c2a4f','#2a2a2e','#c8102e','#123a30','#5a1a1a','#0f1a33','#7a5a1f','#e8e0c8','#101014','#203a5a','#2f2418'],
      fonts:['bold 21px Georgia,"Times New Roman",serif','italic bold 22px Georgia,serif','bold 18px "Gill Sans","Trebuchet MS",sans-serif','italic 22px Georgia,serif','bold 20px "Times New Roman",serif']}},
  start:{lon:6.14986,lat:46.20885,street:'Quai du Mont-Blanc'},
  titleCam:[6.1500,46.2080],
  landmarks:[   // 실제 자리(OSM). 모양은 extras.js
    {n:"JET D'EAU",lon:6.15589,lat:46.20738,big:1,free:1},
    {n:'OLD TOWN',lon:6.1470,lat:46.2010,big:1,free:1},
    {n:'ST. PIERRE CATHEDRAL',lon:6.14855,lat:46.20108,free:1},
    {n:'FLOWER CLOCK',lon:6.15098,lat:46.20418,free:1},
    {n:'CORNAVIN STATION',lon:6.14287,lat:46.21037,free:1},
    {n:'MONT-BLANC BRIDGE',lon:6.14880,lat:46.20590,free:1},
    {n:'REFORMATION WALL',lon:6.14590,lat:46.20026,free:1},
    {n:'ENGLISH GARDEN',lon:6.15160,lat:46.20430,free:1}
  ]
};
