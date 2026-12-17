/* 도시 설정: 카트만두(바산타푸르 더르바르 광장~타멜~왕궁 거리). 맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고). 지도는 같은 폴더의 map.js + tiles/
   만드는 법은 tools/kathmandu/filter_osm.py 안 순서(범위 85.300,27.700~85.322,27.720, 2026-12-04 사용자 선택 1번)
   간판 글자만 네팔 글자(데바나가리)와 영어를 섞는다(2026-12-04 사용자 선택, 방콕과 같은 방식). 미니맵·안내·미션 등 게임 진행 글자는 영어. 실제 상호·브랜드 이름은 쓰지 않는다
   통행은 다른 도시처럼 오른쪽(2026-12-04 사용자 선택. 실제 네팔은 왼쪽 통행). 승인 시안 docs/mockups/kathmandu.html 6장 전부 */
window.CITY={
  id:'kathmandu',
  name:'Kathmandu',
  label:'KATHMANDU',
  area:'Old Town',
  tz:'Asia/Kathmandu',
  clock:'KATHMANDU',
  lat:27.71000,lon:85.31150,
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'kathmandu-best',resumeKey:'kt-resume',
  goal:20000,
  blurb:'Temple squares, Thamel lanes and Himalayan mornings. Live Kathmandu time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL) · Elevation: Copernicus GLO-30',
  billboards:['KATHMANDU','काठमाडौं','THAMEL','NAMASTE','नमस्ते','MOMO','TREKKING','TAXI'],
  places:['Boudhanath','Patan','Bhaktapur','Swayambhu hill','Pashupati','a Thamel rooftop','New Road','the bus park'],
  style:{pedPal:[.8,1.2,1,1.4],
    street:'blue',streetSigns:true,subway:false,crowd:{lon:85.3105,lat:27.7140,r:300},shopReach:14,
    // 위층 간판: 서울·방콕과 같은 방식(낮은 상가 건물 층마다 간판, 세로 돌출간판), 네팔 글자와 영어 섞기
    floorSignMaxH:24,floorSignChance:.6,floorSignSkip:.2,floorSignVertical:.45,neonCount:50,floorSignStack:true,acUnits:false,
    floorSignFont:'"Noto Sans Devanagari","Kohinoor Devanagari","Devanagari Sangam MN","Nirmala UI","Mangal",sans-serif',
    floorFilm:['स्वागतम्','खुला छ','WELCOME','OPEN DAILY'],
    neon:['मःम','OPEN','चिया','ROOFTOP','खाजा','EXCHANGE','HOTEL','दाल भात','२४ घण्टा','BAKERY'],
    open:'खुला',
    shops:{
      names:['मःम','चिया पसल','खाजा घर','किराना पसल','औषधि पसल','PHARMACY','मिठाई पसल','कपडा पसल','जुत्ता पसल','किताब पसल','मोबाइल','सुन चाँदी','हार्डवेयर','फलफूल',
             'तरकारी','भोजनालय','बेकरी','दाल भात','सेकुवा','TREKKING GEAR','MOMO','THANGKA ART','SINGING BOWLS','MONEY EXCHANGE','PASHMINA','BOOKS','GUEST HOUSE','CAFE','TEA HOUSE','TAILOR','टेलर','मसला पसल'],
      bands:['#f4f1ea','#c8202a','#1f5fbf','#f2c230','#14945a','#ff7a1a','#101014','#8a2a2a','#0aa5b8','#6a2fa0','#ffffff','#d8402a','#2a6fb0','#e8e2d0','#b8862a','#1a8f3c'],
      fonts:['bold 24px "Noto Sans Devanagari","Kohinoor Devanagari","Devanagari Sangam MN","Nirmala UI","Mangal",sans-serif','900 23px "Noto Sans Devanagari","Kohinoor Devanagari","Devanagari Sangam MN","Nirmala UI","Mangal",sans-serif','bold 22px Arial,sans-serif']
    },
    floorSigns:['होटल','गेस्ट हाउस','ट्रेकिङ एजेन्सी','डेन्टल क्लिनिक','स्कूल','ब्युटी पार्लर','योग','अफिस','GUEST HOUSE','TREKKING AGENCY','YOGA','DENTAL','TRAVELS','LODGE',
                'ROOFTOP CAFE','टेलर','क्लिनिक','थाङ्का','पुस्तक पसल','भाषा कक्षा','MASSAGE','ट्राभल्स','TRAVEL & TOURS','लज']
  },
  // 시작 자리: 왕궁 거리(두르바르 마르그) 남쪽, 북쪽을 보면 히말라야(시안 ②). 시험용 주소 ?at=경도,위도
  start:{lon:85.3170,lat:27.7085,street:'Durbar Marg',face:{lon:85.3170,lat:27.80}},   // face: 북쪽 멀리(히말라야 쪽)를 보고 출발. 엔진 기본은 남쪽이라 예전엔 산을 등지고 시작했다(2026-12-05)
  titleCam:[85.3100,27.7060],
  landmarks:[   // 미니맵·안내 이름은 영어(간판만 네팔 글자). 사원 모양은 extras.js가 OSM 사원 자리에 세운다
    {n:'BASANTAPUR SQUARE',lon:85.3070,lat:27.7044,big:1},
    {n:'KASTHAMANDAP',lon:85.30576,lat:27.70396},
    {n:'TALEJU TEMPLE',lon:85.30792,lat:27.70495},
    {n:'ASAN TOLE',lon:85.31075,lat:27.70745,big:1},
    {n:'THAMEL',lon:85.3105,lat:27.7150,big:1},
    {n:'KATHESIMBHU STUPA',lon:85.3099,lat:27.7087},
    {n:'RANI POKHARI',lon:85.3155,lat:27.7080,big:1},
    {n:'RATNA PARK',lon:85.3145,lat:27.7055,big:1},
    {n:'NARAYANHITI',lon:85.3195,lat:27.7150,big:1}
  ]};
