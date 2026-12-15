// 릴스 영상 자동 검사 묶음(2026-12-15 재발 방지).
// voice(대본.py, wav폴더): 목소리를 음성 인식으로 받아 적어 대본과 맞춰 봄(tools/voice/vo_check.py). 틀리면 throw → 영상을 만들지 않음.
//   faster-whisper가 깔린 파이썬을 VOPY로 준다(없으면 python3). 검사를 돌릴 수 없어도 throw.
// stamp(mp4, 내용): 검사를 모두 통과한 영상 옆에 <mp4>.check.json을 씀. 보내기 직전 훅(tools/hooks/presend_check.py)이 이 표를 보고 통과한 영상만 보내게 함.
const {execFileSync}=require('child_process'),fs=require('fs'),path=require('path');
exports.voice=(linesPy,vd)=>{const py=process.env.VOPY||'python3';let out;
 try{out=execFileSync(py,[path.join(__dirname,'../voice/vo_check.py'),linesPy,vd],{stdio:['ignore','pipe','ignore'],maxBuffer:1<<24}).toString()}
 catch(e){out=(e.stdout||'').toString();if(!out.trim())throw new Error('목소리 검사를 돌리지 못함(VOPY에 faster-whisper가 깔린 파이썬을 줄 것) — 영상을 만들지 않음')}
 const r=JSON.parse(out.trim().split('\n').pop());for(const l of r.lines)console.log(`목소리 ${l.ok?'통과':'실패'} ${l.name}: "${l.heard}"${l.letters.length?' 알파벳으로 읽힘 '+l.letters.join(','):''} (일치 ${l.match})`);
 if(!r.ok)throw new Error('목소리 검사 실패 — 영상을 만들지 않음');console.log('목소리 검사 통과');return r};
exports.stamp=(mp4,info)=>{const p=path.resolve(mp4),st=fs.statSync(p);fs.writeFileSync(p+'.check.json',JSON.stringify({file:path.basename(p),size:st.size,time:new Date().toISOString(),...info},null,1));console.log('검사 표 씀',p+'.check.json')};
