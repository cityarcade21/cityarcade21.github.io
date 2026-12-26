// Room1009 휴대폰 푸시 알림 서버(Cloudflare Worker, 2026-12-22 사용자 선택: 2시간 쉼이 끝나면 그 사람에게만, 서버는 Cloudflare)
// 내용 없는 푸시만 보낸다 → 알림 글(인물 말투)은 휴대폰의 room1009/sw.js가 고른다. 그래서 암호화 없이 VAPID 서명만 한다.
// KV(PUSH): "d:<보낼 시각 13자리>:<id>" = 구독 정보, "i:<id>" = 지금 걸린 d: 키. 예약 확인은 5분마다(wrangler.toml crons)
// 비밀 값 VAPID_JWK(개인키 JWK 글자)는 저장소에 넣지 않는다 — 올리는 법은 README.md
const PUB='BO4KHAKmSV22z005BKjVCvpX16dpYhiW1A69kI4K24CbxUvPIH-wmL8iUlRsOJimZnv553qIwEeQzZOZYnzsFIA';
const ORIGINS=['https://cityarcade21.com','https://www.cityarcade21.com','http://127.0.0.1:8811','http://localhost:8811'];
const MAXWAIT=3*3600e3;   // 1시간 쉼(예전 2시간)보다 너무 먼 예약은 받지 않음

const b64u=b=>btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const enc=s=>new TextEncoder().encode(s);
async function idOf(ep){const h=await crypto.subtle.digest('SHA-256',enc(ep));return b64u(h).slice(0,22)}
function cors(req){const o=req.headers.get('Origin');return{'Access-Control-Allow-Origin':ORIGINS.includes(o)?o:ORIGINS[0],'Access-Control-Allow-Methods':'POST,OPTIONS','Access-Control-Allow-Headers':'Content-Type','Vary':'Origin'}}
const J=(o,s,h)=>new Response(JSON.stringify(o),{status:s||200,headers:{'Content-Type':'application/json',...h}});

async function vapid(env,ep){
 const k=await crypto.subtle.importKey('jwk',JSON.parse(env.VAPID_JWK),{name:'ECDSA',namedCurve:'P-256'},false,['sign']);
 const u=new URL(ep),h=b64u(enc(JSON.stringify({typ:'JWT',alg:'ES256'}))),c=b64u(enc(JSON.stringify({aud:u.origin,exp:Math.floor(Date.now()/1000)+12*3600,sub:'https://cityarcade21.com/'})));
 const s=await crypto.subtle.sign({name:'ECDSA',hash:'SHA-256'},k,enc(h+'.'+c));   // WebCrypto는 이미 r||s 64바이트
 return 'vapid t='+h+'.'+c+'.'+b64u(s)+', k='+PUB;
}
async function send(env,sub){
 const r=await fetch(sub.endpoint,{method:'POST',headers:{Authorization:await vapid(env,sub.endpoint),TTL:String(6*3600),Urgency:'high','Content-Length':'0'}});
 return r.status;
}
async function unschedule(env,id){const old=await env.PUSH.get('i:'+id);if(old)await env.PUSH.delete(old);await env.PUSH.delete('i:'+id)}

export default{
 async fetch(req,env){
  const H=cors(req),p=new URL(req.url).pathname;
  if(req.method=='OPTIONS')return new Response(null,{headers:H});
  if(req.method=='GET'&&p=='/')return J({ok:1,pub:PUB},200,H);
  if(req.method!='POST')return J({err:'method'},405,H);
  let b;try{b=await req.json()}catch(e){return J({err:'json'},400,H)}
  const sub=b&&b.sub;if(!sub||typeof sub.endpoint!='string'||!/^https:\/\//.test(sub.endpoint)||sub.endpoint.length>800)return J({err:'sub'},400,H);
  const id=await idOf(sub.endpoint);
  if(p=='/unsub'){await unschedule(env,id);return J({ok:1},200,H)}
  if(p=='/sub'){
   const at=+b.at,now=Date.now();if(!(at>now-60e3&&at<now+MAXWAIT))return J({err:'at'},400,H);
   await unschedule(env,id);const key='d:'+String(Math.round(at)).padStart(13,'0')+':'+id;
   await env.PUSH.put(key,JSON.stringify({endpoint:sub.endpoint}),{expirationTtl:Math.ceil((at-now)/1000)+86400});
   await env.PUSH.put('i:'+id,key,{expirationTtl:Math.ceil((at-now)/1000)+86400});
   return J({ok:1,at},200,H);
  }
  if(p=='/test'){const st=await send(env,{endpoint:sub.endpoint});return J({ok:1,status:st},200,H)}   // 바로 한 번(시험용)
  return J({err:'path'},404,H);
 },
 async scheduled(ev,env){
  const now=Date.now();let cur;
  do{const L=await env.PUSH.list({prefix:'d:',cursor:cur,limit:500});
   for(const k of L.keys){const t=+k.name.slice(2,15);if(t>now)return;
    const v=await env.PUSH.get(k.name);const id=k.name.slice(16);
    if(v){try{const st=await send(env,JSON.parse(v));if(st>=500)continue}catch(e){continue}}   // 서버 쪽 잠깐 고장은 다음 5분에 다시
    await env.PUSH.delete(k.name);await env.PUSH.delete('i:'+id)}
   cur=L.list_complete?null:L.cursor}while(cur);
 }
};
