// 시나리오 3편 미리보기(2026-12-08 사용자 선택 1·2·5): s1 같은 시간 다른 하늘, s2 케이 오로라, s5 잭의 엽서
// 걷기: 차를 세운 채 F로 내리고 W로 걸음(walk). cam: me:1이면 차가 가운데, 없으면 게임 카메라가 보던 곳(걷는 사람). k 거리 배수, dy 높이, ly 보는 높이, [처음,끝]이면 장면 동안 바뀜
const K='char=kay&',J='char=jack&',D='date=2026-12-08&',S=+(process.env.SEC||0);
const stay={drive:{v:0,until:0,stop:1}},walk={...stay,events:[{i:4,down:'KeyF'},{i:6,up:'KeyF'},{i:14,down:'KeyW'}]},halt=(n)=>({...stay,events:[...walk.events,{i:n,up:'KeyW'}]});   // halt: n프레임에 멈춰 섬
const at=(c,r,a)=>({place:{ring:[c[0],c[1],r,a]}});
const CPT=[-73.981022,40.766469],TSQ=[-73.98647,40.75638],ARC=[2.29502,48.87378],EIF=[2.29452,48.85826],NEE=[127.10266,37.51255],HAM=[13.1326,67.9461],REI=[13.0888,67.9325],VIK=[-19.00282,63.42051],TAL=[85.30792,27.70495];
const sc=(name,city,q,o,sec)=>Object.assign({name,city,q,sec:S||sec,warm:150},o);
module.exports={scenes:[
// 1. 같은 시간 다른 하늘(뉴욕 타임스스퀘어 03:24 = 서울 17:24, 2026-12-08 사용자 결정. 센트럴파크 아침판은 at(CPT,400,78.6)·hour=8.5 + 서울 22.5)
sc('s1a','manhattan',J+D+'hour=3.4&wx=clear',{...at(TSQ,60,-100),...stay,cam:{me:1,k:[14,1.4],dy:[90,1],ly:[0,5]}},4),     // 하늘에서 잭의 차로 내려옴
sc('s1b','jamsil',K+D+'hour=17.4&wx=clear',{...at(NEE,490,247),...halt(16),cam:{k:[0.9,1.7],dy:[-0.3,1.0],ly:[4,6],fov:75}},4),   // 케이가 석촌호수 섬(매직아일랜드)에 내려 롯데월드타워·노을·관람차·노란 오리를 봄, 카메라 뒤로 빠짐
sc('s1c','manhattan',J+D+'hour=3.4&wx=clear',{...at(TSQ,60,-100),...halt(50),cam:{k:[0.8,0.9],dy:-0.3,ly:3.8,fov:78}},3.4),                  // 잭이 내려서 하늘을 봄(가까이, 2026-12-09)
sc('s1d','jamsil',K+D+'hour=17.4&wx=clear',{...at(NEE,490,247),...halt(16),cam:{k:[0.8,0.9],dy:-0.3,ly:3.8,fov:78}},3.4),               // 케이가 섬에서 타워 쪽 하늘을 봄(가까이)
sc('s1e','jamsil',K+D+'hour=17.45&wx=clear',{...at(NEE,150,-100),...stay,cam:{rlon:NEE[0],rlat:NEE[1],ra:[35,60],rR:[320,1100],rH:[20,380],rY:[200,120],fov:55}},5), // 서울 하늘로 크게 빠짐
// 2. 케이, 오로라를 기다리다(로포텐 12월)
sc('s2a','lofoten',K+'date=2026-12-20&hour=12&wx=clear',{...at(REI,40,-60),...stay,cam:{me:1,k:[16,1.4],dy:[130,1],ly:[0,3]}},4),
sc('s2b','lofoten',K+'date=2026-12-20&hour=14.5&wx=clear',{...at(HAM,30,-120),...halt(30),cam:{k:[1.0,1.6],dy:[0,1],ly:[2,3.5]}},4),   // 케이가 내려 서서 바다·산을 바라봄, 카메라 뒤로 빠짐
sc('s2c','lofoten',K+'date=2026-12-20&hour=15.2&wx=clear',{...at(HAM,30,-120),...halt(30),cam:{k:1.3,yaw:[-20,15],ly:[2,3]}},3),   // 기다림: 카메라 천천히 돎(줌인 대신)
sc('s2d','lofoten',K+'date=2026-12-20&hour=22&wx=clear&aurora=1&kp=7',{...at(HAM,30,-120),...halt(40),cam:{k:[0.6,6],dy:[0,30],ly:[4,45]},warm:45},5),
// 5. 잭이 보낸 엽서
sc('s5a','paris',J+D+'hour=14&wx=clear',{...at(EIF,200,-120),...walk,cam:{k:[1,2],dy:[0,3],ly:[1,12]}},5),
sc('s5b','vik',J+'hour=13&wx=clear',{...at(VIK,60,-90),...walk,cam:{k:[0.9,1.5],ly:[1,4]}},5),
sc('s5c','kathmandu',J+'hour=13&wx=clear',{...at(TAL,30,-90),...walk,cam:{k:[9,1],dy:[45,0],ly:[0,3]}},5),
sc('s5d','jamsil',K+D+'hour=17.6&wx=clear',{...at(NEE,150,-100),...stay,cam:{me:1,yaw:180,k:[2.2,0.9],dy:[1,0],ly:[1,1]}},3),   // 케이 차 앞에서 다가감(전조등)
]};
