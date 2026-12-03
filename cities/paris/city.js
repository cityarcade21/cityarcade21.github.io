/* 도시 설정: 파리. 맨해튼과 같은 꼴(cities/manhattan/city.js). 지도는 같은 폴더의 map.js(window.CITY_MAP)와 tiles/(500m 칸: 건물·녹지).
   파리판 게임 paris/index.html은 tools/paris/make_paris_game.py가 맨해튼 index.html에서 만든다. 게임에 보이는 글자는 모두 영어. */
window.CITY={
  id:'paris',                     // 저장 키 ca-trip-paris
  name:'Paris',
  label:'PARIS',
  area:'Paris',
  tz:'Europe/Paris',
  clock:'PARIS',
  lat:48.8640,lon:2.3205,
  // 켜고 끄는 기능(엔진 ENGINE_PLAN 3단계). 파리는 보행 광장·센트럴 파크가 없다. 명소는 파리 것 15곳(개선문·에펠탑·루브르 등)을 켠다
  features:{plaza:false,park:false,landmarks:true},
  goal:20000,
  blurb:'Real streets of central Paris, from the Arc de Triomphe to Notre-Dame, live Paris time and weather.',
  credit:'Map data: IGN BD TOPO (roads, buildings, water), Etalab Open Licence 2.0',
  billboards:['PARIS','CAFÉ','LIVE','CINÉMA','JAZZ','TAXI','24H','MÉTRO'],
  places:['the Marais','a Saint-Germain café','the Left Bank','Rue de Rivoli','Les Halles','a Montmartre studio','the Latin Quarter','Place Vendôme'],
  // 시작 자리: 이 경위도에서 가장 가까운 이 이름의 차도(샹젤리제, 개선문 쪽). 시험용 주소 ?at=경도,위도로 바꿀 수 있다
  start:{lon:2.2990,lat:48.8724,street:'Avenue des Champs Élysées'},
  // 시작 화면 카메라가 도는 중심 [경도, 위도] (개선문)
  titleCam:[2.29502,48.87378]
};
