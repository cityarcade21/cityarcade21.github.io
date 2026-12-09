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
  style:{},
  start:{lon:6.14986,lat:46.20885,street:'Quai du Mont-Blanc'},
  titleCam:[6.1500,46.2080],
  landmarks:[]
};
