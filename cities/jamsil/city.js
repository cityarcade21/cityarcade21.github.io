/* 도시 설정: 잠실 석촌호수 주변 (시험판, 2026-12-05 시작). 서울(cities/seoul/city.js)을 복사해 바꿈. 지도는 같은 폴더의 map.js
   map.js는 tools/jamsil/build_osm_map.py가 OSM 자료로 만든다. 주소 ?city=jamsil. 간판 글자는 서울처럼 한글, 안내 글자는 영어
   실제 상호(롯데월드타워·매직아일랜드 등)는 쓰지 않는다: 모양만, 이름은 가상 */
window.CITY={
  id:'jamsil',
  name:'Seoul Jamsil',
  label:'JAMSIL',
  area:'Seokchon Lake',
  tz:'Asia/Seoul',
  clock:'SEOUL',
  lat:37.5095,lon:127.1035,
  // 보행 광장·센트럴 파크 같은 공원은 없다. 명소는 미니맵 이름표만
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'jamsil-best',resumeKey:'jd-resume',   // 서울(강남)과 따로 저장
  goal:20000,
  blurb:'Real streets around Seokchon Lake in Jamsil, live Seoul time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['SEOUL','K-POP','LIVE','CAFE','24H','KARAOKE','TAXI','NOODLES'],
  // 캐슬아일랜드 걸어서 배달(2026-12-05 사용자 선택 1번): 엔진 base:'walk' + to(함수). 롯데월드 쪽 길에 차를 세우고 긴 다리를 걸어 건너 성 앞 광장까지.
  // 자리(성 앞·차 세울 곳)는 extras.js가 성을 지은 뒤 window.__castleJob()으로 준다. Kay 대사는 기본 door 대사(목소리 있음)
  missions:{add:{castle:{base:'walk',tag:'CASTLE ISLAND',name:'Island delivery',short:'ISLAND',active:'CASTLE ISLAND',color:0xff9a5c,
    cargo:['a box of balloons','parade costumes','a crate of popcorn','fresh churros','a bag of tickets'],
    pick:['Picked up {cargo}','Park by the footbridge, walk it to {place}'],done:'Delivered to the castle',pay:1.3,extraT:40,noStar:true,   // 경찰 별 없음(2026-12-05 사용자 선택)
    
    to:()=>window.__castleJob&&window.__castleJob()}}},
  places:['Jamsil Station','Seokchon Station','Songpa Station','Seokchon Lake','Songpa Naru Park','Seokchon-dong Tombs','Samjeondo Monument','Olympic Park'],   // 2026-12-05 잠실 이름으로(시안 ③-3)
  // 거리 모양(엔진 STY). 상점 이름은 32개, 게임 글자는 영어
  style:{pedHero:2,pedPal:[1.6,1,1.2,.7],
    peds:150,   // 길 행인 수(기본 90, 2026-12-07 사용자 요청 "위쪽 길에도 사람 많게")
    lakeDrop:3,   // 석촌호수 호숫가 산책로를 위쪽 길보다 낮추는 깊이(m, 2026-12-05 사용자 선택 3m. 4~5로 바꾸면 계단 단 수·옹벽·물 높이가 따라 바뀐다. 0이면 평평)
    street:'blue',lights:'bar',streetSigns:false,subway:false,crowd:{lon:127.1000,lat:37.5133,r:220},shopReach:14,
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
  // 시작 자리: 잠실역 남쪽 송파대로. 시험용 주소 ?at=경도,위도
  start:{lon:127.1037,lat:37.5070,street:'Songpa-daero',face:{lon:127.1035,lat:37.5095}},   // face: 북쪽 석촌호수를 보고 출발(기본은 남쪽, 2026-12-09 사용자 요청 "반대편을 바라보고")
  titleCam:[127.1035,37.5095],titleR:170,titleH:210,   // 시작 화면 카메라를 멀리·높이(기본 150m·70m는 너무 붙어 보임, 2026-12-09 사용자 지적)
  // 이름은 모두 가상(실제 상호 피함). 역 이름은 실제 지명
  landmarks:[
    {n:'SEOKCHON LAKE',lon:127.1035,lat:37.5100,big:1,park:1,mm:'석촌호수'},
    {n:'SKY NEEDLE TOWER',lon:127.10266,lat:37.51255,mm:'스카이니들타워',shape:'needle'},
    {n:'CASTLE ISLAND',lon:127.0999,lat:37.5090,big:1,mm:'캐슬아일랜드'},
    {n:'JAMSIL STATION',lon:127.1000,lat:37.5133,big:1,mm:'잠실역'},
    {n:'SEOKCHON STATION',lon:127.1068,lat:37.5053,big:1,mm:'석촌역'},
    {n:'SONGPA NARU STATION',lon:127.1121,lat:37.5103,big:1,mm:'송파나루역'},
    {n:'SEOKCHON GOBUN STATION',lon:127.0970,lat:37.5024,big:1,mm:'석촌고분역'},
    {n:'SEOKCHON-DONG TOMBS',lon:127.10218,lat:37.5033,big:1,mm:'석촌동 고분군'},   // 2026-12-05 명소(실제 유적, extras.js relics)
    {n:'SAMJEONDO MONUMENT',lon:127.10166,lat:37.51057,big:1,mm:'삼전도비'},
    // 2026-12-08 명소 5곳(시안 jamsil_landmarks5.html 1번, extras.js lm5). free: 건물에 붙이지 않고 미니맵 이름만. 상업 건물 이름은 지어낸 것
    {n:'SKY NEEDLE MALL',x:81,z:-465,free:1,mm:'스카이니들몰'},
    {n:'CASTLE WORLD',x:-469,z:-175,free:1,mm:'캐슬월드'},
    {n:'LAKE CROWN HOTEL',x:-323,z:-205,free:1,mm:'레이크크라운호텔'},
    {n:'SEOUL NORI MADANG',x:-467,z:14,free:1,mm:'서울놀이마당'},
    {n:'LAKESIDE STAGE',x:-230,z:-55,free:1,mm:'수변무대'},
    // 2026-12-08 명소 7곳 더(시안 jamsil_landmarks7.html, extras.js lm7). 호텔 레이크·송파구청은 실명(사용자 선택·공공시설)
    {n:'NEEDLE DEPT STORE',x:-130,z:-363,free:1,mm:'니들백화점'},
    {n:'CASTLE GOLD TOWER',x:-268,z:-539,free:1,mm:'캐슬골드타워'},
    {n:'PALACE TWINS',x:-842,z:-170,free:1,mm:'팰리스트윈스'},
    {n:'SONGPA-GU OFFICE',x:224,z:-562,free:1,mm:'송파구청'},
    {n:'BANGI FOOD ALLEY',x:335,z:-480,free:1,mm:'방이 먹자골목'},
    {n:'GIANT DUCK',x:-196,z:26,free:1,noMap:1,mm:'노란 오리'},
    {n:'HOTEL LAKE',x:-215,z:291,free:1,mm:'호텔 레이크'},
    // 2026-12-08 송파대로 가게 2곳(시안 jamsil_bk_lg.html 둘 다 1번, 실명 사용자 선택, extras.js lm8)
    {n:'BURGER KING',x:136,z:147,free:1,mm:'버거킹'},
    {n:'LG BEST SHOP',x:90,z:79,free:1,mm:'LG베스트샵'},
    // 2026-12-10 BBQ치킨 석촌점(석촌호수로18길 11 1층, 시안 jamsil_bbq.html 2번, 실명 사용자 요청, extras.js lm10)
    {n:'BBQ CHICKEN',x:-195,z:389,free:1,mm:'BBQ치킨 석촌점'},
    // 2026-12-10 잠실11 가게 3곳(extras.js lm11)
    {n:'GS25',x:-200,z:437,free:1,mm:'GS25 석촌호수점'},{n:'팔팔감자탕',x:-174,z:424,free:1,mm:'팔팔감자탕'},{n:'7-ELEVEN',x:-253,z:302,free:1,mm:'세븐일레븐'}
  ]
};
