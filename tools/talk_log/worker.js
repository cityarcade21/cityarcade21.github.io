/* 미도리 알아듣기 기록(Cloudflare Worker "midori-log", D1 "midori-log"). 2026-12-30 사용자 "기록을 네가 저장해서 다음부터 네가 알아서 학습을 해"
   저장하는 것: 들은 글자, 다른 인식 후보, 고른 상황과 점수. 목소리는 받지 않는다. 사용자가 고른 범위: 비밀 주소(talk/?log=열쇠)를 한 번 연 기기만
   POST /log {k 기기 열쇠, sid, ver, eng, dev, test, items:[{t,alts,pick,score,near,ask}]} · GET /read?after=<id> (Authorization: Bearer 읽기 열쇠) → 줄들
   열쇠 자체는 어디에도 적지 않고 sha256만 변수(DEV_HASH, READ_HASH)에 둔다. 올리기: tools/talk_log/README.md */
const hex=async s=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s)))].map(b=>b.toString(16).padStart(2,'0')).join('');
const OK=['https://cityarcade21.com','https://www.cityarcade21.com'],cut=(s,n)=>String(s??'').slice(0,n);
export default{async fetch(q,env){const u=new URL(q.url),o=q.headers.get('origin'),H={'access-control-allow-origin':OK.includes(o)||/^http:\/\/localhost(:\d+)?$/.test(o||'')?o:OK[0],'access-control-allow-headers':'content-type','vary':'origin'};
 if(q.method==='OPTIONS')return new Response(null,{status:204,headers:H});
 try{
  if(q.method==='POST'&&u.pathname==='/log'){const b=JSON.parse((await q.text()).slice(0,20000));if(await hex(cut(b.k,64))!==env.DEV_HASH)return new Response('no',{status:403,headers:H});
   const at=new Date().toISOString(),S=env.DB.prepare('INSERT INTO said(at,sid,test,ver,eng,dev,t,alts,pick,score,near,ask) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)'),I=(b.items||[]).slice(0,20).filter(i=>i&&i.t);
   if(I.length)await env.DB.batch(I.map(i=>S.bind(at,cut(b.sid,16),b.test?1:0,cut(b.ver,12),cut(b.eng,16),cut(b.dev,120),cut(i.t,300),cut(JSON.stringify((i.alts||[]).slice(0,5).map(a=>cut(a,300))),1600),cut(i.pick,40),+i.score||0,cut(i.near,40),cut(i.ask,24))));
   return new Response('ok',{headers:H})}
  if(q.method==='GET'&&u.pathname==='/read'){if(await hex((q.headers.get('authorization')||'').replace(/^Bearer /,''))!==env.READ_HASH)return new Response('no',{status:403});
   const r=await env.DB.prepare('SELECT * FROM said WHERE id>? ORDER BY id LIMIT 5000').bind(+u.searchParams.get('after')||0).all();return Response.json(r.results)}
 }catch(e){return new Response('bad',{status:400,headers:H})}
 return new Response('',{status:404,headers:H})}};
