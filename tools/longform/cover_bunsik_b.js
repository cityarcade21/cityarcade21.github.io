// 분식집 B판 릴스 커버 시안 4가지: COVER=tools/longform/cover_bunsik_b.js REEL=1 node tools/longform/render5b.js <timeline.json> <글꼴> <저장>
// 제목은 프로필 3:4 잘림(y 240~1680) 안, x 90~990. 배경은 모두 3D 무대
module.exports={
 // A 가게 간판이 곧 제목
 A:{t:2,vis:'bpn',cam:[[0,1.55,4.9],[0,1.46,0],50],
  setup:S=>{for(const o of S.sign)o.visible=false;S.B(24,11,1.6,0xd23a2a,0,26,-15.2);S.B(25,12,1,0x7a1a14,0,26,-15.9);S.vt('공주님의|분식집',300,150,62,0xfff2c8,0,26,-14.4,22,.8)},
  draw:(g,W,H)=>{}},
 // B 베스 얼굴 크게, 벽에 거짓말 한 줄
 B:{t:9.5,vis:'bpn',cam:[[.05,1.62,1.85],[0,1.76,.05],50],setup:S=>{for(const o of S.sign)o.visible=false},
  draw:(g,W,H)=>{g.textAlign='center';g.fillStyle='#8f1f1a';g.font='900 150px KR';g.fillText('먹어 본 적',W/2,440);g.fillText('없어요.',W/2,610);
   g.save();g.translate(800,1500);g.rotate(-.1);g.font='900 76px KR';const w=g.measureText('꼬치 9개 먹음').width;g.fillStyle='#ffd34a';g.fillRect(-w/2-30,-66,w+60,104);g.fillStyle='#2a1512';g.fillText('꼬치 9개 먹음',0,12);g.restore()}},
 // C 네이비스가 이르고 베스가 쳐다보는 두 사람
 C:{t:7,vis:'bn',cam:[[.4,1.6,3.0],[.38,1.56,-.1],50],setup:S=>{for(const o of S.sign)o.visible=false},
  draw:(g,W,H)=>{g.textAlign='left';g.lineJoin='round';const st=(t,x,y,z,c)=>{g.font=`900 ${z}px KR`;g.lineWidth=z*.16;g.strokeStyle='#14202e';g.strokeText(t,x,y);g.fillStyle=c;g.fillText(t,x,y)};
   st('사장님이',100,440,132,'#ffffff');st('다 드셨다.',100,600,132,'#5fe9ff')}},
 // D 손님까지 다 모인 결산
 D:{t:49.6,vis:'bpnds',cam:[[0,1.6,6.2],[0,1.42,.5],54],setup:S=>{for(const o of S.sign)o.visible=false},
  draw:(g,W,H)=>{g.textAlign='center';g.lineJoin='round';const st=(t,x,y,z,c)=>{g.font=`900 ${z}px KR`;g.lineWidth=z*.16;g.strokeStyle='#1d0f14';g.strokeText(t,x,y);g.fillStyle=c;g.fillText(t,x,y)};
   st('오늘 매출',W/2,420,104,'#ffffff');st('-45달러',W/2,620,200,'#ff5fa8')}}
};
