/* 도시 설정: 호놀룰루 와이키키~다이아몬드 헤드 (시험판, 2026-12-05 시작, docs/cities/honolulu.md). 지도는 tools/honolulu/build_honolulu.py.
   실제 호텔·가게 상호는 쓰지 않는다. 지명(Waikiki, Diamond Head 등)은 실제 이름. 맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고)
   지도는 같은 폴더의 map.js. 게임에 보이는 글자는 모두 영어. index.html CITY-LOAD 목록에 한 줄 넣으면 ?city=honolulu로 열린다 */
window.CITY={
  id:'honolulu',
  name:'Honolulu',
  label:'HONOLULU',
  area:'Waikiki',
  tz:'Pacific/Honolulu',
  clock:'HONOLULU',
  lat:21.27150,lon:-157.82250,
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'honolulu-best',resumeKey:'honolulu-resume',
  goal:20000,
  blurb:'Real streets of Waikiki and Diamond Head, live Honolulu time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['ALOHA','SURF','SHAVE ICE','LUAU','POKE','TIKI','HULA','SUNSET'],
  places:['Waikiki Beach','Kapiolani Park','the Ala Wai Canal','Diamond Head','Kapahulu','the zoo gate','the surf rental','the beach park'],
  style:{},
  start:{lon:-157.8277,lat:21.2771,street:'Kalākaua Avenue'},
  titleCam:[-157.8260,21.2765],
  landmarks:[
    {n:'WAIKIKI BEACH',lon:-157.8285,lat:21.2760,big:1,mm:'Waikiki Beach'},
    {n:'KAPIOLANI PARK',lon:-157.8190,lat:21.2675,big:1,park:1,mm:'Kapiolani Park'},
    {n:'ALA WAI CANAL',lon:-157.8300,lat:21.2855,big:1,mm:'Ala Wai Canal'},
    {n:'DIAMOND HEAD',lon:-157.8060,lat:21.2620,big:1,mm:'Diamond Head'}
  ]
};
