// 도시 편 장면(맨해튼·파리는 낮, 서울은 밤. 2026-12-04 사용자: 밤은 잘 안 보여서). drive: 목표 경위도(aim)를 보며 곧게 v m/s로 달림
module.exports={scenes:[
// 맨해튼: 타임스스퀘어 북쪽에서 남쪽 전광판 쪽으로
{name:'m_tsq',city:'manhattan',q:'hour=14&wx=clear&at=-73.9850,40.7600',drive:{v:9,aim:[-73.9866,40.7565]},sec:4.8,warm:45},
// 맨해튼: 타임스스퀘어 남쪽에서 북쪽으로(반대 방향, 행인)
{name:'m_tsq2',city:'manhattan',q:'hour=14&wx=clear&at=-73.9862,40.7568',drive:{v:6,aim:[-73.9851,40.7590],snap:true},sec:2.8,warm:30},
// 파리: 샹젤리제에서 개선문 쪽으로
{name:'p_arc',city:'paris',q:'hour=16&wx=clear&at=2.2978,48.8728',drive:{v:6,aim:[2.29502,48.87378]},sec:4.0,warm:30},
// 파리: 세느강 둑에 멈춰 서서 강 건너 에펠탑을 봄(앞이 강이라 달리면 걸림 → 일부러 v:0)
{name:'p_eiffel',city:'paris',q:'hour=16&wx=clear&at=2.2918,48.8597',drive:{v:0,aim:[2.29452,48.85826]},sec:3.4,warm:30},
// 서울: 강남역 남쪽에서 강남대로 북쪽으로 맑은 밤(간판 거리)
{name:'s_soju',city:'seoul',q:'hour=21&wx=clear&at=127.0277,37.4972',drive:{v:6,aim:[127.0271,37.5005]},sec:2.8,warm:30},
// 서울: 강남역 남쪽에서 북쪽으로 비 오는 밤(예전 강남대로 북쪽 출발은 2.5초쯤 걸려 멈춤)
{name:'s_rain',city:'seoul',q:'hour=20.5&wx=rain&at=127.0277,37.4972',drive:{v:7,aim:[127.0271,37.5005]},sec:6.6,warm:30},
]};
