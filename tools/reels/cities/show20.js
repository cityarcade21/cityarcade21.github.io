// 장면 시안 20(docs/mockups/reels_storyboard.html)을 실제 게임으로. 홀수 케이, 짝수 잭(2026-12-08 사용자). 미리보기용 짧게
const K='char=kay&',J='char=jack&',ARC=[2.29502,48.87378],EIF=[2.29452,48.85826],FR=[-73.0431,-49.2714],MIT=[-110.1000,36.9870];
const out=(n)=>({drive:{v:9,h:n.h,until:3,stop:8},events:[{i:10,down:'KeyF'},{i:12,up:'KeyF'},{i:18,down:'KeyW'}]});   // 멈추고 내려서 걷기
module.exports={scenes:[
{name:'01',city:'manhattan',q:K+'hour=21&wx=clear&at=-73.9850,40.7600',drive:{v:8,aim:[-73.9866,40.7565]},cam:{k:2.6,dy:70,me:1},sec:0.5,warm:45},
{name:'02',city:'manhattan',q:J+'hour=21&wx=rain&at=-73.9850,40.7600',drive:{v:8,aim:[-73.9866,40.7565]},cam:{k:0.85,dy:-0.9,ly:2.2,me:1},sec:0.5,warm:45},
{name:'03',city:'manhattan',q:K+'hour=16.6&wx=clear',place:{x:-432,z:-740,h:3.1416},face:{i:8,aim:[-73.9770,40.7700]},...out({h:3.1416}),cam:{yaw:150,k:0.45,ly:0.6},sec:2.4,warm:30},
{name:'04',city:'manhattan',q:J+'hour=19&wx=fog&at=-73.9832,40.7630',drive:{v:8,aim:[-73.9800,40.7670],snap:true},cam:{fov:16,k:5.5,dy:1.5,ly:1,me:1},sec:0.5,warm:45},
{name:'05',city:'paris',q:K+'hour=20.3&wx=clear',orbit:{c:ARC,r:45,v:8,a0:-15,yaw:100},speed:6,cam:{k:1.5,dy:10,ly:6},sec:0.5,warm:20},
{name:'06',city:'paris',q:J+'hour=7.2&wx=fog&at=2.2918,48.8597',drive:{v:0,aim:EIF},events:[{i:4,down:'KeyF'},{i:6,up:'KeyF'},{i:10,down:'KeyW'}],cam:{k:0.9,dy:0.5,ly:3},sec:1.6,warm:30},
{name:'07',city:'paris',q:K+'hour=13&wx=clear&at=2.2978,48.8728',drive:{v:6,aim:ARC},cam:{yaw:180,k:0.33,dy:0.4,ly:0.6,me:1},sec:0.5,warm:30},
{name:'08',city:'seoul',q:J+'hour=21&wx=rain&at=127.0277,37.4972',drive:{v:12,aim:[127.0271,37.5005],snap:true},sec:0.5,warm:45},
{name:'09',city:'seoul',q:K+'hour=19&wx=clear&at=127.0277,37.4972',drive:{v:6,aim:[127.0271,37.5005],snap:true},cam:{k:3,dy:85,me:1},sec:0.5,warm:45},
{name:'10',city:'seoul',q:J+'hour=21&wx=snow&at=127.0277,37.4972',...out({}),cam:{yaw:160,k:0.7,dy:0.5,ly:1},sec:2.4,warm:30},
{name:'11',city:'vik',q:K+'hour=12.6&wx=cloudy&at=-19.01826,63.41394',drive:{v:7,aim:[-19.0280,63.4040],snap:true},cam:{k:3,dy:28,me:1},sec:0.5,warm:45},
{name:'12',city:'vik',q:J+'hour=1&wx=clear&aurora=1&kp=7&at=-19.0105,63.4209',...out({}),face:{i:8,aim:[-19.0105,63.4800]},cam:{k:1.3,dy:0.8,ly:5},sec:2.4,warm:400},   // 오로라는 천천히 밝아져서 오래 미리 돌림,
{name:'13',city:'vik',q:K+'hour=13&wx=rain&at=-19.0488,63.4546',drive:{v:8,aim:[-19.04611,63.40463],snap:true},sec:0.5,warm:45},
{name:'14',city:'lofoten',q:J+'date=2026-12-20&hour=12&wx=snow&at=13.1326,67.9461',drive:{v:8,aim:[13.1160,67.9420],snap:true},cam:{yaw:85,k:1.8,dy:3,me:1},sec:0.5,warm:45},
{name:'15',city:'lofoten',q:K+'date=2026-12-20&hour=22&wx=clear&aurora=1&at=13.0888,67.9325',drive:{v:5,aim:[13.0790,67.9295],snap:true},cam:{k:0.9,dy:-0.6,ly:3.5,me:1},sec:0.5,warm:45},
{name:'16',city:'lofoten',q:J+'date=2026-06-21&hour=0.5&wx=clear&at=13.1160,67.9420',drive:{v:8,aim:[13.0888,67.9325],snap:true},cam:{k:4,dy:70,me:1},sec:0.5,warm:45},
{name:'17',city:'patagonia',q:K+'hour=5.6&wx=clear&at=-72.8760,-49.3385',drive:{v:8,aim:FR,snap:true},cam:{k:1,dy:0,ly:2.5,me:1},sec:0.5,warm:45},
{name:'18',city:'patagonia',q:J+'hour=11&wx=clear&wind=60,250,85&at=-72.8520,-49.3470',sec:1.2,warm:5,
  setup:()=>{const P=__me();window.__h0=P.h},
  each:i=>{const P=__me(),G=window.__guanacos,v=6;P.h=window.__h0;P.vx=Math.sin(P.h)*v;P.vz=Math.cos(P.h)*v;
    if(i===0&&G){const fx=Math.sin(P.h),fz=Math.cos(P.h),rx=-fz,rz=fx;[[16,-3],[20,-6],[14,-7]].forEach(([f,r],k)=>{const q=G[k];if(!q)return;q.x=P.x+fx*f+rx*r;q.z=P.z+fz*f+rz*r;q.h=Math.atan2(rx,rz);q.st='cross';q.t=30;q.sp=2+k*.3})}},cam:{fov:40}},
{name:'19',city:'valley',q:K+'hour=16.8&wx=clear&at=-110.0005,37.0905',drive:{v:10,aim:MIT,snap:true},cam:{k:1.6,dy:3,me:1},sec:0.5,warm:45},
{name:'20',city:'valley',q:J+'hour=21.5&wx=clear&at=-110.0005,37.0905',...out({}),cam:{yaw:180,k:0.8,dy:0.3,ly:3},hideDust:true,sec:2.4,warm:30},
]};
