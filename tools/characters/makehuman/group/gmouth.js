// 게임 모델 입 벌리기(2026-12-13 단셀6): 공용 mouth.js를 group.js 장면에 붙임. GMOUTH(i, 벌림 0~1, 오므림 -1~1). HELPX에 mouth.js 다음에 넣음
(()=>{window.GMOUTH=(i,o,r)=>{const m=__S.MS[i];if(!m)return;
 if(m.mo===undefined){m.mo=null;try{const b=m.g2.children.find(x=>x.isSkinnedMesh&&x.name==='body');if(b&&window.Mouth)m.mo=Mouth.setup(m.M,b.geometry,m.BB.head,{id:(window.GMID||{})[i]})}catch(e){window.__LOG=(window.__LOG||'')+'LOG gmouth '+i+' '+e+'\n'}}
 if(m.mo)m.mo.set(o,r)}})();
