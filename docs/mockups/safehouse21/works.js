// 첫 페이지에 나오는 작품. 여기 한 줄을 더하면 A·B·C 시안 모두에 나온다
const G='https://play.google.com/store/apps/details?id=';
const WORKS=[
{n:'크로스레슨',k:'앱',d:'서로 가르쳐 주는 재능교환',i:'cross',l:[['웹','https://crosslesson.com/'],['구글플레이',G+'com.crosslesson.app']]},
{n:'레코디시',k:'앱',d:'나만 보거나 공개하는 메모',i:'rec',l:[['웹','https://recordish.com/'],['구글플레이',G+'com.recordish.app']]},
{n:'붉은 모래',k:'게임',d:'화성에 혼자 남은 20일',i:'red',l:[['게임 시작','https://redsand.recordish.com/']]},
{n:'사랑에 반칙이 있나요?',k:'영상',d:'36초 드라마',i:'love',l:[['회차 보기','/love/']]}];
const links=w=>w.l.map(([t,u])=>`<a href="${u}" aria-label="${w.n} ${t}">${t}</a>`).join('');
