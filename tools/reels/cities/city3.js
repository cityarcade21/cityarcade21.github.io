// 도시 편 2판(2026-12-04 사용자 구성): 뉴욕 콜럼버스 서클에 도착해 내려서 센트럴 파크로 / 파리 개선문 한 바퀴 / 서울 강남역에서 북쪽(신논현 쪽)으로. 글자보다 영상 위주, 약 20초
const CC=[-73.9819,40.7681],GATE=[-73.9810,40.7687],ARC=[2.29502,48.87378];
module.exports={scenes:[
// 뉴욕(게임 좌표: 공원 서쪽 끝 x=-416, 남쪽 끝 z=-697, 북쪽이 -z): 콜럼버스 서클에서 센트럴 파크 웨스트(공원 서쪽 길)를 따라 북쪽으로 → 멈춤(2.5초쯤) → 공원(동쪽) 쪽으로 돌려 내림(F) → 뛰어서(Shift+W, 7m/s) 공원 안으로. 1.4배 빠르게
{name:'ny',city:'manhattan',q:'hour=14&wx=clear',place:{x:-432,z:-740,h:3.1416},drive:{v:9,h:3.1416,until:60,stop:15},face:{i:85,aim:[-73.9770,40.7700]},
 events:[{i:88,down:'KeyF'},{i:90,up:'KeyF'},{i:96,down:'ShiftLeft'},{i:96,down:'KeyW'}],speed:1.4,sec:7,warm:30},
// 파리: 샹젤리제에서 개선문 쪽으로(1.5초만 씀)
{name:'pa_in',city:'paris',q:'hour=16&wx=clear&at=2.2978,48.8728',drive:{v:6,aim:ARC},sec:1.6,warm:30},
// 파리: 개선문 둘레 한 바퀴(반지름 45m, 차 머리를 안쪽으로 100도 돌려 드리프트처럼 → 카메라가 개선문을 봄). 낮은 속도에 6배 빠르게(카메라가 따라오게)
{name:'pa_orbit',city:'paris',q:'hour=16&wx=clear',orbit:{c:ARC,r:45,v:8,a0:-15,yaw:100},speed:6,sec:6,warm:20},
// 서울: 강남역 남쪽에서 강남대로 북쪽(신논현 쪽)으로, 밤. 1.5배 빠르게(1초마다 이동 거리로 걸림 확인)
{name:'se',city:'seoul',q:'hour=20&wx=clear&at=127.0277,37.4972',drive:{v:14,aim:[127.0250,37.5045],snap:true},speed:1.5,sec:6.8,warm:30},
]};
