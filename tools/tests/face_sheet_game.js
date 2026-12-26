// 세리나표정1(2026-12-14): 게임 모델 표정 43개(face_mh.js) 시트. node tools/tests/face_sheet_game.js <모델json> <저장접두어>  env: TEX(얼굴그림) EX(값 덮어쓰기 json) ONLY MG(입 값 배율) SL=0,0.9(입꼬리 아랫입술 맞춤) NM=1(법선 다시) PHONE=1(390x844) ID·FILE·TITLE(인물, 기본 ember) Z CY CX. 서버 8811
// 세리나 표정 사진: node shot.js <모델json> <저장png접두어> [얼굴js]   서버 8811
const {chromium}=require('playwright'),fs=require('fs');
const [,,MODEL,OUT,FJ]=process.argv;const ID=process.env.ID||'ember',FILE=process.env.FILE||'ember_game.json',TITLE=process.env.TITLE||'세리나';
const src=fs.readFileSync(FJ||'room1009/face_mh.js','utf8');
const L=[...src.matchAll(/\['([AB]\d\d)','(\d+)','([^']*)',(\{[^}]*\})/g)].map(m=>[m[1],m[3],JSON.parse(m[4])]);
const EX=process.env.EX?JSON.parse(fs.readFileSync(process.env.EX)):{};for(const k in EX){const i=L.findIndex(x=>x[0]===k);if(i>=0)L[i][2]=EX[k];else L.push([k,EX[k].nm||k,EX[k].w])}
const ONLY=process.env.ONLY?process.env.ONLY.split(','):null;const LL=ONLY?L.filter(x=>ONLY.includes(x[0])):L;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:260,height:260},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
 if(process.env.TEX)await p.route('**/chars/'+ID+'/body.jpg',r=>r.fulfill({body:fs.readFileSync(process.env.TEX),contentType:'image/jpeg'}));
 await p.route('**/chars/'+ID+'/'+FILE,r=>r.fulfill({body:fs.readFileSync(MODEL),contentType:'application/json'}));
 await p.addInitScript(s=>{window.__scene=s},{title:'',nofloor:true,props:[],cam:{x:0,y:9,z:45,lx:0,ly:8,lz:0,fov:30},people:[{id:ID,x:0,z:0,yaw:0}]});
 await p.goto('http://127.0.0.1:8811/tools/characters/group_photo.html');await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});
 await p.addScriptTag({url:'/tools/characters/mouth.js'});if(process.env.MOJS)await p.addScriptTag({path:process.env.MOJS});
 await p.evaluate(([MK,NM,MG,SL,MID])=>{const {P}=window.__GP,K=P[0].K,L=[];K.root.traverse(m=>{if(m.isSkinnedMesh)L.push(m)});const E=[];
   for(const m of K.M.meshes){if(!m.morph)continue;const me=L.find(x=>x.geometry.attributes.position.count===m.pos.length&&!x.__u);if(!me)continue;me.__u=1;E.push({body:m.name==='body',g:me.geometry,mo:m.morph,a:me.geometry.attributes.position,b:Float32Array.from(me.geometry.attributes.position.array)})}
   const eb=E.find(e=>e.body);const hc=K.B.head.children.length;const MO=Mouth.setup(K.M,eb.g,K.B.head,{id:MID,srgb:1});window.__mch=K.B.head.children.slice(hc);if(MO.cover)MO.cover();const o0=Float32Array.from(MO.o0);
   const BP=K.M.meshes.find(m=>m.name==='body').pos,hw=MO.hw,ln=ch=>{const q=ch.map(i=>[BP[i][0],i]).sort((a,b)=>a[0]-b[0]);return q};const QU=ln(MO.c1),QL=ln(MO.c2);
   const itp=(q,x,f)=>{if(x<=q[0][0])return f(q[0][1]);for(let k=1;k<q.length;k++)if(x<=q[k][0]){const a=q[k-1],b=q[k],t=b[0]-a[0]<1e-7?1:(x-a[0])/(b[0]-a[0]);const fa=f(a[1]),fb=f(b[1]);return fa.map((v,j)=>v+(fb[j]-v)*t)}return f(q[q.length-1][1])};
   const sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
   window.__seal=(A,DR,FAL,OF)=>{const dsp=i=>[A[3*i]-o0[3*i],A[3*i+1]-o0[3*i+1],A[3*i+2]-o0[3*i+2]],py=i=>[BP[i][1]];const xs=QU.map(q=>q[0]),x0=Math.min(...xs),x1=Math.max(...xs);
     const cor=[];for(let v=0;v<BP.length;v++){const p=BP[v],dx=Math.abs(p[0])/hw;if(dx>1.4)continue;const x=Math.min(x1,Math.max(x0,p[0])),yl=itp(QL,x,py)[0],yu=itp(QU,x,py)[0];
       if(p[1]>yl+.02*hw||p[1]<yl-FAL*hw)continue;const dU=itp(QU,x,dsp),dL=itp(QL,x,dsp);const w=sm(0,1,1-(yl-p[1])/(FAL*hw))*sm(DR,DR+.4,dx)*(1-sm(1.1,1.4,dx))*OF;if(w<1e-3)continue;cor.push([v,w*(dU[0]-dL[0]),w*(dU[1]-dL[1]),w*(dU[2]-dL[2])])}
     for(const [v,a,b,c] of cor){A[3*v]+=a;A[3*v+1]+=b;A[3*v+2]+=c}};
   window.__set=W=>{for(const e of E){const a=e.body?MO.o0:e.a.array;a.set(e.body?o0:e.b);for(const k in W){if(k==='mouth-open'||k==='round')continue;const D=e.mo[k],v=W[k]*(k.startsWith('mouth-')?MG:1);if(!D||!v)continue;for(let q=0;q<D.i.length;q++){const j=3*D.i[q];a[j]+=D.d[3*q]*v;a[j+1]+=D.d[3*q+1]*v;a[j+2]+=D.d[3*q+2]*v}}e.a.needsUpdate=true}if(SL)window.__seal(MO.o0,SL[0],SL[1],1-sm(.03,.25,(W['mouth-open']||0)*MK));MO.set(Math.min(1,(W['mouth-open']||0)*MK),W.round||0);if(NM){eb.g.computeVertexNormals()}}},[+(process.env.MK||1.2),+(process.env.NM||0),+(process.env.MG||1),process.env.SL?process.env.SL.split(',').map(Number):null,ID]);
 const shots=[];for(const [lab,nm,W] of LL){await p.evaluate(([W,Z,CY,CX])=>{const {T,P,cam,r,sc}=window.__GP,K=P[0].K;window.__set(W);K.root.updateMatrixWorld(true);const h=K.B.head.getWorldPosition(new T.Vector3()),s=K.B.head.getWorldScale(new T.Vector3()).x;
    const hd=K.BD.head,L=Math.hypot(hd.tail[0]-hd.head[0],hd.tail[1]-hd.head[1],hd.tail[2]-hd.head[2])*s,c=h.clone().add(new T.Vector3(0,L*CY,L*.5));
    cam.fov=20;cam.aspect=1;cam.near=.05;cam.updateProjectionMatrix();c.x+=L*CX;const d=L*Z;cam.position.set(c.x,c.y,c.z+d);cam.lookAt(c);r.render(sc,cam)},[W,+(process.env.Z||2.3),+(process.env.CY||.1),+(process.env.CX||0)]);
   shots.push([lab,nm,(await p.screenshot()).toString('base64')])}
 if(process.env.PHONE){const per=15;let no=0;for(let s=0;s*per<shots.length;s++){const g=shots.slice(s*per,s*per+per);const pg=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
  await pg.setContent('<body style="margin:0;background:#1d1626;font:12px sans-serif;color:#fff"><div style="padding:10px 12px 6px;font-size:15px;font-weight:bold">'+TITLE+' 표정 '+(s*per+1)+'–'+(s*per+g.length)+' / '+shots.length+'</div><div style="display:flex;flex-wrap:wrap;padding:0 0 0 0">'+g.map(([l,n,s])=>'<div style="width:130px;height:158px;text-align:center"><img width=126 height=126 style="border-radius:8px" src="data:image/png;base64,'+s+'"><div>'+(++no)+'. '+n+'</div></div>').join('')+'</div></body>');await pg.screenshot({path:OUT+'_'+(s+1)+'.png'});await pg.close()}console.log('phone');await b.close();return}
 const per=+(process.env.PER||20);for(let s=0;s*per<shots.length;s++){const g=shots.slice(s*per,s*per+per);
  await p.setViewportSize({width:1040,height:Math.ceil(g.length/4)*290});
  await p.setContent('<body style="margin:0;display:flex;flex-wrap:wrap;background:#222;font:15px sans-serif;color:#fff">'+g.map(([l,n,s])=>'<div style="width:260px;height:290px;text-align:center"><img width=260 height=260 src="data:image/png;base64,'+s+'"><div>'+l+' '+n+'</div></div>').join('')+'</body>');
  await p.screenshot({path:OUT+'_'+(s+1)+'.png'})}
 console.log('shots',shots.length);await b.close()})();
