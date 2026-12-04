// 엘 찰텐 릴스 장면(capture.js 설정). 각 장면: name(폴더), q(주소 뒤 조건: hour·wx·wind·at=경도,위도), sec(길이), warm(미리 돌릴 프레임),
// keys(누르고 있을 키), hud(계기판 보이기), title(시작 화면), setup·each(브라우저 안에서 도는 함수, 내 차는 __me())
module.exports={city:'patagonia',scenes:[
// 1) 바람: 국도, 돌풍(바람 판 보이게)
{name:'wind',q:'hour=16&wx=clear&wind=55,250,85&at=-72.8520,-49.3470',hud:false,keys:['KeyW'],sec:3.2,warm:45},
// 2) 자갈길 먼지
{name:'ripio',q:'hour=15&wx=clear&wind=30,250,45&at=-72.8945,-49.3150',keys:['KeyW'],sec:2.8,warm:30},
// 3) 과나코가 바로 앞을 건넘(차는 일정한 속도로)
{name:'guanaco',q:'hour=10&wx=clear&at=-72.8520,-49.3470',sec:3.2,warm:5,
  setup:()=>{const P=__me();window.__h0=P.h},
  each:i=>{const P=__me(),G=window.__guanacos,v=Math.max(4,11-i*.09);P.h=window.__h0;P.vx=Math.sin(P.h)*v;P.vz=Math.cos(P.h)*v;
    if(i===0){const fx=Math.sin(P.h),fz=Math.cos(P.h),rx=-fz,rz=fx;
    [[34,-9],[38,-12],[31,-14],[41,-16]].forEach(([f,r],k)=>{const q=G[k];q.x=P.x+fx*f+rx*r;q.z=P.z+fz*f+rz*r;q.h=Math.atan2(rx,rz);q.st='cross';q.t=30;q.sp=4.2+k*.3})}}},
// 4) 노을 마을: San Martín 길에서 피츠로이(서북서) 쪽을 보며 천천히
{name:'village',q:'hour=21.7&wx=clear&at=-72.8880,-49.3270',sec:3.0,warm:10,
  each:i=>{const P=__me();P.h=-2.2+i*.0015;const v=5;P.vx=Math.sin(P.h)*v;P.vz=Math.cos(P.h)*v}},
// 5) 별밤: 남쪽을 보고 천천히
{name:'stars',q:'hour=23.6&wx=clear',sec:3.6,warm:10,setup:()=>{const m=__me();m.h=0.12;m.vx=m.vz=0},
  each:i=>{const m=__me();m.h=0.12;const s=1.2;m.vx=Math.sin(m.h)*s;m.vz=Math.cos(m.h)*s}},
]};
