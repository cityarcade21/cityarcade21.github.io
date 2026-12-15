// 키를 넣은 Code.gs 만들기(저장소에는 키를 넣지 않는다). 사용: node tools/stats/make_gs.js <키> <저장할 파일>
// 7번째 줄(const ADMIN_KEY = ...)만 바꾸고, 만든 코드를 가짜 Apps Script 환경에서 돌려 실제로 그 키가 통과하고
// 틀린 키는 거절되는지 확인한 뒤에만 파일을 저장한다(2026-12-15 재발 방지: 일괄 치환으로 비교 줄까지 바뀐 사고).
const fs=require('fs'),vm=require('vm');
const [key,out]=process.argv.slice(2);if(!key||!out){console.error('사용: node make_gs.js <키> <파일>');process.exit(1)}
const src=fs.readFileSync(__dirname+'/Code.gs','utf8').split('\n');
if(!/^const ADMIN_KEY = 'PUT_ADMIN_KEY_HERE';$/.test(src[6])){console.error('7번째 줄이 예상과 다름');process.exit(1)}
src[6]="const ADMIN_KEY = '"+key.replace(/'/g,"\\'")+"';";
const code=src.join('\n');
const origLines=fs.readFileSync(__dirname+'/Code.gs','utf8').split('\n');
const diff=src.map((l,i)=>l===origLines[i]?-1:i+1).filter(i=>i>0);
if(diff.join()!=='7'){console.error('7번째 줄 외에 바뀐 줄 있음:',diff);process.exit(1)}
const props={};
const ctx={PropertiesService:{getScriptProperties:()=>({getProperty:k=>props[k]||null,setProperty:(k,v)=>{props[k]=v}})},
  ContentService:{createTextOutput:s=>({s,setMimeType(){return this}}),MimeType:{JSON:1}},
  SpreadsheetApp:{getActiveSpreadsheet:()=>{throw new Error('sheet')}},CacheService:{},LockService:{}};
vm.createContext(ctx);vm.runInContext(code,ctx);
const get=k=>{try{return JSON.parse(ctx.doGet({parameter:k===null?{}:{key:k}}).s)}catch(e){return {err:e.message}}};
const bad=get('wrong'),none=get(null);
if(vm.runInContext('keyOk_({parameter:{key:'+JSON.stringify(key)+'}})',ctx)!==true){console.error('실패: 넣은 키가 통과하지 않음');process.exit(1)}
if(vm.runInContext('keyOk_({parameter:{key:"wrong"}})',ctx)!==false||bad.error!=='key'||none.error!=='key'){console.error('실패: 틀린 키가 거절되지 않음');process.exit(1)}
// 키를 이미 저장한 서버에 자리표시 파일을 다시 붙여 넣어도 저장된 키가 유지되는지
const ctx2=Object.assign({},ctx);vm.createContext(ctx2);vm.runInContext(fs.readFileSync(__dirname+'/Code.gs','utf8'),ctx2);
if(vm.runInContext('keyOk_({parameter:{key:'+JSON.stringify(key)+'}})',ctx2)!==true){console.error('실패: 저장된 키가 유지되지 않음');process.exit(1)}
fs.writeFileSync(out,code);console.log('OK: 7번째 줄만 바뀜, 키 통과·틀린 키 거절·저장 키 유지 확인 →',out);
