/* 도시 설정: 모뉴먼트 밸리 US-163 (자연 코스 시험판, 2026-12-03~04). 지도는 같은 폴더의 map.js(window.CITY_MAP, tools/valley/build_osm_map.py)
   게임 안 이름은 "Valley Road": "Monument Valley"는 같은 이름의 모바일 게임 상표(ustwo, 미국 등록)와 겹쳐서 라벨·제목에 쓰지 않는다
   나바호 자치구역 안. 영화·사업체 이름(Forrest Gump Point, John Ford's Point, Goulding's, The View)은 쓰지 않는다(docs/cities/valley.md)
   엔진은 고치지 않고 공통 기능(docs/engine.md)만 켠다: 사막 바닥, 자갈길, 연료·휴게소, 하늘 먼 산(terrain.js hz), 별
   바위산 세 개는 손그림 모양(extras.js, 사용자 결정 B+C) */
window.CITY={
  id:'valley',                    // 저장 키 ca-trip-valley
  name:'Valley Road',
  label:'VALLEY ROAD',
  area:'US-163',
  tz:'America/Denver',            // 유타 쪽(산악 시간). 나바호 자치구역도 일광 절약 시간을 따른다
  clock:'VALLEY',
  lat:37.03,lon:-110.11,
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'valley-best',resumeKey:'vr-resume',
  goal:20000,
  blurb:'A real desert highway through red rock country, live local time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL) · Elevation: Copernicus DEM (© DLR, © Airbus, ESA)',
  billboards:['GAS','EAT','MOTEL','ICE','CAFE','OPEN','DIESEL','COFFEE'],
  places:['Kayenta','Mexican Hat','Bluff','Page','Tuba City','Flagstaff','Moab','Cortez'],
  sky:'sun',stars:true,           // 실제 해 높이 하늘, 별·은하수(가로등 없는 사막 밤)
  // 연료·휴게소(엔진 fuel). 지도 안 주유소는 서쪽 한 곳뿐(실제 자리 OSM amenity=fuel. 이름은 지어낸 MESA STOP)
  // 지도 끝에서 끝까지 약 25km: Hard는 한 통 25km(한 바퀴 돌면 바닥), Easy(기본)는 50km
  fuel:{stations:[[-110.2035,37.0098]],range:25000,easyRange:50000,price:.6,units:'mi',
    water:{n:3,price:2},tow:120,can:15,
    say:{low:{line:'vr_fuel',i:[0,1]},out:{line:'vr_fuel',i:[2]},full:{line:'vr_fuel',i:[3,4]}}},   // Kay 사막 대사(엔진 LINES vr_*, docs/KAY_LINES.md)
  style:{pedHero:0,offroad:80,
    ground:'desert',groundMix:{a:'#9a5230',b:'#7e5a3a',scale:45},   // 붉은 모래 물결 + 흙·덤불 얼룩
    lights:'none',lamps:false,skyline:false,street:'green',subway:false,tanks:false,
    peds:2,cars:0,racers:false,stalls:false,crowd:{lon:-110.175,lat:37.000,r:400},crowdOnly:true,   // 2026-12-04 사용자 요청: 사람은 확 줄이고(공원 갈림길 마을에만 2명), 승용차는 없음. 큰길엔 가끔 화물 트럭만(extras.js)
    dirt:true,gravelSay:['Dirt road','Loose sand: brake earlier, steer gently',{line:'vr_gravel',i:[0,1,2]}],
    jobDist:4,                   // 미션 거리 배율: 지도가 넓어 도시(1)보다 멀리. 지나치게 멀면 줄인다
    fuelSign:'MESA STOP',
    centerLine:0xe9c46a,pathColor:0xc98a5a,beam:[2.4,40],neonCount:0,shopReach:12,
    neon:['GAS','EAT','OPEN','ICE'],
    shops:{names:['GAS','EAT','MOTEL','CAFE','LAUNDRY','GROCERY','DINER','ICE'],
      bands:['#c2462e','#f2c230','#2a6fb0','#e8e2d0','#14945a'],fonts:['900 22px Arial,sans-serif']}
  },
  // 시작: US-163 북동쪽, 남서쪽(바위산 쪽)을 보고 출발. 시험용 주소 ?at=경도,위도
  start:{lon:-110.0005,lat:37.0905,street:'US-163'},
  titleCam:[-110.06,37.05],
  // 바위산 자리(대략, 높이 자료로 확인한 봉우리 근처). 모양은 extras.js. 미니맵 이름표는 일반 지명
  landmarks:[
    {n:'WEST MITTEN BUTTE',lon:-110.1050,lat:36.9855,big:1,mm:'W MITTEN'},
    {n:'EAST MITTEN BUTTE',lon:-110.0950,lat:36.9880,big:1,mm:'E MITTEN'},
    {n:'MERRICK BUTTE',lon:-110.0858,lat:36.9800,big:1,mm:'MERRICK'}
  ]
};
