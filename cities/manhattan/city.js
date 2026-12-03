/* 도시 설정: 맨해튼. 도시마다 다른 "값"만 여기에 둔다. 엔진(index.html)은 window.CITY를 읽는다.
   지도 데이터는 같은 폴더의 map.js(window.CITY_MAP). 새 도시는 cities/<도시>/에 city.js와 map.js를 만들고 index.html의 두 경로를 바꾼다.
   게임에 보이는 글자는 모두 영어. */
window.CITY={
  id:'manhattan',                 // 저장 키(ca-trip-<id>)에 쓰인다. 바꾸면 저장된 돈이 안 보인다
  name:'Manhattan',               // 탭 이름, 환영 알림
  label:'MANHATTAN',              // 시작 화면 맨 위 작은 글씨
  area:'Midtown',                 // 위치 표시가 비었을 때, 폭주차 알림
  tz:'America/New_York',          // 하늘·빛을 맞추는 현지 시간대
  clock:'NYC',                    // 오른쪽 위 시각 옆 도시 약자
  lat:40.7614,lon:-73.9776,       // 날씨(Open-Meteo)를 받는 좌표
  // 지도 기준(경위도 → 게임 좌표 LL). map.js를 만들 때 쓴 원점, 회전(도), 옮김(m). 지도를 다시 만들지 않으면 바꾸지 않는다
  geo:{lon:-73.9825,lat:40.7605,rot:28.91,off:[-67,72]},
  // 켜고 끄는 기능(엔진 ENGINE_PLAN 3단계). 끄면 그 자료와 관련 물체를 쓰지 않는다
  features:{plaza:true,park:true,landmarks:true},
  goal:20000,                     // 다음 도시로 가는 여행 경비 목표
  // 시작 화면 소개 문구에서 도시마다 다른 한 문장
  blurb:'Real Midtown streets, live New York time and weather.',
  credit:'Map data: NYC Open Data (street centerlines, building footprints) · © OpenStreetMap contributors (Central Park)',
  // 전광판 글자(타임스스퀘어 주변 벽)
  billboards:['BROADWAY','NYC','LIVE','NEWS','SHOW','JAZZ','TAXI','24H'],
  // 화물 배달 미션의 목적지 이름(지도 위 실제 위치와는 상관없는 이야기용 이름)
  places:['Times Square','a SoHo loft','Chelsea Market','Central Park West','Wall Street','a Harlem jazz club','the East Village','the Brooklyn Bridge']
};
