/* 도시 설정: 서울 강남역 주변 (시험판). 맨해튼과 같은 꼴(cities/manhattan/city.js). 지도는 같은 폴더의 map.js(window.CITY_MAP)
   map.js는 tools/seoul/build_osm_map.py가 OSM 자료로 만든다. 주소 ?city=seoul. 게임에 보이는 글자는 모두 영어 */
window.CITY={
  id:'seoul',                     // 저장 키 ca-trip-seoul
  name:'Seoul Gangnam',
  label:'SEOUL',
  area:'Gangnam',
  tz:'Asia/Seoul',
  clock:'SEOUL',
  lat:37.4979,lon:127.0276,
  // 보행 광장·센트럴 파크 같은 공원은 없다. 명소는 미니맵 이름표만
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'seoul-best',resumeKey:'sd-resume',   // 맨해튼(solmare-best·md-resume)과 따로 저장
  goal:20000,
  blurb:'Real streets around Gangnam Station, live Seoul time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['SEOUL','K-POP','LIVE','CAFE','24H','KARAOKE','TAXI','NOODLES'],
  places:['Hongdae','a Seongsu cafe','Itaewon','Myeongdong','COEX','a Sinsa-dong boutique','Yeouido','Bukchon'],
  // 거리 모양(엔진 STY). 상점 이름은 32개, 게임 글자는 영어
  style:{pedHero:2,pedPal:[1.6,1,1.2,.7],
    street:'blue',lights:'bar',streetSigns:false,subway:false,shopReach:14,
    // 사람 많은 길(2026-12-08 사용자 요청): 서초사옥~강남역~신논현역(구멍 빌딩) 강남대로를 따라 원 5개. 사람 90→120명, 그쪽 비율 .35→.7
    peds:120,crowdShare:.7,crowd:[{lon:127.0264,lat:37.4966,r:150},{lon:127.0276,lat:37.4979,r:170},{lon:127.0267,lat:37.5001,r:150},{lon:127.0258,lat:37.5023,r:150},{lon:127.0250,lat:37.5045,r:160}],
    // 위층 간판(2026-12-03 승인 시안): 높이 35m 이하·유리 아닌 건물에만, 층마다 거의 다 채우고(8%만 건너뜀), 45% 확률로 세로 돌출간판
    // 한글 간판(2026-12-04 승인 시안 docs/mockups/seoul_korean_look.html): 간판 글자만 한글(안내·미션 글자는 영어 그대로). 실제 상호·브랜드 이름은 쓰지 않는다
    floorSignMaxH:35,floorSignChance:.85,floorSignSkip:.08,floorSignVertical:.45,floorSignStack:true,acUnits:true,
    mmFont:'"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif',   // 미니맵 명소 이름(한글)
    floorSignFont:'"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif',
    floorFilm:['상담환영','수강생모집','진료중','예약환영','1:1 상담'],
    neon:['노래방','PC방','24시','호프','소주','고기','카페','노래연습장','치킨','라이브'],
    open:'영업중',
    shops:{
      names:['24시 편의점','치킨 호프','떡볶이','김밥','삼겹살','베이커리','카페','약국','휴대폰','화장품','미용실','안경','분식','국수','만두','버블티',
             'PC방','노래방','포차','은행','치과','서점','신발','아이스크림','빙수','인생사진','김밥 전문','돈까스','호떡','통닭','문구','마트'],
      bands:['#f4f1ea','#d7262e','#1f5fbf','#f2c230','#14945a','#ff7a1a','#101014','#e83e8c','#0aa5b8','#7b2fbf','#ffffff','#c2185b','#2a6fb0','#e8e2d0','#ff5a1f','#1a8f3c'],
      fonts:['900 24px "Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif','bold 25px "Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif','900 23px "Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif','bold 24px "Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif']
    },
    floorSigns:['치과의원','영어학원','필라테스','노래연습장','PC방','호프','피부과','수학학원','카페','스크린골프','안과','법률사무소','헤어샵','당구장','요가','부동산',
                '한의원','스터디카페','네일아트','성형외과','복싱','피아노학원','세무사','내과','댄스학원','마사지','안경','고깃집','소주방','모텔','사진관','코인노래방']
  },
  // 시작 자리: 강남역 북쪽 강남대로. 시험용 주소 ?at=경도,위도
  start:{lon:127.0272,lat:37.5000,street:'Gangnam-daero'},
  titleCam:[127.0276,37.4979],
  landmarks:[
    {n:'GANGNAM STATION',lon:127.0276,lat:37.4979,big:1,mm:'강남역'},
    {n:'FINANCE CENTER',lon:127.03655,lat:37.49996,mm:'파이낸스센터',shape:'dark'},
    {n:'WAVE TOWER',lon:127.02593,lat:37.49802,shape:'wave',mm:'물결타워'},
    {n:'STEP TOWER',lon:127.02857,lat:37.49711,mm:'계단타워',shape:'black'},
    {n:'KUKKIWON',lon:127.03016,lat:37.50200,shape:'kuk',mm:'국기원'},
    {n:'HIVE BUILDING',lon:127.02475,lat:37.50487,mm:'벌집빌딩',shape:'hive'},
    {n:'CHILDREN YOUTH LIBRARY',lon:127.02956,lat:37.50097,mm:'도서관'},
    // 2026-12-04 추가 11곳(실제 자리, 이름은 가상·건물 이름). 모양은 지도 건물 그대로
    {n:'SKY GATE TOWER',shape:'crown',lon:127.03744,lat:37.50212,mm:'스카이게이트'},
    {n:'STEEL TOWER',shape:'steel',lon:127.03383,lat:37.49942,mm:'스틸타워'},
    {n:'LANDMARK TOWER',shape:'step',lon:127.03168,lat:37.49065,mm:'랜드마크타워'},
    {n:'N TOWER',lon:127.03231,lat:37.49988,mm:'N타워'},
    {n:'CAPITAL TOWER',lon:127.03494,lat:37.49975,mm:'캐피탈타워'},
    {n:'SOUTH TOWER',lon:127.03208,lat:37.49001,mm:'사우스타워'},
    {n:'CENTRAL TOWER',lon:127.02939,lat:37.49531,mm:'센트럴타워'},
    {n:'SEOCHO TOWER',lon:127.02872,lat:37.49438,mm:'서초타워'},
    {n:'UNDERGROUND MALL',lon:127.02773,lat:37.49799,mm:'지하상가',noMap:1},
    {n:'CORNER PLAZA',lon:127.02856,lat:37.49784,mm:'코너프라자'},
    {n:'IS TOWER',lon:127.02803,lat:37.49862,mm:'이즈타워'},
    // 2026-12-08 승인 시안 seoul_gangnam4.html ②③: 모양은 extras.js(map.js bcode 4·5·6). 회사 이름 대신 가상 이름
    {n:'SEOCHO TOWERS',lon:127.02690,lat:37.49658,mm:'서초사옥'},
    {n:'BRICK TWIN TOWER',lon:127.02412,lat:37.50378,mm:'벽돌타워'},
    {n:'SKY GARDEN TOWER',lon:127.02459,lat:37.49747,mm:'정원타워'},   // 부띠크모나코 자리(시안 ④ A안), 모양은 extras.js bcode 7
    // 2026-12-04 넓힌 곳(D안): 역·다리·거리(실제 지명). big: 건물에 붙이지 않고 그 자리
    {n:'EONJU STATION',lon:127.0339,lat:37.5073,big:1,mm:'언주역'},
    {n:'NONHYEON STATION',lon:127.0215,lat:37.5108,big:1,mm:'논현역'},
    {n:'HAKDONG STATION',lon:127.0317,lat:37.5142,big:1,mm:'학동역'},
    {n:'SINSA STATION',lon:127.0200,lat:37.5163,big:1,mm:'신사역'},
    {n:'GAROSU-GIL',lon:127.0229,lat:37.5205,big:1,mm:'가로수길'},
    {n:'APGUJEONG STATION',lon:127.0283,lat:37.5267,big:1,mm:'압구정역'},
    {n:'HANNAM BRIDGE',lon:127.01260,lat:37.52757,big:1,mm:'한남대교'},
    {n:'DONGHO BRIDGE',lon:127.02300,lat:37.53364,big:1,mm:'동호대교'},
    {n:'OKSU STATION',lon:127.0173,lat:37.5416,big:1,mm:'옥수역'}   // big: 가까운 건물에 붙이지 않음(국기원 건물을 빼앗지 않게)
  ]
};
