// 댄스 배포 전 점검(2026-12-19 사용자 "원인분석 재발방지대책"): node tools/dance_check.js [주소]
// ① dance/ 파일에 합치기 충돌 표시(<<<<<<< ======= >>>>>>>)가 남았는지 ② 고르기 화면의 인물 버튼(RANDOM 포함)을 하나씩 눌러 춤이 시작되는지(LOADING에서 안 멈추는지), 화면 오류가 없는지
// 주소를 안 주면 저장소 뿌리에서 시험 서버(8831)를 켜고 끝나면 끔. 실제 주소 확인: node tools/dance_check.js https://cityarcade21.com/dance/
// 끝에 "문제 없음" 또는 "문제 N개"를 찍고, 문제가 있으면 종료 코드 1
const fs=require('fs'),path=require('path'),{spawn}=require('child_process'),{chromium}=require('playwright');
const ROOT=path.join(__dirname,'..'),bad=[];
for(const f of fs.readdirSync(path.join(ROOT,'dance')))if(/\.(html|js)$/.test(f)){const L=fs.readFileSync(path.join(ROOT,'dance',f),'utf8').split('\n');L.forEach((l,i)=>{if(/^(<{7}|={7}|>{7})( |$)/.test(l))bad.push(`dance/${f}:${i+1} 합치기 충돌 표시`)})}
(async()=>{let srv=null,url=process.argv[2];
  if(!url){srv=spawn('python3',['-m','http.server','8831','--bind','127.0.0.1'],{cwd:ROOT,stdio:'ignore'});url='http://127.0.0.1:8831/dance/';await new Promise(r=>setTimeout(r,1000))}
  const b=await chromium.launch();try{const p=await b.newPage({viewport:{width:390,height:844}});let errs=[];p.on('pageerror',e=>errs.push(e.message));
    await p.goto(url);await p.waitForFunction(()=>typeof girls!=='undefined'&&Object.keys(girls).length,null,{timeout:60000}).catch(()=>bad.push('첫 화면 인물 불러오기 실패(LOADING에서 멈춤?) '+errs.join(' | ')));
    const C=await p.evaluate(()=>[...document.querySelectorAll('[data-c]')].filter(e=>e.style.display!=='none').map(e=>e.dataset.c)).catch(()=>[]);
    for(const c of C){errs=[];await p.evaluate(()=>{const k=document.getElementById('club');if(k)k.style.display='none';select()});await p.waitForTimeout(500);
      await p.evaluate(c=>document.querySelector('[data-c="'+c+'"]').click(),c);
      const ok=await p.waitForFunction(()=>phase==='dance'&&cur,null,{timeout:30000}).then(()=>1,()=>0);
      const who=ok?await p.evaluate(()=>cur.c+'/'+(cur.f&&cur.f.id)):'';
      if(!ok||errs.length)bad.push(`${c}: ${ok?'춤 시작함':'춤 시작 안 됨'} ${errs.join(' | ')}`);else console.log('통과',c,who)}
  }finally{await b.close();if(srv)srv.kill()}
  if(bad.length){console.log('문제 '+bad.length+'개\n'+bad.join('\n'));process.exit(1)}console.log('문제 없음')})();
