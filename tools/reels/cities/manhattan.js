// 맨해튼 단독 릴스(2026-12-04 사용자 대본: 타임스스퀘어 노을 → 애비뉴 노란 택시 → 센트럴 파크 내려서 뛰기 → 밤 애비뉴). 스샷 방식: 장면마다 2초 찍고 가장 좋은 한 장을 compose에서 고름
module.exports={scenes:[
// 1) 타임스스퀘어: 7번가 북쪽에서 남쪽 전광판 쪽으로, 노을
{name:'tsq',q:'hour=18.5&wx=clear&at=-73.9850,40.7600',drive:{v:8,aim:[-73.9866,40.7565]},sec:2,warm:45},
// 2) 노란 택시: 넓은 애비뉴(7번가 남쪽 방향, 타임스스퀘어 남쪽), 해 질 녘
{name:'cabs',q:'hour=19&wx=clear&at=-73.9880,40.7530',drive:{v:8,aim:[-73.9900,40.7500],snap:true},sec:2,warm:60},
{name:'cabs2',q:'hour=19&wx=clear&at=-73.9790,40.7590',drive:{v:8,aim:[-73.9770,40.7620],snap:true},sec:2,warm:60},
// 3) 센트럴 파크: 공원 서쪽 길에서 서고 내려서 공원 쪽으로 뜀(게임 좌표 직접)
{name:'park',q:'hour=18.8&wx=clear',place:{x:-432,z:-740,h:3.1416},drive:{v:9,h:3.1416,until:30,stop:15},face:{i:50,aim:[-73.9770,40.7700]},
 events:[{i:53,down:'KeyF'},{i:55,up:'KeyF'},{i:60,down:'ShiftLeft'},{i:60,down:'KeyW'}],sec:4,warm:30},
// 4) 밤 애비뉴: 7번가를 북쪽 카네기 홀·57번가 쪽으로, 해 진 직후
{name:'night',q:'hour=19.6&wx=clear&at=-73.9832,40.7630',drive:{v:8,aim:[-73.9800,40.7670],snap:true},sec:2,warm:45},
]};
