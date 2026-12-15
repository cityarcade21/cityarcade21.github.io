// 카지노 특별 손님 표정 확인(세리나표정2, 2026-12-15): node tools/tests/casino_face_shot.js <저장.jpg> [손님=ember] [주소=http://127.0.0.1:8811]
// 손님을 보이게 하고 머리 앞에서 보통 / 이김(win) / 짐(bust) / 생각(think) 표정을 찍어 한 줄로 붙인다
const {chromium}=require('playwright');const [,,OUT,CH='ember',BASE='http://127.0.0.1:8811']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>errs.push(e.message));await p.route(/fonts\.|googleusercontent|script\.google/,r=>r.abort());
 await p.goto(BASE+'/casino/?special='+CH);await p.waitForFunction(c=>{const g=GUESTS.find(x=>x.ch===c);return g&&g.fig.K},CH,{timeout:90000}).catch(()=>errs.push('손님 없음'));
 const IM=[],log=[];for(const k of [null,'win','bust','think']){if(k)await p.evaluate(([c,k])=>{const g=GUESTS.find(x=>x.ch===c);g.fig.K.fx.E=null;g.fig.K.fx.ex=0;g.fig.face(k,99)},[CH,k]);
  await p.waitForTimeout(1200);const r=await p.evaluate(c=>{const g=GUESTS.find(x=>x.ch===c),f=g.fig,K=f.K;f.visible=true;f.mixer.update(.016);f.updateMatrixWorld(true);const h=K.B.head,T=THREE,hp=h.getWorldPosition(new T.Vector3()),q=f.getWorldQuaternion(new T.Quaternion()),fw=new T.Vector3(0,0,1).applyQuaternion(q);
   const c2=new T.PerspectiveCamera(20,1,.01,50);hp.y+=.08;c2.position.copy(hp).addScaledVector(fw,.9);c2.lookAt(hp);const sz=R.getSize(new T.Vector2());R.setSize(300,300,false);R.render(scene,c2);const u=R.domElement.toDataURL('image/jpeg',.9);R.setSize(sz.x,sz.y,false);
   return {u,s:(K.fx.E&&K.fx.E.c)+':'+K.fx.ex.toFixed(2)+' FX'+K.FX.length}},CH);IM.push(r.u);log.push(r.s)}
 const p2=await b.newPage({viewport:{width:1200,height:300}});await p2.setContent('<body style="margin:0;display:flex">'+IM.map(u=>'<img width=300 height=300 src="'+u+'">').join('')+'</body>');await p2.screenshot({path:OUT,type:'jpeg',quality:85});
 console.log(CH,log.join(' '),JSON.stringify(errs.slice(0,5)));await b.close()})();
