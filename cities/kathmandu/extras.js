/* 카트만두 전용 코드. 엔진 index.html이 city.js·map.js·terrain.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js·docs/engine.md 참고
   승인 시안 docs/mockups/kathmandu.html 6장(2026-12-04 사용자 "전부 다 하기")
   - 사원: OSM 사원 자리(TEMPLES, tools/kathmandu/filter_osm.py가 채움)에 층층 지붕 탑·작은 사당·스투파. 지도에는 0.6m 받침으로 남아 차·걷기 충돌은 엔진이 한다
   - 하늘: 분지 둘레 언덕 + 그 뒤 눈 덮인 히말라야(terrain.js hz.el·hz.far, tools/kathmandu/himal.py), 서쪽 언덕 위 스와얌부 스투파
   - 길: 전봇대와 엉킨 전깃줄, 골목 위 기도 깃발 줄, 바산타푸르 비둘기, 젖은 길 반사(비), 행인 우산(비)
   - 교통: 오토바이 무리, 초록 전기 삼륜(템포), 소형 버스, 자전거 릭샤, 흰 택시. 통행은 오른쪽(엔진 그대로)
   - 티하르(빛의 축제, 해마다 날짜가 다름): TIHAR 기간에만 건물 줄 전구·문 앞 등잔. 시험 ?tihar=1/0 */
window.CITY_X=(()=>{
const CX={};
const TEMPLES=/*TEMPLES*/[{"k":"p","t":2,"p":[[85.31018,27.706737],[85.310146,27.70664],[85.310255,27.70661],[85.310289,27.706708]],"n":"Janma Dyo"},{"k":"p","t":2,"p":[[85.306199,27.704418],[85.306317,27.704377],[85.306364,27.704484],[85.306246,27.704525]],"n":"Narayan Mandir"},{"k":"p","t":3,"p":[[85.31524,27.707887],[85.315421,27.707883],[85.315416,27.707719],[85.315234,27.707723]],"n":"Bal Gopaleshwar (Yamaleshwar) Mahadev"},{"k":"c","t":1,"p":[[85.307312,27.698849],[85.307354,27.698838],[85.307339,27.698796],[85.307297,27.698808]],"n":"त :  बाहाल"},{"k":"p","t":2,"p":[[85.31189,27.702098],[85.311989,27.702095],[85.311986,27.701989],[85.311887,27.701992]],"n":"Sankata Temple"},{"k":"p","t":2,"p":[[85.309366,27.705944],[85.309433,27.706084],[85.309488,27.706063],[85.309422,27.705923]],"n":"Akash Bhairab Temple"},{"k":"p","t":2,"p":[[85.307369,27.704825],[85.307346,27.704734],[85.307245,27.704754],[85.307268,27.704845]],"n":"Gopinath Temple"},{"k":"p","t":2,"p":[[85.307279,27.70457],[85.307307,27.704698],[85.307161,27.704723],[85.307133,27.704595]],"n":"Jagan Nath Temple"},{"k":"p","t":2,"p":[[85.307466,27.704922],[85.307358,27.704946],[85.307386,27.705041],[85.307493,27.705016]],"n":"Kageshwor Temple"},{"k":"p","t":3,"p":[[85.305694,27.704049],[85.305907,27.704011],[85.305863,27.703818],[85.30565,27.703857]],"n":"Kasthamandap"},{"k":"p","t":3,"p":[[85.306315,27.704331],[85.306249,27.704139],[85.306032,27.704197],[85.306099,27.704388]],"n":"Maju Dega Mandir"},{"k":"p","t":2,"p":[[85.306549,27.704343],[85.306398,27.70439],[85.306435,27.704483],[85.306586,27.704436]],"n":"Shiva Parvati Temple"},{"k":"p","t":1,"p":[[85.307115,27.704694],[85.307127,27.704744],[85.30707,27.704755],[85.307058,27.704705]],"n":"Kal Bhairab Temple"},{"k":"p","t":1,"p":[[85.305578,27.70387],[85.305631,27.703854],[85.305609,27.703799],[85.305557,27.703814]],"n":"Shiva Temple"},{"k":"p","t":1,"p":[[85.305756,27.704128],[85.305674,27.704139],[85.305661,27.704067],[85.305743,27.704055]],"n":"Shiva Temple"},{"k":"p","t":1,"p":[[85.308534,27.704397],[85.308519,27.704386],[85.308499,27.704383],[85.308481,27.704391],[85.30847,27.704406],[85.30847,27.704423],[85.308481,27.704438],[85.308499,27.704445],[85.308519,27.704443],[85.308534,27.704431],[85.308539,27.704414]],"n":"Panch Mukti Hanuman Temple"},{"k":"p","t":2,"p":[[85.308319,27.705181],[85.308472,27.705149],[85.308451,27.705069],[85.308298,27.7051]],"n":"Tarani Devi Temple"},{"k":"p","t":2,"p":[[85.317891,27.705117],[85.317917,27.705204],[85.318016,27.705181],[85.31799,27.705094]],"n":"Dharma Chakra Vihar"},{"k":"p","t":2,"p":[[85.312392,27.715512],[85.312421,27.715647],[85.312587,27.715618],[85.31257,27.71554],[85.312557,27.715484]],"n":"Bhagwan bahal"},{"k":"p","t":2,"p":[[85.302427,27.706442],[85.302435,27.706441],[85.3025,27.706433],[85.302547,27.706428],[85.302538,27.706367],[85.302418,27.706381]],"n":""},{"k":"s","t":2,"p":[[85.302903,27.706596],[85.302877,27.706472],[85.303025,27.706447],[85.30305,27.706572]],"n":""},{"k":"p","t":1,"p":[[85.301425,27.710924],[85.301476,27.71094],[85.301482,27.710834],[85.301467,27.710824]],"n":"ganesh mandir"},{"k":"p","t":2,"p":[[85.309981,27.709185],[85.310041,27.70918],[85.310029,27.709068],[85.309968,27.709073]],"n":""},{"k":"p","t":2,"p":[[85.306473,27.706677],[85.306446,27.706599],[85.306534,27.706574],[85.306562,27.706653]],"n":""},{"k":"p","t":1,"p":[[85.320393,27.7036],[85.320404,27.703678],[85.320451,27.703673],[85.320441,27.703595]],"n":"Buddha Bihar"},{"k":"p","t":1,"p":[[85.30183,27.700232],[85.301765,27.700255],[85.301789,27.700306],[85.301854,27.700283]],"n":"Nil Barahi Temple"},{"k":"p","t":1,"p":[[85.323419,27.708014],[85.323468,27.707992],[85.323432,27.707928],[85.323383,27.707949]],"n":"Ram Sita Temple"},{"k":"s","t":2,"p":[[85.312263,27.705845],[85.312247,27.705836],[85.312235,27.705823],[85.312229,27.705807],[85.312228,27.705791],[85.312233,27.705775],[85.312244,27.70576],[85.312261,27.70575],[85.31228,27.705745],[85.312301,27.705746],[85.312319,27.705754],[85.312334,27.705766],[85.312343,27.705782],[85.312345,27.7058],[85.312341,27.705817],[85.312331,27.705831],[85.312316,27.705842],[85.312299,27.705848],[85.31228,27.705849]],"n":"Madha Boudha Stupa"},{"k":"c","t":1,"p":[[85.312365,27.715249],[85.312432,27.715235],[85.312426,27.715214],[85.312359,27.715228]],"n":"Kuber Deuta"},{"k":"p","t":1,"p":[[85.311713,27.715197],[85.311651,27.715206],[85.311636,27.715121],[85.311697,27.715113]],"n":"Ganesh Mandir"},{"k":"p","t":1,"p":[[85.312446,27.714946],[85.312479,27.71494],[85.312475,27.714921],[85.312504,27.714917],[85.312493,27.714864],[85.312431,27.714874]],"n":"Bhimsen Pati"},{"k":"c","t":1,"p":[[85.312734,27.716256],[85.312771,27.716254],[85.312769,27.716218],[85.312732,27.71622]],"n":"Manamaiju"},{"k":"p","t":1,"p":[[85.312816,27.71556],[85.312804,27.71551],[85.312922,27.715489],[85.312933,27.715539]],"n":"Saraswati Mandir"},{"k":"p","t":1,"p":[[85.309398,27.703769],[85.309448,27.70376],[85.309438,27.703719],[85.309388,27.703728]],"n":""},{"k":"s","t":2,"p":[[85.312882,27.70224],[85.313003,27.702235],[85.312997,27.702125],[85.312876,27.70213]],"n":"Buddha Stupa"},{"k":"p","t":1,"p":[[85.319051,27.707808],[85.319038,27.70775],[85.319119,27.707736],[85.319132,27.707793]],"n":"Kamaladi Ganesh"},{"k":"p","t":1,"p":[[85.304418,27.700058],[85.304396,27.700017],[85.304346,27.700038],[85.304368,27.70008]],"n":"Shiva Temple"},{"k":"c","t":1,"p":[[85.30634,27.70416],[85.306342,27.704167],[85.30636,27.704162],[85.30636,27.704162],[85.306358,27.704155],[85.306358,27.704155]],"n":""},{"k":"c","t":1,"p":[[85.306336,27.704153],[85.306336,27.704154],[85.306334,27.704154],[85.306334,27.704155],[85.306332,27.704155],[85.306333,27.704158],[85.306332,27.704158],[85.306333,27.704159],[85.306332,27.704159],[85.306332,27.70416],[85.306333,27.704161],[85.306332,27.704161],[85.306335,27.704169],[85.306335,27.704169],[85.306336,27.704171],[85.306337,27.704171],[85.306337,27.704172],[85.306338,27.704172],[85.306338,27.704174],[85.306341,27.704174],[85.306341,27.704174],[85.306343,27.704174],[85.306343,27.704174],[85.306345,27.704174],[85.306345,27.704174],[85.306355,27.704172],[85.306354,27.704171],[85.306356,27.704171],[85.306356,27.70417],[85.306358,27.70417],[85.306358,27.704169],[85.30636,27.704168],[85.306359,27.704166],[85.30636,27.704166],[85.306359,27.704164],[85.30636,27.704164],[85.306359,27.704163],[85.30636,27.704162],[85.30636,27.704162],[85.30636,27.704162],[85.306342,27.704167],[85.30634,27.70416],[85.306358,27.704155],[85.306358,27.704155],[85.306357,27.704155],[85.306356,27.704153],[85.306356,27.704153],[85.306355,27.704152],[85.306354,27.704152],[85.306354,27.70415],[85.306351,27.70415],[85.306351,27.70415],[85.306349,27.70415],[85.306349,27.70415],[85.306347,27.70415],[85.306347,27.704149],[85.306337,27.704152],[85.306338,27.704153]],"n":""},{"k":"p","t":1,"p":[[85.319178,27.707854],[85.319251,27.707847],[85.31924,27.707765],[85.319168,27.707773]],"n":""},{"k":"p","t":1,"p":[[85.318753,27.713708],[85.318855,27.71369],[85.318848,27.713655],[85.318746,27.713672]],"n":""},{"k":"c","t":1,"p":[[85.303606,27.698692],[85.303608,27.698664],[85.303648,27.698669],[85.303645,27.698701],[85.303605,27.698703]],"n":"nasa dya"},{"k":"c","t":1,"p":[[85.302507,27.70572],[85.302539,27.705741],[85.302531,27.70575],[85.302499,27.705729]],"n":"ganesh tample"},{"k":"p","t":1,"p":[[85.302479,27.705829],[85.302433,27.705828],[85.302432,27.705922],[85.302467,27.705923],[85.302468,27.705864],[85.302479,27.705864]],"n":""},{"k":"p","t":1,"p":[[85.310043,27.706616],[85.310064,27.706672],[85.310128,27.706653],[85.310106,27.706597]],"n":"seto machendra bahal"},{"k":"c","t":1,"p":[[85.308013,27.705287],[85.308051,27.705278],[85.308039,27.70524],[85.308001,27.705249]],"n":""},{"k":"c","t":1,"p":[[85.308064,27.705317],[85.308102,27.705308],[85.308095,27.705273],[85.308054,27.705283]],"n":"Ganesh Mandir"},{"k":"p","t":1,"p":[[85.308164,27.705669],[85.308212,27.705661],[85.3082,27.705611],[85.308153,27.705619]],"n":""},{"k":"c","t":1,"p":[[85.308666,27.705719],[85.30865,27.705678],[85.308682,27.705668],[85.308699,27.705709]],"n":""},{"k":"p","t":1,"p":[[85.302348,27.70078],[85.302351,27.700736],[85.302398,27.700739],[85.302394,27.700783]],"n":"Tankeshwar Mahadev Temple"},{"k":"p","t":1,"p":[[85.300083,27.704479],[85.300128,27.704484],[85.300136,27.704425],[85.300091,27.704421]],"n":""},{"k":"p","t":2,"p":[[85.309809,27.709585],[85.309827,27.709553],[85.309823,27.709517],[85.309797,27.709489],[85.309759,27.709478],[85.30972,27.709487],[85.309692,27.709513],[85.309685,27.709548],[85.3097,27.709581],[85.309733,27.709602],[85.309774,27.709603]],"n":""},{"k":"s","t":1,"p":[[85.313868,27.716783],[85.313896,27.716783],[85.313896,27.716759],[85.313868,27.716759]],"n":"chorten"},{"k":"p","t":2,"p":[[85.304879,27.700579],[85.305041,27.70051],[85.304967,27.700373],[85.304805,27.700442],[85.304842,27.700511],[85.304845,27.700517]],"n":"Jaisi Deval Temple"},{"k":"c","t":1,"p":[[85.304184,27.69883],[85.304218,27.698839],[85.304227,27.698807],[85.304193,27.698799]],"n":"Wonde Narayan Temple"},{"k":"c","t":1,"p":[[85.307694,27.705299],[85.307732,27.705293],[85.307726,27.705262],[85.307688,27.705268]],"n":""},{"k":"p","t":1,"p":[[85.307653,27.705367],[85.307646,27.705286],[85.307604,27.705289],[85.307612,27.70537]],"n":""},{"k":"p","t":1,"p":[[85.322082,27.718588],[85.322177,27.718559],[85.322156,27.718507],[85.322061,27.718537]],"n":""},{"k":"p","t":1,"p":[[85.319179,27.71386],[85.319159,27.713859],[85.31914,27.713866],[85.319127,27.713879],[85.319122,27.713896],[85.319125,27.713913],[85.319137,27.713928],[85.319154,27.713936],[85.319174,27.713937],[85.319192,27.71393],[85.319206,27.713917],[85.319211,27.7139],[85.319208,27.713883],[85.319196,27.713869]],"n":""},{"k":"p","t":2,"p":[[85.309771,27.706845],[85.309791,27.706951],[85.309851,27.706943],[85.309831,27.706836]],"n":""},{"k":"c","t":1,"p":[[85.30636,27.704162],[85.30636,27.704162],[85.30636,27.704162],[85.306359,27.704163],[85.30636,27.704164],[85.306359,27.704164],[85.30636,27.704166],[85.306359,27.704166],[85.30636,27.704168],[85.306358,27.704169],[85.306358,27.70417],[85.306356,27.70417],[85.306356,27.704171],[85.306354,27.704171],[85.306355,27.704172],[85.306345,27.704174],[85.306345,27.704174],[85.306343,27.704174],[85.306343,27.704174],[85.306341,27.704174],[85.306341,27.704174],[85.306338,27.704174],[85.306338,27.704172],[85.306337,27.704172],[85.306337,27.704171],[85.306336,27.704171],[85.306335,27.704169],[85.306335,27.704169],[85.306332,27.704161],[85.306333,27.704161],[85.306332,27.70416],[85.306332,27.704159],[85.306333,27.704159],[85.306332,27.704158],[85.306333,27.704158],[85.306332,27.704155],[85.306334,27.704155],[85.306334,27.704154],[85.306336,27.704154],[85.306336,27.704153],[85.306338,27.704153],[85.306337,27.704152],[85.306347,27.704149],[85.306347,27.70415],[85.306349,27.70415],[85.306349,27.70415],[85.306351,27.70415],[85.306351,27.70415],[85.306354,27.70415],[85.306354,27.704152],[85.306355,27.704152],[85.306356,27.704153],[85.306356,27.704153],[85.306357,27.704155],[85.306358,27.704155],[85.306358,27.704155],[85.306358,27.704155]],"n":""},{"k":"c","t":1,"p":[[85.312828,27.702104],[85.312828,27.702063],[85.31286,27.702061],[85.312862,27.702103]],"n":"Ganesh Temple Sundhara"},{"k":"c","t":1,"p":[[85.309772,27.706219],[85.309815,27.706208],[85.309827,27.706246],[85.309783,27.706256]],"n":""},{"k":"p","t":2,"p":[[85.306197,27.703914],[85.306318,27.703893],[85.306327,27.703892],[85.306352,27.704002],[85.306222,27.704025],[85.30622,27.704016]],"n":"Trailokya Mohan Mandir"},{"k":"p","t":3,"p":[[85.307774,27.705148],[85.308244,27.705055],[85.308144,27.704657],[85.307671,27.704749]],"n":"Taleju Temple"},{"k":"c","t":1,"p":[[85.306652,27.706722],[85.306678,27.706715],[85.30667,27.706692],[85.306644,27.706699]],"n":""},{"k":"p","t":1,"p":[[85.305847,27.713473],[85.30591,27.713469],[85.305907,27.71341],[85.305844,27.713414]],"n":""},{"k":"s","t":1,"c":[85.309961,27.709007],"r":4.8,"n":"Kathesimbhu"}]/*END*/;
// 티하르 기간(현지 날짜, 앞뒤 하루 여유). 해마다 음력으로 바뀌므로 새 해 날짜를 여기에 더한다
const TIHAR=[['2026-11-06','2026-11-12'],['2027-10-26','2027-11-01'],['2028-10-14','2028-10-20']];
const tiharOn=()=>{const q=new URLSearchParams(location.search).get('tihar');if(q!=null)return q==='1';
  try{const d=new Date().toLocaleDateString('en-CA',{timeZone:'Asia/Kathmandu'});return TIHAR.some(([a,b])=>d>=a&&d<=b)}catch(e){return false}};
const TIHAR_ON=tiharOn();
let ENVX=null,lastNight=null;
const merge=(THREE,list)=>{const P=[],N=[],U=[];for(let g of list){if(g.index)g=g.toNonIndexed();P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);U.push(...g.attributes.uv.array)}
  const m=new THREE.BufferGeometry();m.setAttribute('position',new THREE.Float32BufferAttribute(P,3));m.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));m.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));m.computeBoundingSphere();return m};
const put=(arr,geo,x,y,z,ry,sx,sy,sz)=>{const g=geo.clone();if(sx)g.scale(sx,sy,sz);if(ry)g.rotateY(ry);g.translate(x,y,z);arr.push(g)};
// 윤곽의 가운데·긴 쪽 방향·폭(방콕과 같음)
const foot=P=>{let x=0,z=0;for(const p of P){x+=p[0];z+=p[1]}x/=P.length;z/=P.length;let best=0,ang=0;
  for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L>best){best=L;ang=Math.atan2(b[1]-a[1],b[0]-a[0])}}
  const c=Math.cos(ang),sn=Math.sin(ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const p of P){const u=(p[0]-x)*c+(p[1]-z)*sn,v=-(p[0]-x)*sn+(p[1]-z)*c;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  return {x:x+c*(u0+u1)/2-sn*(v0+v1)/2,z:z+sn*(u0+u1)/2+c*(v0+v1)/2,w:u1-u0,d:v1-v0,ang}};

// ---------- 사원(시안 ①④) ----------
let lampM=null,TPL=[];
const buildTemples=X=>{const THREE=X.THREE,R=X.R||Math.random;
  const G={brick:[],step:[],wood:[],dark:[],roof:[],groof:[],gold:[],white:[],stone:[],lamp:[],eye:[]};
  const box=new THREE.BoxGeometry(1,1,1),sq=new THREE.CylinderGeometry(Math.SQRT1_2,Math.SQRT1_2,1,4,1).rotateY(Math.PI/4),   // 한 변 1인 정사각 기둥
    pyr=(top,bot,h)=>new THREE.CylinderGeometry(top*Math.SQRT1_2,bot*Math.SQRT1_2,h,4,1).rotateY(Math.PI/4),   // 아래 한 변 bot, 위 한 변 top
    cone=new THREE.ConeGeometry(.5,1,6),ball=new THREE.SphereGeometry(.5,8,6),lampG=new THREE.BoxGeometry(.12,.1,.12),
    dome=new THREE.SphereGeometry(1,20,10,0,Math.PI*2,0,Math.PI/2);
  for(const T of TEMPLES){
    let x,z,w,d,ang=0;
    if(T.c){[x,z]=X.LL(T.c[0],T.c[1]);w=d=T.r*2}else{const f=foot(T.p.map(q=>X.LL(q[0],q[1])));x=f.x;z=f.z;w=f.w;d=f.d;ang=f.ang}
    const ry=-ang,big=Math.min(w,d);if(big<1.2)continue;
    TPL.push([x,z,T.k,T.t]);
    if(T.k==='s'){   // 스투파: 흰 받침 3단, 흰 반구, 금색 네모 칸(눈), 13겹 금색 탑, 우산
      const r=big/2*(T.c?1:.92);let y=0;
      for(let i=0;i<3;i++){const s=r*2.1*(1-i*.1),h=r*.09;put(G.white,box,x,y+h/2,z,ry,s,h,s);y+=h}
      put(G.white,dome,x,y,z,0,r*.92,r*.78,r*.92);y+=r*.74;
      const hm=r*.42;put(G.gold,box,x,y+hm/2,z,ry,hm,hm,hm);put(G.eye,box,x,y+hm*.55,z,ry,hm*1.02,hm*.32,hm*1.02);y+=hm;
      for(let i=0;i<13;i++){const s=r*(.34-i*.018),h=r*.065;put(i%2?G.gold:G.groof,pyr(s*.96,s,h),x,y+h/2,z,ry);y+=h}
      put(G.gold,pyr(r*.05,r*.42,r*.16),x,y+r*.08,z,ry);y+=r*.16;put(G.gold,cone,x,y+r*.15,z,0,r*.06,r*.3,r*.06);
      T._top=[x,y,z,r];
      // 버터 등불: 받침 둘레
      const n=Math.round(r*7);for(let i=0;i<n;i++){const a=i/n*6.283;put(G.lamp,lampG,x+Math.cos(a)*(r*1.12),r*.28,z+Math.sin(a)*(r*1.12))}
      if(T.c){CX.solids=CX.solids||[];CX.solids.push([x,z,r*1.05])}
      continue}
    if(T.k==='c'){   // 작은 사당: 낮은 받침, 벽돌 몸통, 가늘어지는 돌 탑(시카라)
      const s=big*.95;put(G.step,box,x,.3,z,ry,s,.6,s);put(G.brick,box,x,.6+s*.4,z,ry,s*.7,s*.8,s*.7);
      put(G.stone,pyr(s*.08,s*.72,s*1.4),x,.6+s*.8+s*.7,z,ry);put(G.gold,cone,x,.6+s*2.2+.25,z,0,.22,.5,.22);
      put(G.lamp,lampG,x+Math.sin(ry)*s*.38,.75,z+Math.cos(ry)*s*.38);continue}
    // 층층 지붕 탑(파고다): 계단 받침, 층마다 나무 몸통과 넓게 튀어나온 지붕, 금색 끝 장식
    const steps=T.t===3?(w*d>380?7:5):T.t===2?3:1,sh=.55;let y=0,pw=w,pd=d;
    for(let i=0;i<steps;i++){put(i%2?G.step:G.brick,box,x,y+sh/2,z,ry,pw,sh,pd);y+=sh;pw*=.9-(steps>4?.02:0);pd*=.9-(steps>4?.02:0)}
    let b=Math.min(pw,pd)*.62;const gold=/Taleju/.test(T.n)||R()<.12;
    for(let k=0;k<T.t;k++){
      const bh=k?Math.max(1.5,b*.36):Math.max(2.6,b*.62);
      put(G.wood,box,x,y+bh/2,z,ry,b,bh,b);
      // 문(네 면): 어두운 나무
      for(let q=0;q<4;q++){const a=ry+q*Math.PI/2,o=b/2+.03;put(G.dark,box,x+Math.sin(a)*o,y+bh*.42,z+Math.cos(a)*o,a,b*.34,bh*.7,.06)}
      put(G.dark,box,x,y+bh-.12,z,ry,b+.12,.24,b+.12);   // 처마 밑 띠
      y+=bh;const ov=Math.max(1,b*.4),nb=b*.7,rh=Math.max(1.1,b*.46);
      put(gold?G.groof:G.roof,pyr(nb*.78,b+ov*2,rh),x,y+rh/2,z,ry);
      put(G.gold,pyr(b+ov*2+.02,b+ov*2+.12,.14),x,y+.07,z,ry);   // 지붕 끝 금색 테두리
      y+=rh*.7;b=nb}
    const fh=Math.max(1.1,b*.9);put(G.gold,cone,x,y+fh/2,z,0,b*.26,fh,b*.26);put(G.gold,ball,x,y+fh*.35,z,0,b*.3,b*.3,b*.3);
    put(G.lamp,lampG,x+Math.sin(ry)*(w/2+.2),.25,z+Math.cos(ry)*(w/2+.2))}
  const L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  // 스투파 눈: 금색 바탕에 파란 눈썹·눈(네 면)
  const [ec,ex]=X.cnv(128,64);ex.fillStyle='#d9a830';ex.fillRect(0,0,128,64);ex.strokeStyle='#1d2a6a';ex.lineWidth=6;ex.fillStyle='#1d2a6a';
  for(const cx of [36,92]){ex.beginPath();ex.arc(cx,30,18,Math.PI*1.15,Math.PI*1.85);ex.stroke();ex.beginPath();ex.ellipse(cx,40,13,6,0,0,7);ex.fill()}
  ex.beginPath();ex.moveTo(64,40);ex.quadraticCurveTo(58,52,66,56);ex.stroke();
  const eyeM=new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(ec),emissive:0x2a1a00});
  const mats={brick:L(0x9a4630,0x1a0a06),step:L(0x7a3a28,0x140806),wood:L(0x5a3220,0x0e0604),dark:L(0x2a160c),roof:L(0x3a2c26,0x0a0806),groof:L(0xc89a34,0x2a1a04),
    gold:L(0xe0b040,0x3a2a08),white:L(0xf2eee4,0x2a2824),stone:L(0xb8ab98,0x1a1814),eye:eyeM};
  lampM=new THREE.MeshBasicMaterial({color:0xffc860});mats.lamp=lampM;
  for(const k in G)if(G[k].length){const m=new THREE.Mesh(merge(THREE,G[k]),mats[k]);X.scene.add(m)}
  window.__temples=TPL.length};

// 스투파 기도 깃발: 탑 끝에서 땅 둘레로 8줄(시안 ④)
const FLAGC=[0x2a6fd6,0xf4f4f0,0xd8302a,0x2a9a4a,0xf2c230];
const flagLine=(F,W,A,B,y0,y1,dip,step,sz)=>{const L=Math.hypot(B[0]-A[0],B[1]-A[1]),n=Math.max(2,Math.round(L/step));let prev=null;
  for(let i=0;i<=n;i++){const t=i/n,x=A[0]+(B[0]-A[0])*t,z=A[1]+(B[1]-A[1])*t,y=y0+(y1-y0)*t-dip*4*t*(1-t);if(prev)W.push(prev[0],prev[1],prev[2],x,y,z);prev=[x,y,z];
    if(i&&i<n)F[i%5].push([x,y,z,Math.atan2(B[1]-A[1],B[0]-A[0]),sz])}};
const buildFlags=X=>{const THREE=X.THREE,R=X.R||Math.random,M=window.CITY_MAP,F=[[],[],[],[],[]],W=[];
  for(const T of TEMPLES)if(T._top){const [x,y,z,r]=T._top;for(let i=0;i<8;i++){const a=i/8*6.283+.2,D=r*2.6+4;flagLine(F,W,[x,z],[x+Math.cos(a)*D,z+Math.sin(a)*D],y-r*.2,1.6,r*.25,.7,.35)}}
  // 골목 위 깃발 줄: 타멜·아산 둘레 좁은 길에서 25m마다 45%
  if(M){const N=M.nodes,cz=[X.LL(85.3105,27.7140),X.LL(85.3095,27.7075)];
    for(const e of M.edges){const w=e[2]/10;if(w>9)continue;const q=[[N[2*e[0]]/10,N[2*e[0]+1]/10]];for(let i=7;i+1<e.length;i+=2)q.push([e[i]/10,e[i+1]/10]);q.push([N[2*e[1]]/10,N[2*e[1]+1]/10]);
      if(!cz.some(c=>Math.hypot(q[0][0]-c[0],q[0][1]-c[1])<380))continue;let acc=R()*25;
      for(let i=1;i<q.length;i++){const a=q[i-1],b=q[i],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L<.1)continue;const dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L;
        for(let s=acc;s<L;s+=25){if(R()<.45){const px=a[0]+dx*s,pz=a[1]+dz*s,o=w/2+1.2,sk=(R()-.5)*6;
          flagLine(F,W,[px-dz*o-dx*sk,pz+dx*o-dz*sk],[px+dz*o+dx*sk,pz-dx*o+dz*sk],7+R()*2,7+R()*2,.8+R(),.75,.32)}}
        acc=((acc-L)%25+25)%25}}}
  const qg=new THREE.PlaneGeometry(1,1.15);
  F.forEach((arr,i)=>{if(!arr.length)return;const m=new THREE.InstancedMesh(qg,new THREE.MeshLambertMaterial({color:FLAGC[i],emissive:new THREE.Color(FLAGC[i]).multiplyScalar(.2),side:THREE.DoubleSide}),arr.length);
    const o=new THREE.Object3D();arr.forEach((f,k)=>{o.position.set(f[0],f[1]-f[4]*.6,f[2]);o.rotation.set(0,-f[3],0);o.scale.set(f[4],f[4],f[4]);o.updateMatrix();m.setMatrixAt(k,o.matrix)});X.scene.add(m)});
  if(W.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(W,3));X.scene.add(new THREE.LineSegments(g,new THREE.LineBasicMaterial({color:0xd8d4c8})))}
  window.__flags=F.reduce((a,b)=>a+b.length,0)};

// ---------- 전봇대와 엉킨 전깃줄(시안 ②③⑤): 모든 길 한쪽에 38m마다 기둥, 기둥 사이 3~5가닥, 가끔 길 건너는 줄 ----------
const buildWires=X=>{const THREE=X.THREE,R=X.R||Math.random,M=window.CITY_MAP;if(!M)return;const N=M.nodes;let nP=0;
  // 240m 구역별로 나눠 담는다(2026-12-05 성능): 예전엔 도시 전체 전봇대·전깃줄이 한 덩어리라 어디서든 전부(삼각형 약 8만) 그려졌다. 이제 먼 구역은 엔진 addFar가 숨긴다
  const CELL=new Map(),cell=(x,z)=>{const k=Math.floor(x/240)+','+Math.floor(z/240);let c=CELL.get(k);if(!c)CELL.set(k,c={P:[],T:[],W:[]});return c};let W=null;
  const poleG=new THREE.CylinderGeometry(.13,.17,9,6),trG=new THREE.CylinderGeometry(.45,.45,.9,8);
  const sag=(a,b,y0,y1,dip)=>{let prev=null;for(let i=0;i<=6;i++){const t=i/6,x=a[0]+(b[0]-a[0])*t,y=y0+(y1-y0)*t-dip*4*t*(1-t),z=a[1]+(b[1]-a[1])*t;if(prev)W.push(prev[0],prev[1],prev[2],x,y,z);prev=[x,y,z]}};
  for(const e of M.edges){if(!e[6])continue;const w=e[2]/10,q=[[N[2*e[0]]/10,N[2*e[0]+1]/10]];for(let i=7;i+1<e.length;i+=2)q.push([e[i]/10,e[i+1]/10]);q.push([N[2*e[1]]/10,N[2*e[1]+1]/10]);
    const sd=R()<.5?-1:1,posts=[];let acc=10;
    for(let i=1;i<q.length;i++){const a=q[i-1],b=q[i],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L<.1)continue;const dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L;
      for(let s=acc;s<L;s+=38){const o=w/2+.6,x=a[0]+dx*s-dz*sd*o,z=a[1]+dz*s+dx*sd*o;if(X.inBuilding(x,z,.3))continue;posts.push([x,z,-dz*sd,dx*sd]);const c=cell(x,z);nP++;put(c.P,poleG,x,4.5,z);if(R()<.2)put(c.T,trG,x-dz*sd*.5,6.2,z+dx*sd*.5)}
      acc=((acc-L)%38+38)%38}
    for(let i=1;i<posts.length;i++){W=cell(posts[i][0],posts[i][1]).W;const n=3+Math.floor(R()*3);for(let k=0;k<n;k++)sag(posts[i-1],posts[i],7+R()*1.6,7+R()*1.6,.4+R()*1.1)}
    for(const p of posts)if(R()<.18)sag((W=cell(p[0],p[1]).W,p),[p[0]-p[2]*(w+1.2),p[1]-p[3]*(w+1.2)],7.5,6+R()*2,.6)}
  const L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  const pm=L(0x7a7a74,0x121212),tm=L(0x3a3c3a),wm=new THREE.LineBasicMaterial({color:0x101010}),add=o=>{X.scene.add(o);const g=o.geometry;if(!g.boundingSphere)g.computeBoundingSphere();const c=g.boundingSphere.center;if(X.addFar)X.addFar(o,c.x,c.z,Math.min(g.boundingSphere.radius,200),true)};
  for(const c of CELL.values()){if(c.P.length)add(new THREE.Mesh(merge(THREE,c.P),pm));if(c.T.length)add(new THREE.Mesh(merge(THREE,c.T),tm));
    if(c.W.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(c.W,3));add(new THREE.LineSegments(g,wm))}}
  window.__wires=nP};

// ---------- 바산타푸르 비둘기(시안 ①): 광장 바닥에서 쪼다가 차·사람이 가까우면 날아오른다 ----------
let PIG=null;
const buildPigeons=X=>{const THREE=X.THREE,R=Math.random,[cx,cz]=X.LL(85.3068,27.7042),n=90;
  const g=new THREE.BoxGeometry(.28,.18,.14),m=new THREE.InstancedMesh(g,new THREE.MeshLambertMaterial({color:0x8a8e9a}),n);m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);m.frustumCulled=false;
  const B=[];for(let i=0;i<n;i++){let x,z,k=0;do{x=cx+(R()-.5)*70;z=cz+(R()-.5)*60}while(k++<20&&(X.inBuilding(x,z,.4)||X.roadD(x,z)>-1));B.push({hx:x,hz:z,x,z,y:.1,vy:0,ph:R()*6,fly:0})}
  X.scene.add(m);PIG={m,B,o:new THREE.Object3D(),cx,cz}};
const pigTick=dt=>{if(!PIG||!ENVX)return;const cam=ENVX.camera;if(!cam)return;const px=cam.position.x,pz=cam.position.z;
  if(Math.hypot(px-PIG.cx,pz-PIG.cz)>260)return;const night=ENVX.ENV&&ENVX.ENV.night;
  PIG.B.forEach((b,i)=>{const d=Math.hypot(b.x-px,b.z-pz);if(d<10&&!b.fly)b.fly=4+Math.random()*3;
    if(b.fly>0){b.fly-=dt;b.y=Math.min(9,b.y+dt*6);const a=Math.atan2(b.z-pz,b.x-px);b.x+=Math.cos(a)*dt*4;b.z+=Math.sin(a)*dt*4}
    else{b.y=Math.max(.1,b.y-dt*3);b.x+=(b.hx-b.x)*dt*.3;b.z+=(b.hz-b.z)*dt*.3}
    b.ph+=dt*(b.fly>0?18:3);PIG.o.position.set(b.x,b.y+(b.fly>0?Math.sin(b.ph)*.15:Math.abs(Math.sin(b.ph))*.04),b.z);PIG.o.rotation.set(b.fly>0?0:Math.sin(b.ph)*.4,b.ph*.1,0);
    const s=night&&!b.fly?0:1;PIG.o.scale.set(s,s,s);PIG.o.updateMatrix();PIG.m.setMatrixAt(i,PIG.o.matrix)});
  PIG.m.instanceMatrix.needsUpdate=true};

// ---------- 젖은 길 반사(시안 ⑤, 방콕 방식): 비 오면 진하게, 맑은 밤엔 옅게, 맑은 낮엔 없음 ----------
let wetM=[],wetK=null;
const buildWet=X=>{const THREE=X.THREE,R=X.R||Math.random,M=window.CITY_MAP;if(!M)return;const N=M.nodes,cols=[0xffb020,0x2acfa0,0xff3a2a,0xfff0c0,0xff4fa3];
  const G=cols.map(()=>[]),flat=(arr,x,z,dx,dz,len,w)=>{const g=new THREE.PlaneGeometry(len,w).rotateX(-Math.PI/2),uv=g.attributes.uv;for(let k=0;k<uv.count;k++){const a=uv.getX(k);uv.setXY(k,uv.getY(k),a)}g.rotateY(Math.atan2(-dz,dx));g.translate(x,.09,z);arr.push(g)};
  for(const e of M.edges){if(!e[6])continue;const w=e[2]/10,q=[[N[2*e[0]]/10,N[2*e[0]+1]/10]];for(let i=7;i+1<e.length;i+=2)q.push([e[i]/10,e[i+1]/10]);q.push([N[2*e[1]]/10,N[2*e[1]+1]/10]);
    for(let i=1;i<q.length;i++){const a=q[i-1],b=q[i],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L<2)continue;const dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L;
      for(let s=2;s<L;s+=5+R()*6)for(const sd of [-1,1]){if(R()<.45)continue;const off=sd*(w/2-.8-R()*.8);flat(G[Math.floor(R()*cols.length)],a[0]+dx*s-dz*off,a[1]+dz*s+dx*off,dx,dz,2.5+R()*4,.45+R()*.4)}}}
  const [rc,rx]=X.cnv(64,256),img=rx.createImageData(64,256);
  for(let y=0;y<256;y++){const band=.35+.65*Math.abs(Math.sin(y*.11+Math.sin(y*.037)*3))*(R()<.85?1:.3);
    for(let x=0;x<64;x++){const u=(x-31.5)/32,v=Math.max(0,1-u*u*1.3)**2*band*(1-Math.abs(y-128)/140),q=(y*64+x)*4;img.data[q]=img.data[q+1]=img.data[q+2]=Math.round(255*v);img.data[q+3]=255}}
  rx.putImageData(img,0,0);const rTex=new THREE.CanvasTexture(rc);
  cols.forEach((c,i)=>{if(!G[i].length)return;const m=new THREE.MeshBasicMaterial({color:c,map:rTex,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false});
    const mesh=new THREE.Mesh(merge(THREE,G[i]),m);mesh.renderOrder=1;mesh.visible=false;X.scene.add(mesh);wetM.push(mesh)})};
const wetTick=()=>{const E=ENVX&&ENVX.ENV;if(!E||!wetM.length)return;const rain=E.wx==='rain'||E.wx==='storm',k=(rain?(E.night?.75:.28):E.night?.18:0)+'';
  if(k===wetK)return;wetK=k;const a=+k;for(const m of wetM){m.visible=a>0;m.material.opacity=a}};

// 비 올 때 행인 우산(방콕과 같음, 엔진 XAPI.PED)
let UMB=null,umbTry=0;
const buildUmb=X=>{const THREE=X.THREE,P=X.PED;if(!P||!P.head)return;const n=P.head.instanceMatrix.count;
  const cone=new THREE.ConeGeometry(.6,.3,8,1,true).translate(0,.15,0),pole=new THREE.CylinderGeometry(.015,.015,.55,4).translate(0,-.27,0),g=merge(THREE,[cone,pole]);
  const m=new THREE.InstancedMesh(g,new THREE.MeshLambertMaterial({color:0xffffff,side:THREE.DoubleSide}),n);m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);m.frustumCulled=false;m.visible=false;
  const cols=[0x1d1f24,0x1d1f24,0xd7262e,0x2a6fb0,0xf2c230,0x14945a,0x8a2a2a,0xe8e4d8];
  const use=[];for(let i=0;i<n;i++){use.push(Math.random()<.6);m.setColorAt(i,new THREE.Color(cols[Math.floor(Math.random()*cols.length)]))}
  X.scene.add(m);UMB={m,P,use,n,M:new THREE.Matrix4(),Z:new THREE.Matrix4().makeScale(0,0,0)}};
const umbTick=()=>{if(!UMB){if(umbTry++<300&&ENVX){try{buildUmb(ENVX)}catch(e){}}if(!UMB)return}const E=ENVX.ENV,rain=E&&(E.wx==='rain'||E.wx==='storm');UMB.m.visible=!!rain;if(!rain)return;
  const H=UMB.P.head,a=H.instanceMatrix.array,cnt=H.count;
  for(let i=0;i<UMB.n;i++){const y=a[i*16+13];if(i>=cnt||!UMB.use[i]||y<1){UMB.m.setMatrixAt(i,UMB.Z);continue}
    UMB.M.makeTranslation(a[i*16+12],y+.5,a[i*16+14]);UMB.m.setMatrixAt(i,UMB.M)}
  UMB.m.instanceMatrix.needsUpdate=true};

// ---------- 티하르 줄 전구(시안 ⑥): 건물을 만들 때(칸마다) 벽 위 가장자리·층 줄에 색 점, 문 앞 등잔. 칸 그룹에 넣어 칸과 함께 지워진다 ----------
const TH_PEND=new Map();let thMat=null;
CX.building=(b,X)=>{if(!TIHAR_ON||b.h<4)return false;const P=b.pts,grp=X.CUR||X.scene;if(!TH_PEND.has(grp))TH_PEND.set(grp,{P:[],C:[],X});const T=TH_PEND.get(grp),R=Math.random;
  const cols=[[1,.8,.3],[1,.4,.2],[.3,.9,1],[1,.3,.6],[.6,1,.4]],lv=Math.min(4,Math.floor(b.h/3.2));
  for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L<3)continue;const n=Math.floor(L/.9),nx=(c[1]-a[1])/L*.15,nz=-(c[0]-a[0])/L*.15;
    for(let f=0;f<lv;f++){const y=f===lv-1?b.h-.2:3.1+f*3.2,ci=Math.floor(R()*5);for(let k=0;k<n;k++){const t=(k+.5)/n,cc=cols[(ci+k)%5];T.P.push(a[0]+(c[0]-a[0])*t+nx,y-Math.abs(Math.sin(k*.7))*.25,a[1]+(c[1]-a[1])*t+nz);T.C.push(cc[0],cc[1],cc[2])}}
    if(R()<.5){const t=.5;T.P.push(a[0]+(c[0]-a[0])*t+nx*3,.3,a[1]+(c[1]-a[1])*t+nz*3);T.C.push(1,.75,.3)}}
  return false};
const tiharTick=()=>{if(!TH_PEND.size)return;const THREE=ENVX&&ENVX.THREE;if(!THREE)return;
  if(!thMat)thMat=new THREE.PointsMaterial({size:3.5,vertexColors:true,sizeAttenuation:false});
  for(const [grp,T] of TH_PEND){if(!T.P.length)continue;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(T.P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(T.C,3));
    const pts=new THREE.Points(g,thMat);thMat.userData.shared=true;grp.add(pts)}
  TH_PEND.clear()};

// ---------- 하늘: 분지 둘레 언덕 + 눈 덮인 히말라야 + 서쪽 언덕 위 스와얌부(시안 ②) ----------
const ss=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t)};
const HZK=(()=>{const H=window.CITY_TERRAIN&&window.CITY_TERRAIN.hz;if(!H)return null;const st=H.step||.5,n=H.el.length;
  const at=(arr,az)=>{const f=((az%360)+360)%360/st,i=Math.floor(f)%n,j=(i+1)%n,u=f-Math.floor(f);return (arr[i]*(1-u)+arr[j]*u)/20};
  const rim=[],far=[];for(let px=0;px<=1024;px+=2){const az=((768-px)/1024*360+720)%360;rim.push([px,at(H.el,az)*2.84]);
    // 히말라야: 둘레 언덕 위로 보이게 북쪽(서북서~동북동)만 키운다(실제로는 언덕에 반쯤 가림, 시안 ②처럼 보이게)
    const bb=az>180?az-360:az,wgt=ss(-75,-40,bb)*(1-ss(55,85,bb)),f=at(H.far,az);const pk=1.1*Math.abs(Math.sin(px*.19))**3+.6*Math.abs(Math.sin(px*.53+1))**4;   // 30m 자료가 뭉갠 뾰족한 봉우리를 보탠다
    far.push([px,wgt>0?((f*2.1+3.8+pk*1.3)*wgt+at(H.el,az)*(1-wgt)*.9)*2.84:0,wgt])}
  return {rim,far}})();
CX.skyPaint=(x,k)=>{if(!HZK)return;const C=window.THREE?new THREE.Color():null,mix=(a,b,t)=>C?'#'+C.set(a).lerp(new THREE.Color(b),t).getHexString():a;
  const day=k.day??.5,haze=mix(k.s[4],k.s[5],.5),farC=mix('#5d6a8a',haze,.2+(1-day)*.3),snow=mix(k.s[3],'#ffffff',.8+day*.2),rimC=mix(k.s[5],'#0a0c0a',.5-day*.15);
  // 히말라야 뒤 지평선 하늘을 파랗게: 흰 눈이 밝은 하늘에 묻히지 않게(낮일수록 진하게, 시안 kathmandu_sky_blue, 2026-12-05 사용자 승인)
  {const bA=Math.max(0,Math.min(1,(day-.15)/.5));if(bA>.01){const gb=x.createLinearGradient(0,150,0,256);gb.addColorStop(0,'rgba(120,160,215,0)');gb.addColorStop(.55,`rgba(120,160,215,${.55*bA})`);gb.addColorStop(1,`rgba(130,165,215,${.7*bA})`);x.fillStyle=gb;x.fillRect(0,150,1024,106)}}
  x.fillStyle=farC;x.beginPath();x.moveTo(0,262);for(const [px,e] of HZK.far)x.lineTo(px,256-e);x.lineTo(1024,262);x.closePath();x.fill();
  x.save();x.clip();x.fillStyle=snow;x.globalAlpha=1;
  // 눈: 봉우리 선에서 아래로, 언덕 위로 나온 높이의 절반쯤(부드럽게 들쭉날쭉)
  x.beginPath();x.moveTo(0,256);for(const [px,e] of HZK.far)x.lineTo(px,256-e);
  for(let i=HZK.far.length-1;i>=0;i--){const [px,e,w]=HZK.far[i],r=HZK.rim[i][1],sn=w>.2?Math.max(0,e-r)*(.62+.18*Math.sin(px*.11)+.1*Math.sin(px*.37)):0;x.lineTo(px,256-e+sn)}
  x.closePath();x.fill();
  // 봉우리 오른쪽 옅은 그늘: 흰 눈을 하늘과 구분(시안 kathmandu_himal_fix, 2026-12-05)
  x.globalAlpha=.35;x.fillStyle='#8a9ac0';x.beginPath();x.moveTo(0,256);for(const [px,e] of HZK.far)x.lineTo(px+1.5,256-e+2.5);x.lineTo(1024,256);x.closePath();x.fill();
  x.restore();
  // 둘레 언덕
  x.fillStyle=rimC;x.beginPath();x.moveTo(0,262);for(const [px,e] of HZK.rim)x.lineTo(px,256-e);x.lineTo(1024,262);x.closePath();x.fill();
  // 스와얌부(방위 285도, 약 2km): 언덕 위 흰 반구와 금색 탑, 밤엔 불빛 줄
  const px=768-285/360*1024+1024,i=Math.round(px/2)%HZK.rim.length,ty=256-HZK.rim[i][1];
  x.fillStyle=mix('#f2eee4',k.s[5],.35-day*.2);x.beginPath();x.ellipse(px,ty,5,3.2,0,Math.PI,0);x.fill();x.fillStyle='#d9a830';x.fillRect(px-1,ty-7,2,4.5);
  if(!(day>.3)){x.fillStyle='rgba(255,200,90,.85)';for(let j=-6;j<=6;j++)x.fillRect(px+j*1.6,ty+1.5+Math.abs(j)*.35,1,1)}};

// ---------- 교통(엔진 훅 CX.spawnTraffic): 오토바이 무리 36%, 전기 삼륜 템포 12%, 소형 버스 9%, 자전거 릭샤 4%, 흰 택시 14%, 보통 차 25% ----------
const CAR_COLS=[0xf4f1ea,0xd7d2c8,0x3a3f55,0x8a9099,0x1d1f24,0xb8bec6,0x7a1f2b,0xc8202a];
const SHIRTS=[0x3a3f55,0xf4f1ea,0x2a6fb0,0x14945a,0x8a2a2a,0xc8502a,0x1d1f24,0xe8b838];
let VM=null;
const vMats=T=>{if(VM)return VM;const L=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e||0});
  VM={dark:L(0x1b1c20),seat:L(0x3a2a2a),metal:L(0x8d9096),tire:L(0x111114),skin:L(0xa8724e),glass:L(0x223040),head:new T.MeshBasicMaterial({color:0xfff4c8}),tail:new T.MeshBasicMaterial({color:0xff2a3a}),col:{}};
  VM.c=c=>VM.col[c]||(VM.col[c]=L(c,new T.Color(c).multiplyScalar(.12)));
  VM.wheel=new T.CylinderGeometry(.3,.3,.18,10).rotateZ(Math.PI/2);VM.bwheel=new T.CylinderGeometry(.32,.32,.1,10).rotateZ(Math.PI/2);VM.rwheel=new T.TorusGeometry(.36,.035,4,14).rotateY(Math.PI/2);return VM};
const bx=(T,par,w,h,d,m,x,y,z)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);par.add(o);return o};
function wheels(A,inner,M,geo,front,rear,xs,y){const T=A.THREE,wf=new T.Group(),wr=new T.Group();wf.position.set(0,y,front);wr.position.set(0,y,rear);inner.add(wf,wr);
  for(const x of xs.f){const w=new T.Mesh(geo,M.tire);w.position.x=x;wf.add(w)}for(const x of xs.r){const w=new T.Mesh(geo,M.tire);w.position.x=x;wr.add(w)}return {wf,wr}}
// 오토바이(헬멧, 가끔 뒤에 한 명 더)
function makeBike(A){const T=A.THREE,M=vMats(T),g=new T.Group(),inner=new T.Group();g.add(inner);
  const bc=[0xd7262e,0x1d1f24,0xf4f1ea,0x2a6fb0,0x8a9099][Math.floor(Math.random()*5)];
  bx(T,inner,.28,.42,1.35,M.c(bc),0,.6,0);bx(T,inner,.3,.14,.6,M.seat,0,.88,-.2);bx(T,inner,.62,.05,.05,M.metal,0,1.12,.55);
  bx(T,inner,.14,.1,.05,M.head,0,.85,.72);bx(T,inner,.12,.08,.04,M.tail,0,.72,-.7);
  const rider=(z,sc,helmet)=>{bx(T,inner,.42,.58,.28,M.c(sc),0,1.25,z);bx(T,inner,.36,.18,.5,M.dark,0,.98,z+.1);
    const hd=new T.Mesh(new T.SphereGeometry(helmet?.17:.14,8,6),helmet?M.c([0xf4f1ea,0x1d1f24,0xd7262e,0x2a6fb0,0xf2c230][Math.floor(Math.random()*5)]):M.dark);hd.position.set(0,1.68,z);inner.add(hd)};
  rider(-.12,SHIRTS[Math.floor(Math.random()*SHIRTS.length)],true);if(Math.random()<.35)rider(-.5,SHIRTS[Math.floor(Math.random()*SHIRTS.length)],Math.random()<.5);
  bx(T,inner,.1,.08,.5,M.skin,-.22,1.3,.2);bx(T,inner,.1,.08,.5,M.skin,.22,1.3,.2);
  const w=wheels(A,inner,M,M.bwheel,.62,-.6,{f:[0],r:[0]},.32);A.scene.add(g);return {g,parts:{inner,...w}}}
// 초록 전기 삼륜(템포): 네모난 몸통, 앞바퀴 하나, 흰 띠, 뒤 열린 문
function makeTempo(A){const T=A.THREE,M=vMats(T),g=new T.Group(),inner=new T.Group();g.add(inner);const body=M.c(0x2d9a5a),wht=M.c(0xf2f2ea);
  bx(T,inner,1.45,1.55,3.0,body,0,1.35,-.1);bx(T,inner,1.47,.18,3.02,wht,0,1.3,-.1);bx(T,inner,1.2,.55,.06,M.glass,0,1.75,1.41);
  bx(T,inner,1.5,.12,3.05,M.c(0x1d5a3a),0,2.15,-.1);bx(T,inner,.9,.9,.05,M.dark,0,1.25,-1.62);
  bx(T,inner,.2,.12,.05,M.head,0,1.0,1.41);for(const x of [-.6,.6])bx(T,inner,.14,.2,.04,M.tail,x,.9,-1.62);
  const w=wheels(A,inner,M,M.wheel,1.1,-1.0,{f:[0],r:[-.6,.6]},.3);A.scene.add(g);return {g,parts:{inner,...w}}}
// 소형 버스: 흰 몸통에 색 띠, 창 줄
function makeMicro(A){const T=A.THREE,M=vMats(T),g=new T.Group(),inner=new T.Group();g.add(inner);const band=[0x2a6fd6,0xd8302a,0x14945a,0xf2c230][Math.floor(Math.random()*4)];
  bx(T,inner,1.85,1.7,5.2,M.c(0xeeeee6),0,1.35,0);bx(T,inner,1.87,.25,5.22,M.c(band),0,.85,0);bx(T,inner,1.88,.55,4.4,M.glass,0,1.75,-.3);bx(T,inner,1.6,.6,.06,M.glass,0,1.75,2.61);
  for(const x of [-.7,.7]){bx(T,inner,.22,.14,.05,M.head,x,1.0,2.61);bx(T,inner,.16,.22,.05,M.tail,x,1.0,-2.61)}
  bx(T,inner,1.6,.18,3.0,M.dark,0,2.28,-.3);   // 지붕 짐칸
  const w=wheels(A,inner,M,M.wheel,1.75,-1.75,{f:[-.85,.85],r:[-.85,.85]},.32);A.scene.add(g);return {g,parts:{inner,...w}}}
// 자전거 릭샤: 빨간 접이 덮개, 노란 의자, 앞에 페달 모는 사람
function makeRick(A){const T=A.THREE,M=vMats(T),g=new T.Group(),inner=new T.Group();g.add(inner);
  bx(T,inner,1.1,.12,1.0,M.c(0x8a2a2a),0,.6,-.5);bx(T,inner,1.0,.35,.5,M.c(0xe0b040),0,.85,-.6);bx(T,inner,1.0,.6,.1,M.c(0xe0b040),0,1.15,-.85);
  const hood=new T.Mesh(new T.CylinderGeometry(.62,.62,1.1,8,1,true,0,Math.PI).rotateZ(Math.PI/2),M.c(0xc8202a));hood.position.set(0,1.45,-.75);hood.material.side=T.DoubleSide;inner.add(hood);
  bx(T,inner,.06,.06,1.1,M.metal,0,.7,.35);bx(T,inner,.36,.55,.26,M.c(SHIRTS[Math.floor(Math.random()*8)]),0,1.4,.55);const hd=new T.Mesh(new T.SphereGeometry(.13,8,6),M.dark);hd.position.set(0,1.82,.55);inner.add(hd);
  const w=wheels(A,inner,M,M.rwheel,.85,-.55,{f:[0],r:[-.55,.55]},.36);A.scene.add(g);return {g,parts:{inner,...w}}}
const mk=(A,c,half,cruise)=>{const t=A.body(c.g,c.parts);t.k=Math.floor(Math.random()*6);t.cruise=cruise;t.v=cruise;t.stop=0;t.half=half;return t};
CX.spawnTraffic=A=>{const r=Math.random(),T=A.THREE;window.__ktmTr=A.traffic;   // 시험용
  if(r<.36){   // 오토바이 무리: 3~6대가 한 차선에서 좌우로 비켜 달린다
    const n=3+Math.floor(Math.random()*4),lead=mk(A,makeBike(A),.55,A.rf(10,13));lead.lo=A.rf(-.6,.6);A.placeTraffic(lead,true);A.traffic.push(lead);
    for(let i=1;i<n;i++){const t=mk(A,makeBike(A),.55,lead.cruise*A.rf(.97,1.04));t.k=lead.k;t.e=lead.e;t.dir=lead.dir;t.s=Math.max(0,lead.s-i*A.rf(2.4,3.8));t.lo=A.rf(-.75,.75);
      t.x=lead.x;t.z=lead.z;t.h=lead.h;t.vx=t.vz=0;A.traffic.push(t)}
    return true}
  if(r<.48){const t=mk(A,makeTempo(A),1.6,A.rf(7,10));A.placeTraffic(t,true);A.traffic.push(t);return true}
  if(r<.57){const t=mk(A,makeMicro(A),2.7,A.rf(8,11));A.placeTraffic(t,true);A.traffic.push(t);return true}
  if(r<.61){const t=mk(A,makeRick(A),1.1,A.rf(3,4.5));t.lo=.5;A.placeTraffic(t,true);A.traffic.push(t);return true}
  if(r<.75){   // 흰 택시: 작은 차에 지붕 TAXI 등
    const c=A.makeCar(0xf4f4ee,'traffic','hatch'),M=vMats(T),bb=new T.Box3().setFromObject(c.parts.inner),top=bb.max.y;
    bx(T,c.parts.inner,.55,.2,.26,new T.MeshBasicMaterial({color:0xfff2b0}),0,top+.1,-.2);
    const t=mk(A,c,undefined,A.rf(9,12));A.placeTraffic(t,true);A.traffic.push(t);return true}
  const c=A.makeCar(CAR_COLS[Math.floor(Math.random()*CAR_COLS.length)],'traffic',['hatch','sedan','suv','hatch','pickup'][Math.floor(Math.random()*5)]);
  const t=mk(A,c,undefined,A.rf(9,13));A.placeTraffic(t,true);A.traffic.push(t);return true};

// 거리 이름: 영어 이름이 없는 길(네팔 글자)·같은 길 다른 표기
CX.stName=n=>{n=n||'';if(/[ऀ-ॿ]/.test(n))return n==='योगवीर सिंह मार्ग'?'Yogbir Singh Marg':'';return n.replace('Darbar Marg','Durbar Marg').replace('Narayanhiti path','Narayanhiti Path').replace('Dallu bridge','Dallu Bridge')};
// 미니맵: 사원 금색 점, 스투파 흰 점
CX.mini=(ctx,P2)=>{if(!TPL.length)return;ctx.save();for(const [x,z,k,t] of TPL){if(k==='c')continue;const [px,py]=P2(x,z);ctx.fillStyle=k==='s'?'#f4f0e4':'#e0b040';ctx.beginPath();ctx.arc(px,py,k==='s'?3:t>1?2.6:1.8,0,7);ctx.fill()}ctx.restore()};

CX.init=X=>{ENVX=X;
  buildTemples(X);buildFlags(X);buildWires(X);buildPigeons(X);buildWet(X);
  {const k=TEMPLES.find(t=>t.c);if(k)window.__ktmStupa=k._top}
  window.__ktm={temples:TPL.length,tihar:TIHAR_ON,LL:X.LL,roadD:X.roadD,scene:X.scene};   // 시험용
};
CX.tick=dt=>{dt=Math.min(dt,.1);
  const night=!!(ENVX&&ENVX.ENV&&ENVX.ENV.night);if(night!==lastNight&&lampM){lastNight=night;lampM.color.setHex(night?0xffc860:0xb8a070)}
  wetTick();umbTick();pigTick(dt);if(TIHAR_ON)tiharTick()};
return CX})();
