// 분식집 B판 릴스 커버 시안 2차 8가지(1차 D처럼 궁금하게, 한글 아래 영어): COVER=tools/longform/cover_bunsik_b2.js REEL=1 PICK=ABCDEFGH node tools/longform/render5b.js <timeline.json> <글꼴> <저장>
// 글자는 y 340~740, x 90~990 (프로필 3:4 잘림 안). 작은 줄(흰색) + 큰 줄(색) + 영어
const setup=S=>{for(const o of S.sign)o.visible=false;const w=window.__C.p.K.wand;if(w)w.visible=false};   // 요술봉 별이 카운터를 뚫고 노랗게 비쳐서 숨김
const T=(a,b,en,col)=>new Function('g','W','H',`const A=${JSON.stringify([a,b,en,col])};g.textAlign='center';g.lineJoin='round';
const st=(t,y,z,c,mw)=>{g.font='900 '+z+'px KR';const w=g.measureText(t).width;if(w>mw){z=Math.floor(z*mw/w);g.font='900 '+z+'px KR'}g.lineWidth=Math.max(10,z*.16);g.strokeStyle='#1d0f14';g.strokeText(t,W/2,y);g.fillStyle=c;g.fillText(t,W/2,y)};
st(A[0],425,96,'#ffffff',860);st(A[1],612,200,A[3],860);st(A[2],708,58,'#ffffff',860);`);
const mk=(t,vis,cam,a,b,en,col)=>({t,vis,cam,setup,draw:T(a,b,en,col)});
module.exports={
 A:mk(47.6,'bpn',[[0,1.6,4.6],[0,1.5,0],50],'떡볶이집 사장이','50달러 먹음','The boss ate $50 worth','#ffd34a'),
 B:mk(45,'bp',[[-.75,1.55,3.1],[-.55,1.52,.1],50],'오늘 번 돈','단돈 5달러','We made $5 today','#7df09a'),
 C:mk(20.8,'nr',[[-.7,1.6,4.9],[.9,1.78,.5],50],'이 손님만','공짜','Free. Only for him.','#ff5fa8'),
 D:mk(15.6,'n',[[.7,1.6,1.7],[.82,1.8,-.35],50],'오늘의 추천 메뉴','비상구','Today\'s special: the fire exit','#5fe9ff'),
 E:mk(2.2,'bpn',[[0,1.25,3.9],[0,1.6,0],54],'이 가게 사장','수상하다','Something is off about the boss','#ff7a5a'),
 F:mk(40.9,'b',[[.05,1.62,1.85],[0,1.76,.05],50],'떡볶이 맛을','책으로 배움','She learned it from a book','#ffd34a'),
 G:mk(49.6,'bpnds',[[0,1.6,6.1],[0,1.56,.5],54],'공주님','딱 걸렸다','Busted, Princess','#ff5fa8'),
 H:mk(31.4,'ns',[[-.7,1.6,4.3],[.95,1.55,.5],50],'베이글 시켰는데','김밥 나옴','Ordered a bagel. Got kimbap.','#7df09a')
};
