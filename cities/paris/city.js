/* 도시 설정: 파리. 맨해튼과 같은 꼴(cities/manhattan/city.js). 지도는 같은 폴더의 map.js(window.CITY_MAP)와 tiles/(500m 칸: 건물·녹지).
   엔진 index.html이 ?city=paris로 연다(예전 주소 paris/는 넘겨 주기). 파리 전용 모양·소품은 같은 폴더의 extras.js. 게임에 보이는 글자는 모두 영어. */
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
  // 모양 (엔진 index.html의 STY). 산책로 모래색, 흰 중앙선, 칸마다 네온 3개, 옥상 물탱크 없음, 미션 빛기둥 작게(건물이 약 20m), 명소 이름 첫 글자만 대문자
  style:{pedHero:2,pedPal:[1.4,1.3,1.1,.6],pathColor:0xc8b898,centerLine:0xe9e4d8,neonCount:3,tanks:false,beam:[1.6,34],titleCase:true,open:'OUVERT',
    shops:{names:['BOULANGERIE','CAFÉ','BRASSERIE','PHARMACIE','LIBRAIRIE','FLEURISTE','BISTROT','TABAC','FROMAGERIE','PÂTISSERIE','CRÊPERIE','BOUCHERIE','CAVE À VINS','CHOCOLATIER','PARFUMERIE','BIJOUTERIE',
        'HÔTEL','RESTAURANT','COIFFEUR','OPTICIEN','PRESSING','ÉPICERIE','BOUTIQUE','GALERIE','CAFÉ-BAR','TRAITEUR','CHAUSSURES','PAPETERIE','MAROQUINERIE','BANQUE','SALON DE THÉ','CINÉMA'],
      bands:['#6b1a24','#1d3d2c','#1c2a4f','#2a2a2e','#4a1d2e','#123a30','#5a1a1a','#0f1a33','#7a5a1f','#1a3a2a','#3a2016','#e8e0c8','#101014','#4b0f1f','#203a5a','#2f2418'],
      fonts:['bold 21px Georgia,"Times New Roman",serif','italic bold 22px Georgia,serif','600 19px "Didot",Georgia,serif','bold 18px "Gill Sans","Trebuchet MS",sans-serif','italic 22px Georgia,serif','bold 20px "Times New Roman",serif']}},
  // 파리 전용 코드는 같은 폴더의 extras.js(개선문, 에펠탑, 파리 거리 소품, 거리 이름판)
  bestKey:'paris-best',resumeKey:'pd-resume',   // 저장 키(예전 파리판 paris/과 같게)
  // 터널(엔진 NATURE_PLAN 12): 알마 지하차도 두 갈래. 동남↔서남, 동북↔서북. 입구 모양은 extras.js(portal:false)
  tunnels:[{a:[2.30273775,48.86441745],b:[2.3008193,48.86415084],portal:false},{a:[2.30271217,48.86449554],b:[2.30080076,48.86421189],portal:false}],
  walkTip:'Get out with the button at the top right and walk along the Seine',
  goal:20000,
  blurb:'Real streets of central Paris, from the Arc de Triomphe to Notre-Dame, live Paris time and weather.',
  credit:'Map data: IGN BD TOPO (roads, buildings, water), Etalab Open Licence 2.0',
  billboards:['PARIS','CAFÉ','LIVE','CINÉMA','JAZZ','TAXI','24H','MÉTRO'],
  places:['the Marais','a Saint-Germain café','the Left Bank','Rue de Rivoli','Les Halles','a Montmartre studio','the Latin Quarter','Place Vendôme'],
  // 시작 자리: 이 경위도에서 가장 가까운 이 이름의 차도(샹젤리제, 개선문 쪽). 시험용 주소 ?at=경도,위도로 바꿀 수 있다
  start:{lon:2.2990,lat:48.8724,street:'Avenue des Champs Élysées',face:{lon:2.29502,lat:48.87378}},   // 개선문을 바라보고 시작(2026-12-04 사용자 요청)
  // 시작 화면 카메라가 도는 중심 [경도, 위도] (개선문)
  titleCam:[2.29502,48.87378],
  // 명소(미니맵 이름표). lon·lat은 경위도. 값의 뜻은 index.html의 LANDMARKS 설명
  landmarks:[
    {n:'ARC DE TRIOMPHE',lon:2.29502,lat:48.87378,big:1},{n:'EIFFEL TOWER',lon:2.29452,lat:48.85826,big:1},{n:'LOUVRE',lon:2.3376,lat:48.8606,big:1},{n:'NOTRE-DAME',lon:2.3499,lat:48.8530,big:1},
    {n:'PLACE DE LA CONCORDE',lon:2.3212,lat:48.8656,mm:'CONCORDE'},{n:'GRAND PALAIS',lon:2.3125,lat:48.8661},{n:'LES INVALIDES',lon:2.3125,lat:48.8556,mm:'INVALIDES'},{n:'MADELEINE',lon:2.3245,lat:48.8700},
    {n:'OPÉRA GARNIER',lon:2.3317,lat:48.8720,mm:'OPÉRA'},{n:'TUILERIES',lon:2.3270,lat:48.8635,park:1,big:1},{n:'CHAMPS-ÉLYSÉES',lon:2.3070,lat:48.8698},{n:"MUSÉE D'ORSAY",lon:2.3266,lat:48.8600,mm:'ORSAY'},
    {n:'TROCADÉRO',lon:2.2890,lat:48.8620},{n:'PONT NEUF',lon:2.3413,lat:48.8571},{n:'PALAIS ROYAL',lon:2.3372,lat:48.8637},
    {n:'LUXEMBOURG',lon:2.3372,lat:48.8467,park:1,big:1},{n:'PANTHÉON',lon:2.3464,lat:48.8462},
    {n:'LES HALLES',lon:2.3472,lat:48.8619},{n:'PRINTEMPS',lon:2.3277,lat:48.8740},{n:'ODÉON',lon:2.3387,lat:48.8495},{n:'FONTAINE SAINT-MICHEL',lon:2.34371,lat:48.85321,mm:'ST-MICHEL'},{n:'SHAKESPEARE AND COMPANY',lon:2.34710,lat:48.85258,mm:'SHAKESPEARE'}   // 2026-12-08 대형 건물 3곳(사용자 선택: 미니맵 이름 넣기)   // 2026-12-07 지도 남쪽 넓힘
  ]
};
