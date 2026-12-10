/* 도시 설정: 방콕 수쿰윗(나나~아속). 맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고). 지도는 같은 폴더의 map.js + tiles/
   map.js는 tools/city/build_osm_city.py로 만듦(범위 100.5520,13.7330~100.5640,13.7440, 2026-12-04 사용자 선택 "좁게")
   간판 글자만 태국 글자와 영어를 섞는다(2026-12-04 사용자 선택). 미니맵·안내·미션 등 게임 진행 글자는 영어. 실제 상호·브랜드 이름은 쓰지 않는다
   유흥가(소이 카우보이·나나 플라자)는 이름·간판·명소 표시를 넣지 않는다(PO 지시). 통행은 다른 도시처럼 오른쪽(2026-12-04 사용자 결정) */
window.CITY={
  id:'bangkok',
  name:'Bangkok',
  label:'BANGKOK',
  area:'Sukhumvit',
  tz:'Asia/Bangkok',
  clock:'BANGKOK',
  lat:13.73700,lon:100.56030,
  features:{plaza:false,park:false,landmarks:true},
  bestKey:'bangkok-best',resumeKey:'bk-resume',
  goal:20000,
  blurb:'Real streets of Sukhumvit, under the skytrain. Live Bangkok time and weather.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['BANGKOK','SUKHUMVIT','กรุงเทพฯ','TUK TUK','24H','ASOK','TAXI','STREET FOOD'],
  places:['Chatuchak market','Siam Square','the river pier','Chinatown','Lumpini Park','a Thonglor cafe','Ari','Ekkamai'],
  style:{pedHero:2,pedPal:[1,.7,.6,1.8],pedCoat:0,
    street:'blue',streetSigns:true,subway:false,crowd:{lon:100.5600,lat:13.7372,r:240},shopReach:14,
    // 위층 간판: 서울과 같은 방식(낮은 상가 건물 층마다 간판, 세로 돌출간판), 태국 글자와 영어 섞기
    floorSignMaxH:30,floorSignChance:.7,floorSignSkip:.15,floorSignVertical:.55,neonCount:90,floorSignStack:true,acUnits:true,
    floorSignFont:'"Noto Sans Thai","Thonburi","Leelawadee UI","Tahoma","Loma",sans-serif',
    floorFilm:['เปิดบริการ','ยินดีต้อนรับ','OPEN DAILY','WELCOME'],
    neon:['ก๋วยเตี๋ยว','24 ชม.','OPEN','ส้มตำ','ชาไทย','ข้าวมันไก่','อาหารไทย','EXCHANGE','HOTEL','หมูกระทะ'],
    open:'เปิด',
    shops:{
      names:['ร้านสะดวกซื้อ','ก๋วยเตี๋ยว','ข้าวมันไก่','ส้มตำ','ผัดไทย','กาแฟ','ชานม','ร้านขายยา','PHARMACY','ร้านทอง','มือถือ','ซักรีด','เบเกอรี่','ไอศกรีม','ข้าวต้ม','หมูกระทะ',
             'ร้านตัดผม','แว่นตา','ธนาคาร','คลินิก','ร้านหนังสือ','รองเท้า','ผลไม้','น้ำผลไม้','ชาไทย','ข้าวเหนียวมะม่วง','แลกเงิน','EXCHANGE','TAILOR','ตัดสูท','มินิมาร์ท','NOODLES'],
      bands:['#f4f1ea','#d7262e','#1f5fbf','#f2c230','#14945a','#ff7a1a','#101014','#e83e8c','#0aa5b8','#7b2fbf','#ffffff','#c2185b','#2a6fb0','#e8e2d0','#ff5a1f','#1a8f3c'],
      fonts:['bold 24px "Noto Sans Thai","Thonburi","Leelawadee UI","Tahoma","Loma",sans-serif','900 23px "Noto Sans Thai","Thonburi","Leelawadee UI","Tahoma","Loma",sans-serif','bold 22px Arial,sans-serif']
    },
    floorSigns:['คลินิกทันตกรรม','โรงเรียนสอนภาษา','ฟิตเนส','ร้านเสริมสวย','สปา','HOTEL','DENTAL','สำนักงานบัญชี','โยคะ','มวยไทย','อพาร์ตเมนต์','ทนายความ',
                'LANGUAGE SCHOOL','คลินิก','TAILOR','แลกเงิน','ร้านอาหาร','GUEST HOUSE','ตัดสูท','นวดแผนไทย','ห้องพัก','MUAY THAI','กาแฟ','ร้านแว่นตา']
  },
  // 시작 자리: 나나~아속 사이 수쿰윗 로드. 시험용 주소 ?at=경도,위도
  start:{lon:100.5582,lat:13.7387,street:'Sukhumvit Road'},
  titleCam:[100.5600,13.7372],
  landmarks:[   // 미니맵·안내 이름은 영어(2026-12-04 사용자: 간판만 태국 글자). 고층·가옥은 실제 자리, 이름은 가상
    {n:'ASOK STATION',lon:100.5604,lat:13.7369,big:1},
    {n:'NANA STATION',lon:100.5549,lat:13.7405,big:1},
    {n:'ASOK JUNCTION',lon:100.5614,lat:13.7362,big:1,noMap:1},
    {n:'ASOK SKY TOWER',shape:'crown',lon:100.56087,lat:13.73907},
    {n:'CORNER TOWER',shape:'led',lon:100.56206,lat:13.73636},
    {n:'TWIN HILLS',shape:'twin',lon:100.56198,lat:13.73744},
    {n:'TEAK HOUSE',shape:'teak',lon:100.56127,lat:13.73924,big:1}
  ]};
