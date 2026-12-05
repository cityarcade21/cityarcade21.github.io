/* 카트만두 자유 시점 사진(엔진 장면을 따로 만든 카메라로 찍음, 확인용): node tools/tests/ktm_view.js <폴더> [주소]
   VIEWS: [이름, 주소 옵션, 카메라 경도,위도,높이, 보는 곳 경도,위도,높이] */
const {chromium}=require('playwright');
const OUT=process.argv[2]||'.',BASE=(process.argv[3]||'http://127.0.0.1:8802/').replace(/\/?$/,'/');
const V=[
  ['v1_durbar','hour=17',[85.3083,27.7030,14],[85.3062,27.7044,6]],
  ['v2_north','hour=8',[85.3170,27.7065,40],[85.3170,27.7300,30]],
  ['v3_stupa','hour=21',null,null],
  ['v5_street','hour=8',[85.3176,27.7075,2.2],[85.3176,27.7200,3]],
  ['v6_road','hour=8',[85.3146,27.7085,2.2],[85.3146,27.7200,3]],
  ['v4_maju','hour=11',[85.3070,27.7037,8],[85.3062,27.70428,8]]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  for(const [n,q,c,t] of V){if(process.env.ONLY&&!n.includes(process.env.ONLY))continue;const ctx=await b.newContext({viewport:{width:390,height:844}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
    await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
    const at=c?`&at=${c[0]},${c[1]}`:'&at=85.3099,27.7087';
    await p.goto(BASE+'?city=kathmandu&wx=clear&'+q+at,{waitUntil:'load',timeout:120000});
    await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(6000);
    await p.evaluate(([c,t])=>{const K=window.__ktm,T=THREE;let cp,tp;
      if(!c){const s=window.__ktmStupa;cp=[s[0]+s[3]*4,s[3]*1.4,s[2]+s[3]*3];tp=[s[0],s[3]*1.2,s[2]]}
      else{const a=K.LL(c[0],c[1]),bb=K.LL(t[0],t[1]);cp=[a[0],c[2],a[1]];tp=[bb[0],t[2],bb[1]]}
      const cam=new T.PerspectiveCamera(60,390/844,.5,3000);cam.position.set(...cp);cam.lookAt(...tp);
      const r=new T.WebGLRenderer({antialias:true});r.setSize(390,844);r.domElement.style.cssText='position:fixed;left:0;top:0;z-index:99999';document.body.appendChild(r.domElement);
      window.__dbg=()=>r.render(K.scene,cam);r.render(K.scene,cam)},[c,t]);
    await p.waitForTimeout(800);await p.evaluate(()=>window.__dbg());
    await p.screenshot({path:OUT+'/'+n+'.png'});console.log(n,errs.slice(0,2));await ctx.close()}
  await b.close()})();
