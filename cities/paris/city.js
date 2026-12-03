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
  titleCam:[2.29502,48.87378],
  // 명소(미니맵 이름표). lon·lat은 경위도. 값의 뜻은 index.html의 LANDMARKS 설명
  landmarks:[
    {n:'ARC DE TRIOMPHE',lon:2.29502,lat:48.87378,big:1},{n:'EIFFEL TOWER',lon:2.29452,lat:48.85826,big:1},{n:'LOUVRE',lon:2.3376,lat:48.8606,big:1},{n:'NOTRE-DAME',lon:2.3499,lat:48.8530,big:1},
    {n:'PLACE DE LA CONCORDE',lon:2.3212,lat:48.8656,mm:'CONCORDE'},{n:'GRAND PALAIS',lon:2.3125,lat:48.8661},{n:'LES INVALIDES',lon:2.3125,lat:48.8556,mm:'INVALIDES'},{n:'MADELEINE',lon:2.3245,lat:48.8700},
    {n:'OPÉRA GARNIER',lon:2.3317,lat:48.8720,mm:'OPÉRA'},{n:'TUILERIES',lon:2.3270,lat:48.8635,park:1,big:1},{n:'CHAMPS-ÉLYSÉES',lon:2.3070,lat:48.8698},{n:"MUSÉE D'ORSAY",lon:2.3266,lat:48.8600,mm:'ORSAY'},
    {n:'TROCADÉRO',lon:2.2890,lat:48.8620},{n:'PONT NEUF',lon:2.3413,lat:48.8571},{n:'PALAIS ROYAL',lon:2.3372,lat:48.8637}
  ]
};
