// 입 벌리기 확인 사진(2026-12-12 입벌림개선1): 9명 × 여러 입 모양을 한 장에.
// node tools/characters/mouth_shot.js <저장.jpg> [인물,쉼표] [모드 grid|talk|close|dbg|wire] [배율] [주소]   (서버: python3 -m http.server 8802 --bind 127.0.0.1)
const {chromium}=require('playwright');
const out=process.argv[2],ids=(process.argv[3]||'jack,kay,blackred,pixie,navis,deepdark,ember,oak,bess').split(','),mode=process.argv[4]||'grid',dsf=+(process.argv[5]||1),base=process.argv[6]||'http://127.0.0.1:8802';
const NAME={jack:'JACK',kay:'KAY',blackred:'BLACKRAY',pixie:'PIXIE',navis:'NAVIS',deepdark:'DEEPDARK',ember:'SERENA',oak:'OAK',bess:'BESS'};
const COLS={grid:[['다묾',{}],['말 .35',{open:.35}],['말 .7',{open:.7}],['최대 1',{open:1}],['오 .6',{open:.6,round:.8}],['이 .4',{open:.4,round:-.8}],['비스듬 .7',{open:.7,yaw:35}],['옆 .7',{open:.7,yaw:80}]],
  close:[['다묾',{zoom:2.4}],['.35',{open:.35,zoom:2.4}],['.7',{open:.7,zoom:2.4}],['1',{open:1,zoom:2.4}],['오',{open:.6,round:.8,zoom:2.4}],['이',{open:.4,round:-.8,zoom:2.4}],['비스듬',{open:.7,yaw:35,zoom:2.4}],['옆',{open:.7,yaw:70,zoom:2.4}],['아래서',{open:.7,pitch:-25,zoom:2.4}],['위에서',{open:.7,pitch:25,zoom:2.4}]],
  talk:[['다묾',{}],['말 .35',{open:.35}],['말 .7',{open:.7}],['비스듬 .7',{open:.7,yaw:35}],['옆 .7',{open:.7,yaw:80}]],
  dbg:[['몸 숨김 1',{open:1,zoom:2.4,hide:1}],['몸 숨김 옆',{open:1,zoom:2,hide:1,yaw:80}],['1',{open:1,zoom:2.4}],['선 1',{open:1,zoom:2.4,wire:1}],['다묾 선',{zoom:2.4,wire:1}],['옆 선',{open:1,zoom:2,yaw:80,wire:1}]],
  one:[['1',{open:1,zoom:2.4}]],one7:[['.7',{open:.7,zoom:2.4}]],
  wire:[['선 다묾',{zoom:2.4,wire:1}],['선 1',{open:1,zoom:2.4,wire:1}],['선 옆',{open:1,yaw:80,zoom:2,wire:1}]]}[mode];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1600,height:1200},deviceScaleFactor:dsf});
  p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(base+'/tools/characters/mouth_test.html');await p.waitForFunction('window.__ready');
  if(process.env.MOPT)await p.evaluate(o=>{window.__mopt=o},JSON.parse(process.env.MOPT));
  const w=+(process.env.CW||200),h=+(process.env.CH||230),rows=ids.map(id=>({cells:COLS.map(([l,o],k)=>Object.assign({id,label:(k?'':NAME[id]+' ')+l},o))}));
  const [W,H]=await p.evaluate(([rows,w,h])=>__mt.sheet(rows,w,h),[rows,w,h]);await p.setViewportSize({width:W,height:H});
  await p.screenshot({path:out,type:'jpeg',quality:88,clip:{x:0,y:0,width:W,height:H}});console.log(out,W,H);await b.close()})();
