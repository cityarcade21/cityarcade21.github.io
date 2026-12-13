module.exports=async p=>{await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/\/index\.html|:\d+\/(\?|$)/,async r=>{if(r.request().resourceType()!=='document')return r.continue();const res=await r.fetch();let b=await res.text();
 b=b.replace('setupStalls();initPeds();','setupStalls();initPeds();window.__G={player,traffic,peds,spawnTraffic,trafficLogical,placePed,DEDGES,edgeAt,pedOffset,TSQ,QS,kayModel,kayInst,kayWalk,scene,camera,resetKay:()=>{kayMP=null},inBuilding,LL};');r.fulfill({response:res,body:b})});
await p.addInitScript(()=>{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))});};
