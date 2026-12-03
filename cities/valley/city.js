/* 도시 설정: 모뉴먼트 밸리 US-163 (자연 코스 시험판, 2026-12-03). 지도는 같은 폴더의 map.js(window.CITY_MAP, tools/valley/build_osm_map.py)
   게임 안 이름은 "Valley Road": "Monument Valley"는 같은 이름의 모바일 게임 상표(ustwo, 미국 등록)와 겹쳐서 라벨·제목에 쓰지 않는다
   나바호 자치구역 안. 영화·사업체 이름(Forrest Gump Point, John Ford's Point, Goulding's, The View)은 쓰지 않는다(docs/MONUMENT_VALLEY.md)
   엔진에는 새 연결을 만들지 않는다(docs/NATURE_PLAN.md). 바위산·연료·휴게소는 공통 기능이 정리된 뒤 붙인다 */
window.CITY={
  id:'valley',                    // 저장 키 ca-trip-valley
  name:'Valley Road',
  label:'VALLEY ROAD',
  area:'US-163',
  tz:'America/Denver',            // 유타 쪽(산악 시간). 애리조나 나바호 자치구역도 일광 절약 시간을 따른다
  clock:'VALLEY',
  lat:37.03,lon:-110.11,
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'valley-best',resumeKey:'vr-resume',
  goal:20000,
  blurb:'A real desert highway through red rock country, live local time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['GAS','EAT','MOTEL','ICE','CAFE','OPEN','DIESEL','COFFEE'],
  places:['Kayenta','Mexican Hat','Bluff','Page','Tuba City','Flagstaff','Moab','Cortez'],
  style:{
    lights:'none',street:'green',subway:false,tanks:false,shopReach:12,
    centerLine:0xe9c46a,pathColor:0xc98a5a,beam:[2.4,40],
    neon:['GAS','EAT','OPEN','ICE'],
    shops:{names:['GAS','EAT','TRADING POST','MOTEL','CAFE','LAUNDRY','GROCERY','DINER'],
      bands:['#c2462e','#f2c230','#2a6fb0','#e8e2d0','#14945a'],fonts:['900 22px Arial,sans-serif']},
    // 자연 코스 표준(NATURE_PLAN 7): 엔진이 받아들이면 그대로 켜진다
    peds:.1,cars:.25,lamps:false
  },
  // 시작: US-163 북동쪽, 남서쪽(바위산 쪽)을 보고 출발. 시험용 주소 ?at=경도,위도
  start:{lon:-110.0005,lat:37.0905,street:'US-163'},
  titleCam:[-110.06,37.05],
  // 바위산(뷰트)은 아직 모양 없음: 미니맵 이름표만. 지형 이름은 그대로(일반 지명)
  landmarks:[
    {n:'WEST MITTEN BUTTE',lon:-110.1060,lat:36.9877,big:1,mm:'W MITTEN'},
    {n:'EAST MITTEN BUTTE',lon:-110.0937,lat:36.9866,big:1,mm:'E MITTEN'},
    {n:'MERRICK BUTTE',lon:-110.0855,lat:36.9768,big:1,mm:'MERRICK'},
    {n:'VISITOR CENTER',lon:-110.1130,lat:36.9832,big:1,mm:'VISITOR CTR'}
  ]
};
